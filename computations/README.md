# Reproducing the finite computations

## Fixed rows, finite groups and changes of numerator

Run from the repository root with Python 3.12 and assertions enabled. No additional packages are needed.

~~~sh
python -B computations/check_rows.py
python -B computations/check_groups.py
python -B computations/check_obstructions.py
~~~

- [Rows](check_rows.py) compares signed products against all divisors of $(px)^2$. The three empty rows require 81, 81 and 243 divisors respectively. The positive control at $p=1009,H=3$ has four strict Type I triples and two strict Type II triples.
- [Groups](check_groups.py) checks all noncyclic invariant-factor lists of order at most $4n+2$ for $1\le n\le5$. Entries are nonzero. Up to independent signs and permutation, 29,003 lists in eleven groups give 43, 16 and 6 instances of the respective shapes. The ternary check covers ranks zero through three and lengths zero through six, including zero columns, for 39,257 lists. A separate rank-four example has a nontrivial stabilizer.
- [Obstructions](check_obstructions.py) tests the examples in [rational descent](../papers/rational-descent.md) and [one local replacement](../papers/one-place.md). It also illustrates the restrictions in [three tests](../papers/three-tests.md) on one input. The finite lists in that example have no asymptotic interpretation.

## Counting and the prime regression case

From the repository root, use Python 3.12 with the standard library.

~~~sh
python -B computations/type_ii.py
python -B computations/type_ii.py --prime 1009
python -B computations/prime_window.py
~~~

[Type II enumeration](type_ii.py) checks complete ordered lists against the direct equation search in [Section 4](../papers/type-ii.md). It finds 1905 triples for 168 primes below 1000, including 2. The six classes through 30000 give 1269 triples for 83 primes with 11 equality cases. The ranges overlap. The optional argument lists the triples for one small prime followed by its count. Both searches use elementary loops and are impractical at large inputs.

The [prime regression case](prime-window.md) is separate. It uses a partial search for witnesses and supplies its own primality certificate. See the linked explanation for CSV export, a checksum and the exact limits of the tested algorithm.

## Historical height data

The **625 listed primes**, the **historical interval counts** and a **fresh exhaustive search** have different evidential status. The first two commands below need only Python 3.9 or later. Run them from the repository root with assertions enabled. None of these programs writes to the data directory.

~~~sh
python -B computations/verify.py
python -B computations/scan.py
python -B computations/scan.py --limit 10000000
~~~

## Quantities being checked

For a prime $p\equiv1\pmod4$, call $2\le a<p$ admissible when $a$ is a quadratic nonresidue modulo $p$ and $p/a$ has a ceiling continued fraction of length at most three. With $r=(-p)\bmod a$, the length condition is $r\mid a+1$. Indeed, $r=1$ gives length two. Otherwise $\gcd(a,r)=1$ and the next remainder must be $1$. Composite $a$ are allowed.

* $Q_3$ is the least admissible integer.
* $J$ minimizes $\max(U,V)$ over positive integers $U,V$ with $p\nmid V$ and $a=UV^{-1}\bmod p$ admissible. In particular $J\le Q_3$ via $(U,V)=(Q_3,1)$.
* A cube exception for height $H$ means $H^3\ge p$. This says nothing by itself about failure of the Erdős–Straus equation.

[The JSON list](../data/cf-cuberoot-exceptions.json) records the integer exceptions as pairs $[p,Q_3]$. [The CSV](../data/cf-rational-height-625.csv) gives $p,Q_3,J,U,V,a$, the class modulo 840 and the indicator of $J^3\ge p$. The stored pair is one minimizer. Uniqueness is not required. Read large integers as integers, including when importing the interval summary.

### Checking every listed input

For each row the program reconstructs three ordered denominators twice, first from $Q_3$ and then from the witness represented by $U/V$. It checks $0<x<y<z$ and $4xyz=p(yz+xz+xy)$ in exact integer arithmetic. The 1,250 checks can include repeated triples.

[verify.py](verify.py) tests primality of the listed inputs by trial division, checks all integer candidates through the first hit using the ceiling Euclidean algorithm and Euler's criterion, and computes a candidate height using $nz\mid p+n+z$ and $(nz/p)=-1$ with $2\le n\le z<Q_3$. Here $(nz/p)$ denotes the Legendre symbol. It then independently checks the winning slope and **every** positive numerator and denominator strictly below its height, in both orders, without assuming the candidate search was complete. It compares all eight columns to the published CSV and separately checks the example $p=564551057070001$.

| Listed inputs | Total | $J<Q_3$ | $J^3<p$ | $J^3\ge p$ |
|---|---:|---:|---:|---:|
| All | 625 | 594 | 578 | 47 |
| Classes 1, 121, 169, 289, 361, 529 modulo 840 | 620 | 594 | 578 | 42 |
| Class 1 modulo 840 | 161 | 154 | 147 | 14 |

The largest remaining input is $159727681$. The largest $J^3/p$ on the list is $24389/2521$, at $p=2521$. The final integer exception in the list has $p=5435428078081$, $Q_3=42580$ and $(U,V)=(71,114)$.

[scan.py](scan.py) starts from scratch. It generates every target prime up to the inclusive limit by Eratosthenes, searches all integers in increasing order using the divisibility test and evaluates the rational height by scanning successive square boundaries only for integer exceptions. The inequality $J\le Q_3$ justifies this restriction. The archived answers are read only after this search.

| Inclusive limit | Target primes | Integer exceptions | Rational exceptions |
|---:|---:|---:|---:|
| 1,000,000 | 39,175 | 114 | 38 |
| 10,000,000 | 332,180 | 211 | 45 |

## How the historical list was assembled

The original JSON ends at $2\times10^{17}$. We retain its original endpoint. The later extension to $10^{18}$ is recorded separately in [sweep.csv](../data/sweep.csv). All ranges here cover primes $p\equiv1\pmod4$, including those outside the six classes. No overlapping spot checks are added to the totals.

1. For $p\le32^3$, find the first admissible integer directly. In $b^3<p\le c^3$, where $c=\min(2b,10000)$, any hit at or below $b$ guarantees $Q_3^3<p$. Sieve these hits away and check the first admissible integer for each remaining prime. Starting at $b=32$ and repeating with $b=47$ and a different stride gave the same **621** exceptions through $10^{12}$. The JSON band counts omit the initial direct search.
2. For $p>10^{12}$ any cube exception has $Q_3>10000$. Of the **seven** cube failures among all archived pairs above that threshold, three were already in step 1. The four new primes are $1064869347721$, $1100176587721$, $1519036929601$ and $5435428078081$.
3. The extension from $2\times10^{17}$ to $10^{18}$ added no cube failures. All 625 listed inputs satisfy $Q_3^2<p$. Inferring that the list is exhaustive up to the historical endpoint still depends on the sieves finding every relevant prime.

### Interval ledger

With $N=10^{15}$, row $i$ represents $(iN,(i+1)N]$. All counts in this table concern **only** records with $Q_3>10000$. The composite column tests $Q_3$. The two-step column tests $Q_3\mid p+1$. Peak ties use the smallest $p$.

| Rows | Stored pairs | Composite | Two-step | Cube failures | Peak $Q_3$ | Prime at peak |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 3,357 | 2,417 | 42 | 7 | 42,580 | 5,435,428,078,081 |
| 1 | 3,145 | 2,296 | 40 | 0 | 52,679 | 1,159,467,331,182,241 |
| 2–19 | 55,364 | 40,131 | 587 | 0 | 81,343 | 18,942,706,900,356,409 |
| 20–199 | 526,184 | 383,139 | 5,644 | 0 | 92,351 | 195,757,212,973,082,401 |
| 200–999 | 2,244,316 | 1,632,942 | 23,824 | 0 | 130,984 | 996,005,025,330,479,641 |
| Total | 2,832,366 | 2,060,925 | 30,137 | 7 | 130,984 | 996,005,025,330,479,641 |

The first two rows derive from individual CPU result lists with strides 120120 and 185640. Rows 2–19 derive from 18 CPU lists and rows 20–199 from 180 GPU lists, both using stride 2282280. These 198 intervals had a second pass with stride 120120. Rows 200–999 derive from the 800 binary lists of the final GPU sweep with stride 2282280. Its historical audit checked the listed primes and first witnesses separately. No second complete sieve of those 800 intervals is claimed.

The release ledger was computed from the sorted records of all 1,000 intervals. Each SHA-256 covers the concatenation of the pairs in increasing order of $p$, packed as an unsigned 64-bit $p$ followed by an unsigned 32-bit $Q_3$, both little-endian, with no padding or header (Python struct format `<QI`). The SHA-256 of all 2,832,366 packed records concatenated in row order is `b5e2d4d44bdc8d01d874a57304ed4141e5d4182888a6ab8df4e9bdfc56e45b76`.

The release omits bulk lists and raw execution logs. The summary checks in `verify.py` compare a fingerprint, row boundaries, aggregate counts, peak-witness conditions and the seven failures against the smaller list. They do not regenerate the per-row digests, prove primality or minimality for all historical peaks, or check for omissions from the original searches.

## Optional CPU replay

[replay.py](replay.py) and [short-cf-sieve.c](short-cf-sieve.c) adapt the CPU implementation for local recomputation. They need SymPy (tested with 1.14.0), a 64-bit compiler with unsigned 128-bit arithmetic, and a writable temporary directory for the compiled library. Use Clang with LLD on Windows or Clang/GCC on Linux. Set `CC` to the compiler executable if needed. Windows was tested. The default is a small run through $10^6$.

~~~sh
python -B computations/replay.py
python -B computations/replay.py --bands
python -B computations/replay.py --bands --alternate
python -B computations/replay.py --shard 0 --jobs 3
~~~

The two band commands check the list through $10^{12}$. The last command is substantially heavier. It recomputes a full interval of width $10^{15}$ and compares counts, peak, exceptions and digest to that row. To check the entire historical range, run the band search and repeat the interval command for indices 0 through 999. This is a large computation. Only the requested interval is run. No accelerator or remote service is used.

For this snapshot we ran both band checks and replayed **interval 0**. The 3,357 pairs in that interval reproduced the recorded SHA-256 and all seven large-witness exceptions. Together these runs reproduced the 625 integer exceptions through $10^{15}$. The later 999 intervals were summarized from stored records.

For primes above the initial cutoff, failure of the tests $q=2,3,5,7$ forces the six classes. Indeed $p\equiv5\pmod8$ gives $q=2$, while a nonsquare modulo 3, 5 or 7 gives that odd prime as $q$ by reciprocity and direct checking of $r\mid q+1$. For a surviving prime $p=a+Wt$ we have $p\equiv1\pmod8$. Write $d$ for the odd part of $q$. On $p\equiv-r\pmod q$ the sign is the Jacobi symbol $(-r/d)$ by reciprocity, including for composite $q$. Each rule with negative sign and $r\mid q+1$ removes a progression of $t$ of period $q/\gcd(q,W)$ when the congruence is soluble. Small prime divisors also remove composite candidates above the cutoff.

The C kernel applies periodic masks and checks remaining $q$ in order. Its final test uses the Jacobi symbol directly in this version. The driver tests primality with SymPy and checks each retained witness with Euler's criterion. It raises an error for an unresolved prime at the search cap (100,000 for bands and 500,000 for intervals). The two stride options share code and mathematical assumptions. Agreement is computational evidence within a finite range.
