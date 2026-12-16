"""Independent small-range check. No residue-class pruning and no imports from verify.py."""
import argparse
import csv
import json
from math import isqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def targets(limit):
    alive = bytearray([1]) * (limit + 1)
    for i in range(2, isqrt(limit) + 1):
        if alive[i]:
            alive[i*i::i] = bytes((limit - i*i)//i + 1)
    for p in range(5, limit + 1, 4):
        if alive[p]:
            yield p


def good(p, a):
    # The second ceiling remainder must be zero or one.
    r = (-p) % a
    return r > 0 and (a+1) % r == 0 and pow(a, (p-1)//2, p) == p-1


def least_integer(p):
    for q in range(2, p):
        if good(p, q):
            return q
    raise ValueError(f"No integer witness for p={p}")


def least_rational(p, q):
    # At height h test both sides of the positive square. No symmetry assumption.
    for h in range(2, q):
        for t in range(1, h):
            if good(p, h*pow(t, -1, p) % p) or good(p, t*pow(h, -1, p) % p):
                return h
    return q


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10**6)
    limit = parser.parse_args().limit
    if not 5 <= limit <= 10**8:
        parser.error("Pick a limit from 5 through 100000000.")
    hits = []
    failures = []
    count = 0
    for p in targets(limit):
        count += 1
        q = least_integer(p)
        assert q*q < p, (p, q)
        if q**3 >= p:
            hits.append((p, q))
            j = least_rational(p, q)
            failures.append((p, j, int(j**3 >= p)))
    # The lists above were built without seeing the archived inputs or answers.
    data = json.loads((DATA / "cf-cuberoot-exceptions.json").read_text(encoding="ascii"))
    assert hits == [(p, q) for p, q in data["exceptions"] if p <= limit]
    with (DATA / "cf-rational-height-625.csv").open(encoding="ascii", newline="") as fp:
        expected = [(int(r["p"]), int(r["J"]), int(r["J_cubed_ge_p"]))
                    for r in csv.DictReader(fp) if int(r["p"]) <= limit]
    assert failures == expected
    print("Limit", limit, "target primes", count, "Q3 cube exceptions", len(hits),
          "J cube exceptions", sum(x[2] for x in failures))
    print("The independently computed lists match the archived prefixes.")


if __name__ == "__main__":
    main()
