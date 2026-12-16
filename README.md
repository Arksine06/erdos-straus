# Short continued fractions in the Erdős–Straus problem

**Arksine** · Version 0.1.0 · [Citation](CITATION.cff)

How small a certificate can we find for a given prime? This repository studies one sufficient test for [Erdős problem 242](https://www.erdosproblems.com/242). It contains a mathematical note, finite data and code for checking the results. **The universal existence question remains open in this work.**

For $n>2$ the target is to find positive integers $x<y<z$ with $4/n=1/x+1/y+1/z$. For a prime $p\equiv1\pmod4$, look for an integer $2\le A<p$ such that

$$
\left(\frac A p\right)=-1,\qquad ((-p)\bmod A)\mid A+1.
$$

The remainder is the distance from $p$ to the next multiple of $A$. A successful $A$ gives a negative continued fraction of length at most three and a procedure for producing the three denominators. For instance, $1009=92\cdot11-3$ and $3\mid12$. The witness $11$ gives

$$
\frac4{1009}=\frac1{276}+\frac1{3027}+\frac1{92828}.
$$

## What does this release cover?

**A comparison of heights.** $Q_3$ is the least successful integer $A$. The rational height $J$ is the smallest $\max(U,V)$ over positive representations $AV\equiv U\pmod p$ of a successful $A$, with $p\nmid V$. Both tests accept exactly the same primes. A large integer witness may have a small rational representation.

**An explicit separation.** Fix any primes $r\equiv23\pmod{36}$ and $T>r$ with $T\equiv7\pmod8$. For infinitely many primes $p\equiv1\pmod{840}$,

$$
h(p)=Q_{\mathrm{II}}(p)=r,\qquad J(p)=Q_3(p)=T.
$$

Here $h$ is the least quadratic nonresidue and $Q_{\mathrm{II}}$ is the least modulus $4atd-1$ dividing $pt+a$ for positive integers $a,t,d$. We can keep $r=23$ while choosing $T$ arbitrarily large. This distinguishes two search costs. All primes in the construction come with solutions.

**A finite comparison.** The supplied list contains 625 primes for which $Q_3^3\ge p$. Of these, 594 have a smaller rational height, 578 satisfy $J^3<p$ and 47 still have $J^3\ge p$. The 47 are exceptions to a proposed height bound. Every row has a witness and gives a solution.

## Start here

1. Read the [proof and worked examples](papers/short-witnesses.md). The [references](REFERENCES.md) identify the prior short test and the obstruction used in the proof.
2. Inspect the [625 observations](data/cf-rational-height-625.csv) or run the checks from this directory using Python 3.12.

~~~sh
python -B computations/verify.py
python -B computations/scan.py --limit 1000000
~~~

The first command checks all supplied rows and the historical interval index. For each row it reconstructs and checks a strictly ordered solution from each of the two witnesses. The second command reconstructs a small range independently. The [computation guide](computations/README.md) distinguishes the checks from the original scan through $10^{18}$. A statement about that entire range depends on the completeness of the historical search.

3. See the [Lean guide](lean/README.md) for the exact declarations in the companion project [Arksine06/erdos-straus-lean](https://github.com/Arksine06/erdos-straus-lean). The [status table](STATUS.md) separates paper proofs, formally checked implications and computation. The [open questions](FRONTIER.md) explain what is still missing.

## Provenance

This is AI-assisted research released for scrutiny. The short criterion and the common obstruction have public antecedents in [pasky's work](REFERENCES.md). The note spells out the specialization that controls the Type II modulus and both heights. No claim of priority or peer review is made. Please cite the specific revision and identify any data or proof you use.

## Licensing

Copyright © 2026 Arksine. The source code, scripts and workflows are distributed under the [MIT License](LICENSE). The original documentation, mathematical prose and project data are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0.md). Third-party material retains its original terms.
