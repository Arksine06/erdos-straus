"""Finite examples for the descent, one-place and three-test notes. Python 3.10+."""
from math import gcd, isqrt
from fractions import Fraction


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def solutions(K, p):
    triples, pairs = set(), 0
    for x in range(p//K+1, 3*p//K+1):
        h = K*x-p
        for y in range(max(x, p*x//h+1), 2*p*x//h+1):
            pairs += 1
            z, rem = divmod(p*x*y, h*y-p*x)
            if rem == 0 and z >= y:
                triples.add((x, y, z))
    return triples, pairs


def fixed_term(p, t):
    # The residue (4t-p)/(pt) in lowest terms equals 1/y + 1/z.
    a, b = 4*t-p, p*t
    g = gcd(a, b)
    a, b = a//g, b//g
    assert a > 0
    return any(b*b % D == 0 and (D+b) % a == (b*b//D+b) % a == 0
               for D in range(1, b+1))


def finite_checks():
    p = 1201
    assert prime(p) and pow(-52, (p-1)//2, p) == p-1
    triples, _ = solutions(4, p)
    assert len([1 for x,y,z in triples if x < y < z]) == 11
    assert len(triples) == 11 and all(gcd(*a) % 13 for a in triples)
    assert not solutions(52, p)[0]
    assert not solutions(36, 1009)[0]
    other, _ = solutions(4, 3361)
    assert len(other) == 15 and all(x < y < z and gcd(x,y,z) > 1 for x,y,z in other)
    print("36/1009 has no triple. All 15 triples for 4/3361 are strict and nonprimitive.")
    print("p=1201: 11 strict triples for 4/p, zero weak triples for 52/p")

    p, f = 54601, 47
    assert prime(p) and prime(f) and p % 840 == 1
    x = (p+3)//4
    N = p*x
    assert x == 11*17*73 and x % f and pow(f, (p-1)//2, p) == 1
    for d in (11, 17):
        for typ, D in enumerate((d, p*d), 1):
            y, z = (N+D)//3, (N+N*N//D)//3
            assert x < y < z and 4*x*y*z == p*(x*y + y*z + z*x)
            assert gcd(x,y,z) == d and sum(t%p == 0 for t in (x,y,z)) == typ
            B = p if typ == 1 else 1
            b = x // d
            c = (1 + B*b) // 3
            assert (d*b, d*(p//B)*c, d*p*b*c) == (x,y,z)
            assert all(w % (p*p) for w in (x,y,z))
            # The place f is replaced, with a = 1 and the same first coordinate for all four.
            b = Fraction(1,d)
            c = (1+B*b)/(4*f*f-p)
            assert 4*f*f*d*b*c == 1+B*b+p*c
            local = (d*b, d*(p//B)*c, d*p*b*c)
            assert local[0] == 1 and all(t.denominator % f for t in local)
            assert sum(1/t for t in local) == Fraction(4*f*f,p)
            sign = -4*f*f*d if typ == 1 else -x*pow(d*f*f,-1,p)
            assert pow(sign, (p-1)//2, p) == p-1
    assert solutions(4*f*f, p) == (set(), 179)
    assert 4*(11*f*f)-p == 42595 and pow(11, (p-1)//2, p) == p-1
    print("p=54601: both types at gcd 11 and 17, zero weak triples for 8836/p (179 pairs)")

    # All six possible nonempty proper subsets for each source triple.
    target_terms = set()
    for n in range(3, 6):
        for triple in solutions(4, n)[0]:
            for u in triple:
                for den in (n, 4*u-n):
                    t, rem = divmod(p*u, den)
                    if not rem:
                        target_terms.add(t)
    assert target_terms == {p, 2*p, 4*p}
    assert not any(fixed_term(p,t) for t in target_terms)
    starts = []
    for n in (1, 2, 3):
        b = p//(4*n)+1
        h = 4*n*b-p
        for a in range(1,n+1):
            if n%a == 0 and any((a+k*b)%h == 0 for k in (1,p)):
                starts.append(n)
    assert starts and min(starts) == 3
    # Fixed illustrative pairs x=(p+3)/4, y=p(x+D)/3, using two floored powers.
    u = isqrt(p)
    v = next(i for i in range(1,u+1) if (i+1)**3 > p)
    for D in (u, 2*v, u+3*v):
        y, rem = divmod(p*(x+D), 3)
        if not rem:
            a, b = 3*y-N, N*y
            assert a <= 0 or b%a or b//a in (x,y) or x == y
    print("Finite example: source n=3..5 excluded, starts n=1,2 fail, three chosen pairs fail")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable verification.")
    finite_checks()
