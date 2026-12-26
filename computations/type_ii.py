"""Enumerate strict Type II triples and compare against a direct equation search."""

from argparse import ArgumentParser
from math import isqrt

CLASSES = (1, 121, 169, 289, 361, 529)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d * d != n:
                yield n // d


def root_multiple(u):
    """Return c*i for u=c*i^2 with c squarefree."""
    i = 1
    q = 2
    while q*q <= u:
        while u % (q*q) == 0:
            u //= q*q
            i *= q
        q += 1
    return u * i


def records(p):
    for u in range(1, (p - 1) // 4 + 1):
        modulus = 4 * root_multiple(u)
        for d in divisors(p + 4*u):
            if d % 4 != 3:
                continue
            w = (d + 1) // 4
            hit = (d + 1) % modulus == 0
            check(hit == (w*w % u == 0), ("modulus", p, u, w))
            if hit:
                x, a = divmod(p*w + u, d)
                z, b = divmod(x*w, u)
                check(a == b == 0 and 0 < x < p*w < p*z and x % p, (p, u, w))
                check(4*x*w*z == p*w*z + x*(w + z), ("equation", p, u, w))
                check((4*x - p)*w - x == u, ("inverse", p, u, w))
                yield (x, p*w, p*z), (u, w)


def direct(p):
    # From strict order, 4/p < 3/x. Also 1/w < (4*x-p)/x < 2/w.
    for x in range(p // 4 + 1, (3*p - 1) // 4 + 1):
        h = 4*x - p
        for w in range(x // h + 1, (2*x - 1) // h + 1):
            z, r = divmod(x*w, h*w - x)
            if r == 0 and x % p and x < p*w < p*z:
                yield x, p*w, p*z


def compare(p):
    rows = sorted(records(p))
    actual = [triple for triple, _ in rows]
    check(actual == sorted(direct(p)), ("different lists", p))
    check(len(set(actual)) == len(rows), ("duplicate", p))
    if p % 840 in CLASSES:
        ties = 0
        for (x, _, _), (u, w) in rows:
            gap = 3*p + 9 - 11*x
            check(w >= 3 and gap >= 0, ("bound", p, u, w))
            check((gap == 0) == ((u, w) == (9, 3)), ("equality", p, u, w))
            ties += int(gap == 0)
        check(ties == int(p % 11 == 8), ("attainment", p))
    return rows


def regression():
    small = []
    six = []
    for p in range(2, 30_001):
        selected = p % 840 in CLASSES
        if (p >= 1000 and not selected) or not prime(p):
            continue
        rows = compare(p)
        if p < 1000:
            small.append(len(rows))
        if selected:
            six.append((len(rows), sum(r == (9, 3) for _, r in rows)))
    totals = (len(small), sum(small), len(six), sum(n for n, _ in six), sum(k for _, k in six))
    check(totals == (168, 1905, 83, 1269, 11), totals)
    print("Below 1000: 168 primes including 2, 1905 strict Type II triples")
    print("Six classes through 30000: 83 primes, 1269 triples, 11 attaining equality")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, help="list triples for one small prime")
    args = parser.parse_args()
    if args.prime is None:
        regression()
    elif not prime(args.prime):
        parser.error("--prime requires a prime integer")
    else:
        result = compare(args.prime)
        print("x y z | u w")
        for triple, label in result:
            print(*triple, "|", *label)
        print("Count:", len(result))
