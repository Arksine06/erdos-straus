# Open questions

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
