# Many small first denominators for the Erdős–Straus equation

Arksine · Research note

## 1. The result

For a prime $p\equiv1\pmod4$ consider positive integers

$$
x<y<z,\qquad \frac4p=\frac1x+\frac1y+\frac1z.
$$

A **row** is specified by $x$, or equivalently by the shift $H=4x-p$. A solution has Type I or Type II according as exactly one or two of its denominators are multiples of $p$. Call a row **paired** if it contains solutions

$$
(x,y+t,z),\qquad (x,y,z+D),\qquad t,D>0,\qquad 4tD=px.
$$

For $0<H<p$ these have different types, as proved in the [spacing note](paired-solutions.md).

**Theorem.** Let $X$ be a sufficiently large integer, $V=\log X$, and consider primes $X<p\le 2X$ with $p\equiv1\pmod4$. Use natural logarithms throughout. In each line of the table set $W=V/L$. Apart from $O(X\exp(-\gamma W))$ primes, every such $p$ has at least $\delta W$ **distinct** rows of the indicated kind in the window

$$
\exp(\sqrt L)\le H\le \exp(hL).
$$

| Kind of row | $L$ | $h$ | $\delta$ | $\gamma$ |
|---|---|---:|---:|---:|
| Paired | $V^{1/3}$ | 1.5968 | 0.001 | 0.054 |
| Contains Type II | $V^{1/4}$ | 8 | 0.005 | 0.138 |
| Contains Type II | $V^{1/4}$ | 8 | $4\cdot10^{-7}$ | 0.154 |

Each line gives a separate bound. The last two trade off the number of first denominators guaranteed against the size of the exceptional set. Even a row containing many solutions is counted once. In the first line, $H^2\le2p$ and $\delta W\ge2$ eventually. Thus outside that exceptional set there are at least two distinct rows with both types inside the square-root window.

We give no numerical starting point. The bounds allow individual exceptions, including a prime with no solution. The asymptotic estimates are paper proofs. [Lean checks three finite steps](../lean/README.md) in Sections 6 and 7, covering the second moment under a product law, the transfer of a signed sum of congruence indicators and the extraction of disjoint pairs.

**Method.** Count usable large primes $q$ in an auxiliary congruence construction. Each $q$ determines at most one successful row for a given input. Different $q$ can still select the same row. Sections 3–5 estimate conditional means on a complete period, Section 6 transfers a polynomial second moment to integers in the interval, and Section 7 bounds repeated rows. Section 8 verifies the constants.

**Prior work.** The parameter family in the paired case occurs in [Bello Hernández, Benito and Fernández, equation (3)](https://arxiv.org/pdf/1010.2035v2#page=2). For grouping by a large prime, disjointness and conditional independence, see [Dahan, Propositions 7.3 and 7.5](https://arxiv.org/pdf/2611.08717v1#page=52). For related orthogonal polynomials in the binomial setting see [Peled, Yadin and Yehudayoff, appendix](https://arxiv.org/pdf/0801.0059v3#page=29). [Trybushnyi, Theorem 1.1](https://arxiv.org/pdf/2611.14167v2#page=1) gives the exponent $3/4$ for an exceptional set defined by nonexistence of a decomposition. [Kandukoori, Ramesh and Kumar](https://github.com/sushaan-k/erdos-straus-lean/blob/f6c99eaaca6ec7a7226a7a16bef1cd2b09e36660/README.md#L9-L25) also treat this exponent, including a prime version and [formal results on weighted prime sums and transfer](https://github.com/sushaan-k/erdos-straus-lean/blob/f6c99eaaca6ec7a7226a7a16bef1cd2b09e36660/README.md#L91-L110). Here the exceptional condition concerns the number and location of distinct first denominators, with an extra pairing condition in the first line. We make no claim of priority.

## 2. Two constructions

Put $\rho=499/1000$ and $H_0=\exp(\sqrt L)$. For each range $(e^{uL},e^{vL}]$ below take consecutive complete blocks $(Z,2Z]$ starting at $Z=e^{uL}$ and doubling $Z$ at each step. Omit the last incomplete block. Let $q$ denote a prime in a retained block. We use an integer input $P$ in the counting argument, reserving $p$ for a target prime. In both constructions require

$$
H_0\le H\le Y,\quad H\equiv3\pmod4,\quad
1\le d\le H^\rho,\quad (d,H)=1,\quad
cd\mid P+H,\quad q\mid P+H. \tag{1}
$$

Here $(d,H)$ denotes the gcd. An **event** consists of fixed parameters satisfying the restrictions independent of $P$. It occurs when the last two congruences in (1) hold.

**Paired rows.** Use one range $(u,v)=(1,9.8)$ with $L=V^{1/3}$. Take

$$
c=16,\quad Y=\min(Z^\rho,e^{3.2\rho L}),\quad
H\mid 4dq+1,\quad \theta_H=\frac{\varphi(H)}H .
$$

The weight of this event is $\theta_H$. Since $3.2\rho=1.5968$ and $3.2\rho^2<0.8$, we have $d\le e^{0.8L}<q$. At a target prime $p$, put $x=(p+H)/4$. Occurrence gives $w=dq$ with $4w\mid x$ and $H\mid4w+1$. These are the conditions of [Theorem 1 of the spacing note](paired-solutions.md), which gives the required pair with $t=x/(4w)$ and $D=pw$.

**Type II rows.** Now $L=V^{1/4}$. Use six disjoint ranges $(u,v)=(j-2,j)$ for $j=6,8,10,12,14,16$. Take

$$
c=4,\quad Y=Z^\rho,\quad d=mn,\quad (m,n)=1,\quad H\mid qm+n,
\qquad \theta_H=\frac{\varphi(H)}H\left(1+\frac12\mathbf1_{3\mid H}\right).
$$

Here $m,n$ are positive integers. The weight is at most one, including when $3\mid H$. We have $H\le e^{16\rho L}<e^{8L}$ and $d\le e^{16\rho^2 L}<e^{4L}<q$. When the event occurs at a target prime $p$, we have $qmn\mid x=(p+H)/4$. The two larger denominators are

$$
y=\frac{px(qm+n)}{Hqm},\qquad
z=\frac{px(qm+n)}{Hn}.
$$

Both are integer multiples of $p$ since $H\mid qm+n$ and $qmn\mid x$. We have $x<y<z$ because $H<p$ for large $X$ and $qm>n$. Moreover $1/y+1/z=H/(px)$ and $p\nmid x$.

**Uniqueness for fixed $q$.** In either construction $H<q$, so $q\mid P+H$ determines at most one $H$. For fixed $q,H$ the paired congruence determines $d$ modulo $H$, and $d<H$. In the Type II case two choices would give $H\mid mn'-m'n$ by eliminating $q$. Both cross products are at most $H^{2\rho}<H$, so the two reduced fractions coincide. This proves uniqueness even for composite $H$.

## 3. The complete period

Treat each construction separately. Let $M$ be the least common multiple of all $cd$ for $1\le d\le e^{0.8L}$ in the paired case and $1\le d\le e^{16\rho^2 L}$ in the Type II case. All the primes $q$ exceed every prime factor of $M$. Take $P$ uniformly modulo $M\prod_q q$ and first fix $P\bmod M$. The residues $P\bmod q$ are then independent and uniform by the Chinese remainder theorem.

For a given $q$, let $S_q(P)$ be the sum of the weights of its occurring events. By uniqueness $0\le S_q\le1$. Conditional on the small residue the $S_q$ are independent with means

$$
\lambda_q(P)=\sum_{\text{events for }q}
       \frac{\theta_H}{q}\mathbf1_{cd\mid P+H}.
$$

In particular $S_q>0$ means exactly one hit, regardless of weight. There is at most one candidate per $H$ for fixed $q$, so $\lambda_q\le Z^{\rho-1}\le e^{-(1-\rho)L}$. We also evaluate these periodic functions at individual integers.

**Mean estimate.** For each range $j$, write $\Lambda_j=\sum_{q\text{ in range }j}\lambda_q$, labeling the single paired range by $*$. Uniformly for every small residue,

$$
\Lambda_j\le (b_j+o(1))W,
\qquad
\Lambda_j=(b_j+o(1))W\quad\text{on target primes}, \tag{2}
$$

where

$$
\begin{aligned}
b_*&=\frac{\rho^3}{64}\big(9.24+20.48\log(9.8/3.2)\big),\\
b_j&=\frac{13\rho^5}{12\cdot72\zeta(2)}
          \big(j^3-(j-2)^3\big)\quad\text{in the Type II case}.
\end{aligned}
$$

We prove (2) next. The equality only uses that $p\equiv1\pmod4$ and $p$ is coprime to all the small $d$.

## 4. Uniform error for the prime sums

On a block let $I_Z=\int_Z^{2Z}dt/(t\log t)$ and

$$
E_H=\max_{(a,H)=1}\left|
 \sum_{\substack{Z<q\le2Z\\q\equiv a\bmod H}}\frac1q
 -\frac{I_Z}{\varphi(H)}\right|.
$$

All the residue classes used here are units. They are $-(4d)^{-1}$ or $-nm^{-1}$ modulo $H$. We claim

$$
\sum_{H\le Y}E_H\ll L^{-40},\qquad E_H\ll L/H. \tag{3}
$$

For the first bound apply [Bombieri–Vinogradov in the form of Kedlaya, Theorem 17.1](https://kskedlaya.org/ant/chap-bombieri.html). Write $\psi(t;H,a)$ for the sum of the von Mangoldt function over integers at most $t$ congruent to $a\bmod H$, and let

$$
D_H(t)=\max_{(a,H)=1}|\psi(t;H,a)-t/\varphi(H)|.
$$

At each $t\in[Z,2Z]$ the theorem gives $\sum_{H\le Y}D_H(t)\ll_A t(\log t)^{-A}$ for any fixed $A>0$ since $Y\le Z^{0.499}$. Partial summation with $f(t)=1/(t\log t)$ gives

$$
E_H\le f(2Z)D_H(2Z)+f(Z)D_H(Z)
 +\int_Z^{2Z}|f'(t)|D_H(t)\,dt+O(Z^{-1/2}\log^2 Z).
$$

The last error discards higher prime powers, using at most $O(\sqrt Z\log Z)$ such powers, each of weight at most $1/Z$. Sum over $H$ **inside** the integral. The total prime-power error is $O(Z^{-0.001}\log^2 Z)$, and $\log Z\asymp L$, proving the first part of (3). The second follows by counting all integers in a residue class and using

$$
\frac{H}{\varphi(H)}
 \le\zeta(2)\prod_{\ell\mid H,\ \ell\ \mathrm{prime}}(1+1/\ell)
 \le \zeta(2)(1+\log H).
$$

The error for a given modulus may occur more than once. Write $\tau_k(n)$ for the number of ordered factorizations into $k$ positive integers, and $\tau=\tau_2$. For a representative $P$ of the small residue, set

$$
M_H=\sum_{\substack{d\le H^\rho\\ cd\mid P+H}}\tau(d).
$$

This bounds the number of requested classes with multiplicity in both cases. For $T<H\le2T$ and $d,e\le B=(2T)^\rho$ the two small congruences require one class modulo $c[d,e]$, where $[d,e]$ is the lcm. Since $[d,e]\le B^2\le2T$, this class contributes $O(1/[d,e])$ to the sum of $1/H$. Thus

$$
\sum_{T<H\le2T}\frac{M_H^2}H
 \ll \sum_{d,e\le B}\frac{\tau(d)\tau(e)}{[d,e]}
 \ll (1+\log(2T))^8 .
$$

Indeed write $d=gu,e=gv$ with $g=(d,e)$, so $[d,e]=guv$. Dropping the coprimality of $u,v$ after this substitution bounds the double sum by

$$
\left(\sum_{g\le B}\frac{\tau(g)^2}g\right)
\left(\sum_{u\le B}\frac{\tau(u)}u\right)^2.
$$

Use $\tau(ab)\le\tau(a)\tau(b)$, $\tau(g)^2\le\tau_4(g)$ by checking prime powers, and $\sum_{n\le B}\tau_k(n)/n\le(1+\log B)^k$. Summing the dyadic estimates gives $\sum_{H\le Y} M_H^2/H\ll L^9$. By (3), $\sum_{H\le Y}HE_H^2\ll L^{-39}$. Consequently the total error on the block is at most

$$
\sum_{H\le Y}M_HE_H\ll L^{-15}
$$

by Cauchy–Schwarz. There are only $O(L)$ blocks.

## 5. Evaluating the means

After this replacement, divide the block main term by $I_Z$. For fixed $d$ let $A_d=\max(H_0,d^{1/\rho})$ and sum only when $A_d\le Y$. The small congruence requires $H\equiv-P\pmod{cd}$. If $P\not\equiv1\pmod4$ or $(P,d)>1$ there is no contribution. Otherwise this congruence enforces both $H\equiv3\pmod4$ and $(H,d)=1$.

For any residue class modulo $k$, the sum of $1/H$ in $[A_d,Y]$ is $\log(Y/A_d)/k+O(1/A_d)$ by partial summation of the count with error at most one. The weight divided by $\varphi(H)$ is $1/H$ in the paired case. In the Type II case there is an extra $1/(2H)$ for $3\mid H$. When $3\nmid d$ this restriction triples the step, and when $3\mid d$ it is impossible. Hence the main contribution for each allowed parameter choice is

$$
\frac{\eta(d)}{cd}\log(Y/A_d)+O(1/A_d),
\qquad
\eta(d)=
\begin{cases}
1 &\text{paired},\\
1+\tfrac16\mathbf1_{3\nmid d} &\text{Type II}.
\end{cases}
$$

On the block, all endpoint errors together are $O(1)$ since $\sum_{d\ge1}\tau(d)d^{-1/\rho}<\infty$. Adding the omitted nonnegative main terms gives a uniform upper bound. For target primes no main terms were omitted.

In the paired case, expanding the logarithm as an integral leaves

$$
\frac1{16}\int_{\sqrt L}^{\log Y}\ \sum_{d\le e^{\rho t}}\frac1d\,dt
 =\frac{\rho}{32}\log^2 Y+O(L).
$$

In the Type II case we need the harmonic sums over coprime ordered pairs. For $D\ge1$,

$$
\sum_{\substack{mn\le D\\(m,n)=1}}\frac1{mn}
 =\frac{\log^2D}{2\zeta(2)}+O(\log(2D)).
$$

With $3\nmid mn$ imposed, the leading coefficient is halved. To see both estimates, first drop coprimality. For unrestricted integers put $\alpha=1$, and for integers prime to three put $\alpha=2/3$. In either set the harmonic sum to $T$ equals $\alpha\log T+O(1)$ for $T\ge1$. Summing first in $n$ and then integrating the harmonic sum in $m$ gives $\alpha^2\log^2 D/2+O(\log(2D))$ for the double sum. Now insert $\sum_{g\mid(m,n)}\mu(g)$, where $\mu$ is the Möbius function. The inner sum has cutoff $D/g^2$ and prefactor $\mu(g)/g^2$, with $3\nmid g$ in the restricted case. Replacing $\log^2(D/g^2)$ by $\log^2 D$ for $g\le\sqrt D$ costs $O(\log(2D))$ by convergence of $\sum_{g\ge1}(1+\log^2g)/g^2$. Extending the leading sum to infinity costs $O(D^{-1/2}\log^2 D)$. Its Euler product is $1/\zeta(2)$, divided by $1-3^{-2}$ in the restricted case. The ratio of coefficients is $(2/3)^2/(1-3^{-2})=1/2$.

Thus the Type II main sum after division by $I_Z$ is

$$
\begin{aligned}
\frac14\int_{\sqrt L}^{\log Y}
  \ \sum_{\substack{mn\le e^{\rho t}\\(m,n)=1}}\frac{\eta(mn)}{mn}\,dt
 &=\frac{13}{12}\frac{\rho^2}{24\zeta(2)}\log^3Y+O(L^2)\\
 &=\frac{13}{12}\frac{\rho^5}{24\zeta(2)}\log^3 Z+O(L^2).
\end{aligned}
$$

Here the factor $13/12$ is $1+(1/6)(1/2)$. The lower limit of integration removes $O(L^{3/2})$ in this calculation and $O(L)$ in the paired case.

Restore $I_Z$ and sum. Changing variables $s=(\log t)/L$ converts $dt/(t\log t)$ to $ds/s$. In each range, for a fixed Lipschitz function $F$,

$$
\sum_Z I_Z F((\log Z)/L)
 =\int_u^v F(s)\,\frac{ds}s+O_F(1/L),
$$

since the mesh and the omitted end interval have length at most $(\log 2)/L$ and $u\ge1$. In particular $\sum I_Z=O(1)$. For paired rows use $\log Y=\rho L\min(s,3.2)$ at the left endpoints and

$$
\int_1^{9.8}\min(s,3.2)^2\,\frac{ds}s
=\frac{3.2^2-1}{2}+3.2^2\log(9.8/3.2).
$$

For Type II use $\int_{j-2}^j s^3\,ds/s=(j^3-(j-2)^3)/3$. These are exactly the constants in (2), since $W=L^2$ and $W=L^3$ respectively.

## 6. Few successful large primes

Choose fixed positive $a_j$ and a retention probability $0<r<1$. Write $k_j=\lfloor a_j W\rfloor$ and

$$
C_r=\sum_j a_j\big(1+\log(rb_j/a_j)\big).
$$

Give each $q$ an independent Bernoulli variable $B_q$ with mean $r$, independent of $P$. Let $\mathcal Q_j$ be the primes in range $j$ in the retained blocks. Form the polynomial

$$
U(P,B)=\prod_j
 \left(\sum_{\substack{D\subseteq\mathcal Q_j\\ |D|=k_j}}
        \prod_{q\in D}(r\lambda_q(P)-B_q S_q(P))\right).
$$

**On the complete period.** Given the small residue, average over both the $q$ coordinates and the $B_q$. The individual factors $r\lambda_q-B_qS_q$ are independent and centered. Their second moments are at most $r\lambda_q$ since $S_q^2\le S_q$. In the square of $U$, two different choices of the subsets leave a factor occurring exactly once. Such terms have zero expectation. Bounding the remaining elementary symmetric sums by powers divided by factorials gives

$$
\mathbb E_{P,B} U^2
 \le \sup_{P\bmod M}\prod_j\frac{(r\Lambda_j(P))^{k_j}}{k_j!}
 \le \exp((C_r+o(1))W). \tag{4}
$$

The last inequality uses (2) and Stirling's formula.

**Transfer to integers.** Now fix all $B_q$ before expanding $U^2$. Each factor is a sum over events of terms with coefficients of absolute value at most one, multiplying the indicator of either $cd\mid P+H$ alone or both congruences in (1). Each product of indicators is empty or a single residue class modulo the lcm of its moduli, which divides the complete period. Its count in $(X,2X]$ differs from $X$ times its period average by at most one. This is valid even when the period exceeds $X$.

The number of events in a range is at most $\exp((\kappa_j+o(1))L)$ with

$$
\kappa_*=9.8+0.8,\qquad \kappa_j=(1+\rho^2)j\quad\text{for Type II}.
$$

For the first bound choose $q,d$ and note that $H\mid4dq+1$. For the second choose $q$ and a pair $mn\le e^{j\rho^2 L}$, then $H\mid qm+n$. There are $O(T(1+\log T))$ pairs with $mn\le T$. Each positive integer of size at most $e^{O(L)}$ has at most $e^{o(L)}$ divisors, uniformly. Indeed for fixed $\epsilon>0$ one has $\tau(N)\ll_\epsilon N^\epsilon$, by bounding $a+1\le2^a\le\ell^{a\epsilon}$ at large primes $\ell$ and absorbing a bounded factor at each smaller prime.

Allow all ordered choices with repetition for an upper bound on the number of terms. The two choices in each factor contribute only $\exp(O(W))$. Since $LW=\log X$, the total number of terms is at most

$$
X^{\sigma+o(1)},\qquad \sigma=2\sum_j a_j\kappa_j.
$$

Averaging the discrepancy bound over $B$ adds no factor. For the choices in Section 8, $\sigma<1$ and $C_r>0$. By (4),

$$
\sum_{X<P\le2X}\mathbb E_B U(P,B)^2
 \le X\exp((C_r+o(1))W)+X^{\sigma+o(1)}. \tag{5}
$$

**At an individual target prime.** Let $N(p)$ count the $q$ with $S_q(p)>0$, without weights. If $N(p)<\beta W$ for fixed $\beta>0$, then all these hits are switched off with probability at least $(1-r)^{\beta W}$. On this event the factor for range $j$ is

$$
(1-o(1))\frac{(r\Lambda_j(p))^{k_j}}{k_j!}.
$$

Indeed, sample $k_j$ times independently from the range with probabilities $\lambda_q(p)/\Lambda_j(p)$. By (2) and the exponential bound on each $\lambda_q$, the probability of any repeat is at most $k_j^2\max_q\lambda_q(p)/\Lambda_j(p)=o(1)$. The probability of no repeat gives exactly the correction to the power divided by the factorial. Thus

$$
\mathbb E_B U(p,B)^2\ge
 \exp\big((2C_r+\beta\log(1-r)+o(1))W\big).
$$

Comparing with the nonnegative sum (5), using $W=o(\log X)$, gives

$$
\#\{p:N(p)<\beta W\}
 \le X\exp\big(-(C_r+\beta\log(1-r)+o(1))W\big). \tag{6}
$$

Here and below the count runs over the target primes. No independence assumption on the residues of actual primes entered the comparison.

## 7. Distinct rows

Let $R(p)$ be the number of different $H$ hit by the construction across **all** its ranges. We show that for every fixed $\epsilon>0$,

$$
\#\{p:N(p)-R(p)\ge\epsilon W\}
 \ll X\exp(-0.4W). \tag{7}
$$

Condition on the small residue as in Section 3. Let $r_H$ be the expected number of hits at $H$, without weights. For a given $H$ there are $O(H^\rho(1+\log H))$ choices of the remaining small parameters. Each allows one residue class of $q$ modulo $H$. In a block with $Z\ge H^{1/\rho}$ the reciprocal sum even over all integers of that class is $O(1/H)$, since there are at most $Z/H+1$ candidates. Summing the $O(L)$ blocks gives

$$
r_H\ll LH^{\rho-1}(1+\log H)\le e^{-0.45\sqrt L}
$$

for sufficiently large $L$, since $H\ge H_0$. Also $\sum_H r_H\ll LW$ by (2), because $\sum_H\theta_H r_H=\sum_j\Lambda_j$ and $1/\theta_H\ll L$.

If a row has $h>0$ hits, it supplies $\lfloor h/2\rfloor\ge(h-1)/2$ disjoint pairs. With at least $\epsilon W$ excess hits we can therefore select an ordered list of $s=\lceil W/\sqrt L\rceil$ pairs of events, each pair on a common row, with all $2s$ primes $q$ distinct. Here $s\le\epsilon W/2$ eventually, and a prime $q$ can hit at most once.

For each such list, conditional independence gives the product of the individual hit probabilities. **After** taking these products, enlarge the sum by dropping distinctness. The expected number of the original lists is at most

$$
\left(\sum_H r_H^2\right)^s
 \le\left(\max_H r_H\sum_H r_H\right)^s
 \le \exp(-0.4W).
$$

This holds for every small residue. There are at most $\exp(O(sL))=X^{o(1)}$ possible lists by the event counts in Section 6. Each list again specifies one congruence class or none. Transferring the list count to $(X,2X]$ costs at most $X^{o(1)}$, absorbed by $X\exp(-0.4W)$. This proves (7).

## 8. Parameter checks

Choose $\beta$ and $\epsilon$ so that $\delta=\beta-\epsilon$. By (6) and (7) the desired conclusion follows once $\sigma<1$ and $C_r+\beta\log(1-r)>\gamma$, since $\gamma<0.4$. All terminating decimals below are rational numbers.

Put $F(t)=2(t+t^3/3+t^5/5)$. For $0<t<1$,

$$
0<\log\frac{1+t}{1-t}
-2\sum_{\nu=0}^{m-1}\frac{t^{2\nu+1}}{2\nu+1}
\le \frac{2t^{2m+1}}{(2m+1)(1-t^2)}.
$$

Taking $m=4,\ t=1/3$ gives $.6931<\log2<.6932$.

For the six Type II ranges set $\Delta_j=j^3-(j-2)^3$ and $a_j=h_j/10^5$. Using $\zeta(2)=\pi^2/6$, $\pi<22/7$ and $\rho^5=(1-.002)^5/32>.99/32$,

$$
\frac{b_j}{a_j}>\frac{28.27\Delta_j}{h_j}.
$$

The bound on $\pi$ follows, for example, by integrating $x^4(1-x)^4/(1+x^2)$ over $[0,1]$, obtaining $22/7-\pi>0$.

| $j$ | $h_j$ | $\Delta_j$ | $u_j$ | $t_j$ | $\ell_j$ | $100h_j(1+\ell_j)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 763 | 152 | 2 | .166 | 1.72 | 207536 |
| 8 | 835 | 296 | 3 | .111 | 2.30 | 275550 |
| 10 | 773 | 488 | 4 | .054 | 2.88 | 299924 |
| 12 | 648 | 728 | 4 | .327 | 3.45 | 288360 |
| 14 | 508 | 1016 | 5 | .276 | 4.03 | 255524 |
| 16 | 380 | 1352 | 6 | .2221 | 4.61 | 213180 |

Two rational comparisons in each row give

$$
28.27\Delta_j(1-t_j)>h_j2^{u_j}(1+t_j),
\qquad .6931u_j+F(t_j)>\ell_j .
$$

The first differences, in order, are $25.09936,\ 17.60088,\ 14.91696,\ 92.38088,\ 52.30368,\ 10.675016$. Each second difference is greater than $.0002$. Thus $\log(b_j/a_j)>\ell_j$, and summing gives

$$
A=\sum a_j=.03907,\quad \sum ja_j=.39956,\quad
C_1=\sum a_j(1+\log(b_j/a_j))>\frac{1540074}{10^7}=.1540074 .
$$

The Type II square expansion costs $X^{2(1+\rho^2)\sum j a_j+o(1)}=X^{.99810167912+o(1)}$.

In the paired case take $a_*=.047$, giving $\sigma=2(.047)(9.8+.8)=.9964<1$. Here $\log(49/16)>\log2+34/81>1.11$. Therefore $b_*>.062$ by its formula and $\rho=.499$. Moreover

$$
\log(.95\cdot.062/.047)=\log(589/470)>F(.1121)>.225
$$

because $119/1059>.1121$.

For the switch costs the same logarithm series gives

$$
\log10 < 3(.6932)+2/9+\frac{2}{3\cdot 9^3(1-1/81)}<2.303.
$$

Consequently $\log20<3$, $\log20000<10$, and

$$
-\log .9\le\frac{2/19}{1-1/19^2}<.106,\qquad
-\log .99995<1/19999<.000051.
$$

Since $C_r=C_1+(\sum_j a_j)\log r$, we obtain the following lower bounds. The duplicate allowance $\epsilon$ in the table is measured in units of $W$.

| Aim | $r$ | $\beta$ | $\epsilon$ | $\beta-\epsilon$ | Strict lower bound for $C_r+\beta\log(1-r)$ |
|---|---:|---:|---:|---:|---:|
| Paired | .95 | .00105 | .00005 | .001 | $.047(1+.225)-.00105\cdot3=.054425$ |
| Type II | .9 | .00505 | .00005 | .005 | $.1540074-.03907\cdot.106-.00505\cdot2.303=.13823583$ |
| Type II | .99995 | .0000005 | .0000001 | .0000004 | $.1540074-.03907\cdot.000051-.000005=.15400040743$ |

The last bound exceeds $0.154$ by $4.0743\cdot10^{-7}$. Each margin is fixed, so the $o(1)$ in (6) can be absorbed for sufficiently large $X$. This completes the proof.

**Verification.** Separate AI-assisted reviews checked the construction, the large-prime averages, the transfer, the multiplicity argument and the rational comparisons. [Lean](../lean/README.md) proves the fixed-row bijection and gap theorem, the first inequality of (4) for finite product distributions, a signed discrepancy estimate for congruence systems and the extraction of disjoint pairs in Section 7. Identifying the arithmetic model, estimating the means, expanding and counting the terms, and deriving the three asymptotic bounds remain paper arguments.
