# Erdős–Straus decompositions and short witnesses

**Arksine** · Version 0.4.1 · [Citation](CITATION.cff)

[Erdős problem 242](https://www.erdosproblems.com/242) asks whether every integer $n>2$ admits a decomposition

$$
\frac4n=\frac1x+\frac1y+\frac1z,\qquad 0<x<y<z
$$

in integers. **The universal existence question remains open in this work.**

## Two solutions with the same first denominator

For $4/73$ take $(20,220,4015)$ and $(20,219,4380)$. The second denominators differ by one, the third by $365$, and $4\cdot1\cdot365=73\cdot20$. What forces this equality?

Fix a prime $p\equiv1\pmod4$ and a first denominator $x$ with $0<H=4x-p<p$. The [note on paired solutions](papers/paired-solutions.md) proves that a pair with $4\,|\Delta y|\,|\Delta z|=px$ exists exactly when a positive $w$ satisfies

$$
4w\mid x,\qquad H\mid4w+1.
$$

This condition picks out a [known parameter family](REFERENCES.md). We recover $w$ from the two solutions. If $p\equiv1\pmod{24}$ and $H^2\le2p$, a pair with one solution of each type either attains the equality or has $4\,|\Delta y|\,|\Delta z|>16px$. The example $p=97$ shows what even that wider search can miss.

[Which residues can the divisors actually reach?](papers/row-obstructions.md) gives two intervals of exponents for constructing solutions and explains a failure modulo $35$. The prime factors generate the full unit group, but two copies of $3$ leave one required exponent out of reach.

[Lean proves both spacing theorems](lean/README.md) from the strict rational equation. The proof gives an explicit bijection, determines both types and shows that every real threshold from $1$ through $16$ selects exactly the same mixed pairs. The residue tests have separate, partial formalizations.

## How often do such rows occur?

The [analytic note](papers/many-rows.md) counts **distinct first denominators** for primes $X<p\le2X$ with $p\equiv1\pmod4$. Write $V=\log X$. For sufficiently large $X$, outside $O(X\exp(-0.054 V^{2/3}))$ exceptions, each such prime has at least $0.001 V^{2/3}$ paired rows with $H\le\exp(1.5968 V^{1/3})$.

For rows containing Type II solutions the note gives two further estimates with $H\le\exp(8 V^{1/4})$. They trade off the number of rows guaranteed against the number of exceptions. The proof counts each row once even if several large primes produce it. Lean checks the finite second moment, a signed interval estimate and the extraction of disjoint pairs. The three asymptotic bounds remain paper results and allow individual exceptions. See the [evidence table](STATUS.md), [prior work](REFERENCES.md) and [remaining questions](FRONTIER.md).

## When a search fails

Fix a prime $p$ and a first denominator $x$. Can a failed search for $y,z$ be explained by one missing residue? Could several tests fail together even when there are many solutions? Four notes address these questions from different directions.

| Read | Result | What remains open |
|---|---|---|
| [Aperiodic signed sums](papers/signed-sums.md) | A list of $n$ nonzero entries with aperiodic signed support in a noncyclic finite abelian group of order at most $4n+2$ misses exactly one point. Three configurations occur. | Which primes supply a successful row? |
| [Rational descent with a prescribed gcd](papers/rational-descent.md) | For the two ordered types under the stated hypotheses, local square tests and a sign characterize descent. For $4/1201$, both types pass at gcd 13, yet no integral triple has that gcd. | How can one force an integral triple? |
| [Replacing one local point](papers/one-place.md) | In specified progressions, a square change of numerator can preserve the local tests while eliminating all integer solutions. | The numerator varies. The case of a fixed numerator four is still open. |
| [Three tests on the same primes](papers/three-tests.md) | A fixed finite list of two-denominator formulas, transfers from small inputs and the next-multiple tests can all miss on primes with many solutions of both types. | Searches outside those three classes remain possible. |

**An example to check first.** For $p=12917$ and $x=3245$, the row modulus $4x-p$ is 63. Quotienting by the wrong subgroup suggests a solution. The [direct divisor check](computations/check_rows.py) shows exactly which residues are missing and checks all 81 divisors.

~~~sh
python -B computations/check_rows.py
python -B computations/check_groups.py
python -B computations/check_obstructions.py
~~~

These are finite checks. The [Lean guide](lean/README.md) identifies the growth, parity, scaling and counting statements verified in the companion library. The four main arguments are paper proofs. See the [scope table](STATUS.md), [prior work](REFERENCES.md) and [open questions](FRONTIER.md).

## Counting strict Type II solutions

For a prime $p$, consider $4/p=1/x+1/(pw)+1/(pz)$ with $0<x<pw<pz$ and $p\nmid x$. The [counting note](papers/type-ii.md) gives a bijection between these triples and the positive pairs $(u,w)$ satisfying

$$
4u<p,\qquad u\mid w^2,\qquad 4w-1\mid p+4u.
$$

It derives a finite divisor sum. On the six classes $1,121,169,289,361,529$ modulo $840$ it proves $11x\le3p+9$ and identifies the equality case. For instance, $1009$ has eight strict Type II solutions. Exactly one attains the bound. The [source comparison](REFERENCES.md) explains the earlier parametrizations, including Mizony and Gardes, and the known equality family.

A separate [prime regression case](computations/prime-window.md) tests one fixed search routine. All one million trials fail on a certified 794-digit prime for which we exhibit at least 284 distinct solutions. An earlier failure on a composite was already public.

Run from the repository root with Python 3.12.

~~~sh
python -B computations/type_ii.py --prime 1009
python -B computations/type_ii.py
python -B computations/prime_window.py
~~~

The [evidence table](STATUS.md) and [Lean guide](lean/README.md) distinguish the formalized statements, paper deductions and finite checks.

## Short continued fractions

For $n>2$ the target is to find positive integers $x<y<z$ with $4/n=1/x+1/y+1/z$. For a prime $p\equiv1\pmod4$, look for an integer $2\le A<p$ such that

$$
\left(\frac A p\right)=-1,\qquad ((-p)\bmod A)\mid A+1.
$$

The remainder is the distance from $p$ to the next multiple of $A$. A successful $A$ gives a negative continued fraction of length at most three and a procedure for producing the three denominators. For instance, $1009=92\cdot11-3$ and $3\mid12$. The witness $11$ gives

$$
\frac4{1009}=\frac1{276}+\frac1{3027}+\frac1{92828}.
$$

### Heights and separation

**A comparison of heights.** $Q_3$ is the least successful integer $A$. The rational height $J$ is the smallest $\max(U,V)$ over positive representations $AV\equiv U\pmod p$ of a successful $A$, with $p\nmid V$. Both tests accept exactly the same primes. A large integer witness may have a small rational representation.

**An explicit separation.** Fix any primes $r\equiv23\pmod{36}$ and $T>r$ with $T\equiv7\pmod8$. For infinitely many primes $p\equiv1\pmod{840}$,

$$
h(p)=Q_{\mathrm{II}}(p)=r,\qquad J(p)=Q_3(p)=T.
$$

Here $h$ is the least quadratic nonresidue and $Q_{\mathrm{II}}$ is the least modulus $4atd-1$ dividing $pt+a$ for positive integers $a,t,d$. We can keep $r=23$ while choosing $T$ arbitrarily large. This distinguishes two search costs. All primes in the construction come with solutions.

**A finite comparison.** The supplied list contains 625 primes for which $Q_3^3\ge p$. Of these, 594 have a smaller rational height, 578 satisfy $J^3<p$ and 47 still have $J^3\ge p$. The 47 are exceptions to a proposed height bound. Every row has a witness and gives a solution.

### Reproduce the height comparison

1. Read the [proof and worked examples](papers/short-witnesses.md). The [references](REFERENCES.md) identify the prior short test and the obstruction used in the proof.
2. Inspect the [625 observations](data/cf-rational-height-625.csv) or run the checks from this directory using Python 3.12.

~~~sh
python -B computations/verify.py
python -B computations/scan.py --limit 1000000
~~~

The first command checks all supplied rows and the historical interval index. For each row it reconstructs and checks a strictly ordered solution from each of the two witnesses. The second command reconstructs a small range independently. The [computation guide](computations/README.md) distinguishes the checks from the original scan through $10^{18}$. A statement about that entire range depends on the completeness of the historical search.

3. See the [Lean guide](lean/README.md) for the exact declarations in the companion project [Arksine06/erdos-straus-lean](https://github.com/Arksine06/erdos-straus-lean). The [status table](STATUS.md) separates paper proofs, formally checked implications and computation. The [open questions](FRONTIER.md) explain what is still missing.

## Provenance

The paired-solution argument and the residue tests were written and reviewed in separate AI-assisted passes. The review derived the gap formula from the original equation and checked the restrictions on the two solution types. The [source comparison](REFERENCES.md) credits the known parameter family, single-solution tests and earlier work on small moduli. We make no claim of priority.

AI agents contributed to the conception, derivations, writing, code, Lean proofs, computation and separate review passes. These checks are not human peer review. The short criterion and the common obstruction have public antecedents in [pasky's work](REFERENCES.md). The note spells out the specialization that controls the Type II modulus and both heights. No claim of priority or peer review is made. Please cite the specific revision and identify any data or proof you use.

We make no claim of priority for the Type II parametrization. A separate AI-assisted review rederived the strict ordering criterion and the six-class bound from the equation. An independently implemented verifier recovered the same 284 triples for the prime test case. The count is a lower bound.

## Licensing

Copyright © 2026 Arksine. The source code, scripts and workflows are distributed under the [MIT License](LICENSE). The original documentation, mathematical prose and project data are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0.md). Third-party material retains its original terms.
