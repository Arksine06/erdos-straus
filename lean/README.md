# Guide to the Lean companion

## Paired solutions and finite estimates in v0.4.1

The [companion](https://github.com/Arksine06/erdos-straus-lean/tree/v0.4.1) imports 114 modules and checks 543 selected axiom reports. The [module guide](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/MODULES.md#spacing-and-finite-estimates-in-v041) lists the ten new modules. Names below omit the `ErdosStraus` prefix.

### The spacing theorems

- [PairBijection.equivalence](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/PairBijection.lean) proves the bijection in [Theorem 1](../papers/paired-solutions.md). The hypotheses are primality, $0<H<p$ and $H+p=4x$. The inverse sends a pair to $D/p$. The same file proves $x=4wt$ and identifies the two types.
- [MixedGap.separation](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/MixedGap.lean) proves Theorem 2 from the two original strict solutions, their types and the window assumptions. It builds the indices and parameters internally. The rational identity used is $Gmn=(m-pj)^2$.
- [MixedGap.pair_iff and threshold_iff](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/GapThreshold.lean) give the exact form of each qualifying pair and the row test for every real $1\le T\le16$. These statements do not guarantee a qualifying row for every prime.

### Counting distinct rows

The [analytic note](../papers/many-rows.md) gives three asymptotic bounds. The following steps are machine checked.

| Section | Lean result | Hypotheses and conclusion |
|---|---|---|
| 6 | [SwitchMoment.averaged_ranges](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/SwitchMoment.lean) | The first inequality in (4) for finite product distributions with scores in $[0,1]$. |
| 6 | [IntervalTransfer.systems](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/IntervalTransfer.lean) | For a signed expansion into intersections of congruences with coefficient magnitudes at most one, the error against a positive common period divisible by every modulus is at most the number of terms. Uses an [attributed counting lemma](../REFERENCES.md#lean-proof-dependencies-in-v041). |
| 7 | [RowPairs.extract](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/RowPairs.lean) | From $N$ hits assigned to $R$ rows and $N-R\ge2s$, extract $s$ same-row pairs with $2s$ distinct hits. |

The arithmetic event construction, the conditional law on the period, the prime sums, the application of the transfer estimate to the expanded square, the tail estimates and the asymptotic constants are still paper arguments.

### Residue tests

For the [residue note](../papers/row-obstructions.md), [RowSigns](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/RowSigns.lean) checks the interval union and divisor tests for $3,7,15$. [ExponentLift](https://github.com/Arksine06/erdos-straus-lean/blob/v0.4.1/ExponentLift.lean) checks exponent correction and the obstruction modulo $12$. The general group argument, the factor list modulo $35$ and the passage from these tests to solutions are given on paper.

## Historical verification through v0.3.0

The companion project is [Arksine06/erdos-straus-lean](https://github.com/Arksine06/erdos-straus-lean). Use its module index and pinned toolchain. The v0.3.0 map uses [commit 439d954](https://github.com/Arksine06/erdos-straus-lean/tree/439d9543b0458fdedbe74ee50934aa163ee812ce) with Lean 4.33.1 and mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. The [upstream check](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/scripts/check-upstream.py) compares the target type with [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/28503fd490f4419ab2301b0503d9223ed764ef8a/FormalConjectures/ErdosProblems/242.lean#L39-L43), imports 96 modules and checks 458 selected axiom reports. Reproduction commands are in the [companion README](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/README.md).

## Signed sums and divisibility

The names below are relative to `ErdosStraus`. Follow the source links for the hypotheses and proofs. The [complete list](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/scripts/check-upstream.py) adds 36 named declarations including supporting lemmas.

| Declaration | Exact use |
|---|---|
| [SignedGrowth.signed_eq](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/SignedGrowth.lean#L267) | The difference of two copies of the ordinary subset sumset equals the signed support |
| [SignedGrowth.signed_card](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/SignedGrowth.lean#L346) | Nonzero entries and an aperiodic signed support give at least $2n+1$ points |
| [SignedGrowth.bounds](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/SignedGrowth.lean#L272) | With a finite nontrivial group, initial pair lying in no common cyclic subgroup, remaining entries nonzero and signed support aperiodic, $2n\le \#P\le \#G/2$ |
| [TernaryParity.zero_iff](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/TernaryParity.lean#L59) | Even evaluation weight for every point is equivalent to even multiplicity of each nonzero ternary additive map up to sign |
| [CommonDivisor.scale and restrict](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/CommonDivisor.lean#L15) | Strict solutions for $km/p$ correspond to those for $k/p$ with all denominators divisible by $m>0$ |
| [CommonDivisor.product and spread](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/CommonDivisor.lean#L41) | The two-term factor identity and a sufficient exchange of a pair |
| [CommonDivisor.injective](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/CommonDivisor.lean#L91) | For a strict pair of maximal sum, divisors of a common divisor of $y,z,N$ are distinct modulo $h$ |
| [CommonDivisor.exchange_iff](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/CommonDivisor.lean#L112) | The two-term exchange criterion in lowest terms |
| [FractionPowerBound.rationalUniform](https://github.com/Arksine06/erdos-straus-lean/blob/439d9543b0458fdedbe74ee50934aa163ee812ce/FractionPowerBound.lean#L177-L190) | Earlier bound for the entire finite set of weakly ordered positive triples, with the constant uniform in the two inputs |

The [signed-sum note](../papers/signed-sums.md) chooses the initial pair and completes the classification, complement count and stabilizer proof on paper. The [descent criterion](../papers/rational-descent.md) and [one-place theorem](../papers/one-place.md) rely on external geometric or analytic results. The [three-test argument](../papers/three-tests.md) takes roots in the last row of this table and sums over small inputs. The simultaneous theorem, its progression estimates and the examples have no complete Lean formalization in this project.

## Strict Type II triples

The [counting note](../papers/type-ii.md) uses the same $x,w,z,u$ as [Oriented.lean](https://github.com/Arksine06/erdos-straus-lean/blob/21f710b854fafaa7a9feebafdad79700848c5b84/Oriented.lean). The variable $z$ is the multiplier of the last denominator. The equivalence in Lean is an existence statement about a bijection.

| Declaration | Scope |
|---|---|
| `ErdosStraus.Oriented.modulus` | Squarefree $c$, positive $i$, $D+1=4w$. Converts $ci^2\mid w^2$ to $4ci\mid D+1$ |
| `ErdosStraus.Oriented.orientation` | For $u,w>0$, $4xw=pw+x+u$ and $xw=uz$, the cutoff $4u<p$ is equivalent to $w<z$ |
| `ErdosStraus.Oriented.forward` | A row produces a strict Type II solution with $xw=uz$ |
| `ErdosStraus.Oriented.ordered` | A row suffices for the ordered target at that input |
| `ErdosStraus.Oriented.backward` | Every strict Type II solution for prime $p$ yields a row |
| `ErdosStraus.Oriented.equivalent` | For prime $p$, an equivalence of rows and solutions preserving $w$ and $xw=uz$ |

[Completion.lean](https://github.com/Arksine06/erdos-straus-lean/blob/21f710b854fafaa7a9feebafdad79700848c5b84/Completion.lean) writes $X=x$ and $d=(4X-p)w-X=u$. Its equation casts $p$ and $w,z$ to rationals before multiplying. The other file casts the natural products. These expressions agree by the cast law for multiplication. The two modules prove their results separately. In the note $w<z$ implies the weaker order assumed by `six`.

| Declaration | Scope |
|---|---|
| `ErdosStraus.Completion.necessary` | For prime $p$, $p\nmid X$, $X,w>0$, $w\le z$ and the equation, derives `Test` and $dz=Xw$ |
| `ErdosStraus.Completion.sufficient` | For prime $p\equiv1\pmod4$ and $w>0$, the test yields a strict completion unique among $z\ge w$ |
| `ErdosStraus.Completion.criterion` | Combines these directions at $p\equiv1\pmod4$ for prime $p$, $X,w>0$, $p\nmid X$ |
| `ErdosStraus.Completion.sharp` | The test, $p>52$ and $w\ge3$ suffice for the bound and equality criterion |
| `ErdosStraus.Completion.six` | Adds the six residue classes to the assumptions of `necessary` and obtains $w\ge3$, $11X\le3p+9$ and equality exactly at $w=3,d=9$ |
| `ErdosStraus.Completion.stress` | Separate numerical example on input $5374009$ |

The divisor sum, the classification of primes admitting an equality triple, and infinite occurrence are paper deductions. The Python checks, including the 794-digit case, have no Lean certification here. Neither the count nor the bound proves universal existence.

## Short witnesses

The remaining entries map the [height note](../papers/short-witnesses.md) to declarations relative to the namespace `ErdosStraus`.

| Module and declaration | What it establishes |
|---|---|
| `UpstreamTarget.lean` · `Upstream.orderedTargetIffPrimeBranch` | Connects the positive, strictly ordered rational target to the prime branch |
| `ShortNegativeFraction.lean` · `ShortNegativeFraction.HasShort` | The bounded witness predicate with the Jacobi symbol and the divisibility test |
| `ShortNegativeFraction.lean` · `ShortNegativeFraction.tripleIffShort` | Equivalence with a positive polynomial triple of negative sign |
| `ContinuantSign.lean` · `ContinuantSign.signIff` | The sign and five divisibility alternatives |
| `PellDivisibility.lean` · `PellDivisibility.orderedOfPolynomial` | Recovers a strictly ordered decomposition from the polynomial and a divisibility alternative |
| `ShortNegativeFraction.lean` · `ShortNegativeFraction.orderedOfShort` | A short witness suffices for the target at that prime |
| `ShortNegativeFraction.lean` · `ShortNegativeFraction.upstreamOfShort` | A universal supply of such witnesses would imply the upstream target |
| `SeparationCore.lean` · `SeparationCore.exclude` | Rules out the common integer system in Section 3, Step 4, given positivity, a Bézout identity, two divisibilities, $xy=Hu+1$ and $H>3c+1$ |

In `HasShort`, $q$ denotes the paper's $A$ and the Lean expression `q - p % q` equals the least positive distance to the next multiple because $2\le q<p$ and $p$ is prime.

The height minimization, the prime construction, the reduction to the integer system and the completeness of the historical search are outside the scope of these declarations. No theorem here removes the witness hypothesis.
