# Two heights for short negative continued fractions

**Arksine** · Research note · Version 0.1.0

We compare two ways of measuring a witness for a sufficient condition in Erdős problem 242. We then construct primes where both heights can be prescribed while the least quadratic nonresidue and a Type II modulus stay fixed. The argument gives no universal supply of witnesses.

The [source notes](../REFERENCES.md) credit earlier statements of the short test, the height descriptions and the common obstruction. Sections 1–2 give the details needed to read the construction in Section 3 independently. The [formalization map](../lean/README.md) records exactly which implications have Lean proofs.

## 1. From a short witness to three denominators

Throughout, $p$ is prime, $p\equiv1\pmod4$, and $\chi(A)=(A/p)$ is the Legendre symbol. Call $A$ a **short witness** when

$$
2\le A<p,\qquad \chi(A)=-1,\qquad n=(-p)\bmod A,\qquad n\mid A+1.
$$

Here and below a remainder is the least nonnegative one. We have $0<n<A$. With $z=(p+n)/A$ and $m=(A+1)/n$ we get

$$
A=mn-1,\qquad Y=mz-1,\qquad
p=mnz-n-z,\qquad zA=p+n,\quad nY=p+z,\quad AY=mp+1.
$$

The ceiling algorithm first writes $p=zA-n$. When $n>1$, its next remainder is $1$ precisely when $n\mid A+1$. In that case

$$
\frac{p}{A}=z-\frac{1}{m-1/n},\qquad m,n,z\ge2.
$$

When $n=1$, the expansion is $z-1/A$, of length two. We still use $m=A+1$ in the polynomial identities. Thus the test means that the **negative** continued fraction of $p/A$ has length at most three and its denominator has negative character.

### The sign and the five cases

The criterion in [pasky's notes](../REFERENCES.md) has the following useful form. Among $m,n,z,A,Y$ there is a multiple of four exactly when $\chi(A)=-1$. We give a reciprocity check that also covers $n=1$.

For coprime positive odd $s,t$, Jacobi reciprocity gives

$$
\left(\frac{-s}{t}\right)\left(\frac{-t}{s}\right)
=(-1)^{(s-1)/2+(t-1)/2+(s-1)(t-1)/4}.
$$

This equals $-1$ if either entry is $3\bmod4$. The following pairs give this product equal to $\chi(A)$.

* When $n,z$ are odd, take $(s,t)=(n,z)$. Indeed $\chi(A)=\chi(n)\chi(z)$ by $zA=p+n$. Reciprocity at $p$ and the two divisibilities by $n,z$ give the formula. A common divisor of $n,z$ divides $p$, and both are smaller than $p$.
* When $A$ is odd, take $(s,t)=(n,A)$ if $n$ is odd, or $(m,A)$ if $m$ is odd. We have $\chi(A)=(-n/A)$ in Jacobi notation. Since $mn\equiv1\pmod A$, the symbols of $m$ and $n$ modulo $A$ agree. Also $-A$ is $1$ modulo either factor of $mn$.
* Exchange $n,z$ and $A,Y$ as needed. The character is unchanged since $AY\equiv1\pmod p$.

For clarity, the full check modulo four is below. Interchange the ends to place their residue classes in increasing order. Each row follows by imposing $mnz-n-z\equiv1\pmod4$. The last column lists exactly the middle residues giving both a negative sign and a multiple of four among the five entries.

| $(n,z)$ mod 4 | Possible $m$ mod 4 | Odd pair | Negative cases for $m$ mod 4 |
|---|---|---|---|
| $(0,3)$ | $0,1,2,3$ | $(z,Y)$ for even $m$, $(m,A)$ for odd $m$ | $0,1,2,3$ |
| $(1,1)$ | $3$ | $(n,z)$ | none |
| $(1,2)$ | $0,2$ | $(n,A)$ | $0$ |
| $(1,3)$ | $3$ | $(n,z)$ | $3$ |
| $(2,3)$ | $1,3$ | $(m,A)$ | $3$ |
| $(3,3)$ | $3$ | $(n,z)$ | $3$ |

### Recovery

In each row, adding the reciprocals and using the displayed identities gives $4/p$. Exchanging $n,z$ covers the two remaining cases.

| Condition | Three positive denominators, before sorting |
|---|---|
| $m=4c$ | $cnz,\ pcn,\ pcz$ |
| $n=4c$ | $cY,\ pcm,\ pcmY$ |
| $A=4c$ | $cz,\ czY,\ pcY$ |

No two denominators can be equal. Otherwise $4/p=1/u+2/v$ gives $(4u-p)(2v-p)=p^2$ with positive factors. The first factor is $3\bmod4$ while every positive divisor of $p^2$ is $1\bmod4$. Sorting therefore gives a strictly increasing triple.

**Example.** For $p=1009$, choose $A=11$. Then $1009=92\cdot11-3$, $3\mid12$, and $(11/1009)=(8/11)=-1$. Since $m=4$, the first row gives

$$
\frac4{1009}=\frac1{276}+\frac1{3027}+\frac1{92828}.
$$

## 2. Two costs for the same set of witnesses

Let $Q_3(p)$ be the least short witness. Let $J(p)$ be the least $\max(U,V)$ for positive $U,V$ with $p\nmid V$ and $AV\equiv U\pmod p$ for some short witness $A$. Empty minima are $+\infty$. We allow any positive representative, including $A/1$.

**Height identity.** Combining the integer and rational descriptions in [FOREST_H4 and z110](../REFERENCES.md) yields

$$
J(p)=\min\left\{Q_3(p),\ \min_{\text{short witnesses with }n>1}\max(n,z)\right\}.
$$

**Proof.** If $n>1$, the reversed word is again a short witness, with denominator $Y$. Indeed $p=nY-z$ with $0<z<Y$, $z\mid Y+1$ and $\chi(Y)=\chi(A)$. The slopes $A/1,1/Y,n/z$ all represent $A$ modulo $p$.

Conversely, suppose $AV\equiv U\pmod p$. If $V<z$, then $VA\le(z-1)A=p+n-A<p$, so $U\ge VA\ge A$. If $U<n$, apply the same argument to $YU\equiv V\pmod p$ to get $V\ge Y$. Otherwise $U\ge n$ and $V\ge z$. For length two, $Az=p+1$ and $z$ is the reverse witness. Either $V\ge z$ or $VA<p$ gives $U\ge A$. These bounds exhaust all representations. $\square$

**Corollary.** If any short witness exists, then $J(p)\le\lceil\sqrt p\rceil$. For length two use the smaller factor of $p+1$. For length three reverse if necessary so $z\ge n$. If $z\le\sqrt p$, use $n/z$. Otherwise $A=\lceil p/z\rceil\le\lceil\sqrt p\rceil$, since $0<n<z$ in that case. This does not establish $Q_3(p)^2<p$.

**What the difference measures.** At $p=5435428078081$, the least integer witness is $42580$. The rational representation $71/114$ gives the much larger witness $47679193668$ at a cost of only $114$. Here $p=671537939\cdot71\cdot114-71-114$. See the [checked data](../data/cf-rational-height-625.csv) for the minima.

## 3. Prescribing the heights while fixing a Type II modulus

Write $h(p)$ for the least positive quadratic nonresidue and use the following particular Type II search parameter.

$$
Q_{\mathrm{II}}(p)=\min\{4atd-1:\ a,t,d\in\mathbb Z_{>0},\quad 4atd-1\mid pt+a\}.
$$

This measures a modulus. It differs from the height of a parameter pair and from the smallest denominator in an Egyptian fraction decomposition. See the [parameter correspondence](../REFERENCES.md).

**Separation theorem.** Fix any prime $r\equiv23\pmod{36}$ and any prime $T>r$ with $T\equiv7\pmod8$. There are infinitely many primes $p\equiv1\pmod{840}$ such that

$$
h(p)=Q_{\mathrm{II}}(p)=r,\qquad J(p)=Q_3(p)=T.
$$

In particular, $r=23$ can stay fixed as $T$ grows. The primes $p$ depend on $T$.

**Relation to prior work.** The common equations in Steps 3–4 already occur in [pasky's z110, Section 2, equation (1)](https://github.com/pasky/erdos-straus/blob/0421c518db074e47580d6bcfcd2d5f2c0c8d274a/notes/z110/FREE.md#L37-L56). In that notation $(Q,D_0,k,l,\pi_q)$ correspond to $(H,u,i,j,c)$ here. Substituting $x=iu-1$ and $y=ju-1$ into $xy=Hu+1$ gives $iju-i-j=H$. Our choice of $c$ both realizes the Type II minimum and allows a single size argument for every possible $H$. We make no priority claim for the obstruction or the height comparison.

### Step 1. Assign the small characters

Put $a=(r+1)/12$ and $c=(r-a)/3$. Then $a\equiv2\pmod3$, $a\ge2$, $c$ is a positive integer and $r>3c+1$. Factor $L=\operatorname{lcm}(1,\ldots,T-1)=r^eL_0$ with $r\nmid L_0$. Choose primes satisfying

$$
p\equiv c\pmod{r^e},\qquad p\equiv1\pmod{L_0},\qquad
p\equiv-2\pmod T,\qquad p>2T^2 .
$$

The three moduli are pairwise coprime and the residues are units. The Chinese remainder theorem and Dirichlet's theorem give infinitely many such primes. Since $840\mid L_0$, each lies in the required class.

Every prime below $T$ except $r$ is a quadratic residue modulo $p$, by reciprocity and the supplementary law for $2$. For $r$, use $3c=r-a$ and $12a=r+1$ to get $c\equiv-4a^2\pmod r$. As $r\equiv3\pmod4$, reciprocity now gives $\chi(r)=-1$. Multiplicativity yields $h(p)=r$.

### Step 2. Attain the two upper bounds

Taking $t=3,d=1$ gives $4atd-1=r\mid3p+a$. For any smaller candidate $Q=4a't'd'-1<r$, we have $Q\mid L_0$ and $p\equiv1\pmod Q$. But

$$
0<a'+t'\le a't'+1\le (Q+5)/4<Q
$$

because $Q\ge3$. Thus $Q\nmid pt'+a'$, proving $Q_{\mathrm{II}}=r$. With $w=(3p+a)/r$ the actual solution is

$$
\frac4p=\frac1{aw}+\frac1{3ap}+\frac1{3pw}.
$$

Indeed $12aw=3p+a+w$ and $a<w<3p$. Also $p\nmid aw$, since $rw\equiv a\pmod p$ and $0<a<p$. Thus exactly two denominators contain $p$. The terminal condition on $T$ gives $\chi(T)=(-2/T)=-1$ and $(-p)\bmod T=2\mid T+1$. Hence $J\le Q_3\le T$.

### Step 3. Reduce both possible improvements to the same equations

Suppose $J<T$. By Section 2 one of the following must occur.

1. There is a short integer witness $A<T$. Write $A=Hu$ where $H$ is the full power of $r$ dividing $A$. Its exponent is odd by Step 1, so $H\ge r$. Take $x=(-p)\bmod A$ and $y=(A+1)/x$. Since $H\mid r^e$ and $u\mid L_0$, we have $H\mid x+c$ and $u\mid x+1$.
2. There is a length-three witness with $n,z<T$. The identity $zA=p+n$ gives $\chi(nz)=-1$ and $\gcd(n,z)=1$. After reversing, write $n=Hu$, with $H$ again the full, odd-exponent power of $r$. We have $u,z\mid L_0$. Now $z\mid p+n$ gives $z\mid n+1$. Set $x=z$ and $y=(n+1)/z$. The relation $n\mid p+z$ gives $H\mid x+c$ and $u\mid x+1$.

In either case the positive integers satisfy

$$
H>3c+1,\quad \gcd(H,u)=1,\quad xy=Hu+1,\quad H\mid x+c,\quad u\mid x+1.
$$

### Step 4. The common contradiction

Since $xy\equiv1\pmod u$ and $x\equiv-1\pmod u$, also $u\mid y+1$. Write $i=(x+1)/u$, $j=(y+1)/u$. From $cy\equiv-1\pmod H$ we get $H\mid u(i+cj)$, hence $H\mid i+cj$ by coprimality.

On the other hand $x\ge H-c$ and $cy\ge H-1$. Both factors below are positive, so

$$
(x-c)(y-1)-2(c+1)
\ \ge\ (H-2c)\frac{H-1-c}{c}-2(c+1)
\ =\ \frac{H(H-3c-1)}c>0.
$$

Expanding gives $u(i+cj)=x+1+c(y+1)<xy-1=Hu$. Thus $0<i+cj<H$, a contradiction. This finishes the proof. $\square$

[SeparationCore.exclude](../lean/README.md) formalizes Step 4 with a Bézout certificate. The rest of the separation theorem is a paper argument.

**Example and limits.** Take $r=23$, $c=7$, $T=31$, $p=564551057070001$. Here $h=Q_{\mathrm{II}}=23$ and $J=Q_3=31$. The theorem gives no optimized bound on $p$ in terms of $T$. In the [z110 construction](../REFERENCES.md), the estimates relative to $p$ concern a different family. They cannot be combined with this exact-height conclusion without a new argument. Every prime constructed here already has a solution.
