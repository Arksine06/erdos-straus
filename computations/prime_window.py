"""Verify one fixed-window regression case using only integer arithmetic."""

import argparse
from collections import Counter
from hashlib import sha256
from math import gcd, isqrt, lcm, prod

H0 = 4_004_087
LIMIT = 2_000_000
WIDTH = 1_000


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def primes_below(n):
    flags = bytearray(b"\x01") * n
    for q in range(2, n):
        if flags[q]:
            yield q
            for m in range(q * q, n, q):
                flags[m] = 0


def certified_prime():
    m = lcm(*range(1, 513))
    factors = list(primes_below(1301))[1:]  # All odd primes up to 1300.
    q = prod(r for r in factors if r > 512)
    a = 1 + m * q * pow(q, -1, m)
    b = m * m * q
    p = a + b * (((-1 - a) * pow(b, -1, H0)) % H0 + 9046 * H0)
    check(len(str(p)) == 794 and p % 840 == 1 and (p + 1) % H0 == 0, "input")
    f = (m // 512) * q
    check(f * f > p and (p - 1) % f == 0, "size of known part")
    rest = f
    for r in factors:
        check(rest % r == 0, r)
        while rest % r == 0:
            rest //= r
    check(rest == 1 and len(factors) == 210, "known factorization")
    covered = set()

    def split(value, group):
        # Invariant: value = base ^ ((p-1)/product(group)) modulo p.
        if len(group) == 1:
            if gcd(value - 1, p) == 1:
                covered.add(group[0])
            return
        i = len(group) // 2
        left, right = group[:i], group[i:]
        split(pow(value, prod(right), p), left)
        split(pow(value, prod(left), p), right)

    for base in (2, 3, 4, 5):
        check(pow(base, p - 1, p) == 1, ("Fermat", base))
        remaining = [r for r in factors if r not in covered]
        if remaining:
            split(pow(base, (p - 1) // prod(remaining), p), remaining)
    check(covered == set(factors), "order witnesses")
    return p


def window(p):
    cells = 0
    for i in range(WIDTH):
        x = (p + 3) // 4 + i
        h = 4 * x - p
        first = (p * x + h - 1) // h
        excess = h * first - p * x
        check(h == 3 + 4 * i and 0 < excess < h, ("ceiling", i))
        square = x * x
        for j in range(1, WIDTH + 1):
            d = excess + h * j
            check(0 < d < p and square % d != 0, ("possible hit", i, j))
            cells += 1
    t = (p + 1) // 2
    check(p * (p * p + p + 1) < 4 * p * p * t, "fallback")
    check(cells == 1_000_000, "window size")
    return cells


def candidates(p):
    # Sieve the 1000 possible x simultaneously. Keep each large cofactor intact.
    start = (p + 3) // 4
    rest = list(range(start, start + WIDTH))
    powers = [[] for _ in rest]
    for q in primes_below(LIMIT):
        for i in range((-start) % q, WIDTH, q):
            k = 0
            while rest[i] % q == 0:
                rest[i] //= q
                k += 1
            powers[i].append((q, k))
    for i, cofactor in enumerate(rest):
        x = start + i
        h = 4 * x - p
        n = p * x
        small = [1]
        for q, k in powers[i]:
            small = [s * q**e for e in range(2 * k + 1) for s in small]
        for block in {1, cofactor, cofactor**2}:
            for scale in (block, block * p):
                if scale >= n:
                    continue
                # Check the congruence before forming most large products.
                residue = scale % h
                for a in small:
                    if (a * residue + n % h) % h:
                        continue
                    d = a * scale
                    if d >= n:
                        continue
                    other, r = divmod(n * n, d)
                    y, ry = divmod(n + d, h)
                    z, rz = divmod(n + other, h)
                    check(r == ry == rz == 0, ("factor pair", i))
                    check(y > (n + h - 1) // h + WIDTH, ("window", i))
                    yield x, y, z


def kind(p, triple):
    x, y, z = triple
    check(0 < x < y < z and 4*x*y*z == p*(x*y + x*z + y*z), "identity")
    return sum(v % p == 0 for v in triple)


def solutions(p):
    found = set(candidates(p))
    rows = len({x for x, _, _ in found})
    counts = Counter(kind(p, t) for t in found)
    check(rows == 44 and counts == {1: 181, 2: 101}, (rows, counts))
    b, c, d = (p + 1) // H0, (p + H0) // 4, (H0 + 1) // 4
    outer = [(c, c*b, p*c*b), (d*b, p*d, p*d*b)]
    for k, t in enumerate(outer, 1):
        check(t[0] >= (p + 3) // 4 + WIDTH and kind(p, t) == k, ("outer", k))
        found.add(t)
    totals = Counter(kind(p, t) for t in found)
    check(len(found) == 284 and totals == {1: 182, 2: 102}, totals)
    return sorted(found)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="print only verified triples as CSV")
    args = parser.parse_args()
    p = certified_prime()
    cells = window(p)
    triples = solutions(p)
    csv = "x,y,z\n" + "".join(f"{x},{y},{z}\n" for x, y, z in triples)
    digest = sha256(csv.encode("ascii")).hexdigest()
    check(digest == "5265ed330365f74aa84a0de052353e52e1a7932ec8c64fafb7e6b65459f10205",
          "regression set changed")
    if args.csv:
        print(csv, end="")
        return
    print("p =", p)
    print("794 digits, 210 order witnesses verified")
    print(f"{cells} cells, zero hits, fallback sum below 4/p")
    print("44 first denominators within range: 181 Type I and 101 Type II")
    print("Two further triples outside the first range, one of each type")
    print(f"At least {len(triples)} distinct strict solutions")
    print("CSV SHA-256 (ASCII, LF):", digest)


if __name__ == "__main__":
    main()
