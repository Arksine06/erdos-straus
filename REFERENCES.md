# Sources and dependencies

These references identify the statements used or compared in the [note](papers/short-witnesses.md). The note supplies its own proofs. It does not require conjectural estimates, unpublished numerical tables or a hypothesis on zeros of L-functions.

## Dependencies of the v0.3.0 notes

The notes cite individual statements where used. Their roles differ.

- [Signed sums](papers/signed-sums.md) credits the signed-divisor approach in [centl](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/BINARY-R-KNESER-DEFECT.md), the [fixed-shift work of Hughes](https://github.com/mathdiscoveries/erdos-straus-type-ii/blob/2a501a4893cb000d659893df22f6b628ed680dea/README.md) and the classical divisible-code criterion of Ward as described by [Kurz](https://arxiv.org/abs/2311.01947). The noncyclic classification uses a direct subset-sum argument. The shifted parity calculation is given in full.
- [Rational descent](papers/rational-descent.md) uses [Cao, Demarche and Xu, Theorem 1.5](https://arxiv.org/pdf/1604.02709#page=3), together with the comparison and Brauer group references in that note. [Bright and Loughran](https://arxiv.org/pdf/1908.02526v2#page=2) give earlier integer sign conditions.
- [One local replacement](papers/one-place.md) uses the descent note for each individual family. It derives the uniform coverage estimate using [Pomerance and Weingartner](https://arxiv.org/pdf/2511.16817v2#page=6) and [Elsholtz and Tao, Proposition 1.4](https://arxiv.org/pdf/1107.1010v6#page=6).
- [Three tests](papers/three-tests.md) uses the [integer-power theorem in our earlier Lean library](https://github.com/Arksine06/erdos-straus-lean/blob/21f710b854fafaa7a9feebafdad79700848c5b84/FractionPowerBound.lean#L177-L190) for the small-input window. Its interval count uses [Thorner and Zaman, Theorem 1.1](https://arxiv.org/pdf/2108.10878v2#page=1), retaining the possible exceptional zero.

For context on a different counting question, [math-notes-1729, Theorem 1.1](https://github.com/math-notes-1729/mean-counts/blob/f99b0c6cbc8dad12c48e27f0271f0871e71e915b/averages.tex#L63-L110) states a Type I upper bound of order $X\log^2 X$ with a maximum over numerators inside the prime sum. That paper fixes the divisible position and allows ties. We record this earlier statement without claiming priority, relying on its proof or certifying its full argument.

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

## Counting Type II triples

The [counting note](papers/type-ii.md) uses $x$ for the nonmultiple of $p$ and $pw<pz$ for the two multiples. The order convention matters when comparing counts. These sources supply antecedents and comparisons. We make no claim to the first parametrization, optimal bound or formalization.

### The same divisor conditions and reconstruction

* Marie-Line Gardes and Michel Mizony, [Repères–IREM 87 (April 2012), p. 86, §§3.3.1–2](https://bibnum.publimath.fr/IWR/IWR12003.pdf#page=8), already give the identity with $d\mid m^2$ and $4m-1\mid mp+d$. Multiplication by $4$ gives the other congruence below. Universal supply of parameters is posed there as a conjecture.
* Michel Mizony and Marie-Line Gardes, [Un point sur la conjecture d'Erdös et Straus, §1.3](https://math.univ-lyon1.fr/~mizony/SurErdos_Straus2.pdf#page=3) and [§2.4, equation (4)](https://math.univ-lyon1.fr/~mizony/SurErdos_Straus2.pdf#page=6). Their $m=w,d=u,a=(p+4u)/(4w-1)$ give $x=wa-u$ and $z=w^2a/u-w$. Their involution exchanges the multiples by sending $(w,u)$ to $(z,x^2/u)$. Our cutoff selects the orientation $w<z$. Compare also [the December 2012 text](https://math.univ-lyon1.fr/~mizony/SurErdos_Straus_2013a.pdf#page=3).
* Marie-Line Gardes, [2013 thesis, pp. 100–102](https://theses.hal.science/tel-00948332), reports Thépault's complementary test. For fixed $w$ put $A=w^2/u$. Then $4w-1\mid w+pA$ is equivalent to $4w-1\mid pw+u$ by multiplying by $u$ and cancelling $w$. Both $w$ and $u$ are units modulo $4w-1$. Taking the complementary divisor keeps $w$ fixed. Exchanging the two multiples changes $w$.
* Elsholtz and Tao, [§2, equations (2.13)–(2.22), Propositions 2.6–2.7 and Lemma 2.8](https://arxiv.org/pdf/1107.1010v6#page=14). A normalized sextuple already gives uniqueness. In the orientation with $a<b$, take $x=abd$, $w=acd$, $z=bcd$, $u=a^2d$. Then $e=4x-p$, $f=4w-1$ and $ef=p+4u$. We count one strict order and exclude ties.
* Marc Chamberland, [INTEGERS 26 (2026), A42, Theorem 1, equation (2) and Table 1](https://math.colgate.edu/~integers/aa42/aa42.pdf#page=2). Take $q=4w-1$, $r=4x-p$ and $u=s_1s_2$ in the weakly ordered existence test. The products of two divisors of $w$ are precisely the divisors of $w^2$. For the reverse direction use $s_1=\gcd(u,w)$ and $s_2=u/s_1$. For $p=29,w=4,u=4$, both $1\cdot4$ and $2\cdot2$ yield the same pair. Table 1 also illustrates the two orientations at $p=41$.
* Kyle Bradford, [Propositions 2 and 4](https://arxiv.org/pdf/2403.16047v1#page=2), gives a fixed-$x$ formulation. With $H=4x-p$ and $u=Hw-x$, the test $u\mid x^2$ is equivalent to $u\mid w^2$ because $\gcd(H,u)=\gcd(H,x)=1$ for prime $p$ with $p\nmid x$.
* The Free Computation Foundation's centl notes describe the [square completion](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/ES-TYPEII-SQUARE-COMPLETION-LOPEZ-A.md#L256-L289), [squarefree parameters and reconstruction](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/ES-TYPEII-ROOT-GEOMETRY.md#L10-L186) and [historical attribution](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/STRONG-ES-MIZONY-THEPAULT-PROVENANCE.md#L21-L92). Their $d=sb^2,a=sbc$ correspond to $u,w$.

### The equality family and the bound

* Thomas F. Bloom and Christian Elsholtz, [Egyptian fractions, pp. 239–240, Theorem 1](https://www.math.tugraz.at/~elsholtz/WWW/papers/bloom-elsholtz-naw5-2022-23-4-237.pdf#page=3). In the first family $4acd-1\mid cp+a$, the choice $a=3,c=d=1$ gives the equality construction. Equivalently use $F=11$ in the [centl factorization of $4p+1$](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/FOUR-P-PLUS-ONE-FILTER.md#L7-L76). Our inequality compares this family with **all** strict Type II triples in the six classes.
* Compare the [centl finite bound for the López families](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/LOPEZ-AB-FINITE-DECISION-BOUND.md#L257-L343). Its Type B bound $3(p+1)/11$ concerns the parameter $dn$ of a multiple of $p$. Proposition 2 bounds the denominator $x$ coprime to $p$. Both comparisons use small congruence exclusions.

### Earlier code and scope

* In our [previous short-witness note, §3](papers/short-witnesses.md), $w=atd$ and $u=a^2d$ give the same divisibility test without the strict cutoff. The v0.1.0 modules [UnifiedEndpoint](https://github.com/Arksine06/erdos-straus-lean/blob/927dd3399a3057f3985301835ae6a78edd6ed2f1/UnifiedEndpoint.lean#L68-L82) and [HarmonicWindow](https://github.com/Arksine06/erdos-straus-lean/blob/927dd3399a3057f3985301835ae6a78edd6ed2f1/HarmonicWindow.lean#L191-L217) already give the complementary test with $(d,e,t,A)=(1,p,w,w^2/u)$ and a unique completion at fixed $(x,w)$. In the latter module $(W,U,q)=(x,w,4x-p)$. See also the [earlier construction with strict order](https://github.com/Arksine06/erdos-straus-lean/blob/927dd3399a3057f3985301835ae6a78edd6ed2f1/UnifiedEndpoint.lean#L111-L131) for prime $p\equiv1\pmod4$.
* Leon DeNardo / Project Threefold, [family equivalences](https://github.com/ProjectThreefold/ErdosStrausEquivalence/blob/8df70bd1964a2c29b498a476f07954a7df0bf063/ErdosStrausEquivalence/Basic.lean#L620-L646), treats existence through two families. Tyler B. Hughes, [Type II predicates](https://github.com/mathdiscoveries/erdos-straus-type-ii/blob/2a501a4893cb000d659893df22f6b628ed680dea/ErdosStrausTypeII/Specs.lean#L31-L44) and [fixed-shift counts](https://github.com/mathdiscoveries/erdos-straus-type-ii/blob/2a501a4893cb000d659893df22f6b628ed680dea/ErdosStrausTypeII/PaperDraft2.lean#L76-L81), studies simultaneous failure at fixed shifts. The object counted here is a set of triples for a single prime. References to external Lean source describe statements and do not certify third-party builds.

## Data

The [computation guide](computations/README.md) records which inputs came from the historical search and which checks can be repeated directly from this distribution. The height data are unchanged from v0.1.0. The separate [prime regression case](computations/prime-window.md) identifies the exact solver revision and the earlier composite example reported by cktang88.
