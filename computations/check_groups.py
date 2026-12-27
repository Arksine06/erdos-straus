"""Exhaustive checks in small finite groups. Python 3.10+, no packages."""
from itertools import combinations_with_replacement as multisets, product
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O to enable verification.")


def shapes(bound, head=()):
    """All noncyclic invariant factor lists with product at most bound."""
    if len(head) >= 2:
        yield head
    step = head[-1] if head else 1
    for q in range(max(2, step), bound + 1, step):
        yield from shapes(bound // q, head + (q,))


def group(shape):
    coords = list(product(*(range(q) for q in shape)))
    ix = {t: i for i, t in enumerate(coords)}
    add = [[ix[tuple((a + b) % q for a, b, q in zip(x, y, shape))]
            for y in coords] for x in coords]
    neg = [line.index(0) for line in add]
    return add, neg


def periods(S, add):
    return {i for i, line in enumerate(add) if all(line[s] in S for s in S)}


def multiples(i, add):
    row = [0]
    while (j := add[row[-1]][i]) != 0:
        row.append(j)
    return row


def expected(n, shape, add, neg):
    d = len(add)
    mult = [multiples(i, add) for i in range(d)]
    cases = {}

    def record(xs, gap, case):
        key = tuple(sorted(min(x, neg[x]) for x in xs))
        assert cases.setdefault(key, (gap, case)) == (gap, case)

    if shape == (2, 2*n) and n >= 2:
        for v, ring in enumerate(mult):
            if len(ring) != 2*n:
                continue
            for w, small in enumerate(mult):
                if len(small) != 2 or w in ring:
                    continue
                for j in range(2*n):
                    if j % n:
                        record([v]*(n-1) + [add[ring[j]][w]], ring[n], 1)
                for m in range(2, n-1):
                    gap = add[ring[n]][small[(m+1) % 2]]
                    record([v]*(n-m) + [add[v][w]]*m, gap, 2)
    if shape == (3, 6) and n == 4:
        for a, b in product(range(d), repeat=2):
            if len(mult[a]) == len(mult[b]) == 6 and b not in mult[a]:
                record([a, a, b, b], mult[a][3], 3)
    return cases


def check_shapes(limit):
    counts = [0, 0, 0, 0]
    groups = 0
    for shape in shapes(4*limit + 2):
        groups += 1
        add, neg = group(shape)
        d = len(add)
        directions = [i for i in range(1, d) if i <= neg[i]]
        for n in range(1, limit + 1):
            if d > 4*n + 2:
                continue
            cases = expected(n, shape, add, neg)
            for xs in multisets(directions, n):
                counts[0] += 1
                S = {0}
                for x in xs:
                    S = S.union((add[x][s] for s in S), (add[neg[x]][s] for s in S))
                if periods(S, add) != {0}:
                    assert xs not in cases
                    continue
                gap, case = cases.pop(xs)
                assert set(range(d)) - S == {gap}
                counts[case] += 1
            assert not cases
    print(f"n<= {limit}, {groups} groups, {counts[0]} lists, cases={counts[1:]}")


def check_ternary(rank, limit):
    add, neg = group((3,) * rank)
    d = len(add)
    candidates = [v for v in range(d) if v <= neg[v]]
    hext, _ = group((2,) + (3,) * rank)
    tested = missed = periodic = 0
    for n in range(limit + 1):
        for xs in multisets(candidates, n):
            tested += 1
            values = {(): 0}
            # Generate all 3^n coefficient words, retaining their images.
            for v in xs:
                values = {w+(j,): add[b][e] for w, b in values.items()
                          for j, e in enumerate((0, v, neg[v]))}
            assert len(values) == 3**n
            S = {b + d*((n - w.count(0)) % 2) for w, b in values.items()}
            kernel = [w for w, b in values.items() if b == 0]
            classes = {}
            z = 0
            for i, f in enumerate(zip(*kernel)):
                if not any(f):
                    z += 1
                    continue
                g = tuple(-u % 3 for u in f)
                classes.setdefault(min(f, g), []).append((i, 1 if f < g else 2))
            assert (d not in S) == all(len(block) % 2 == 0 for block in classes.values())
            if d in S:
                continue
            missed += 1
            expected_gaps = 2*(d - len(set(values.values())))
            numerator = 3**z * prod((3**len(block) + 3)//4 for block in classes.values())
            q, rem = divmod(numerator, len(kernel))
            assert not rem and expected_gaps + q == 2*d - len(S)
            E_image = {0}
            for block in classes.values():
                vec = [0]*n
                for i, sign in block:
                    vec[i] = sign
                v = values[tuple(vec)]
                E_image = {add[a][b] for a in E_image for b in (0, v, neg[v])}
            assert periods(S, hext) == E_image
            assert (2*d - len(S) == 1) == (n == 2*rank)
            periodic += len(E_image) > 1
    print(f"rank={rank} n<= {limit} lists={tested} t-missing={missed} "
          f"periodic-among-misses={periodic}")


def periodic_example():
    # Columns e1, -e1-e4, e2, -e2-e4, e3, -e3+e4 in base-three indexing.
    add, neg = group((2, 3, 3, 3, 3))
    S = {0}
    for v in (27, 56, 9, 20, 3, 7):
        x = 81 + v
        S = {add[a][b] for a in S for b in (0, x, neg[x])}
    assert 81 not in S and len(S) == 159
    assert periods(S, add) == {0, 1, 2}
    assert set(range(162)) - S == {81, 82, 83}
    print("rank=4 n=6 special example: three gaps and period group of order three")


if __name__ == "__main__":
    check_shapes(5)
    for r in range(4):
        check_ternary(r, 6)
    periodic_example()
