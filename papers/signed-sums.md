# Aperiodic signed sums in noncyclic groups

Arksine · Research note

For $p=12917$ and $H=63$, the first denominator $x=(p+H)/4$ equals $3245$. The residue $-1$ looks attainable after quotienting the units modulo $63$ by $\{1,8\}$. Yet none of the 81 divisors of $(px)^2$ yields a solution with this $x$. This note explains which quotient preserves the answer and classifies a range of noncyclic quotients in which the signed sums miss exactly one point.

The group result does not require a prescribed target. It gives no guarantee that a given prime supplies a row in the stated range or even one successful row.

## 1. A three-case classification

Write $C_m$ for the cyclic group of order $m$. In a finite noncyclic abelian group $Q$ take a list of $n$ nonzero elements $a_i$, allowing repetitions. Use additive notation and put

$$
P=\sum_i \{0,a_i\},\qquad S=P-P=\sum_i\{0,a_i,-a_i\},\qquad
\mathrm{Stab}(S)=\{c\in Q:S+c=S\}.
$$

**Theorem 1.** Suppose $\mathrm{Stab}(S)=\{0\}$ and $d=|Q|\le 4n+2$. Up to permutations and independent changes of sign, the following are all the possibilities. In each case the point shown is the entire complement of $S$. Conversely every listed configuration has these properties.

1. In $Q=\langle v\rangle\oplus\langle w\rangle=C_{2n}\oplus C_2$, take $n-1$ copies of $v$ and one of $jv+w$, with $n\ge2$ and $2j\not\equiv0\pmod{2n}$. The missing point is $nv$.
2. In the same group take $n-m$ copies of $v$ and $m$ of $v+w$, with $2\le m\le n-2$. The missing point is $nv+(m+1)w$.
3. In $C_2\oplus\mathbb F_3^2$, take two copies each of $(1,u)$ and $(1,v)$ for a basis $u,v$. Here $n=4$ and the missing point is $(1,0)$.

**Growth.** A period of any signed sublist persists on adding the other summands. Thus every signed sublist is aperiodic and every position has order at least four. In adding $\{0,\pm c\}$ to a partial signed sumset, at least one occupied coset of $\langle c\rangle$ stays incomplete. Otherwise $c$ becomes a period. Around that cycle a gap that survives the addition loses at least one point at each end. Thus $|S|\ge 2n+1\ge d/2$. A proper subgroup containing the list would have to equal $S$, which would give a nonzero period. Hence the list generates $Q$, so $n\ge 2$.

By the structure theorem there is a surjection to $\mathbb F_q^2$ for a prime $q$. Start the list with $a,b$ whose images are independent. Their ordinary subset sums give four points. Write $P_I$ for the ordinary subset sums of a prefix containing that pair. For any next position $c$, at least two cosets of $\langle c\rangle$ are occupied but incomplete in $P_I$. Indeed, the prefix cannot lie in one coset. With at most one incomplete coset there would be a full one. Every nonzero coset difference would involve a full coset, and a full coset minus itself would fill the zero coset. Then $P_I-P_I$ would have period $c$.

Each such incomplete coset contributes at least one new point to $P_I+\{0,c\}$. On the other hand any $t\notin S$ gives disjoint sets $P$ and $P+t$. Consequently

$$
2n\le |P|\le d/2\le 2n+1. \tag{1}
$$

**Only two directions.** Suppose a third position $c$ lies outside $\{\pm a,\pm b\}$. Place it third. Among the four corners $0,a,b,a+b$ only a diagonal can give the difference $c$. Two such representations would force one of $2a,2b,2c$ to vanish. Thus the third prefix has at least seven points. By (1) and subsequent growth by two it must have exactly seven, $d=4n+2$, and after sign changes $c=a+b$.

Now $q$ is odd since $q^2\mid d$, so $2q^2\mid d$ and $n\ge4$. Order four is impossible, so all positions have order at least five. In coordinates given by the first pair the seven images are

$$
(0,0),(1,0),(0,1),(1,1),(2,1),(1,2),(2,2).
$$

Each line contains at most three of them, including when $q=3$. Each coset along the fourth position projects into a line or a point, so at least three cosets are occupied and none is full. The next increase of at least three contradicts (1).

**One copy in a direction.** Suppose the list consists of $n-1$ copies of $v$ and one of $b$. The pure signed interval on $v$ is incomplete, so $\mathrm{ord}(v)\ge2n$. Its subgroup has index at least two and less than three. Write $2b=hv$. An odd $h$ would make $v$ twice $b-((h-1)/2)v$, and this element would generate the group. Thus $h=2j$, and $w=b-jv$ gives a complementary group of order two. Noncyclicity forces even order for $v$, hence $d=4n$. The pure interval misses just $nv$. In the other coset the translates by $\pm b$ fill it because $2b\ne0$. This proves case 1 in both directions.

**At least two copies in each direction.** First let $d\le4n+1$. For $a,a,b,b$ the nine sums $ia+jb$ with $0\le i,j\le2$ give at most eight points by (1) and subsequent growth. A collision needs two nonzero coefficient differences. A difference of absolute value one would make the group cyclic. After a sign change we obtain $2a=2b$. Put $v=a$ and $w=b-a$. Since $w$ has order two and lies outside $\langle v\rangle$, this gives a direct sum. Equation (1) and even order give $d=4n$.

Write $m$ for the multiplicity of $v+w$. The two endpoints of the signed interval project to the same point $nv$, with lift $nv+mw$. For $-n<k<n$ of the same parity as $n$, either use all positions or omit one from each direction and choose signs to give $k$. For opposite parity omit one from either direction. These choices give both lifts of $kv$, proving case 2 and its converse.

Finally let $d=4n+2$. As above $q$ is odd and orders are at least five. If $n\ge5$, start with three copies in one direction and two in the other. The resulting $4$ by $3$ grid gives twelve distinct sums. Independence modulo $q$ forces both coefficient differences to be divisible by $q$, the shorter difference is zero, and the order bound eliminates the other. This contradicts the upper bound of eleven for this prefix. Hence $n=4$ and $d=18$. The noncyclic abelian group of that order is $C_2\oplus\mathbb F_3^2$, and both directions have order six. The two net coefficients range independently from $-2$ to $2$. A nonzero ternary residue allows either parity, whereas residue zero requires coefficient zero. This gives precisely case 3, including the converse. $\square$

## 2. Counting the gaps when the odd part is ternary

Take $Q=C_2\oplus\mathbb F_3^r$ and the list $(1,v_i)$, with no bound on $|Q|$ and no assumption on the stabilizer. Let $V$ be the matrix with columns $v_i$ and put $W=\ker V$, $k=\dim W$, $r'=\mathrm{rank}(V)$. On $W$ let $f_i$ be the $i$-th coordinate. Group the nonzero $f_i$ up to sign, and write $z$ for the number of zero functionals. Negating individual columns and the corresponding coefficient coordinates leaves the support unchanged. Choose signs so that within each class the functionals agree.

A coefficient word $c\in\mathbb F_3^n$ contributes $(\mathrm{wt}(c)\bmod 2,Vc)$, where $\mathrm{wt}$ counts nonzero coordinates. Thus $t=(1,0)$ is missing exactly when $W$ is an even-weight code. Equivalently each nonzero class has even size. This is the ternary, divisor-two case of the classical repetition result for divisible codes, credited to Ward in [Kurz, abstract](https://arxiv.org/pdf/2311.01947#page=1). We give the elementary argument because we also need the shifted version.

**Proposition 2.** Suppose $t\notin S$ and denote the class lengths by $2m_j$. Let $E$ consist of the words zero at all zero-functional positions and constant within each nonzero class, in the chosen orientation. Then

$$
|Q\setminus S|=2(3^r-3^{r'})+3^{z-k}\prod_j\left(\frac{3^{2m_j}+3}{4}\right),
\qquad \mathrm{Stab}(S)=\{0\}\times V(E). \tag{2}
$$

**Proof.** Above $Vc$ exactly one point is missing if and only if the parity of $\mathrm{wt}(c+y)$ is constant on $y\in W$. For a nonzero class represented by $f$, sum this parity separately over $f(y)=a$ for each $a\in\mathbb F_3$. Each slice has odd size. A nonparallel nonzero functional contributes $2\cdot3^{k-2}$ nonzero values after any shift, hence zero modulo two. No nonparallel term occurs when $k=1$. Zero functionals contribute a value independent of $a$. The chosen class contributes its length minus the number of entries $c_i=-a$, modulo two.

With $c=0$, constancy forces each class length to be even, and the converse follows by pairing. For general $c$, the three counts in each class must have the same parity and so must all be even. This is sufficient, since the parity is then determined by the zero-functional positions alone. When $k=0$ all positions are of this last kind.

The number of strings of length $2m$ with all three counts even is

$$
\frac18\sum_{\epsilon_i=\pm1}(\epsilon_0+\epsilon_1+\epsilon_2)^{2m}
=\frac{3^{2m}+3}{4}.
$$

Multiply over the classes, allow $3^z$ choices elsewhere and divide by the $3^k$ representatives of each image. Both points are missing outside $\mathrm{im}(V)$. This proves the count.

Adding any word in $E$ permutes the three counts within each class and preserves every zero-functional coordinate. It therefore induces a period. Conversely a period must have first coordinate zero, since tripling a period with first coordinate one would make $t$ a period despite $0\in S$ and $t\notin S$. Its other coordinate lies in $\mathrm{im}(V)$, say $V\delta$. Translation of the zero word shows that all three counts of $\delta$ are even in each nonzero class. If $\delta_i\ne\delta_j$ in one class, set $c_i=c_j=\delta_j-\delta_i$ and all other entries to zero. In $c+\delta$ one entry moves from $\delta_i$ to $\delta_j$ and the second from $\delta_j$ to the third symbol. Two counts become odd. A fiber with one gap has become full, a contradiction. At a zero-functional position with $\delta_i\ne0$, compare the zero word and the word supported only there with value $\delta_i$. Their weight parities differ, yet after translation both have that coordinate nonzero and agree elsewhere. This also contradicts preservation of the missing point in each fiber. Thus $\delta\in E$. $\square$

Since $W\subseteq E$, aperiodicity is equivalent to $E=W$. In that case the indicators of the nonzero classes form a basis of all relations. The columns therefore split as a direct sum of independent single columns and minimally dependent blocks of even length. Conversely such blocks, oriented to have all-ones relations, give an aperiodic support missing $t$.

The nonzero classes span $W^\ast$, so $n\ge z+2k$ and $n\le2r'-z$. Each factor in (2) is at least $3^{m_j}$ with equality only for $m_j=1$. Under the missing-target assumption there is exactly one gap if and only if $n=2r$. Indeed one gap forces $r'=r$ and $3^{(n+z)/2-k}\le1$, forcing $z=0$ and $n=2r$. Conversely $n=2r$ forces $r'=r$, $z=0$ and exactly $k$ pairs, giving one gap.

**A periodic test.** In rank four use the six columns $e_1,-e_1-e_4,e_2,-e_2-e_4,e_3,-e_3+e_4$. The relations are $(a,a,b,b,a+b,a+b)$. Three classes and two independent relations give the period group $\{0\}\times\langle e_4\rangle$. The three gaps are exactly $t$ plus this subgroup.

## 3. A fixed Erdős–Straus row

Let $p\equiv1\pmod4$ be prime and $0<H<p$ with $H\equiv3\pmod4$. Put $x=(p+H)/4$ and $N=px$. We ask for $x<y<z$ in positive integers with $4/p=1/x+1/y+1/z$. Since $(N,H)=1$, we can use every prime factor of $N$, with multiplicity, as a position in the units modulo $H$. Write $S_0$ for the corresponding signed products.

**Exact test.** A row succeeds if and only if $-1\in S_0$. Indeed a hit is a positive rational product $\lambda\equiv-1\pmod H$ of those primes with net exponents bounded in absolute value by their multiplicities. It cannot equal one since $H>2$. Use the smaller of it and its reciprocal, so that $D=N\lambda$ is an integer divisor of $N^2$ with $0<D<N$. Both $D$ and $N^2/D$ are congruent to $-N$ modulo $H$. Hence

$$
y=\frac{N+D}{H},\qquad z=\frac{N+N^2/D}{H}
$$

are integers, with $y>N/H>x$ and $y<z$. The equation follows from $(Hy-N)(Hz-N)=N^2$. Conversely a solution has $Hy>N$ since $H/N=1/y+1/z$. Taking $D=Hy-N$ recovers the unique smaller product $D/N$. Several assignments of signs to repeated prime factors may yield that same product.

Take $B=\mathrm{Stab}(S_0)$ and form $Q=(\mathbb Z/H\mathbb Z)^\times/B$. In additive notation, remove the zero images from the factor list, leaving $n$ positions. Its support $S$ is aperiodic and $S_0$ is the full inverse image of $S$. If $Q$ is noncyclic and $|Q|\le4n+2$, Theorem 1 now applies. The row is empty **exactly when** the image of $-1$ equals the listed missing point.

There is a further restriction. Since $N\equiv(2x)^2\pmod H$, the sum of the positions lies in $2Q$, even after independent changes of sign. In case 1 its $w$ coordinate rules this out. In case 2 both $n$ and $m$ must be even. Case 3 already satisfies the restriction. A test on a single type requires its own lifting argument if the list of allowed products changes.

| $p$ | $H$ | $x$ | $B$ | Order of $Q$ | $n$ | Missing residues before quotient |
|---:|---:|---:|---|---:|---:|---|
| 39233 | 51 | 9821 | 1, 16 | 16 | 4 | 35, 50 |
| 12917 | 63 | 3245 | 1, 55 | 18 | 4 | 8, 62 |
| 47183641 | 171 | 11795953 | 1, 26, 64, 125, 134, 163 | 18 | 4 | 8, 37, 46, 107, 145, 170 |

All three rows are empty. For the middle one $x=5\cdot11\cdot59$ and $5\cdot11\equiv p\cdot59\equiv55\equiv-8\pmod{63}$. The subgroup $\{1,8\}$ identifies $55$ with $-1$. That projected hit cannot lift, since the actual missing residues are $8$ and $62$. For comparison, $p=1009,H=3$ gives six strictly increasing solutions, four with one denominator divisible by $p$ and two with two such denominators.

## 4. Related work and verification

We make no claim of priority. We credit the following related results and have written out the arguments above to specify the hypotheses and the part checked in Lean.

- [centl on signed products and the full stabilizer, §1](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/BINARY-R-KNESER-DEFECT.md) uses the factors of $px$ and the target $-1$ in a prime-shift setting. Its [index-six classification](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/FAB-KNESER-INDEX6-CLASSIFICATION.md) uses a cyclic quotient and a different list. Our classification concerns noncyclic quotients.
- [Tyler B. Hughes, Math Discoveries](https://github.com/mathdiscoveries/erdos-straus-type-ii/blob/2a501a4893cb000d659893df22f6b628ed680dea/README.md) describes a Lean proof of the fixed-shift split into two types and a signed prime-power criterion for Type II. [Hexagon 2612.00589v2, proof of Theorem 1.1](https://hexagonmath.org/pdf/2612.00589v2#page=3) uses a subgroup generated by frequent residues in an estimate over primes.
- [Lev, Theorem 2](https://arxiv.org/pdf/2110.01081#page=2) concerns zero-sum-free sequences with fewer than $2n$ ordinary subset sums. [Balandraud et al., Theorem 1.5](https://arxiv.org/pdf/1112.1929#page=3) treats a symmetric set of more than four distinct elements. Here repetitions matter, and the ordinary subset sum count can equal $2n$ or $2n+1$.
- The weight-parity criterion in Section 2 is classical. See H. N. Ward, *Divisible codes*, Arch. Math. 36 (1981), 485–494, as summarized by [S. Kurz](https://arxiv.org/abs/2311.01947). The shifted-fiber calculation and the proof of the full stabilizer are included separately.

[The finite group checks](../computations/check_groups.py) compare the three families with direct enumeration and also test (2). [The row checks](../computations/check_rows.py) compute the full stabilizer and separately scan all divisors of $N^2$. Both scripts use the Python standard library. Run them with Python 3.10 or newer without optimization.

The [companion Lean modules](../lean/README.md) prove growth bounds with explicit hypotheses and the parity equivalence for ternary homomorphisms. The case analysis, the gap count, the full stabilizer formula and the arithmetic application remain paper proofs. AI tools assisted the derivations, drafting, formalization and separate checks. These checks do not constitute external peer review.
