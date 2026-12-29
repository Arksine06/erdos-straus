# Which residues can the divisors actually reach?

Arksine · Research note

At $p=61\,388\,209$ and $x=15\,347\,061$, the prime factors of $px$ generate the entire unit group modulo $35$. Yet no solution for $4/p$ starts with this $x$. The obstruction is that the factor $3$ occurs only twice. We explain this example and give a related test that keeps track of the exact power of $2$ available in a row.

## 1. A divisor test with a budget for each prime

Throughout, $p\equiv1\pmod{24}$ is prime, $H=4x-p$ lies between $0$ and $p$ exclusively, and $N=px$. We ask for integers $x<y<z$ with $4/p=1/x+1/y+1/z$. We use the [row criterion and type conventions](paired-solutions.md). In particular, $H\equiv3\pmod4$ and $\gcd(N,H)=1$.

A row has a solution exactly when two positive divisors $s,t$ of $N$ satisfy

$$
s+t\equiv0\pmod H.
$$

Indeed, given the index $u$ in (1) of the companion note, reduce $u/N=s/t$. Then $s<t$, and $u\mid N^2$ bounds each prime exponent in $u/N$ between the negative and positive of its exponent in $N$. Hence $s,t\mid N$, and reducing modulo $H$ gives the claim. Conversely, equal divisors are impossible since $H$ is odd and exceeds one. Order them as $s<t$ and use $u=Ns/t$, whose complement is $Nt/s$.

Equivalently, list the prime factors of $N$ **with multiplicity**. Assign each occurrence an exponent from $\{-1,0,1\}$ and multiply the resulting units modulo $H$. The row has a solution exactly when the product can be $-1$. This formulation of the divisor test has antecedents in [Dahan, §2](https://arxiv.org/html/2608.24035v2#S2) and [CENTL's two-target formulation](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/ES-TWO-TARGET-SIGNED-BOX-EQUIVALENCE.md#L11-L96).

For example, if the divisors of $N$ occupy **strictly more than half** the unit classes, their residues must meet their negatives. At $p=73,H=3,x=19$ the occupied classes consist only of $1$, exactly half the group. This row is empty.

## 2. Two intervals of exponents

Write $\chi$ for the Jacobi symbol modulo $H$. Since $\chi(-1)=-1$ and $p\equiv4x\pmod H$, a solution requires at least one prime factor $q$ of $x$ with $\chi(q)=-1$. Otherwise all divisors of $N$ have positive sign.

Suppose $v=v_2(x)\ge1$. Then $H\equiv7\pmod8$, so $\chi(2)=1$. For an odd prime $q\mid x$, consider

$$
2^i q\equiv-1\pmod H. \tag{1}
$$

Negative exponents denote modular inverses.

**Proposition 1.** A solution of (1) with $-v\le i\le v$ gives Type II. A solution with $2\le i\le2v+2$ gives Type I. When $x=2^vq$ with $\chi(q)=-1$, each interval is also necessary for its respective type. This necessity continues to hold if $x$ has additional odd prime factors all congruent to $1$ modulo $H$.

**Proof.** In the first interval $b=xq2^i$ is an integer dividing $x^2$ with $b\equiv-x\pmod H$. Equality $b=x$ is impossible, and if $b>x$ we replace it by $x^2/b$, which has the same residue. This gives Type II by (2) of the companion note.

In the second interval $e=2^{i-2}q\mid x^2$ and $4e\equiv-1\pmod H$. Then $a=x^2/e\equiv-4x^2\equiv-px\pmod H$ gives Type I.

For necessity in the specified family, a Type I solution gives $e=x^2/a$ with $4e\equiv-1$. Its sign forces the exponent of $q$ in $e$ to be exactly one, and the exponent of $2$ ranges from $0$ to $2v$. For Type II, $b/x\equiv-1$ forces the exponent of $q$ in the ratio to be $1$ or $-1$. Inverting if needed gives exponent $1$ while keeping the exponent of $2$ between $-v$ and $v$. The extra factors have residue $1$ throughout.

**Consequence.** Suppose $d=\operatorname{ord}_H(2)=\varphi(H)/2$. Then $\langle2\rangle$ is the kernel of $\chi$ and every negative class belongs to $-\langle2\rangle$. If $d\le3v+3$, a row has a solution exactly when $x$ has a prime factor of negative sign. Indeed, the union of the two intervals covers $[-v,2v+2]$ without gaps. If $d\le2v+1$, each interval alone covers all exponents modulo $d$, so any such factor gives both types.

For $H=7$ the order is $3$, so the stronger conclusion applies. For $H=15$ the order is $4$ and $v=1$ need not give both types. For instance, $p=313$ gives $x=82=2\cdot41$. Taking $e=41$ works for Type I. The divisors of $82^2$ below $82$ are $1,2,4,41$, none congruent to $-82$ modulo $15$. For $H=3$ one can argue separately. A prime $q\mid x$ congruent to $-1$ gives Type I with $e=q$ and Type II with $b=x/q$.

The small moduli have been studied previously. See [CENTL on Jacobi saturation](https://github.com/nightwarelabz/centl/blob/6cb70242a392e8589779323e6df76f9f0e3c06a0/research/erdos-straus/JACOBI-SATURATION.md#L15-L56) and [Dahan, Theorem 2.9](https://arxiv.org/pdf/2611.08717v1#page=14). The intervals here depend on $v_2(x)$.

## 3. A missing half-turn

Suppose the unit group modulo $H$ splits as

$$
(\mathbb Z/H\mathbb Z)^\times=\langle-1\rangle\times\langle r\rangle,\qquad \operatorname{ord}_H(r)=2L,
$$

where $L$ is positive and even. Each occurrence in the factor list of $N$ has a unique expression $(-1)^s r^i$ with $s\in\{0,1\}$ and $i$ taken modulo $2L$. In this section **negative** means $s=1$ in this decomposition.

Set aside one occurrence of $r^L$ and $k$ occurrences of $r$ or $r^{-1}$. All must come from the actual list. Call the remaining occurrences the remainder.

**Proposition 2.** Without a negative occurrence the row is empty. If there is a negative occurrence and $k\ge L/2$, the row has a solution. If there is a negative occurrence and $k=L/2-1$, the row is empty exactly when both conditions hold in the remainder.

1. Every negative occurrence has $i\equiv L/2\pmod L$.
2. Every positive occurrence has $i\equiv0\pmod L$.

**Proof.** We need an odd number of negative occurrences in the product and total exponent zero modulo $2L$. The reserved $r^L$ can correct the final multiple of $L$. Thus we can first work modulo $L$. The other reserved occurrences supply every integer from $-k$ through $k$.

If $k\ge L/2$, choose one negative occurrence and cancel its exponent. If $k=L/2-1$, the interval misses only the class $L/2$. Any negative occurrence outside this class can be used alone with the reserved factors. If all negatives have that class but a positive occurrence has nonzero exponent modulo $L$, append it to one negative and cancel the sum. In the remaining case, any odd number of negatives, in either direction, contributes exactly $L/2$ modulo $L$ and no positive in the remainder changes it. Cancellation is impossible.

## 4. The row modulo 35

For the opening example,

$$
H=35,\quad x=3^2\cdot29\cdot127\cdot463,\quad p\equiv29\pmod{35}.
$$

Take $r=3$. It has order $12$ and $-1$ is outside its subgroup, so the two factors give all $24$ units. In fact the prime factors of $x$ already generate this group. We have

$$
3^6\equiv29,\quad 127\equiv22\equiv-3^9,\quad
463\equiv8\equiv-3^3\pmod{35}.
$$

Reserve the factor $29$ from $x$ and both copies of $3$. Then $L=6$ and $k=2=L/2-1$. The remaining positive occurrence is $p$, of exponent $6$. The two negative occurrences have exponents $9$ and $3$, both congruent to $3$ modulo $6$. Proposition 2 rules out a solution on this row.

A different row works for the very same prime. At $H=47$ the triple

$$
(15\,347\,064,\ 20\,045\,327\,206\,264,\ 11\,756\,815\,949\,154\,654\,852)
$$

satisfies the equation by cross multiplication. The example separates generation of a group, attainment by actual divisors, and existence somewhere for the given input.

## Verification and provenance

The [Lean guide](../lean/README.md) identifies the divisor implications, exponent calculations and small-modulus statements checked in Lean. The general group argument, its application to the prime factor list and the conclusions about solutions here include paper steps. See the [source comparison](../REFERENCES.md) for related work. We make no claim of priority.
