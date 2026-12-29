# Evidence and scope

## Pairs and residues through v0.4.1

| Argument | Evidence | Boundary |
|---|---|---|
| [Exact spacing](papers/paired-solutions.md) | Lean gives an explicit bijection from divisor witnesses to strict solution pairs, recovers the witness and proves the type labels. | A fixed row with $0<H=4x-p<p$. This criterion can fail in a mixed row. |
| [Gap above one](papers/paired-solutions.md) | Lean proves $G=1$ or $G>16$ from the two strict solutions and their types. It identifies the qualifying pairs and rows for every real $1\le T\le16$. | One solution of each type in the same row, $p\equiv1\pmod{24}$ prime and $H^2\le2p$. No optimality claim. |
| [Available powers of two](papers/row-obstructions.md) | Paper criterion. Lean checks the interval union and divisor implications at $3,7,15$. | Necessity of each separate interval requires the stated factorization. The conclusion at $15$ guarantees at least one type. |
| [Missing half-turn](papers/row-obstructions.md) | Paper proof with formal arithmetic lemmas, including the exponent obstruction modulo $12$. | Requires the direct product and actual occurrences. The example excludes a single first denominator. |

The [Lean map](lean/README.md) links the assertions above to their formal scope. None of the four arguments uses a prediction model, a complete prime table or an asymptotic estimate.

### Distribution of the rows

The [analytic note](papers/many-rows.md) proves three bounds on primes with too few distinct first denominators. The paired construction uses the fixed-row result above. The Type II construction uses its own explicit denominators. The proof uses Bombieri–Vinogradov and estimates repeated hits across all prime ranges before counting rows. Its constants and windows are in the theorem and Section 8. The [finite Lean results](lean/README.md) cover the second moment under a product law, the transfer of signed congruence sums and the extraction of disjoint pairs. The estimates are paper proofs for sufficiently large intervals, with no numerical starting point or conclusion for every input.

## Four notes from v0.3.0

| Argument | Evidence | Boundary |
|---|---|---|
| [Noncyclic classification](papers/signed-sums.md) | Paper proof, Lean growth bounds and small-group enumeration | The list must be aperiodic with $d\le 4n+2$ |
| [Ternary complement and stabilizer](papers/signed-sums.md) | Paper proof, Lean parity criterion and finite checks | Entries have first coordinate one and $(1,0)$ is missing in the formula |
| [Fixed rows](papers/signed-sums.md) | Factorization identity and full divisor enumeration in three empty rows and a positive control | The full stabilizer is used to lift a projected hit |
| [Rational descent](papers/rational-descent.md) | Paper proof using the cited geometric theorems, plus finite counts | Ordered valuations, gcd constraints and an assigned positive real point. A prescribed family must meet the square tests |
| [One local replacement](papers/one-place.md) | Paper proof with a separate uniform count for represented primes | Relative density within the specified progression, varying numerator. Descent is checked separately for each family |
| [Simultaneous failures](papers/three-tests.md) | Paper proof using the earlier Lean integer-power bound and an explicit prime distribution estimate | The list is fixed before the prime. A transfer preserves a scaled partial sum. The next multiple has a specified form |

The two progressions used in the last two notes differ. No intersection of their conclusions is claimed. See the [Lean map](lean/README.md) for exact hypotheses.

## Earlier notes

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
