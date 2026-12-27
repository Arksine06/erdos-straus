"""Small reproducible checks for the signed-sums note. Python 3.10+, no packages."""
from collections import Counter
from itertools import product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run without -O to enable verification.")


def factors(value):
    out = []
    d = 2
    while d * d <= value:
        while value % d == 0:
            out.append(d)
            value //= d
        d += 1
    if value > 1:
        out.append(value)
    return out


def row(p, h):
    assert factors(p) == [p] and p % 4 == 1 and 0 < h < p and h % 4 == 3
    x = (p + h) // 4
    N = p * x
    fac = factors(x) + [p]
    assert prod(fac) == N and gcd(h, N) == 1
    units = {a for a in range(h) if gcd(a, h) == 1}
    support = {1}
    for prime in fac:
        support = {a * b % h for a in support for b in (1, prime, pow(prime, -1, h))}
    kernel = {a for a in units if {a * b % h for b in support} == support}
    n = sum(a % h not in kernel for a in fac)
    d = len(units) // len(kernel)
    missing = units - support
    orders = {a: next(k for k in range(1, d + 1) if pow(a, k, h) in kernel) for a in units}
    # Second route: test every divisor of N^2, never use the quotient.
    ds = [1]
    for prime, e in Counter(fac).items():
        ds = [a * prime**j for a in ds for j in range(2 * e + 1)]
    assert len(set(ds)) == len(ds)
    assert {a * pow(N, -1, h) % h for a in ds} == support
    triples = set()
    for D in ds:
        if D >= N or (N + D) % h:
            continue
        E = N * N // D
        assert E * D == N * N and (N + E) % h == 0
        y, z = (N + D) // h, (N + E) // h
        assert x < y < z and 4*x*y*z == p*(x*y + x*z + y*z)
        triples.add((x, y, z))
    assert bool(triples) == (h - 1 in support)
    types = Counter(sum(a % p == 0 for a in triple) for triple in triples)
    if (p, h) == (1009, 3):
        assert types == {1: 4, 2: 2}
    print(f"p={p} H={h} x={x} divisors={len(ds)} d={d} n={n} "
          f"kernel={sorted(kernel)} missing={sorted(missing)} strict={len(triples)} "
          f"I={types[1]} II={types[2]}")
    if (p, h) == (12917, 63):
        assert 8**2 % h == 1 and 8 not in kernel
        assert 5*11 % h == p*59 % h == (-8) % h == 55
        assert 55 in support and h - 1 not in support
    return kernel, missing, d, n, max(orders.values()), len(ds), len(triples)


if __name__ == "__main__":
    assert row(39233, 51) == ({1, 16}, {35, 50}, 16, 4, 8, 81, 0)
    assert row(12917, 63) == ({1, 55}, {8, 62}, 18, 4, 6, 81, 0)
    assert row(47183641, 171) == ({1, 26, 64, 125, 134, 163},
                                 {8, 37, 46, 107, 145, 170}, 18, 4, 6, 243, 0)
    assert row(1009, 3)[-1] == 6  # Positive control, both types
