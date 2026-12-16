"""Compare integer and positive rational heights on the 625 archived #242 inputs.

Run with Python 3.9+ from any directory. No network or third-party packages.
The archived list is input. This script does not certify completeness up to 10^18.
See the adjacent README for definitions and the scope of the computation.
"""
import csv
import json
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "data"
HARD = {1, 121, 169, 289, 361, 529}


def is_prime(p):
    return p >= 3 and p % 2 and all(p % d for d in range(3, isqrt(p) + 1, 2))


def neg(p, a):
    return pow(a, (p - 1) // 2, p) == p - 1


def short(p, a):
    """Direct ceiling Euclidean algorithm, including length two."""
    x, y = p, a
    for _ in range(3):
        x, y = y, (-x) % y
        if y == 0:
            return True
    return False


def height(p, q):
    """Endpoints cost q. Enumerate the middle pair n <= z below q."""
    h, u, v = q, q, 1
    for n in range(2, q):
        if n >= h:
            break
        # z = -p (mod n) is necessary. Test the full product as well.
        for z in range(n + (-p) % n, h, n):
            if (p + n + z) % (n * z) == 0 and neg(p, n * z):
                h, u, v = z, n, z
                break
    return h, u, v


def check_by_slopes(p, h, u, v):
    """Check the winner, then scan all smaller fractions in both orientations."""
    assert gcd(u, v) == 1 and h == max(u, v)
    a = u * pow(v, -1, p) % p
    assert short(p, a) and neg(p, a)
    for den in range(1, h):
        inverse = pow(den, -1, p)
        for num in range(1, h):
            b = num * inverse % p
            if short(p, b) and neg(p, b):
                raise AssertionError((p, h, num, den))
    return a


def recover(p, a):
    """Reconstruct a sorted solution from one witness, with exact checks."""
    assert 2 <= a < p and neg(p, a)
    n = (-p) % a
    assert n and (a + 1) % n == 0
    m, z = (a + 1) // n, (p + n) // a
    assert m*n*z == p + n + z
    for s, t in [(n, z), (z, n)]:
        y = m*t - 1
        if m % 4 == 0:
            c = m // 4
            triple = (c*s*t, p*c*s, p*c*t)
        elif s % 4 == 0:
            c = s // 4
            triple = (c*y, p*c*m, p*c*m*y)
        elif (m*s - 1) % 4 == 0:
            c = (m*s - 1) // 4
            triple = (c*t, c*t*y, p*c*y)
        else:
            continue
        x, y, z = sorted(triple)
        assert 0 < x < y < z and 4*x*y*z == p*(y*z + x*z + x*y)
        return x, y, z
    raise AssertionError((p, a))


def check_split_example():
    """Check one numerical example independently of the list."""
    p, r, t = 564551057070001, 23, 31
    base = lcm(*range(1, t))
    assert p > 2 * t * t and is_prime(p)
    assert p % r == 7 and (p - 1) % (base // r) == 0 and (p + 2) % t == 0
    assert next(k for k in range(2, t + 1) if neg(p, k)) == r
    assert next(k for k in range(2, t + 1) if neg(p, k) and short(p, k)) == t
    assert all((p * b + a) % (4*a*b*d - 1)
               for a in range(1, 6) for b in range(1, 6) for d in range(1, 6)
               if 4*a*b*d - 1 < r)
    assert (3*p + 2) % r == 0
    w = (3*p + 2) // r
    xyz = (2*w, 6*p, 3*p*w)
    assert 0 < xyz[0] < xyz[1] < xyz[2]
    assert sum(Fraction(1, x) for x in xyz) == Fraction(4, p)
    check_by_slopes(p, t, t, 1)
    print("separation sample", p, "h=QII", r, "J=Q3", t)


def check_summary(inputs):
    """Check the index against recorded totals. This does not reproduce the sieve."""
    path = ROOT / "sweep.csv"
    fingerprint = "c2008f34413a593b447bfc917c45ce83e970e715ad1ecd10c2361efee1791b96"
    assert sha256(path.read_bytes().replace(b"\\r\\n", b"\\n")).hexdigest() == fingerprint
    with path.open(newline="", encoding="ascii") as f:
        reader = csv.reader(f)
        assert next(reader) == "index after top count composite two_step cube_failures peak_p peak_Q3 sha256".split()
        rows = list(reader)
    assert len(rows) == 1000
    large = [(p, q) for p, q in inputs if q > 10000]
    for i, row in enumerate(rows):
        j, a, b, n, c, t, e, p, q = map(int, row[:-1])
        assert i == j and a == i * 10**15 and b == a + 10**15
        assert a < p <= b and p % 4 == 1 and q > 10000 and q*q < p
        assert short(p, q) and neg(p, q)
        assert 0 <= c <= n and 0 <= t <= n - c
        assert e == sum(a < x <= b for x, _ in large)
        assert len(row[-1]) == 64 and len(bytes.fromhex(row[-1])) == 32
    totals = tuple(sum(int(row[c]) for row in rows) for c in range(3, 7))
    assert totals == (2832366, 2060925, 30137, 7)
    peak = max(rows, key=lambda row: int(row[8]))
    assert peak[7:9] == ["996005025330479641", "130984"]
    print("Historical summary only: 1000 intervals, counts", totals)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all validation checks are active.")
    check_split_example()
    assert recover(1009, 11) == (276, 3027, 92828)
    data = json.loads((ROOT / "cf-cuberoot-exceptions.json").read_text(encoding="utf-8"))
    inputs = data["exceptions"]
    assert len(inputs) == len({p for p, q in inputs}) == data["count"] == 625
    assert inputs == sorted(inputs) and inputs[-1] == data["last"]
    assert data["top"] == 2 * 10**17 and data["alternate_checked"] is True
    b = 32
    for lo, hi, count in data["bands"]:
        assert lo == b and hi == min(2*b, 10000)
        assert count == sum(lo**3 < p <= hi**3 for p, q in inputs)
        b = hi
    assert b == 10000 and sum(p <= b**3 for p, q in inputs) == 621
    p, q = max(inputs, key=lambda pair: Fraction(pair[1]**3, pair[0]))
    assert [p, q] == data["largest_ratio_input"]
    assert 1 + q**3 // p == data["least_integer_C_for_Q_cubed_lt_Cp"] == 325
    check_summary(inputs)
    output = []
    for p, q in sorted(inputs):
        assert p % 4 == 1 and is_prime(p) and q * q < p <= q ** 3
        assert next(k for k in range(2, q + 1) if short(p, k) and neg(p, k)) == q
        j, u, v = height(p, q)
        a = check_by_slopes(p, j, u, v)
        recover(p, q)
        recover(p, a)
        output.append((p, q, j, u, v, a, p % 840, int(j ** 3 >= p)))
    print("Verified", 2*len(output), "ordered decompositions, counting both inputs per row.")
    for name, rows in [("all", output),
                       ("Mordell", [r for r in output if r[6] in HARD]),
                       ("1 mod 840", [r for r in output if r[6] == 1])]:
        failures = [r for r in rows if r[-1]]
        print(name, "total", len(rows), "strict reductions", sum(r[2] < r[1] for r in rows),
              "rescued", len(rows) - len(failures), "remaining", len(failures),
              "last", failures[-1][0])
    worst = max(output, key=lambda r: Fraction(r[2] ** 3, r[0]))
    print("max J^3/p on the list", Fraction(worst[2] ** 3, worst[0]), "at", worst[0])
    print("last Q exception", output[-1])
    with (ROOT / "cf-rational-height-625.csv").open(newline="", encoding="ascii") as fp:
        rows = csv.reader(fp)
        assert next(rows) == ["p", "Q3", "J", "U", "V", "a_mod_p", "p_mod_840", "J_cubed_ge_p"]
        assert list(rows) == [[str(x) for x in row] for row in output]
    print("All 625 rows agree. No files written.")


if __name__ == "__main__":
    main()
