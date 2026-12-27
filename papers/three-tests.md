# Three tests can miss every solution of the Erdős–Straus equation on the same primes

Arksine · Research note

For a prime $p\equiv1\pmod{840}$, the first denominator in an increasing representation of $4/p$ by three positive unit fractions is at least $(p+3)/4$. We construct many primes attaining this bound with many strict solutions of both types. Three searches miss every solution on the same inputs, including those with larger first denominator. The searches use a fixed finite list of formulas, scaled partial sums from smaller inputs, and two divisibility tests at the next multiple of $4n$ above $p$.

## 1. Statement

A **target** is a triple of integers

$$
1\le x<y<z,\qquad \frac4p=\frac1x+\frac1y+\frac1z.
$$

For an odd prime $p$, clearing denominators forces $p$ to divide at least one entry. If it divides all three, the sum is at most $3/p$. We use **Type I** and **Type II** for exactly one and exactly two divisible entries, respectively, following [Elsholtz and Tao, §1](https://arxiv.org/pdf/1107.1010#page=3). We count each strictly increasing triple once. Its **row** is $H=4x-p$. For $p\equiv1\pmod4$ this is positive and congruent to $3$ modulo $4$.

We specify what counts as success for each search.

1. **Two denominators from a fixed list.** Fix finitely many real numbers $1>\alpha_1>\cdots>\alpha_s>0$ and a finite list of pairs of rational functions over $\mathbb Q$ in $P,U_1,\ldots,U_s$. Evaluate at $P=p$ and $U_i=\lfloor p^{\alpha_i}\rfloor$. Any pair can be chosen after seeing $p$. It succeeds if both values are defined and occur as two different entries of one target, in any order. Allowing all pairs from a finite list of individual formulas is a special case. The list and exponents are independent of the scale and the prime.
2. **Preserving a scaled partial sum.** A source at $n\ge3$ is any positive integer triple $u_1\le u_2\le u_3$ with $\sum_i 1/u_i=4/n$. Composite $n$ and repeated entries are allowed. Write the target entries as $t_1,t_2,t_3$. A transfer succeeds if some nonempty proper subsets $I,J$ of $\{1,2,3\}$ satisfy

$$
\frac np\sum_{i\in I}\frac1{u_i}=\sum_{j\in J}\frac1{t_j}. \tag{1}
$$

3. **The next multiple.** For $n\ge1$ set $b=\lfloor p/(4n)\rfloor+1$ and $h=4nb-p$. For any positive $a\mid n$, test

$$
h\mid a+pb \quad\text{or}\quad h\mid a+b. \tag{2}
$$

We count even a divisibility hit as success in (2). To see the motivation, take $d=n/a$, $k=p$ or $1$ respectively, and $v=(a+kb)/h$. When $v$ is integral the three entries

$$
dab,\qquad (p/k)dav,\qquad pdbv
$$

have reciprocal sum $4/p$, since $pv+kb+a=4dabv$. In the range $n\ll\log p$ and for large $p$, $4n<b<p$, $0<h<4n$ and $a+b<p$. Thus $p\nmid dabv$. For $k=p$ one has $v>b$, and for $k=1$ one has $pv>b$. In both cases $pb> (p/k)a$, so the entries are strictly increasing, of Type I and Type II respectively.

**Theorem 1.** For every fixed list as above, every $0<\epsilon<2/3$ and every $\eta>0$, there are $c,c'>0$ such that for every sufficiently large $X$ at least $X^{1-\eta}$ primes

$$
X<p\le2X,\qquad p\equiv1\pmod{840}
$$

satisfy all of the following.

- Every pair on the list fails.
- Every transfer (1) fails throughout $3\le n\le(\log p)^{2/3-\epsilon}$.
- Both tests (2) fail for all $1\le n\le c'\log p$ and all $a\mid n$.
- Each type has at least $\exp(c\log p/\log\log p)$ different targets on row $3$. Each type also occurs on at least that many different rows greater than $3$.

All logarithms are natural. The theorem is unconditional. Section 4 gives a parameterized version identifying the counting input for the second assertion. The fixed list determines a fixed modulus in Section 3. The final modulus in Section 5 varies with $X$.

The conclusion concerns exactly the operations just specified. For example, a first formula giving only $(p+3)/4$ succeeds in locating a row on this entire family. The result does not rule out searching its actual divisors, using a growing list, taking further floors of arbitrary expressions, changing the preserved sum along a descent, or choosing later multiples in (2). It leaves the existence problem for an arbitrary input open.

## 2. Rational functions of several floored powers

We count all integers $X<r\le2X$ here. For fixed $1\ge\beta_1>\cdots>\beta_j>0$ put $v_i=\lfloor r^{\beta_i}\rfloor$. For a rational number, its denominator always means the positive denominator in lowest terms.

**Lemma 2.** For every nonzero polynomial $G$ over $\mathbb Q$, the number of inputs with $G(\mathbf v)=0$ is $O(X^{1-\delta})$ for some $\delta>0$. For every rational function $R$ over $\mathbb Q$ that is not a polynomial there are $\delta,\lambda>0$ such that the number of inputs at which $R(\mathbf v)$ is defined with denominator at most $X^\lambda$ is $O(X^{1-\delta})$.

**Proof.** We induct on $j$. With no variables a nonzero constant has no zeros and every rational function is constant. At each subsequent step let $T$ denote the first variable and call the remaining variables slow. Put $\beta_2=0$ if there are no slow variables and $\gamma=\beta_1-\beta_2>0$.

Each slow coordinate is nondecreasing and takes $O(X^{\beta_i})$ values. Their combined vector is therefore constant on each of $O(X^{\beta_2})$ intervals of integers. Each individual value of $v_1$ occurs at most $O(X^{1-\beta_1})$ times by the mean value theorem applied to $r^{\beta_1}$ on this range. These counts include intervals cut off at either endpoint.

View $G$ as a polynomial in $T$. By induction, the inputs at which its leading coefficient vanishes contribute $O(X^{1-\delta_0})$ for some $\delta_0>0$. On each remaining interval there are at most $\deg_T G$ possible roots in $v_1$. The resulting count is $O(X^{1-\gamma})$ apart from the discarded inputs. This proves the first assertion.

For the second assertion write $R=A/B$ with relatively prime integer polynomials. We may discard all zeros of any fixed finite collection of nonzero polynomial denominators or leading coefficients by the first assertion.

**Case 1. The denominator depends on $T$.** Over the field of rational functions in the slow variables, $A$ and $B$ are coprime by Gauss's lemma. Clearing denominators in a Bézout identity gives integer polynomials $U,V$ and a nonzero polynomial $C$ in the slow variables alone with

$$
UA+VB=C.
$$

Discard the zeros of $C$ and of the leading coefficient of $B$ in $T$. If the reduced denominator is $m\le X^\lambda$, then $B(\mathbf v)$ divides $mA(\mathbf v)$ and hence divides $mC$ evaluated at the slow variables. For fixed slow values and fixed $m$, this nonzero integer has size $O(X^D)$ for fixed $D$ when $\lambda\le1$. It has $O(X^{\gamma/4})$ signed divisors by $\tau(l)\ll_\xi l^\xi$ for any $\xi>0$. Indeed $e+1\le2^e\le q^{\xi e}$ for all sufficiently large primes $q$, and for each of the finitely many smaller primes the ratios $(e+1)/q^{\xi e}$ are bounded.

For each signed divisor the polynomial $B$ takes that value at most $\deg_T B$ times in $v_1$. Choosing $0<\lambda<\gamma/4$ bounds the remaining input count by

$$
O\bigl(X^{\beta_2+\lambda+\gamma/4+1-\beta_1}\bigr)
=O(X^{1-\gamma/2}).
$$

**Case 2. The denominator is independent of $T$.** Write $R=\sum_{i=0}^d R_i T^i$. At least one coefficient $R_l$ is a nonpolynomial rational function of the slow variables. By induction, outside $O(X^{1-\delta_1})$ inputs, its denominator exceeds $X^{\lambda_1}$ for some $\lambda_1>0$, after poles are discarded. Choose $0<\omega<\gamma$ and $\lambda>0$ so small that

$$
(d+1)\lambda+\binom{d+1}{2}\omega<\lambda_1.
$$

On every interval of constant slow values partition the range of $v_1$ into half-open intervals of length $X^\omega$. If $d+1$ distinct values of $v_1$ in one part gave denominators at most $X^\lambda$, interpolation at these integers would give every coefficient a denominator dividing the product of the $d+1$ denominators times the absolute Vandermonde determinant. This follows by clearing the right hand side of the linear system and applying the integer adjugate matrix. The determinant is the product of the pairwise differences, so this bound is less than $X^{\lambda_1}$, a contradiction.

Each part thus contributes at most $d$ distinct fast values, also when $d=0$. By monotonicity the sum of the spans of the fast values over all intervals of constant slow values is $O(X^{\beta_1})$. There are $O(X^{\beta_1-\omega}+X^{\beta_2})$ parts in total, including one possible partial part per interval. Multiplication by $O(X^{1-\beta_1})$ proves the second assertion. $\square$

## 3. A fixed progression for the list of formulas

**Proposition 3.** Given the list in Section 1, there are a fixed multiple $M_0$ of $840$ and a fixed $\sigma>0$ such that at most $O(X^{1-\sigma})$ primes in $(X,2X]$ congruent to $1$ modulo $M_0$ admit a successful pair.

**Proof.** For a pair $A,B$ adjoin the required third denominator

$$
C=\left(\frac4P-\frac1A-\frac1B\right)^{-1}.
$$

Discard branches with an identically zero entry or identically zero residual reciprocal. An input at which an original expression is undefined cannot succeed by cancellation. Every success requires positive integral values of all three functions. If any is nonpolynomial, apply Lemma 2 with the exponents $1,\alpha_1,\ldots,\alpha_s$. This already gives the required saving on all inputs.

In the remaining case the three polynomials $A_i$ satisfy $\sum_i1/A_i=4/P$ identically. Hold the other variables as indeterminates and take the limit at infinity in a single auxiliary variable $U_j$. Every reciprocal of a polynomial depending on $U_j$ tends to zero. Subtracting the resulting identity from the original one shows that the sum of just those reciprocals is identically zero. If any such term occurs, positivity at a successful input is impossible. Thus any remaining successful triple belongs to $\mathbb Q[P]^3$.

The obstruction for univariate polynomials on square residue classes is classical. See [Elsholtz and Tao, discussion before Proposition 1.9](https://arxiv.org/pdf/1107.1010#page=8), citing Mordell and Schinzel. We give the two signs explicitly because our list need only work on individual primes selected after evaluation.

For a fixed rational polynomial $D(P)$ taking an integer value at $p$, the congruence $D(p)\equiv D(0)\pmod p$ holds outside the finitely many primes dividing coefficient denominators. Thus for large $p$, divisibility by $p$ is equivalent to $D(0)=0$. Divide such polynomials by $P$ when removing a factor $p$ from an entry.

At a possible hit with $p\equiv1\pmod{840}$, choose any entry $u$ prime to $p$, and put $J=4u-p$. Then $J>0$, $J\equiv3\pmod4$ and $\gcd(J,pu)=1$. For every positive divisor $D$ of any power of $u$ we have the Jacobi symbol identity

$$
\left(\frac D J\right)=\left(\frac D p\right). \tag{3}
$$

Indeed, for an odd prime $\ell\mid u$ quadratic reciprocity gives

$$
\left(\frac{\ell}{J}\right)
=(-1)^{(\ell-1)/2}\left(\frac{-p}{\ell}\right)
=\left(\frac p\ell\right)=\left(\frac\ell p\right).
$$

For $2\mid u$ use $J\equiv-p\pmod8$. Multiplicativity proves (3), including when $J$ is composite.

In Type I write the other entries as $y,pz$ with $p\nmid y$. The residual equation $1/y+1/(pz)=J/(pu)$ gives

$$
F=Jy-pu>0,\qquad F(Jz-u)=pu^2.
$$

Since $p\nmid F$, we have $F\mid u^2$. By (3) and $p\equiv4u\pmod J$,

$$
\left(\frac Fp\right)=\left(\frac FJ\right)
=\left(\frac{-4u^2}J\right)=-1.
$$

In Type II write the other entries as $pt,pw$. Now $1/t+1/w=J/u$ gives

$$
F=Jt-u>0,\qquad F(Jw-u)=u^2,\qquad
\left(\frac{uF}p\right)=\left(\frac{uF}J\right)
=\left(\frac{-u^2}J\right)=-1.
$$

The witnesses $F$ and $uF$ are values of rational polynomials in $P$. Include every assignment of the entries consistent with the type. Only entries with zero constant term are assigned a factor of $p$, so division by $P$ always leaves a polynomial. A zero constant term forces divisibility by $p$ at any sufficiently large hit, contradicting the negative sign. For each nonzero constant term include every prime factor of its numerator and denominator in $M_0$, starting from $840$. If $p\equiv1\pmod{M_0}$, every such odd factor is a square modulo $p$ by reciprocity, and $-1$ and $2$ are squares as well. Thus every nonzero constant term has positive sign, also impossible. Taking the minimum saving over the finitely many applications of Lemma 2 proves the proposition. If none were needed one can take $\sigma=1/2$. $\square$

## 4. Transfers from all small inputs

For an integer $N\ge3$, form a set $W_N$ by taking each entry $u$ of every source with $3\le n\le N$ and retaining the positive integers among

$$
\frac un,\qquad \frac{u}{4u-n}. \tag{4}
$$

Keep each value once.

**Lemma 4.** Let $p>4N^2$ be prime. A target is reachable by (1) from the indicated sources if and only if it contains $pw$ for some $w\in W_N$. Every reachable target is of Type II. If also $p\equiv1\pmod{4w-1}$ for every $w\in W_N$, there are no reachable targets.

**Proof.** Write the sorted source as $x\le y\le z$. Positivity and ordering imply

$$
\frac n4<x\le\frac{3n}4,\qquad
y\le\frac{2nx}{4x-n}\le\frac{n(n+1)}2,\qquad
z=\frac{nxy}{4xy-n(x+y)}\le nxy=O(n^4).
$$

For the middle inequality use $4x-n\ge1$ and $2nx/(4x-n)=(n/2)(1+n/(4x-n))$. The final denominator is a positive integer. In particular $x,y\le N^2<p/4$. Any source entry $u\ge p/4$ must be $z$, and the other two entries $a,b$ then satisfy $0<a+b<p$.

If necessary take complements on both sides of (1), so the target side is a single term $1/t$. A single source term $1/u$ gives $t=pu/n$, forcing $n\mid u$ since $p>n$. With two source terms, let $u$ be the omitted entry. Then $t=pu/(4u-n)$. Put $g=\gcd(u,4u-n)=\gcd(u,n)$. The reduced denominator $(4u-n)/g$ must divide $p$. If it is $1$ we obtain the second possibility in (4).

If it is $p$, then $u=gt$ and $4t=p+n/g$. In particular $u\ge p/4$ and $t<p$. The other two entries satisfy

$$
\frac{a+b}{ab}=\frac{4u-n}{nu}=\frac p{nt}.
$$

Since $p\nmid nt$, this forces $p\mid a+b$, impossible. Conversely, either form in (4) gives (1) with the target term $1/(pw)$ by taking the corresponding single source term or its complement. This proves the equivalence.

In a Type I target containing $pw$, the other entries are prime to $p$. Their reciprocal sum $(4w-1)/(pw)$ implies $p\mid4w-1$, so $p\nmid w$. If $w=u/(4u-n)$ then $4w-1=n/(4u-n)\le N$. If $u=nw$, then $w\ge(p+1)/4$ and hence $u>p/4$. This time the other source entries satisfy

$$
\frac{a+b}{ab}=\frac{4w-1}{nw}.
$$

Again $p\nmid nw$ forces $p\mid a+b$, impossible. This excludes Type I.

Finally suppose $p\equiv1\pmod J$ with $J=4w-1$. For any target containing $pw$, the other entries $A,B$ give

$$
(JA-pw)(JB-pw)=p^2w^2.
$$

Both factors are positive since $1/A+1/B=J/(pw)$. Write the first factor as $p^iD$ with $0\le i\le2$ and $D\mid w^2$. Then $D\equiv-w\pmod J$. For any odd prime $\ell\mid w$,

$$
\left(\frac{\ell}{J}\right)
=(-1)^{(\ell-1)/2}\left(\frac{-1}{\ell}\right)=1
$$

by $J\equiv3\pmod4$ and $J\equiv-1\pmod\ell$. If $2\mid w$ then $J\equiv7\pmod8$ gives the same sign. Therefore $(D/J)=1$ and $(-w/J)=-1$ in Jacobi notation, a contradiction. This argument includes $w=1$. $\square$

**Counting the moduli.** Write $F_3(m,n)$ for the number of positive triples $x\le y\le z$ representing $m/n$, with equality of entries allowed. Suppose that for every $\xi>0$ one has $F_3(4,n)\ll_\xi n^{\theta+\xi}$ for all $n\ge3$, where $\theta\ge0$ is fixed. Then

$$
|W_N|\le6\sum_{3\le n\le N} F_3(4,n)\ll_\xi N^{1+\theta+\xi}.
$$

Each value in (4) is at most the corresponding $u$, hence $O(N^4)$. With $M_0$ from Proposition 3 set

$$
M_1=\operatorname{lcm}\bigl(M_0,\{4w-1:w\in W_N\}\bigr).
$$

For $0<\epsilon<1/(1+\theta)$ take

$$
\alpha=\frac1{1+\theta}-\epsilon,\qquad
N=\left\lceil(\log(2X))^\alpha\right\rceil,\qquad V=\log X .
$$

Choose $\xi>0$ so small that $\alpha(1+\theta+\xi)<1$. It follows that

$$
\log M_1\ll_{M_0,\xi}N^{1+\theta+\xi}\log N=o(V). \tag{5}
$$

For $X<p\le2X$ we have $p>4N^2$ once $X$ is large, and $(\log p)^\alpha\le N$. This proves the required transfer obstruction for all these primes congruent to $1$ modulo $M_1$. The rest of the proof uses only (5), so it gives Theorem 1 with transfer exponent $\alpha$ under the stated counting bound.

For $\theta=1/2$ the needed bound follows from [ErdosStraus.FractionPowerBound.rationalUniform, lines 177–190](https://github.com/Arksine06/erdos-straus-lean/blob/21f710b854fafaa7a9feebafdad79700848c5b84/FractionPowerBound.lean#L177-L190). This earlier Lean theorem gives finiteness of the full nondecreasing solution set and, for every integer $k\ge1$, a constant $C_k>0$ independent of both positive integers $m,n$ such that

$$
F_3(m,n)^{2k}m^k\le C_k n^{k+1}.
$$

Taking the $2k$-th root at $m=4$ gives

$$
F_3(4,n)\le \tfrac12 C_k^{1/(2k)} n^{1/2+1/(2k)}.
$$

For each $\xi>0$ fix $k\ge\max(1,1/(2\xi))$ before taking $X$ large. This proves (5) with $\alpha=2/3-\epsilon$, including composite $n$ and repeated denominators. As a separate comparison, [Elsholtz and Planitzer, Theorem 1 and Corollary 1](https://arxiv.org/pdf/1805.02945#page=2) give $\theta=3/5$, which suffices for $\alpha=5/8-\epsilon$ by the same argument.

## 5. Combining the conditions in one progression

**Proof of Theorem 1.** Fix $M_0,\sigma$ from Proposition 3 and $N,M_1,V$ from Section 4 with $\theta=1/2$. Let $\kappa>0$ be a sufficiently small constant, to be specified below. Put

$$
\kappa'=\kappa/10,\qquad L=\lfloor\kappa' V\rfloor,\qquad
M_2=\operatorname{lcm}(M_1,1,2,\ldots,4L).
$$

**Failure at the next multiple.** If $p\equiv1\pmod{M_2}$, then for every $1\le n\le L$ we have

$$
b=\frac{p-1}{4n}+1,\qquad h=4n-1.
$$

Since $4n\equiv1\pmod h$ and $p\equiv1\pmod h$, we have $b\equiv1\pmod h$. Both quantities in (2) are congruent to $a+1$ modulo $h$. But $2\le a+1\le n+1<4n-1$ even for $n=1$. Thus all these tests fail. For large $X$, $L\ge c'\log(2X)$ with $c'=\kappa'/2$.

**Two sets of prime factors.** Take the following disjoint sets of primes, omitting all primes dividing $M_2$.

$$
\begin{aligned}
\mathcal Q_1&=\{q:\ \kappa V<q\le5\kappa V,\ q\equiv3\pmod4,\ q\nmid M_2\},\\
\mathcal Q_3&=\{q:\ 5\kappa V<q\le9\kappa V,\ q\equiv2\pmod3,\ q\nmid M_2\}.
\end{aligned}
$$

Because $4L<\kappa V$, all omitted primes from these intervals divide $M_1$. By (5) their total logarithmic weight is $o(V)$. The [prime number theorem in fixed progressions](https://arxiv.org/pdf/2108.10878v2#page=3), applied separately modulo $4$ and $3$, gives for $i=1,3$

$$
\sum_{q\in\mathcal Q_i}\log q=(2\kappa+o(1))V,\qquad
|\mathcal Q_i|=(2\kappa+o(1))\frac V{\log V}.
$$

Here $\log q=\log V+O_\kappa(1)$ on both intervals. Impose the simultaneous congruences

$$
p\equiv1\pmod{M_2},\qquad
p\equiv-i\pmod q\quad(q\in\mathcal Q_i,\ i=1,3). \tag{6}
$$

All the added moduli are distinct, prime to $M_2$ and greater than $3$. By the Chinese remainder theorem (6) specifies one reduced class $A$ modulo

$$
Q=M_2\prod_{q\in\mathcal Q_1\cup\mathcal Q_3}q.
$$

Since $\log\operatorname{lcm}(1,\ldots,4L)=\sum_{q^j\le4L}\log q\sim4L$ by the prime number theorem, where the sum runs over prime powers, we have

$$
(4\kappa+o(1))V\le\log Q\le(\rho+o(1))V,\qquad \rho=4\kappa+4\kappa'. \tag{7}
$$

**Enough primes after removing all formula hits.** We apply [Thorner and Zaman, Theorem 1.1 and equations (1.2), (1.7)](https://arxiv.org/pdf/2108.10878v2#page=1) directly to $(X,2X]$, with their $x=2X$, $h=X$, $q=Q$ and $a=A$. In their notation the main term is $B=\lambda X/\varphi(Q)$. If there is no exceptional real zero for the modulus, $\lambda=1$. Otherwise the corresponding character $\chi_1$ and zero $\beta_1$ give

$$
\lambda=\frac1X\int_X^{2X}(1-\chi_1(A)t^{\beta_1-1})\,dt.
$$

Their (1.2) at exponent $1/2$ gives $1-\beta_1\gg Q^{-1/2}$, and (1.7) gives $\lambda\gg\min\{1,(1-\beta_1)\log(2X)\}$. This bound for the modulus $Q$ also covers an exceptional character induced from a smaller conductor. In either case

$$
B\gg\frac{X}{Q^{3/2}}\ge X^{1-3\rho/2-o(1)}. \tag{8}
$$

Fix $\nu=1/100$. Choose $\kappa$ so small that

$$
\frac{3\rho}{2}<\min\{\eta,\sigma,1-32/37-\nu\}.
$$

By (8), $B\ge(2X)^{32/37+\nu}$ for all sufficiently large $X$. This meets the theorem's size condition both with an exceptional zero (exponent $32/37$) and without one (exponent $7/12$). Since $x/h=2$, its relative error estimate gives

$$
\sum_{\substack{X<p\le2X\\ p\equiv A\pmod Q}}\log p
=B\left(1+O_\nu\left(\exp\left(
-\frac{c_\nu\log(2X)}
{\log Q+O(1)+(\log(2X))^{2/5}(\log\log(2X))^{1/5}}
\right)\right)\right)
$$

with $c_\nu>0$. By (7) the denominator in the exponent is at most $(\rho+o(1))V$. The error need not tend to zero for fixed $\kappa$. Decrease $\kappa$ once, using the constants in this estimate, so that the absolute relative error is at most $1/2$ for all large $X$. All earlier estimates hold for this fixed choice.

Every prime in (6) is $1$ modulo $M_0$. Dividing the weighted lower bound by $\log(2X)$ and removing all the successful inputs of Proposition 3 leaves at least

$$
\frac{B}{2\log(2X)}-O(X^{1-\sigma})\ \ge\ X^{1-\eta}
$$

primes for large $X$, by the two strict exponent gaps in (8). The removal uses an absolute count on the fixed progression. No density estimate on a different family of primes is needed.

## 6. Many solutions on every remaining prime

**Row $3$.** Put $x=(p+3)/4$ and $R=px$. Then $x\equiv p\equiv1\pmod3$. For every product $d$ of an odd number of distinct primes of $\mathcal Q_3$, we have $d\mid x$ by (6), $d\equiv2\pmod3$ and therefore $d<x$. For each of $D=d,pd$ use

$$
\left(x,\ \frac{R+D}{3},\ \frac{R+R^2/D}{3}\right). \tag{9}
$$

Indeed $D\mid R^2$ and both $D$ and $R^2/D$ are $-R$ modulo $3$. The last two reciprocals sum to $3/R$ and the full sum is $(p+3)/R=4/p$. The middle entry exceeds $x$ because $p>3$, and $D<R$ gives strict order of the two larger entries. With $D=d$, only the last entry is divisible by $p$. With $D=pd$, both larger entries are divisible by $p$. The middle entry recovers $D$, so there are at least $2^{|\mathcal Q_3|-1}$ distinct targets of each type on row $3$.

**Larger rows.** For every product $s$ of an odd number of distinct primes of $\mathcal Q_1$ we have $s\equiv3\pmod4$ and $s\mid p+1$. Also $3<s\le X^{2\kappa+o(1)}=o(p)$ uniformly. Set

$$
b=\frac{p+1}{s},\qquad a=\frac{p+s}{4},\qquad d=\frac{s+1}{4}.
$$

Then $1<b<p$, $b\to\infty$ uniformly, and $a,d$ are positive integers less than $p$. Two targets are

$$
(a,ab,pab),\qquad (db,pd,pdb). \tag{10}
$$

Their reciprocal sums are $(pb+p+1)/(pab)=4/p$ and $(p+b+1)/(pdb)=4/p$, respectively, since $sb=p+1$. The inequalities for $b$ give strict order, and $p\nmid abd$ gives Type I and Type II in that order. The rows are $4a-p=s$ and $4db-p=b+1$, both greater than $3$. Each row number determines $s$ within its type, hence each type occurs on at least $2^{|\mathcal Q_1|-1}$ different later rows.

For each nonempty set of primes half the subsets have odd size, and distinct subsets give distinct products. The two cardinality estimates of Section 5 therefore imply both required lower bounds with any sufficiently small $c>0$, since $\log p=V+O(1)$ throughout the interval. This finishes the proof of Theorem 1. $\square$

## 7. Scope and verification

Large solution counts in progressions have precedents. In particular [Elsholtz and Planitzer, Theorem 4](https://arxiv.org/pdf/1805.02945#page=4) obtain an exponential lower bound in $\log p/\log\log p$ for infinitely many primes in any fixed reduced class. Here (6) forces the transfer and next-multiple tests to fail and supplies the two separate counts by type, on the first row and across later rows. Removing the primes found by the fixed list gives simultaneous failure. The construction depends on that list. It gives no single progression defeating all possible lists, and no estimate for a different progression obtained by imposing unrelated conditions.

We make no claim of priority. The cited Lean theorem supplies the uniform integer-power bound on source counts. The deduction of the transfer window and the simultaneous theorem are paper proofs. No numerical search or formal verification of the simultaneous theorem is claimed. AI tools assisted the conception, derivations, drafting, source checks and mathematical review, as well as the earlier formalization. These checks do not constitute external peer review.
