# Changing the numerator and replacing one local point

Arksine · Research note

For $p=54601$, consider four ways to write $4/p$ as a sum of three unit fractions. All four strictly ordered triples of denominators start with $13651$. Two have gcd $11$ and two have gcd $17$. Multiplying the numerator by $47^2$ gives a fraction that cannot be written as a sum of three positive unit fractions. Yet each of the four triples gives local points passing rational descent for the new fraction. Divide all three coordinates by $47^2$ everywhere except at $47$, then choose a new point there. Even the first coordinate can be shared across all four constructions at every place.

We prove a version with growing families of triples and primes replacing $47$. The exceptional sets are measured **within a specified progression in each block**. The numerator varies with the block. This comparison leaves the existence problem for the fixed numerator $4$ open.

## 1. Statements

Write $E_K(p)$ for the existence of a representation

$$
\frac Kp=\frac1x+\frac1y+\frac1z,\qquad 1\le x\le y\le z,\quad x,y,z\in\mathbb Z.
$$

A strict representation has $x<y<z$. Type I has one denominator divisible by $p$ and Type II has two. In our explicit triples these are the last one or the last two, each of valuation one. The gcd of the three denominators is denoted by $d$.

A **row** for $K$ has index $0<H<p$ with $x_K(H)=(p+H)/K$ integral. It is shared by two numerators when this holds for both. For $p\equiv1\bmod 4$ prime and $K=4t^2<p$, attach to the row the prime factors of $p x_K(H)$ with multiplicities, giving each occurrence of $\ell$ the Jacobi sign $(\ell/H)$. Section 3 explains the role of these signs.

For each sufficiently large integer $r$ let

$$
I_r=[e^r,e^{r+1}),\qquad J=\lfloor\sqrt r\rfloor,\qquad
L=\lfloor(\log r)/40\rfloor,
$$

with natural logarithms. Put

$$
\begin{aligned}
W&=\operatorname{lcm}(840,1,\ldots,4L),\\
\mathcal Q&=\{q\ \text{prime}\mid 4L<q\le8L,\ q\equiv2\bmod3\},\\
s&=|\mathcal Q|,\qquad Q=\prod_{q\in\mathcal Q}q,\qquad M=WQ.
\end{aligned}
$$

Let $\mathcal P_r$ consist of the primes $p\in I_r$ satisfying

$$
p\equiv1\bmod W,\qquad p\equiv-3\bmod Q. \tag{1}
$$

**Theorem 1.** Before choosing $p$, one can select a set $\mathcal F_r$ of $J$ distinct primes $f\sim r^2/2$, uniformly in the list. For all but $o(|\mathcal P_r|)$ primes in $\mathcal P_r$, the following hold simultaneously.

1. Every nearest-multiple test in §2 fails for $1\le n\le L$ in both types. Nevertheless, with $X=(p+3)/4$, row $H=3$ of $4/p$ has at least $2^{s-1}$ strict representations of **each** type. For each product $d$ of an odd number of distinct members of $\mathcal Q$, we exhibit one triple of each type with gcd exactly $d$ and first coordinate $X$.
2. For **every** $f\in\mathcal F_r$, we have $f\nmid X$ and $E_{4f^2}(p)$ is false, even allowing repetitions. Uniformly, $4f^2\sim(\log p)^4$.
3. Fix any such $f$. Each triple exhibited in part 1 yields a family of points for $4f^2/p$ passing rational descent as defined in §3. At the real place and every finite place other than $f$, divide the triple by $f^2$. At $f$ alone choose a new point. Each family keeps its gcd valuations, its type at $p$ and its real ratios. For this $f$, all the families share their first coordinate at each place. For any **fixed** integer $T\ge1$, from a sufficiently large block onward the numerator and all three local coordinates agree with their originals modulo every prime power dividing $T$.
4. For $(1/2+o(1))J$ of the listed primes $f$ we have $(f/p)=1$. For each of these $f$, every row shared by $4$ and $4f^2$ retains all negatively signed prime factors with their full multiplicities. The sublist in this assertion depends on $p$.

**Growing precision.** With $L=\lfloor(\log\log r)/40\rfloor$ instead and all of (1) rebuilt for this $L$, the conclusions hold with the additional congruence guarantee $T=M$ for the current block. In particular this preserves every modulus at most $4L$ simultaneously.

**Fixed progression.** A further version uses $p\equiv1\bmod840$, $p\equiv8\bmod11$ in each $I_r$. For any fixed $0<\delta<1$ take $J=\lfloor r^\delta\rfloor$. Keep the pair of triples with $d=11$ and conclusions 2–4, with relative exceptions measured in this fixed progression. This version makes no assertion about a growing prefix of failed tests.

## 2. The starting triples

For numerator $4$, the nearest-multiple test at $n$ sets

$$
b=\lfloor p/(4n)\rfloor+1,\qquad H=4nb-p.
$$

For each positive divisor $a$ of $n$, the two tests ask respectively whether $H\mid a+pb$ or $H\mid a+b$. These are the divisibilities needed to choose $c=(a+B b)/H$ with $n=da$ in the representation (3) below. Under (1), both $4n$ and $4n-1$ divide $p-1$ for $n\le L$. Hence $H=4n-1$, and $4n\equiv p\equiv b\equiv1\bmod H$. Both expressions reduce to $a+1$, between $2$ and $n+1<4n-1$. Failure concerns this choice of $b$ and this factorization constraint. It can occur even on a row having other successful choices.

Indeed $Q\mid X$ and $X\equiv p\equiv1\bmod3$. For each product $d$ in Theorem 1, one has $d\mid X$ and $d\equiv2\bmod3$, so $d<X$. Put $N_0=pX$. The two triples are

$$
\left(X,\frac{N_0+D}{3},\frac{N_0+N_0^2/D}{3}\right),
\qquad D=d,\ pd\quad\text{respectively}. \tag{2}
$$

Both $D$ and $N_0^2/D$ are integral and congruent to $-N_0\bmod3$. The last two reciprocals sum to $3/N_0$, as required. Since $p>3$ and $D<N_0$, the inequalities are strict. As $3\nmid X$, the gcd is $\gcd(X,D,N_0^2/D)=d$. For $D=d$ only the last denominator is divisible by $p$. For $D=pd$ both final denominators are. In each case a divisible denominator has valuation one, using $p\nmid Xd$ and $0<X+d< p$ for the second case. The second coordinate recovers $D$, so the odd subsets give $2^{s-1}$ distinct triples per type. In the fixed progression $p\equiv1\bmod3$ and $11\mid X$, so this proof applies with $d=11$.

## 3. What survives the change

We use [Rational descent, Theorem 1](rational-descent.md), including its geometric inputs. Here is exactly the part needed. On the rational surface $Kxyz=p(xy+yz+zx)$ with the origin removed, descent refers to the adelic descent set for all linear algebraic group torsors over $\mathbb Q$. Take $p\equiv1\bmod4$ prime, $4\mid K$, $m=Kd$ with $p\nmid m$, and $B=p$ for Type I or $B=1$ for Type II. The covering coordinates satisfy

$$
mabc=a+B b+pc,\qquad (x,y,z)=d\left(ab,(p/B)ac,pbc\right). \tag{3}
$$

For a positive strictly ordered real point and finite points with minimum coordinate valuation $v_q(d)$ at each $q$, prescribe the three valuations at $p$ to be $(0,0,1)$ or $(0,1,1)$ respectively. It suffices that each point lift locally via (3) and that the corresponding Legendre symbol satisfy

$$
\left(\frac{-m}{p}\right)=-1\quad\text{in Type I},\qquad
\left(\frac{-x_p/d}{p}\right)=-1\quad\text{in Type II}.
$$

Here $x_p$ is the first coordinate at the place $p$. The companion note supplies the descent argument. The arithmetic construction and counting estimates in this note do not use its geometric conclusions except to assert membership in the descent set.

**The local construction.** For $K=4$, the triples (2) come from $a=1,\ b=X/d,\ c=(1+B b)/3$. In fact $4dab-p=3$ and $b\equiv2\bmod3$. Both required signs follow directly. Quadratic reciprocity gives

$$
\left(\frac{d}{p}\right)=\left(\frac{p}{d}\right)
=\left(\frac{-3}{d}\right)=\left(\frac{d}{3}\right)=-1,\qquad
\left(\frac{X}{p}\right)=\left(\frac{3}{p}\right)=1
$$

since $p\equiv1\bmod12$. The same calculation works at $d=11$ in the fixed progression.

For a listed $f$ we have $d<f<p$ for large $r$ by §5. Change $K$ to $4f^2$. Away from the finite place $f$, divide $a,b,c$ by $f$. This scales the coordinates in (3) by $1/f^2$, preserves $mab-p$, keeps all required valuations there and multiplies the argument of each Legendre symbol by a square, leaving the sign unchanged. At $f$ set

$$
a=1,\qquad b=1/d,\qquad c=\frac{1+B/d}{4f^2-p}.
$$

Here $4f^2-p$ is a unit, so (3) gives integral coordinates with first coordinate $1$ and minimum valuation $0=v_f(d)$. Thus each family passes descent. For each fixed $f$, the common first coordinate is $X/f^2$ away from $f$ and $1$ at $f$. We make no assertion about descent on the fiber product imposing this equality across the families.

If $f\equiv1\bmod T$, then $f$ is coprime to $T$ and scaling preserves each coordinate modulo the corresponding prime powers at their respective places. The numerator is congruent to $4\bmod T$ as well. When $f\nmid X$, the rational value specified at the real place has $f$-adic valuation $-2$. No global integer has that value. This explains the need for one replacement and why row $3$ itself disappears. Excluding every other possible representation takes the estimate in §4.

**Signs on shared rows.** For $K=4t^2$ as in §1 write $u=x_K(H)$. We have $H\equiv3\bmod4$ and $\gcd(H,pu)=1$. Indeed $0<H<p$, $u<p$ and $\gcd(H,u)=\gcd(p,u)$. For each odd prime $\ell\mid u$ reciprocity gives

$$
\left(\frac{\ell}{H}\right)=\left(\frac{-H}{\ell}\right)
=\left(\frac p\ell\right)=\left(\frac\ell p\right).
$$

For $2\mid u$ the same identity between the outer symbols follows from $H\equiv-p\bmod8$. Also $pu\equiv(2tu)^2\bmod H$, so $(p/H)=(u/p)$. For a solution with this first denominator, $(Hy-pu)(Hz-pu)=(pu)^2$. The rational number $(Hy-pu)/(pu)$ is $-1\bmod H$ and has Jacobi symbol $-1$, where denominators are inverted modulo $H$. Its prime exponents are bounded in absolute value by those in $pu$. Thus a solution must use an odd number of negative occurrences, counting absolute exponents.

On a shared row, $x_{4f^2}(H)=x_4(H)/f^2$. Exactly two occurrences of $f$ disappear. Both have positive sign if $(f/p)=1$, and the occurrence of $p$ retains its sign. This argument needs no congruence $p\equiv1\bmod 4f^2$. It gives no sign guarantee for rows removed entirely.

## 4. A uniform bound for represented primes

The following estimate uses the covering argument of Carl Pomerance and Andreas Weingartner, [*Exceptions to the Erdős–Straus–Schinzel conjecture*, v2, Corollaries 2.2 and 2.4, proof of Theorem 3.1, pp. 6–8](https://arxiv.org/pdf/2511.16817v2#page=6). Their theorem states a lower bound for the number of exceptional primes for each numerator at least eight. We need the intermediate coverage estimates with the endpoint $N$ still free. We give the details, including the coefficient range in their (3.3).

**Lemma 2.** Fix $0<c_1<c_2$. Put $V=\log N$, $R=\log V$. Uniformly for integers $K$ in the range $c_1 V^4\le K\le c_2 V^4$ as $N\to\infty$,

$$
\#\{p\le N\ \text{prime}\mid E_K(p)\}
\ll_{c_1,c_2} \frac{N}{\varphi(K)} V^2 R^2. \tag{4}
$$

Here $\varphi$ is Euler's totient and $\tau$ counts positive divisors.

**Covering congruences.** The $O(\log K)$ primes dividing $K$ can be discarded at this cost. For the others, clearing denominators shows that $p$ divides at least one of them, and the smallest is at most $3p/K<p$. Hence the two types suffice, even with ties. We derive the needed congruences directly.

In Type I write the denominators as $u,v,pw$ with $u\le v$ and in Type II as $u,pv,pw$. In both cases $u$ is the smallest and the equation becomes

$$
Kuvw=uv+Buw+pvw,\qquad B=p,\ 1\ \text{respectively}.
$$

Let $d=\gcd(u,v,w)$. For any prime $\ell\ne p$, after dividing $u,v,w$ by $d$ the three valuations are a permutation of $0,j,j$. Otherwise the product of the two entries with smaller valuations gives a unique term on the right of strictly lower valuation than the left. In Type I all three are $p$-units by the equation and $p\nmid uv$. In Type II, $p\nmid u$ and unequal valuations of $v,w$ would give the same unique minimum. Taking pairwise gcds of the normalized entries now gives pairwise coprime $a,b,c$ with $(u,v,w)=d(ab,ac,bc)$, hence (3).

In Type I, $(Kdab-p)c=a+pb$ and $a\mid b+c$ by (3) and $p\nmid a$. Thus $h=Kdab-p>0$ satisfies

$$
h\frac{b+c}{a}=Kdb^2+1,\qquad
p\equiv-h\bmod Kdb,\qquad Kdb\le Ku\le3p.
$$

In Type II, $h=Kdab-p=(a+b)/c$ gives $h\mid a+b$, $p\equiv-h\bmod Kab$ and $Kab\le Ku\le3p$. Each modulus divides $Ku$ and hence is coprime to $p$. Thus each class arising from a solution is reduced.

For modulus $k\le3N$ the number of primes up to $N$ in a reduced class is

$$
\ll\frac{N}{\varphi(k)\log(2+N/k)}
$$

by Brun–Titchmarsh up to $N/2$ and the trivial count above it. Using $\varphi(Kv)\ge\varphi(K)\varphi(v)$ and renaming the two factors $i,j$, the total in each type apart from the discarded primes is bounded by a constant times

$$
\frac{N}{\varphi(K)}
\sum_{ij\le3N/K}
\frac{T(i,j)}{\varphi(ij)\log(2+N/(Kij))},\qquad
T(i,j)=
\begin{cases}
\tau(Ki^2j+1)&\text{I},\\
\tau(i+j)&\text{II}.
\end{cases} \tag{5}
$$

We count a union from above, so repeated parameter choices cause no loss of validity.

**Type I.** For $U\ge2$ and $K\le U^6$ we claim

$$
\sum_{U/2<ij\le U}\frac{\tau(Ki^2j+1)}{\varphi(ij)}
\ll \log^2(2U)\log(2K). \tag{6}
$$

Use $n/\varphi(n)\le\zeta(2)\sum_{h\mid n}1/h$ by Euler products, then dominate the divisor sum for $ij$ by $\sum_{s\mid i,t\mid j}1/(st)$. Writing $i=s i'$, $j=t j'$, each $s,t$ therefore carries a weight $\ll1/(Ust)$.

When $st\le U^{1/4}$ put $Y=U/(st)$. The pairs with $Y/2<i'j'\le Y$ can be covered by $O(\log(2Y))$ rectangles with upper endpoints $A,B\ge2$ and $AB\asymp Y$. Indeed split $i'$ dyadically with upper endpoint $B$ and bound $j'$ by $A=\max(2,2Y/B)$, using $B=2$ also for $i'=1$. Apply Christian Elsholtz and Terence Tao, [*Counting the number of solutions to the Erdős–Straus equation on unit fractions*, v6, Proposition 1.4](https://arxiv.org/pdf/1107.1010v6#page=6), in the form

$$
\sum_{j'\le A,\ i'\le B}\tau(k j'(i')^2+1)
\ll AB\log(A+B)\log(1+k).
$$

The implicit constant may depend on a fixed polynomial bound for $k$ in $AB$. Here $k=Ks^2t\le U^{13/2}$ and $AB\gg U^{3/4}$, so one fixed power suffices. Including all rectangles and their weights costs

$$
\ll \log^2(2U)\sum_{s,t\ge1}
\frac{\log(2Kst)}{s^2t^2}
\ll \log^2(2U)\log(2K).
$$

When $st>U^{1/4}$ the number of pairs is $O(U\log(2U)/(st))$. Since $Ki^2j+1\le U^8+1$, the usual bound $\tau(n)\ll_\epsilon n^\epsilon$ gives $O(U^{1/32})$ per pair. The remaining sum is

$$
\ll U^{1/32}\log(2U)\sum_{st>U^{1/4}}(st)^{-2}
\ll U^{1/32-1/8}\log(2U),
$$

using convergence of $\sum_{s,t}(st)^{-3/2}$. This proves (6).

For $ij\le K^{1/6}$ we can omit both denominator factors in the sum in (5) at a constant cost. There are $O(K^{1/6}\log(2K))$ pairs, each with $Ki^2j+1\le K^{4/3}+1$, so the divisor bound gives a total $O(K^{1/2})$. For the remaining pairs use dyadic upper endpoints $U=(3N/K)2^{-\nu}$ with $\nu\ge0$. Then $\log(2+N/(Kij))\gg1+\nu$ and $\nu=O(V)$. By (6) the sum in (5) is

$$
\ll K^{1/2}+V^2\log(2K)\sum_{0\le\nu\ll V}\frac1{1+\nu}
\ll_{c_1,c_2} V^2 R^2.
$$

This keeps the small-product term separately and works also when $K^{1/4}>\log N$.

**Type II.** On $U/2<ij\le U$ we have $1/\varphi(ij)\ll R/U$ by the classical lower bound for the totient. By symmetry assume $i\le j$ and split $j$ into dyadic ranges $B/2<j\le B$. For each $i\le2U/B$ the sum of $\tau(i+j)$ over these $j\ge i$ is at most $\sum_{h\le2B}\tau(h)\ll B\log(2B)$. The $O(V)$ ranges of $B$ therefore give a total $O(RV^2)$ on the product interval after including the totient. Summing the same weights $O(1/(1+\nu))$ as before costs $O(R)$, proving (4). This estimate applies before specializing $N$ to any function chosen in the cited proof. $\square$

## 5. Choosing the list and counting the exceptions

We use Siegel–Walfisz in the form recorded by Jesse Thorner and Asif Zaman, [*Refinements to the prime number theorem for arithmetic progressions*, v2, §1.2, p. 3](https://arxiv.org/pdf/2108.10878v2#page=3). By partial summation and differencing at the endpoints of $I_r$, for any fixed $A>0$ and uniformly over reduced classes with modulus $m\le r^5$,

$$
\#\{p\in I_r\ \text{prime}\mid p\equiv a\bmod m\}
=\frac{\int_{e^r}^{e^{r+1}}dt/\log t}{\varphi(m)}
+O_A(e^r r^{-A}). \tag{7}
$$

The constant need not be effective. The prime number theorem and its version for a fixed arithmetic progression give

$$
s\sim2L/\log L,\qquad
\log W\sim4L,\qquad \log Q\sim2L,\qquad \log M\sim6L.
$$

Indeed $\log\operatorname{lcm}(1,\ldots,n)=\sum_{q^k\le n}\log q$ over prime powers. For large $L$, $W,Q$ are coprime and (1) is one reduced class. Thus $M\le r^{1/4}$ in the first case and $M\le(\log r)^{1/4}$ for growing precision. For the fixed progression use $M=9240$ and its corresponding reduced class. In all cases (7) gives $|\mathcal P_r|\asymp e^r/(r\varphi(M))$.

**Choosing $f$ before $p$.** Take the first $J$ primes in the interval

$$
(1-1/\log r)\,r^2/2 < f\le r^2/2
$$

congruent to $1\bmod 2T_r$. For the first and fixed progressions choose $T_r=\operatorname{lcm}(1,\ldots,\lfloor\sqrt{\log\log r}\rfloor)$. This is $(\log r)^{o(1)}$ and every fixed positive integer eventually divides it. For growing precision take $T_r=M$. Apply the same Siegel–Walfisz estimate at the two endpoints, now of size $r^2$ and with modulus bounded by a fixed power of $\log r$. After partial summation the main term is $\asymp r^2/(\varphi(2T_r)(\log r)^2)$, with error $O_A(r^2/(\log r)^A)$ for every fixed $A$. Thus the list exists in all three cases. Its members exceed $M$, hence every required $d$.

**Excluding any represented numerator.** For each fixed member of this list put $N=e^{r+1}$, $K=4f^2\sim r^4$. In (4) we may take $c_1=1/2,c_2=2$. Since $\varphi(4f^2)=2f(f-1)\asymp r^4$, the number of represented primes in the entire block is $O(e^r(\log r)^2/r^2)$ per member. Even if every exception lies in the selected class, the fraction of $\mathcal P_r$ covered by at least one member is

$$
\ll \frac{\varphi(M) J(\log r)^2}{r}=o(1).
$$

Here $M\le r^{1/4}$ and $J\le\sqrt r$ for (1), while $M$ is constant and $\delta<1$ in the fixed progression. This union estimate would require new justification for an unrestricted choice of numerator after seeing $p$.

**Excluding $f\mid X$ and balancing signs.** For a fixed $f$ the extra condition $p\equiv-3\bmod f$ gives one reduced class modulo $Mf$. By (7) its relative frequency is $1/(f-1)+O_A(r^{-A})$, taking a larger exponent in (7) first. Summing over the list costs $O(J/r^2)$.

Take the uniform average over $\mathcal P_r$ and set $S(p)=\sum_{f\in\mathcal F_r}(f/p)$. For distinct $f,g$ in the list, $Mfg\le r^5$ and reciprocity replaces $(f/p)(g/p)$ by $(p/f)(p/g)$. On summing (7) over the unit classes modulo $f,g$ extending (1) or the fixed progression, the main term cancels because both nontrivial character sums vanish. The number of classes and the loss on dividing by $|\mathcal P_r|$ after canceling $e^r$ are bounded by fixed powers of $r$. Hence each off-diagonal average is $O_A(r^{-A})$ for every fixed $A$. The diagonal terms are one, so

$$
\mathbb E S(p)^2=J+o(1),\qquad
\Pr\{|S(p)|>J^{3/4}\}\ll J^{-1/2}.
$$

Outside the union of the three exceptional sets, $(J+S(p))/2=J/2+O(J^{3/4})$ primes have positive sign. Sections 2 and 3 now prove all the assertions. $\square$

These estimates hold block by block. For the fixed progression they also imply relative density one up to a variable cutoff by summing the exponentially growing blocks and bounding the last partial block by its full exceptional count. No intersection with an independently chosen sparse prime sequence follows.

## 6. The finite example and scope of verification

At $p=54601$ we have $X=13651=11\cdot17\cdot73$. Formula (2) applies for $d=11,17$. The prime $f=47$ satisfies $f\nmid X$ and $(f/p)=1$. On the shared row $H=42595$ the first denominator changes from $11\cdot47^2$ to $11$. The negative occurrences of $11$ and $p$ remain, and the two positive occurrences of $47$ disappear.

For $K=8836=4\cdot47^2$ one can test all weakly ordered triples. Necessarily $p/K<x\le3p/K$. Writing $h=Kx-p$, the remaining sum is $h/(px)$ and

$$
x\le y,\qquad px/h<y\le2px/h,\qquad z=\frac{pxy}{hy-px}.
$$

Among the 179 integer pairs $(x,y)$ in these bounds, none yields an integer $z\ge y$. Run [the finite checks](../computations/check_obstructions.py) with `python -B computations/check_obstructions.py` from the repository root. The example illustrates the pointwise construction. It makes no claim about asymptotic thresholds.

**Attribution and verification.** The coverage method is due to Pomerance and Weingartner, building on Elsholtz and Tao. For the geometric background see Martin Bright and Daniel Loughran, [*Brauer–Manin obstruction for Erdős–Straus surfaces*, v2](https://arxiv.org/abs/1908.02526v2), and the specific descent criterion cited in §3. This note combines an explicit family of starting triples with one local replacement, an estimate for the whole preselected list and a sign count on the same inputs. We make no claim of priority. AI agents contributed to the construction, derivations, literature checks, review, writing and finite computations. The mathematical arguments are paper proofs. The script checks finite arithmetic only. No Lean verification of these theorems or human peer review is claimed.
