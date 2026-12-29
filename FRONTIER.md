# Open questions

## Finding a pair without prescribing its spacing

For a prime $p\equiv1\pmod{24}$, must there be at least two distinct first denominators $x$ with $0<H=4x-p$, $H^2\le2p$ and strict solutions of both types? This would be stronger than finding one decomposition. The [gap theorem](papers/paired-solutions.md) restricts pairs once they exist. At $p=97$ two mixed rows exist in the window, yet no pair there meets the threshold $G\le16$.

The [residue tests](papers/row-obstructions.md) give another way to study a candidate $x$. To use them for every input we would have to prove that some actual factorization of $(p+H)/4$ supplies the needed exponents as $H$ varies with $p$ fixed.

The [analytic note](papers/many-rows.md) answers this two-row question outside an exceptional set of size $O(X\exp(-0.054(\log X)^{2/3}))$ in $(X,2X]$ for sufficiently large $X$. The bound grows with $X$, so it leaves room for individual primes with no successful row.

## From one row to an arbitrary input

The [signed-sum theorem](papers/signed-sums.md) describes a group built from the actual prime factors of $px$ for one value of $x$. It provides no mechanism forcing a suitable quotient or an attained target as $x$ varies for a fixed prime. The [three tests](papers/three-tests.md) even fail together on some primes that have many solutions. An existence argument could still use information outside those tests.

The [descent criterion](papers/rational-descent.md) leaves a second gap. Local points passing descent can lack a global integral solution of the prescribed content. The [one-place construction](papers/one-place.md) changes the numerator, so it cannot supply a counterexample at numerator four.

## Can one force a first solution?

The [strict Type II count](papers/type-ii.md) can be evaluated for any given prime by finite search. Showing it is positive on an entire class of primes requires an additional argument. Even a zero Type II count leaves Type I available. The bound on the first denominator restricts solutions that already exist. A [failed search window](computations/prime-window.md) can coexist with many solutions.

## Does a short witness always exist?

For each prime $p\equiv1\pmod4$, does some $2\le A<p$ satisfy $(A/p)=-1$ and $((-p)\bmod A)\mid A+1$? A positive answer would suffice for the ordered target through the prime reduction. A failure of this test alone would leave other ways of decomposing $4/p$ available.

## How small can an integer witness be?

The proposed inequality $Q_3(p)^2<p$ asserts existence as well as size. The [height identity](papers/short-witnesses.md) gives $J(p)\le\lceil\sqrt p\rceil$ once a witness exists. That reasoning allows a small rational representation of a large integer and cannot simply be read backwards. The stricter cube bounds fail on explicit inputs in the [data](data/cf-rational-height-625.csv).

## What would improve the separation argument?

In the constructed family the Type II modulus can stay equal to 23 while both short heights grow. The primes are selected using congruences up to a prescribed threshold. To obtain a useful lower bound relative to $p$, one would have to control the size of a prime meeting the constraints, or replace the constraints. An estimate for a different family needs its own compatibility proof.

## How to check or challenge a result

For an arithmetic discrepancy, record $p$, the proposed witness, the competing representation and the exact command used. For a proof issue, identify the section and the first implication that fails. For a formalization issue, include the module, declaration and toolchain. A claim about all primes should indicate explicitly where a witness is obtained for a fixed input.
