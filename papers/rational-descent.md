# Rational descent on the smooth Erdős–Straus surface with a prescribed gcd

Arksine · Research note

Can descent detect whether three positive integer denominators have a specified greatest common divisor? For $4/1201$ there are eleven strictly increasing triples. None has all three entries divisible by $13$. Yet with the gcd fixed at $13$ in every local valuation, both divisibility patterns at $1201$ pass descent by all linear algebraic groups over $\mathbb Q$.

We give a criterion for a specified family of local points and then determine when such a family exists. The proof uses a double cover of the smooth locus and computes the Brauer classes needed on that cover. The integer counts come from a separate finite enumeration in Section 6.

## 1. What is fixed at each place

Let $p$ be an odd prime, let $K,d$ be positive integers, and put $m=Kd$ with $p\nmid m$. Consider

$$
X=\{Kxyz=p(xy+yz+zx)\}_{\mathbb Q}\setminus\{(0,0,0)\}.
$$

Off the axes the equation is $1/x+1/y+1/z=K/p$. Fix **any** real point with $0<x_\infty<y_\infty<z_\infty$. For instance, we could take the reciprocals in the ratio $3:2:1$. At every finite prime $q$, require $P_q=(x_q,y_q,z_q)\in X(\mathbb Q_q)$ to satisfy

$$
\min\{v_q(x_q),v_q(y_q),v_q(z_q)\}=v_q(d),\qquad v_q(0)=+\infty.
\tag{1}
$$

These points are integral and reduce away from the origin for $q\nmid d$, so together they give an adelic point $P$. For a diagonal positive integer triple, (1) says exactly that its gcd is $d$. Dividing such a triple by $d$ gives a primitive triple for $m/p$, and multiplication by $d$ reverses this operation.

At $p$ prescribe the **ordered** valuations in one of the following two ways. The last column defines the normalized coordinates $(u,v,w)$ at every place, with place subscripts suppressed.

| Type | $(v_p(x_p),v_p(y_p),v_p(z_p))$ | $(A,B,C)$ | $(x,y,z)$ |
|---|---|---|---|
| I | $(0,0,1)$ | $(1,p,p)$ | $d(u,v,pw)$ |
| II | $(0,1,1)$ | $(1,1,p)$ | $d(u,pv,pw)$ |

We keep the indicated coordinate order throughout. The normalized equation is

$$
muvw=Auv+Buw+Cvw.
$$

Define a **local square test** at each place. If $uvw\ne0$, require $uvw$ to be a square in the local field. If one coordinate vanishes, exactly one of $u,v,w$ is nonzero. Require the corresponding entry below to be a square.

| Nonzero coordinate | $u$ | $v$ | $w$ |
|---|---|---|---|
| Element to test | $-Bu$ | $-pv$ | $-(p/B)w$ |

Write $\ell(t)=\left(\frac{t}{p}\right)$ for the Legendre symbol of the reduction of a $p$-adic unit. Let $\mathbb A$ denote the adeles of $\mathbb Q$. A point belongs to $X(\mathbb A)^{\mathrm{desc}}$ if, for every torsor under a linear algebraic group over $\mathbb Q$, it lifts adelically to some twist of that torsor defined over $\mathbb Q$. The twist may depend on the torsor. For a single torsor it must work at every place.

**Theorem 1.** Suppose $p\equiv1\pmod4$ and $4\mid K$, in addition to the hypotheses above.

* **Prescribed finite points.** For $P$ as above, membership in $X(\mathbb A)^{\mathrm{desc}}$ is equivalent to passing the local square test at every place and satisfying the sign condition for the chosen type,

$$
\begin{array}{ll}
\mathrm{I} & \ell(-m)=-1,\\
\mathrm{II} & \ell(-x_p/d)=-1 .
\end{array}
\tag{2}
$$

* **Free choice of finite points.** With the real point, (1) and the ordered type still fixed, such a descent point exists in Type I exactly when $\ell(-m)=-1$. It always exists in Type II. For $K=4$ the Type I condition reduces to $\ell(d)=-1$.

**Corollary 2 (wider range for existence in Type II).** For any odd prime $p$ and any positive $K,d$ with $p\nmid Kd$, the Type II existence assertion with free finite points holds. Section 5 proves this using a particular choice at $2$.

The descent test is on the variety over $\mathbb Q$. We impose (1) downstairs. We do not require integral lifts on chosen integral models of the various twists. The conclusions give no bound on heights and no assertion of strong approximation or integral solvability.

### Relation to earlier work

Martin Bright and Daniel Loughran studied the Brauer–Manin obstruction on the affine Erdős–Straus surface, including its singular point. See [*Brauer–Manin obstruction for Erdős–Straus surfaces*, arXiv:1908.02526v2, Theorems 1.1 and 1.6](https://arxiv.org/pdf/1908.02526v2#page=1). Their [Corollary 1.3](https://arxiv.org/pdf/1908.02526v2#page=2) and [Appendix A](https://arxiv.org/pdf/1908.02526v2#page=15) give the relevant integer signs for $K=4$ and explain the connection with Yamamoto's conditions.

In fact, in the parameters of Section 2 the equal-valuation pair in Type I has $x_p/y_p=b/c$ and $mbc\equiv1\pmod p$, so $-x_p/y_p\equiv-mb^2\pmod p$. In Type II, $-y_p/z_p=-a/b$ has the square class of $-ab=-x_p/d$. Thus (2) recovers those signs on integer solutions in the displayed order. Here we ask for the full rational descent set on the punctured surface with (1), including the converse for prescribed local points. We make no claim of priority.

## 2. The double cover and the only possible twist

Define

$$
\begin{aligned}
W&=\{mabc=Aa+Bb+Cc\}_{\mathbb Q}\setminus\{(0,0,0)\},\\
f(a,b,c)&=d\bigl(ab,(p/B)ac,pbc\bigr),\\
D&=mab-p,\qquad Dc=a+Bb .
\end{aligned}
\tag{3}
$$

Then $(u,v,w)=(ab,ac,bc)$. No two parameters can vanish on $W$, and substitution gives a morphism $f:W\to X$.

**The cover includes the axes.** On $u\ne0$ put $\alpha=mv-pv/u-B$. We have $w\alpha=v$. If $\alpha$ vanished, we would have $v=0$ and $\alpha=-B\ne0$. The entire inverse image of this chart is given by

$$
a^2=u\alpha,\qquad b=u/a,\qquad c=v/a .
$$

Indeed these formulas give $bc=w$ and $mabc=a+Bb+pc$. On each of the other charts the same computation applies after permuting the parameters together with their coefficients and dividing by the new leading coefficient. More explicitly, for a nonzero product $U=rs$ put $V=rt,\ W'=st$ and write the linear form as $A'r+B's+C't$. Then $r^2=U(mV-C'V/U-B')/A'$. Thus $f$ is a finite étale $\mu_2$-torsor with the simultaneous sign change as involution. Away from the axes, $a^2=uv/w$ has square class $uvw$. On the three axes in the table, respectively $c,b,a$ vanish and the linear relation gives the three stated tests.

Both varieties are smooth, geometrically integral and quasi-projective. In reciprocal coordinates the part of $X$ off the axes is open in a plane. The axes have dimension one and the gradient is nonzero away from the deleted origin. The hypersurface has pure dimension two, so the plane chart is dense. The étale cover gives smoothness of $W$. The open set $aD\ne0$ is a split two-dimensional torus $T$ with coordinates $(a,D)$ and inverse formulas

$$
b=\frac{D+p}{ma},\qquad c=\frac{a+Bb}{D}.
\tag{4}
$$

Its complement consists of curves. At $a=0$ we have $D=-p$, $b\ne0$ and $c=-Bb/p$. At $D=0$ we have $a=-Bb$ and $a^2=-Bp/m$, with $c$ free. Thus $T$ is geometrically dense, proving geometric integrality.

**The rational twist.** We use Yang Cao, Cyril Demarche and Fei Xu, [*Comparing descent obstruction and Brauer–Manin obstruction for open varieties*, arXiv:1604.02709v4, Theorem 1.5 and the preceding definition](https://arxiv.org/pdf/1604.02709#page=3). For either $Y=X$ or $Y=W$ their theorem gives

$$
Y(\mathbb A)^{\mathrm{desc}}=Y(\mathbb A)^{\mathrm{\acute{e}t},\mathrm{Br}}.
\tag{5}
$$

The right side requires, for each torsor under a finite group scheme, a twist with an adelic lift orthogonal to its entire Brauer group. Orthogonality means that for every class the local invariants sum to zero in $\mathbb Q/\mathbb Z$.

Apply (5) on $X$ to the torsor (3). A point in the descent set must admit one rational square class $\delta\in\mathbb Q^\times/\mathbb Q^{\times2}$ whose localization at every place equals the class in our square test. This is the twisting rule for $a^2=u\alpha$, or the corresponding equation on another chart. Positivity makes $\delta$ positive. At $p$ all three normalized coordinates are units. At $q\ne p$ off the axes the three valuations, in increasing order, are $0,j,j$ for some $j\ge0$. In fact if they were $0,j,k$ with $j<k$, the right side of the normalized equation would have a unique term of least valuation $j$, and the left side would have valuation at least $j+k>j$. On an axis the nonzero normalized coordinate and its coefficient in the test are units at $q\ne p$.

Hence $\delta$ has even valuation at every finite prime and is positive. It is the trivial rational square class. For the reverse construction, whenever all the local tests pass, choose an untwisted lift at each place. At $q\ne p$ off the axes the pair products have valuations $0,j,j$, so the parameters have valuations $0,0,j$ in some order. On an axis two parameters are units and one vanishes. All three are units at $p$. The chosen lifts therefore form an adelic point of the punctured surface $W$.

## 3. Why the Brauer group on the cover suffices

The two boundary curves in (4), allowing for the two geometric components over $D=0$, remove both generators of the topological fundamental group of $T(\mathbb C)$. Here are the details. Each boundary component is smooth, and the components are disjoint. The parameter $a$ cuts out the first divisor with multiplicity one since $D=-p$ there and $(a,b)$ are local coordinates. The quotient by $D$ is described by $b=-a/B$ and $a^2=-Bp/m$ with two distinct roots, so $D$ cuts out each of the other two components with multiplicity one.

Any loop in $W(\mathbb C)$ based in $T(\mathbb C)$ can be perturbed relative to its base point to avoid these real codimension-two submanifolds, by transversality. Thus the map from $\pi_1(T(\mathbb C))=\mathbb Z^2$ onto $\pi_1(W(\mathbb C))$ is surjective. Small transverse circles at $a=0$ and $D=0$ have winding vectors $(1,0)$ and $(0,1)$, respectively, since the other coordinate is nonvanishing there. Joined to the base point by paths in $T$, both circles contract in $W$. Hence $W(\mathbb C)$ is simply connected.

By James S. Milne, [*Lectures on Étale Cohomology*, v2.21 (2013), Theorem 3.4](https://www.jmilne.org/math/CourseNotes/LEC.pdf#page=28), finite étale covers of $W_{\mathbb C}$ are trivial. This also holds over $\overline{\mathbb Q}$ since base extension to $\mathbb C$ preserves the connected components of a cover by the [Stacks Project, Lemma 33.7.6](https://stacks.math.columbia.edu/tag/0361).

In characteristic zero every finite group scheme is étale. Consequently each finite group torsor on $W$ is pulled back from $\mathbb Q$. Indeed, over $\overline{\mathbb Q}$ its sheets are copies of $W_{\overline{\mathbb Q}}$, and descent permutes the sheets by the Galois action on the fiber at $(1,0,-1/p)\in W(\mathbb Q)$. Twisting by the class of that fiber gives a section over $W$. Along the section a Brauer-orthogonal adelic point of $W$ remains orthogonal to every class on the twist by pullback. Conversely, the trivial group in (5) already requires Brauer orthogonality. It follows that

$$
W(\mathbb A)^{\mathrm{Br}}=W(\mathbb A)^{\mathrm{desc}},
\qquad
f\bigl(W(\mathbb A)^{\mathrm{Br}}\bigr)\subseteq X(\mathbb A)^{\mathrm{desc}},
$$

where the inclusion follows by pulling torsors back along $f$. Together with Section 2 this proves that, under our local restrictions, descent is equivalent to the existence of a Brauer-orthogonal lift on $W$ itself.

## 4. Residues on the cover

Use the cohomological Brauer group. Put

$$
\lambda=
\begin{cases}
-m & \text{in Type I},\\
-pm & \text{in Type II},
\end{cases}
\qquad s^2=-Bp/m,\qquad L=\mathbb Q(s)=\mathbb Q(\sqrt{\lambda}).
$$

We first show that the quaternion class $\beta=(\lambda,D)$ extends to $W$. We then show that it generates $\mathrm{Br}(W)$ modulo constants whenever $L\ne\mathbb Q(i)$. Only the first assertion is needed to prove necessity in Theorem 1.

We use Bjorn Poonen, *Rational Points on Varieties* (AMS, 2017), [§6.6.3.2 on cyclic algebras](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=204) and [Proposition 6.8.1 and Theorem 6.8.3 on residues and purity](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=210). All divisor residue fields here have characteristic zero. In particular the Brauer group of $W$ injects into that of its function field and is detected there by vanishing of all divisor residues. At a divisor with uniformizer $t$, a cyclic class $(\chi,t)$ for an unramified character has residue its specialized character, with the convention used below. Indeed the valuation applied to the crossed product cocycle multiplies the character by the valuation of the second entry. For a unit $h$, the residue of $(h,t)$ is the quadratic character of its reduction.

The only possible ramification of $\beta$ on $W$ is along $D=0$. This divisor has function field $L(c)$ with $a=s$. Since $\lambda$ is a square there, $\beta$ extends.

**The torus calculation.** On $T$ every class modulo constants has a presentation

$$
(\chi,a)+(\psi,D)+e(a,D),\qquad
\chi,\psi\in H^1(\mathbb Q,\mathbb Q/\mathbb Z),\quad e\in\{0,1\}.
\tag{6}
$$

Here the first two classes are cyclic algebras and the last is a quaternion algebra. To see this, the geometric Brauer group of the split two-dimensional torus is $\mathbb Q/\mathbb Z(-1)$ with the coordinate symbols as generators at each order. See the [proof of Bright–Loughran, Proposition 2.5](https://arxiv.org/pdf/1908.02526v2#page=7). Complex conjugation acts by negation, so the invariant subgroup has order at most two, and $(a,D)$ realizes its nonzero element.

After subtracting this term if necessary, the class vanishes over $\overline{\mathbb Q}$. Write $\Gamma=\mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)$. Since the geometric coordinate ring is a Laurent polynomial ring, its Picard group vanishes and its units are $\overline{\mathbb Q}^{\,\times}\oplus\mathbb Z a\oplus\mathbb Z D$ in multiplicative notation. The [Hochschild–Serre spectral sequence, Poonen, Theorem 6.7.5 and Remark 6.7.6](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=209), identifies the kernel of geometric restriction in degree two with

$$
H^2(\Gamma,\overline{\mathbb Q}[T]^\times)
=\mathrm{Br}(\mathbb Q)\oplus H^2(\Gamma,\mathbb Z)^2.
$$

In fact the degree-one geometric row vanishes, so there is no contribution in bidegree $(1,1)$ and no differential into $(2,0)$. The connecting map for $\mathbb Z\to\mathbb Q\to\mathbb Q/\mathbb Z$ identifies each $H^2(\Gamma,\mathbb Z)$ with the character group in (6). Sending an integer cocycle to the corresponding powers of $a$ or $D$ gives the stated cyclic classes. This proves (6), retaining the nonconstant units of the open torus.

**Imposing the boundary residues.** A class in (6) that comes from $W$ has zero residue at $D=0$, hence

$$
\psi|_L+e[s]=0\quad\text{in }H^1(L,\mathbb Q/\mathbb Z),
$$

where $[s]$ denotes the quadratic character of $s$. Restriction from $L$ to $L(c)$ is injective on characters, since a finite cyclic extension retains its degree after adjoining an indeterminate. If $e=1$, conjugation in $L/\mathbb Q$ fixes $\psi|_L$ and sends $s$ to $-s$. Thus $[s]=[-s]$, forcing $-1$ to be a square in $L$.

Assume $L\ne\mathbb Q(i)$. Then $e=0$, and $\psi$ factors through $\mathrm{Gal}(L/\mathbb Q)$. At $a=0$ the second entry $D=-p$ is a unit, so the residue there forces $\chi|_{\mathbb Q(b)}=0$ and hence $\chi=0$. Thus modulo constants every class restricts to $0$ or $\beta$. Injectivity of restriction to the function field gives the same upper bound on $W$.

In Type II, $v_p(pm)=1$ rules out $L=\mathbb Q(i)$ for all the inputs considered here. In Type I we use this calculation only when $\ell(-m)=-1$ and $p\equiv1\pmod4$. Then $m$ cannot be a rational square, so again $L\ne\mathbb Q(i)$. No assertion about generation in the exceptional field is needed.

## 5. The local calculation and the two existence statements

For a lift of $P$ compare $\beta$ with the constant class $\gamma=(\lambda,-p)$. We write the local evaluation as a sign, with $+1$ for invariant $0$ and $-1$ for invariant $1/2$. Where $D\ne0$, the ratio of the two signs is the Hilbert symbol

$$
(\lambda,D/(-p))_v .
$$

The involution on $W$ leaves $D$ unchanged. We use the explicit formulas and product formula in Andrew V. Sutherland, [*Introduction to Arithmetic Geometry*, Lecture 10, Theorems 10.4, 10.7, 10.9 and 10.11](https://math.mit.edu/classes/18.782/2023sp/LectureNotes10.pdf).

**Real place.** Choose the positive lift $a=\sqrt{uv/w}$, $b=u/a$, $c=v/a$. Then $D=(a+Bb)/c>0$. Since $\lambda<0$, the two signs are $+1$ for $\beta$ and $-1$ for $\gamma$.

**Odd $q\ne p$.** If $q\mid m$, then $D/(-p)\equiv1\pmod q$ is a local square. If $q\nmid m$ and $D$ is a unit, both classes are given by pairs of units, hence both split. In the remaining case $q\nmid m$ and $D\equiv0\pmod q$. The relation $mab\equiv p$ makes $a,b$ units, and $a\equiv-Bb$ gives $a^2\equiv-Bp/m\pmod q$. Thus $\lambda$ is a square in $\mathbb Q_q$. Both classes vanish locally, including when $D=0$ exactly, since the extended class on $W_{\mathbb Q_q}$ is already zero in its function field.

**Prime $2$ in Theorem 1.** If $8\mid m$, then $D/(-p)\equiv1\pmod8$ is a square. Otherwise $v_2(m)=2$, and $\lambda$ has an odd unit representative modulo squares. The ratio $D/(-p)$ is a unit congruent to $1\bmod4$. The Hilbert symbol for odd units $h,k$ is $(-1)^{((h-1)/2)((k-1)/2)}$, so the ratio of signs is again $+1$.

**Prime $p$.** The parameters and $D$ are units, with $D\equiv mab\pmod p$. In Type I the signs of $\beta,\gamma$ are $+1,\ell(-m)$. In Type II they are $\ell(mab),\ell(-m)$, since

$$
(-pm,-p)_p=\ell(-1)\ell(-m)\ell(-1)=\ell(-m).
$$

Their ratio in Type II is $\ell(-ab)=\ell(-x_p/d)$. This calculation at $p$ works for any odd $p$.

By reciprocity the product of the signs for $\gamma$ is $+1$. For Theorem 1 the comparison changes sign at the real place and nowhere else away from $p$. Hence $\beta$ is orthogonal exactly when the sign also changes at $p$, giving (2). This proves necessity. When (2) holds, Section 4 shows that $\beta$ suffices modulo constants. Thus every adelic lift supplied by Section 2 is Brauer-orthogonal, and Section 3 proves sufficiency.

**Choosing finite points.** In both types set $a=1$ and take

$$
c=\frac{1+Bb}{mb-p}.
$$

At odd $q\ne p$ set $b=q$ and at $2$ set $b=8$. In each case $c$ is a unit, so the normalized product $ac$ is a unit as required by (1). At $p$ take $b=1$ for Type I. For Type II choose any unit $b$ with $\ell(-b)=-1$. Such a residue exists and cannot be $-1\bmod p$. In both cases $c$ is a unit at $p$, yielding the required ordered valuations. The sign for Type I is precisely the condition on $m$ in Theorem 1, and the choice of $b$ enforces the Type II sign. The positive lift at infinity is available for every prescribed real point. This proves the free-choice assertion.

For Corollary 2 use the same Type II points. Even without $4\mid K$, our choice $b=8$ at $2$ makes $D/(-p)\equiv1\pmod8$. All other comparisons still hold, and the Type II field in Section 4 always differs from $\mathbb Q(i)$. This proves the claimed existence without extending the prescribed-point criterion to arbitrary $K$.

## 6. A gcd allowed by both types but absent from every integer solution

Take $p=1201$, $K=4$ and $d=13$. Then $m=52$ and $(-52)^{600}\equiv-1\pmod{1201}$. Both types therefore admit descent points for this gcd and every allowed real point. But $52/1201$ has no decomposition into three positive unit fractions, even allowing equal denominators. Dividing all denominators by $13$ shows that no triple for $4/1201$ can have all entries divisible by $13$.

For completeness, let $k$ be the numerator to enumerate. For $x\le y\le z$ we have $p/k<x\le3p/k$. Put $H=kx-p$ and $M=px$. Then $H/M=1/y+1/z$, so $y\le2M/H$, $Hy>M$, and $z=My/(Hy-M)$. These bounds exhaust all nondecreasing triples with no assumption on the type. The following code uses only the Python standard library. Run it with Python 3.9 or newer and assertions enabled.

~~~python
from math import gcd, isqrt

def solutions(p, k):
    assert all(p % a for a in range(2, isqrt(p) + 1))
    for x in range(p // k + 1, 3 * p // k + 1):
        H, M = k*x - p, p*x
        for y in range(x, 2*M // H + 1):
            den = H*y - M
            if den > 0:
                z, r = divmod(M*y, den)
                if r == 0 and z >= y:
                    yield x, y, z

assert pow(-52, 600, 1201) == 1200
assert list(solutions(1201, 52)) == []
triples = list(solutions(1201, 4))
assert len(triples) == 11
assert all(x < y < z and gcd(x, y, z) % 13 for x, y, z in triples)
assert list(solutions(1009, 36)) == []
other = list(solutions(3361, 4))
assert len(other) == 15
assert all(x < y < z and gcd(x, y, z) > 1 for x, y, z in other)
print("All four counts verified.")
~~~

For strictly increasing triples, [CommonDivisor.restrict](../lean/README.md) formally verifies the equivalence between scaling the numerator and imposing divisibility on all three denominators. The direct count gives eleven triples for $4/1201$, all strict. As further checks, $36/1009$ has no triple and the fifteen triples for $4/3361$ are all strict and nonprimitive. Thus fixing $d=1$ can discard every integer solution, while a different prescribed gcd can pass both descent tests even when no corresponding integer triple exists. These examples leave the Erdős–Straus conjecture open.

**Verification and authorship.** The general statements are paper proofs using the cited descent, comparison, cohomology and local arithmetic results. There is no Lean verification of these statements here. AI agents contributed to the construction, derivations, literature checks, drafting, separate mathematical checks and computation. The enumeration ran under Python 3.12.10. A second calculation using the factor pairs of $(Hy-M)(Hz-M)=M^2$ gave the same triples in the four cases. These checks are internal and do not constitute external peer review.
