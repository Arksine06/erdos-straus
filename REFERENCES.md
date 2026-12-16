# Sources and dependencies

These references identify the statements used or compared in the [note](papers/short-witnesses.md). The note supplies its own proofs. It does not require conjectural estimates, unpublished numerical tables or a hypothesis on zeros of L-functions.

## Problem and target

* [Erdős problem 242](https://www.erdosproblems.com/242) gives the problem context.
* [Google DeepMind, Formal Conjectures, problem 242](https://github.com/google-deepmind/formal-conjectures/blob/28503fd490f4419ab2301b0503d9223ed764ef8a/FormalConjectures/ErdosProblems/242.lean#L35-L43) fixes the ordered version used by the companion Lean project. The target has $n>2$ and strictly increasing positive denominators.

## Prior short-fraction work

The links below refer to `pasky/erdos-straus`. They are research notes at specific revisions. Their inclusion records prior work and does not certify every claim in the repository.

* [Earlier statement](https://github.com/pasky/erdos-straus/blob/6efeed9dacf701981c154e4368d179628b705903/DEDEKIND_ES.md#L121-L149) and [Theorem 4.5 and Corollary 4.6](https://github.com/pasky/erdos-straus/blob/0421c518db074e47580d6bcfcd2d5f2c0c8d274a/DEDEKIND_ES.md#L130-L154) give the three-entry sign test and constructions. We include the boundary of length two explicitly.
* [FOREST_H4, Proposition 3.3](https://github.com/pasky/erdos-straus/blob/0421c518db074e47580d6bcfcd2d5f2c0c8d274a/FOREST_H4.md#L103-L144) and [z110, Section 1](https://github.com/pasky/erdos-straus/blob/0421c518db074e47580d6bcfcd2d5f2c0c8d274a/notes/z110/FREE.md#L12-L35) describe the integer and rational representatives. Our $Q_3$ corresponds to the integer minimum $D_5$ in that setting. Section 2 of our note gives a direct deduction of the joint height formula.
* [z110, Section 2, equation (1)](https://github.com/pasky/erdos-straus/blob/0421c518db074e47580d6bcfcd2d5f2c0c8d274a/notes/z110/FREE.md#L37-L56) already reduces two short-witness obstructions to a common equation. Its all-level avoidance argument can also be combined with finite congruences to prescribe the two short heights while keeping the least nonresidue fixed. Our construction chooses a particular residue that simultaneously forces $Q_{\mathrm{II}}=r$. The elementary inequality in Step 4 applies at every relevant power of $r$.
* [z110, Section 5](https://github.com/pasky/erdos-straus/blob/0421c518db074e47580d6bcfcd2d5f2c0c8d274a/notes/z110/FREE.md#L129-L135) gives a different construction with $\sqrt T\le J\le T$ and $Q_3=T$. Its estimates in terms of $p$ are outside the scope of our separation theorem.

## Type II and the prime progression

* Christian Elsholtz and Terence Tao, [Counting the number of solutions to the Erdős–Straus equation on unit fractions](https://arxiv.org/pdf/1107.1010#page=8), Proposition 1.9. The second Type II family includes the residue $-4a^2d$ modulo the witness modulus.
* Benjamin Dahan, [Sieve dimension and search depth for the Erdős–Straus conjecture](https://arxiv.org/html/2608.24035v2), Theorem 3.9. The parameters $(u,a,s)$ there correspond to $(a,t,Q)$ here. Minimizing the modulus $Q$ differs from bounding $\max(a,t)$.
* Teruaki Murakami, [A one-quarter exponent for Type II witness moduli in the Erdős–Straus equation](https://hexagonmath.org/pdf/2612.00878v1#page=1), equation (1). This is the same modulus convention. We use the definition only. The conditional bounds in that manuscript are unnecessary here.
* [MIT 18.785, Lecture 18](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf) states Dirichlet's theorem on primes in arithmetic progressions. Section 3 uses this theorem after the Chinese remainder theorem and uses quadratic reciprocity to prescribe the characters.

## Data

The [computation guide](computations/README.md) records which inputs came from the historical search and which checks can be repeated directly from this distribution. All counts in this repository refer to explicit height tests.
