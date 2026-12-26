# Evidence and scope

The [counting note](papers/type-ii.md) and the [height note](papers/short-witnesses.md) each fix their own notation. The formal files live in the separate project [Arksine06/erdos-straus-lean](https://github.com/Arksine06/erdos-straus-lean). See the [declaration map](lean/README.md).

| Statement | Evidence | Limits |
|---|---|---|
| Strict Type II triples at a prime | Proposition 1 and Lean `Oriented.equivalent` | Both sets may be empty |
| Congruence and finite divisor sum | Lean `Oriented.modulus` under $D+1=4w$, then a paper deduction | The sum and its evaluation are outside the Lean statement |
| Six-class bound on $x$ and equality for a given triple | Proposition 2 and Lean `Completion.six` | Type II only |
| Existence and uniqueness of an equality triple when $p\equiv8\pmod{11}$ within the six classes | Paper corollary with explicit construction | Infinitely many examples also use Dirichlet's theorem |
| Enumeration at small primes | [Two independent loops](computations/type_ii.py) | All primes below 1000 and six-class primes through 30000 |
| 794-digit prime, a million misses and 284 solutions | [Certificate and integer checks](computations/prime-window.md) | One program revision and a lower bound on the solution count |
| Ordered problem and prime reduction | Lean equivalence with a local copy of the upstream target | A reduction still needs a prime argument |
| Short witness implies three ordered denominators | Section 1 and Lean | The hypothesis supplies a witness |
| Exact comparison of $J$ and $Q_3$ | Section 2, a deduction from previously described representations | Paper proof |
| Simultaneous prescription of $h,Q_{\mathrm{II}},J,Q_3$ | Section 3 | Paper proof with a Lean proof of the final integer contradiction |
| 625 input primes and both heights | [CSV](data/cf-rational-height-625.csv) and [verifier](computations/verify.py) | Directly checkable on the listed inputs |
| Original scan to $10^{18}$ | [Interval index](data/sweep.csv), [provenance and replay instructions](computations/README.md) | Historical computation. Auditing the index does not re-sieve the interval |
| Every eligible prime has a short witness | [Open question](FRONTIER.md) | No proof in this project |

## How to read the finite comparison

Each row below starts with the **same integer-height exception list** filtered as indicated. The rows overlap. Columns two and three after the input count measure different events and must not be added.

| Filter | $Q_3^3\ge p$ | $J<Q_3$ | $J^3<p$ | $J^3\ge p$ |
|---|---:|---:|---:|---:|
| All listed primes | 625 | 594 | 578 | 47 |
| $p\bmod840$ in $1,121,169,289,361,529$ | 620 | 594 | 578 | 42 |
| $p\equiv1\bmod840$ | 161 | 154 | 147 | 14 |

Among the 47, the largest prime is $159727681$, with $Q_3=1289$ and $J=881$. The largest value of $J^3/p$ on the list is $29^3/2521$. All 625 rows have $Q_3^2<p$. Since $J\le Q_3$, an input outside a **complete** integer-exception list cannot create a rational-height exception. This last inference is where completeness enters.

## Historical checks on the height data

We ran the Python verifier and an independent scan of the prefix through $10^7$. We also replayed the two band searches through $10^{12}$ and the first interval through $10^{15}$ with the CPU sieve. These reproduced the 625 integer exceptions in that prefix. For the remaining 999 intervals we used archived records. The companion project has been checked using its pinned dependencies and local build artifacts. The [proof workflow](https://github.com/Arksine06/erdos-straus-lean/actions/workflows/check.yml) records the remote build and the upstream comparison for each tested revision.
