"""Optional CPU replay of a cubic band scan or one indexed interval.
Runs locally with Python 3, SymPy and clang or GCC. No runtime downloads.
The shared library is built in a temporary folder. No search cutoff is
treated as evidence of a counterexample.
"""
import argparse
import ctypes as ct
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
from struct import pack
from math import gcd, isqrt
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from collections import defaultdict
from sympy import isprime, primerange
from sympy.external.ntheory import jacobi

HERE = Path(__file__).resolve().parent
W = 120120
SIX = (1,121,169,289,361,529)
U, I = ct.c_uint64, ct.c_uint32


def build(tmp):
    win = os.name == "nt"
    cc = os.getenv("CC") or shutil.which("clang") or shutil.which("gcc")
    if not cc:
        raise RuntimeError("Set CC to a C compiler. On Windows use Clang with LLD.")
    lib = Path(tmp)/("cf.dll" if win else "cf.so")
    params = ["-O3", "-march=native", "-fno-builtin", "-shared"]
    if win:
        params += ["-nostdlib", "-fuse-ld=lld", "-Wl,--entry,DllMainCRTStartup"]
    else:
        params += ["-fPIC"]
    subprocess.run([cc,*params,str(HERE/"short-cf-sieve.c"),"-o",str(lib)],check=True)
    dll = ct.CDLL(str(lib))
    dll.sieve.restype = ct.c_int64
    dll.sieve.argtypes = [U,I,I,ct.c_void_p,ct.c_void_p,U,ct.c_void_p,ct.c_void_p,
                          ct.c_void_p,ct.c_void_p,I]
    dll.search.restype = None
    dll.search.argtypes = [ct.c_void_p,I,ct.c_void_p,ct.c_void_p,I,ct.c_void_p]
    return dll


def witness(p, q):
    if q < 2 or q >= p or not p % q:
        return False
    r = (-p) % q
    return (q+1) % r == 0 and pow(q,(p-1)//2,p) == p-1


def first_q(p, limit):
    for q in range(2,min(p,limit+1)):
        if witness(p,q):
            return q
    return None


def make_rules(bound, E):
    # Each rule gives (p mod g, t mod e) for p = a + W t.
    # The offset depending on a is subtracted in row_rules.
    divs = [[] for _ in range(bound+1)]
    for r in range(1, (bound+1)//2+1):
        for q in range(2*r-1,bound+1,r):
            if q > r:
                divs[q].append(r)
    rules = defaultdict(lambda: defaultdict(list))
    for q in range(2,bound+1):
        g = gcd(W,q)
        e = q//g
        if e > E:
            continue
        inv = pow(W//g,-1,e)
        odd = q//(q&-q)
        for r in divs[q]:
            if jacobi(-r,odd) == -1:
                rules[g][-r % g].append((e,inv,r))
    for l in primerange(2,E+1):
        if W % l:
            rules[1][0].append((l,pow(W,-1,l),0))
    return rules


def row_rules(a,rules):
    row = []
    for g,groups in rules.items():
        for e,inv,r in groups.get(a%g,()):
            if e == 1:
                return None
            row.extend((e, -((a+r)//g)*inv % e))
    return row


def runrow(sieve,a,top,cutoff,E,depth,rules,cap):
    start = a + W*max(0,(cutoff-a)//W+1)
    length = (top-start)//W+1
    if length <= 0:
        return 0,[]
    rr = []
    for e,u in zip(rules[::2],rules[1::2]):
        rr.extend([e,(u-(start-a)//W)%e])
    mem = (U*(E*(E+1)//2))()
    work = (U*1024)()
    masks = (U*(3*(E+1)))()
    order = (I*(E+1))()
    out = (U*cap)()
    entries = (I*len(rr))(*rr)
    count = sieve(length,E,len(rr)//2,entries,out,cap,mem,work,masks,order,depth)
    if count < 0:
        raise RuntimeError("Output buffer full. No result for this interval.")
    return length, [start+W*j for j in out[:count]]


DATA = HERE.parent / "data"


def survivors(dll, workers, after, top, bound, period, limit):
    """Get all (p,Q3) in (after,top] with p>bound and Q3>bound."""
    assert 32 <= bound <= after < top <= 10**18
    assert 1 <= period <= bound <= limit <= 500000
    rules = make_rules(bound, period)
    # Primes outside SIX are settled by 2, 3, 5 or 7. All factors of W are <32.
    rows = [(a, row_rules(a, rules)) for a in range(1, W, 8)
            if a % 840 in SIX and gcd(a, W) == 1]
    qs = [q for q in range(period+1, limit+1) if q > bound or q//gcd(q,W) > period]
    qq = (I*len(qs))(*qs)
    inv = (U*len(qs))(*((1 << 64)//q for q in qs))

    def scan_row(row):
        a, rr = row
        if rr is None:
            return []
        _, candidates = runrow(dll.sieve, a, top, after, period, 20, rr, 200000)
        ps = [p for p in candidates if isqrt(p)**2 != p]
        n = len(ps)
        arr, ans = (U*n)(*ps), (I*n)()
        dll.search(arr, n, qq, inv, len(qs), ans)
        result = []
        for p, q in zip(ps, ans):
            if q:
                r = (-p) % q
                assert 2 <= q < p and r and (q+1) % r == 0 and jacobi(q,p) == -1
            if (not q or q > bound) and isprime(p):
                if not q:
                    raise ValueError(f"Unresolved prime {p} at cutoff {limit}")
                assert witness(p, q)
                result.append((p, q))
        return result

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return sorted(pair for batch in pool.map(scan_row, rows) for pair in batch)


def replay_bands(dll, workers, end, alternate):
    b = 47 if alternate else 32
    found = []
    for p in primerange(5, b**3 + 1):
        if p % 4 == 1:
            q = first_q(p, p-1)
            assert q is not None, p
            if q**3 >= p:
                found.append((p, q))
    while b < end:
        c = min(2*b, end)
        pairs = survivors(dll, workers, b**3, c**3, b, min(b, 420), 100000)
        found.extend((p, q) for p, q in pairs if q**3 >= p)
        print("Through", c**3, "cumulative exceptions", len(found), flush=True)
        b = c
    data = json.loads((DATA / "cf-cuberoot-exceptions.json").read_text(encoding="ascii"))
    assert found == [(p, q) for p, q in data["exceptions"] if p <= end**3]
    print("Cube exception list agrees through", end**3)


def replay_shard(dll, workers, index):
    with (DATA / "sweep.csv").open(encoding="ascii", newline="") as fp:
        row = list(csv.DictReader(fp))[index]
    lo, hi = index * 10**15, (index+1) * 10**15
    assert int(row["after"]) == lo and int(row["top"]) == hi
    if index == 0:
        for p in primerange(5, 10001):
            if p % 4 == 1:
                assert first_q(p, p-1) is not None
    pairs = survivors(dll, workers, max(lo, 10000), hi, 10000, 1100, 500000)
    digest = sha256(b"".join(pack("<QI", p, q) for p, q in pairs)).hexdigest()
    print("Interval", index, "count", len(pairs), "SHA-256", digest)
    assert digest == row["sha256"]
    assert len(pairs) == int(row["count"])
    assert sum(not isprime(q) for p, q in pairs) == int(row["composite"])
    assert sum((p+1) % q == 0 for p, q in pairs) == int(row["two_step"])
    assert max(pairs, key=lambda t: t[1]) == (int(row["peak_p"]), int(row["peak_Q3"]))
    exceptions = [(p, q) for p, q in pairs if q**3 >= p]
    assert len(exceptions) == int(row["cube_failures"])
    data = json.loads((DATA / "cf-cuberoot-exceptions.json").read_text(encoding="ascii"))
    assert exceptions == [(p, q) for p, q in data["exceptions"] if lo < p <= hi and q > 10000]
    print("Interval matches the summary.")


def main():
    global W
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--shard", type=int, help="Replay one full interval, numbered 0 to 999.")
    mode.add_argument("--bands", action="store_true", help="Replay the bands through 10000 cubed.")
    parser.add_argument("--alternate", action="store_true", help="Change stride and band boundaries.")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    if not 1 <= args.jobs <= 64:
        parser.error("--jobs must be between 1 and 64")
    if args.shard is not None and not 0 <= args.shard < 1000:
        parser.error("--shard must be between 0 and 999")
    W = 185640 if args.alternate else 120120
    with TemporaryDirectory() as tmp:
        dll = build(tmp)
        try:
            if args.shard is not None:
                replay_shard(dll, args.jobs, args.shard)
            else:
                replay_bands(dll, args.jobs, 10000 if args.bands else 100, args.alternate)
        finally:
            if os.name == "nt":
                import _ctypes
                _ctypes.FreeLibrary(dll._handle)


if __name__ == "__main__":
    main()
