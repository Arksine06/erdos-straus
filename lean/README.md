# Guide to the Lean companion

The companion project is [Arksine06/erdos-straus-lean](https://github.com/Arksine06/erdos-straus-lean). Use its module index and pinned toolchain. This directory maps the [paper](../papers/short-witnesses.md) to selected declarations. All names below are relative to the namespace `ErdosStraus`.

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
