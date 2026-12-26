# Counting Type II decompositions by the smaller multiple of a prime

**Arksine** · [Sources and comparisons](../REFERENCES.md) · [Formal statements](../lean/README.md) · [Enumeration code](../computations/type_ii.py)

For $p=1009$ the two triples $(253,88792,2042216)$ and $(253,92828,1021108)$ have the same first denominator. Counting first denominators loses a solution. Counting both orders of the two multiples of $p$ would count each solution twice. We give a finite divisor sum that counts each strictly ordered Type II triple once. A second application bounds the first denominator on six residue classes.

The underlying divisor parametrization is classical. In particular, [Mizony and Gardes, §1.3 and equation (4)](https://math.univ-lyon1.fr/~mizony/SurErdos_Straus2.pdf#page=3) give the tests and recovery formulas below with $(m,d)=(w,u)$. The point of this note is to make the order convention and both inverse maps explicit, relate them to the Lean statements, and work out the sharp bound. We claim no priority for the parametrization, the order test or the bound. The count can be zero. No step supplies a solution for every prime.

## 1. Which triples are counted?

Let $p$ be prime. Denote by $T(p)$ the number of triples

$$
0<x<pw<pz,\qquad p\nmid x,\qquad
\frac4p=\frac1x+\frac1{pw}+\frac1{pz},
$$

where $x,w,z$ are positive integers. We use strict inequalities throughout. The triples $(1,2,2)$ for $p=2$ and $(1,6,6)$ for $p=3$ illustrate why a weak-order test needs care. Both strict Type II counts are zero. The upstream problem starts at $n>2$ and also permits other types.

**Proposition 1.** These triples correspond bijectively to positive integer pairs $(u,w)$ satisfying

$$
4u<p,\qquad u\mid w^2,\qquad D=4w-1\mid p+4u.
$$

The inverse formulas, with $H=4x-p$, are

$$
u=Hw-x,\qquad x=\frac{pw+u}{D},\qquad z=\frac{xw}{u}.
$$

### From a triple to a pair

Clearing denominators gives $Hwz=x(w+z)$, hence $H>0$ and $(Hw-x)z=xw$. Thus $u=Hw-x>0$ and $uz=xw$. Since $p$ is prime and $p\nmid x$, we have $\gcd(H,x)=1$. It follows from $Hwz=x(w+z)$ that $x\mid wz$. Consequently

$$
w^2=u\frac{wz}{x}.
$$

Also $Dx=pw+u$, or equivalently $DH=p+4u$.

The order cutoff uses integrality. Since $z\ge w+1$, the identity $xw=uz$ gives $(x-u)w\ge u$. Write $r=x-u>0$. Then

$$
(p-4u)w=(4w-1)r-2u\ \ge\ (2w-1)r>0.
$$

This proves $4u<p$.

### From a pair to a triple

Let $H=(p+4u)/D$ and set $x=Hw-u$. Then $4x=p+H$ and $Dx=pw+u$. As $D\ge3$ and $4u<p$, we have $0<H<2p/3$ and $0<u<x<p$. In particular $p\nmid x$ and $x<pw$. Since $xw=Hw^2-uw$, the condition $u\mid w^2$ gives the integer $z=xw/u>w$. Now $(Hw-x)z=xw$ recovers the equation. This direction only needs the pair conditions.

The first construction determines $u$ uniquely and keeps $w$. The second determines $x$ and then $z$ uniquely. Both compositions recover the starting data. The inequality $4u<p$ has already selected the smaller multiple, so no division by two remains.

## 2. A finite sum

For each positive $u$ write $u=ci^2$ with $c$ squarefree. Comparing each prime exponent shows that $u\mid w^2$ is equivalent to $ci\mid w$, even when $c$ and $i$ share a factor. Hence

$$
T(p)=\sum_{1\le u\le\lfloor(p-1)/4\rfloor}
\ \sum_{\substack{D\mid p+4u\\D\equiv-1\pmod{4ci}}}1.
$$

Here $c$ and $i$ depend on $u$ and the inner sum uses positive divisors. Each such $D$ gives $w=(D+1)/4$. The product $u$ is used once regardless of how many factorizations into two divisors of $w$ it has. The sum is a paper corollary of Proposition 1 and the modulus equivalence. Its cost includes finding divisors of each $p+4u$.

For $p=1009$, $u=9$ has $c=1$ and $i=3$. We have $p+4u=1045=5\cdot11\cdot19$. Its divisors congruent to $-1$ modulo $12$ are $11$ and $95$. They give $w=3,24$, hence $(276,3027,92828)$ and $(255,24216,686120)$. All eight triples can be listed with

~~~sh
python -B computations/type_ii.py --prime 1009
~~~

## 3. A sharp bound for six residue classes

**Proposition 2.** Suppose $p$ is prime and

$$
p\bmod840\in\{1,121,169,289,361,529\}.
$$

Every strict Type II triple satisfies $w\ge3$ and

$$
11x\le3p+9.
$$

A given triple attains equality exactly when $(u,w)=(9,3)$. An equality triple exists exactly when $p\equiv8\pmod{11}$, in which case there is just one such triple.

**Proof.** The six classes imply $p>52$, $p\equiv1\pmod3$ and $p\bmod7\in\{1,2,4\}$. If $w=1$, then $u=1$ and $3\mid p+4$, impossible. If $w=2$, then $u\in\{1,2,4\}$ and $7\mid p+4u$, forcing $p\bmod7\in\{3,6,5\}$.

For $w\ge6$, we have $Hw=x+u<2x$, so $3H<x$ and $11x<3p$. For the remaining three values, $u\mid w^2$ implies $u\le w^2$. Substitute in $x=(pw+u)/(4w-1)$.

| $w$ | Upper bound for $x$ | Lower bound for $3p+9-11x$ |
|---|---|---|
| 3 | $(3p+9)/11$ | $0$, attained only for $u=9$ |
| 4 | $(4p+16)/15$ | $(p-41)/15$ |
| 5 | $(5p+25)/19$ | $(2p-104)/19$ |

The last two entries are positive. Since $36<p$, the pair $(9,3)$ is admissible exactly when $11\mid p+36$, equivalently $p\equiv8\pmod{11}$. Setting $v=(p+3)/11$ gives the unique equality triple $(3v,3p,pv)$ by Proposition 1. It is the familiar factorization $4p+1=11(4v-1)$. This is a known construction. See [the comparison of families](../REFERENCES.md).

The example $p=1009$ attains the bound with $x=276$ and has seven other strict Type II triples. In fact each of the six residue classes contains infinitely many equality examples by the Chinese remainder theorem and Dirichlet's theorem on primes in arithmetic progressions. Each class combines with $8$ modulo $11$ to give a reduced class modulo $9240$. In particular the slope $3/11$ cannot be reduced with a fixed additive constant. The restriction to Type II matters. At the same prime the strict Type I solution $(344,946,3818056)$ violates this bound.

## 4. What the checks establish

* The companion Lean library proves the orientation, bijection, modulus test and inequality with the equality criterion for a supplied solution. The [declaration map](../lean/README.md) records the precise hypotheses. The finite sum, the existence and uniqueness assertion for equality, and the progression argument are paper deductions.
* The [Python check](../computations/type_ii.py) compares the full lists against a direct search. Strict order forces $p/4<x<3p/4$ and $x<(4x-p)w<2x$. At fixed $x,w$ the only possible $z$ is $xw/((4x-p)w-x)$. These bounds make the comparison independent of the divisor search.
* The [prime regression case](../computations/prime-window.md) concerns a separate bounded algorithm. Its list is partial. Exhausting one search window gives no upper bound for $T(p)$.

AI agents developed the arguments, wrote the exposition and code, formalized selected results and performed separate mathematical and computational checks. These checks are not human peer review.
