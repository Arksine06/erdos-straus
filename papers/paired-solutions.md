# A gap between pairs of Erdős–Straus solutions

Arksine · Research note

The two triples $(20,220,4015)$ and $(20,219,4380)$ both represent $4/73$. Their second denominators differ by $1$ and their third denominators by $365$. Four times the product of the differences is exactly $73\cdot20$.

We characterize every pair with this equality by a single divisor of the first denominator. For a specified range of first denominators, a pair containing one solution of each type either attains equality or has a product more than sixteen times as large. The argument also explains why allowing a larger tolerance can leave a search unchanged.

## 1. A row and its divisors

Let $p\equiv1\pmod4$ be prime. Fix an integer $x$ with

$$
H=4x-p,\qquad 0<H<p,\qquad N=px.
$$

A **row** consists of the positive integer solutions with this $x$ to

$$
\frac4p=\frac1x+\frac1y+\frac1z,\qquad x<y<z.
$$

A solution is of **Type I** if exactly one denominator is divisible by $p$, and of **Type II** if exactly two are. A row containing both types is **mixed**.

Put $u=Hy-N$ and $v=Hz-N$. Then $H/N=1/y+1/z$ gives $uv=N^2$ and $0<u<N<v$. Conversely, one needs only

$$
u\mid N^2,\qquad 0<u<N,\qquad H\mid N+u. \tag{1}
$$

Indeed, $H$ is odd, $0<H<p$ and $4x=p+H$, so $\gcd(H,N)=1$. Hence $N^2/u\equiv-N\pmod H$. Set

$$
y=\frac{N+u}{H},\qquad z=\frac{N+N^2/u}{H}.
$$

These are integers with $z>y>N/H>x$. They recover the original equation. Increasing $u$ increases $y$ and decreases $z$.

Since $x<p/2$, we have $N<p^2$ and $p\nmid x$. The possible indices in (1) are precisely

$$
\begin{aligned}
\text{I}\quad &u=a,   &a\mid x^2,\quad &a\equiv-px\pmod H,\\
\text{II}\quad &u=pb, &b\mid x^2,\quad &b<x,\quad b\equiv-x\pmod H .
\end{aligned} \tag{2}
$$

Here $a,b$ are positive. In the first case only $z$ is divisible by $p$. In the second case both $y$ and $z$ are. These divisor tests are classical. See [Bradford, Propositions 1 and 2](https://math.colgate.edu/~integers/z54/z54.pdf#page=2) and [Israel's enumeration](https://oeis.org/A073101/internal).

## 2. Recovering a common divisor from two solutions

**Theorem 1.** There is a bijection between the positive integers $w$ satisfying

$$
4w\mid x,\qquad H\mid 4w+1 \tag{3}
$$

and pairs of solutions in the row written in the order

$$
(x,y+t,z),\qquad (x,y,z+D),\qquad t,D>0,\qquad 4tD=N. \tag{4}
$$

The first solution has Type I and the second has Type II. The pair determines $w=D/p$ and $x=4wt$. The types need not be prescribed in (4).

**Construction.** Given $w$, put $t=x/(4w)$ and take

$$
u_1=4xt=x^2/w,\qquad u_2=pt.
$$

Both divide $N^2$ and $0<u_2<u_1<N$ since $p<4x$ and $4t=x/w<p$. Also $H\mid N+u_2=pt(4w+1)$ and $u_1-u_2=Ht$. Thus (1) applies twice. The complementary divisors are $p^2w$ and $4pxw$, in that order. Their difference is $Hpw$, giving $D=pw$ and (4). The types follow from (2).

**Recovery.** Given (4), let $u_1=H(y+t)-N$ and $u_2=Hy-N$. Subtracting both pairs of indices gives

$$
u_1-u_2=Ht,\qquad \frac{N^2}{u_2}-\frac{N^2}{u_1}=HD.
$$

Consequently $Du_1u_2=N^2t$. With $4tD=N$ this gives $u_1u_2=4Nt^2$. Substitute $u_1=u_2+Ht$ and factor to obtain

$$
(u_2-pt)(u_2+4xt)=0.
$$

Positivity forces $u_2=pt$ and $u_1=4xt$. Since $u_1<N$, we have $4t<p$. Primality and $4tD=px$ imply $p\mid D$. Write $D=pw$, so $x=4wt$. Now $\gcd(H,pt)=1$, and $H\mid N+u_2=pt(4w+1)$ gives (3). The recovered indices agree with the construction, and each index determines both denominators. This proves the bijection.

**Where the family comes from.** With $A=x/w$ and $\ell=(4w+1)/H$, condition (3) gives $4\mid A$, $H,\ell\equiv3\pmod4$ and

$$
p=AH\ell-A-H.
$$

This is the subfamily with $4\mid A$ of [Bello Hernández, Benito and Fernández, equation (3)](https://arxiv.org/pdf/1010.2035v2#page=2). Conversely, in this subfamily with $0<H<p$, set $w=(H\ell-1)/4$ and $x=Aw$. The family is known. The point of Theorem 1 is that the two denominator differences recover its parameter.

## 3. An interval with no mixed pairs

For two solutions of different types in the same row write

$$
G=\frac{4\,|y_{\mathrm I}-y_{\mathrm{II}}|\,|z_{\mathrm I}-z_{\mathrm{II}}|}{px}.
$$

**Theorem 2.** Suppose in addition that $p\equiv1\pmod{24}$ and $H^2\le2p$. Every such pair satisfies

$$
G=1\qquad\text{or}\qquad G>16.
$$

The pairs with $G=1$ are exactly the ones in Theorem 1. We make no assertion about two solutions of the same type or the optimality of $16$.

**Proof.** Let the two indices in (2) be $a$ and $pb$. Put $e=x^2/a$ and reduce to lowest terms

$$
\frac{4xb}{a}=\frac{4eb}{x}=\frac nm,\qquad n,m>0.
$$

Since $a\equiv-px\equiv4xb\pmod H$ and $\gcd(a,H)=1$, cross multiplication gives $n=m+jH$ for some integer $j$.

We need the factor of two in

$$
m=\frac{x}{\gcd(4eb,x)}\le\frac x2.
$$

Otherwise $\gcd(4eb,x)=1$. Then $e\mid x^2$ gives $e=1$, and $a=x^2$ forces $H\mid5x^2$ by (2). This would imply $H\mid5$, impossible for $H\equiv3\pmod4$.

Taking differences in the formulas for $y$ and $z$ yields

$$
G=\frac{4x(a-pb)^2}{H^2ab}
 =\frac{(4xm-pn)^2}{H^2mn}
 =\frac{(m-pj)^2}{mn}. \tag{5}
$$

If $j=0$ then $n=m$ and $G=1$. If $j\ne0$, then $p\ge73$ and $36H^2\le72p<p^2$. In particular $6H<p$ and $m\le(p+H)/8<7p/48$. Put $s=p|j|/m>48/7$. Since $n/m\le1+s/6$, equation (5) gives

$$
G\ge\frac{(s-1)^2}{1+s/6}>16.
$$

The last inequality is equivalent to $3s^2-14s-45>0$. This polynomial has value $3/49$ at $48/7$ and is increasing thereafter. Finally the indices order the two denominators in opposite directions, so every pair with $G=1$ has the form (4).

## 4. What a relaxed search can miss

For $p=73$ the opening example has $H=7$, $w=5$ and $t=1$. Its two indices are $80$ and $73$.

For $p=97$ the only admissible $H$ with $H^2\le2p$ are $3,7,11$, giving $x=25,26,27$. None of these $x$ is a multiple of four. Yet (2) gives both types at $H=3$ using $(a,b)=(5,5)$, and at $H=7$ using $(a,b)=(26,2)$. Thus the window contains two mixed rows and no mixed pair with $G\le16$. Under the hypotheses of Theorem 2, the test $G\le T$ selects exactly the same rows for every $1\le T\le16$.

The [companion note](row-obstructions.md) looks at which divisors are available before finding a solution. Neither argument forces a mixed row for every prime.

## Verification and provenance

The [Lean guide](../lean/README.md) links both theorems to proofs starting with the strict rational equation. The formalization includes the explicit bijection, the type labels, the identity $Gmn=(m-pj)^2$ and the row test for real $1\le T\le16$. A separate AI-assisted review checked the statements against the original coordinates and counted the denominators divisible by $p$ directly. We make no priority claim. See [sources and scope](../REFERENCES.md).
