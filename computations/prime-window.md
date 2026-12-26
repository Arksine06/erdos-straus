# A prime regression case for a finite search

A fixed loop can miss every candidate even when many solutions have its chosen first denominator. The [checker](prime_window.py) verifies a 794-digit prime, a million unsuccessful trials and **at least 284 distinct strictly increasing solutions** of the same equation. This is a test of one program at one revision. It gives no counterexample to the Erdős–Straus conjecture.

## Scope and prior report

The reference is Obrian Mc Kenzie (Auro Zera), [`erdos_straus_zera` in `simple_proof.py`, lines 1–52](https://github.com/Suro-One/auro-zera_Erdos-Straus_proof/blob/2ee8a7ea72f92a599ef19a90b98e74a1dfef8360/simple_proof.py#L1-L52). The [same listing in the README](https://github.com/Suro-One/auro-zera_Erdos-Straus_proof/blob/2ee8a7ea72f92a599ef19a90b98e74a1dfef8360/README.md#L41-L92) fixes the loop endpoints and fallback. [cktang88 had already reported a failure on the composite $165199609=12853^2$](https://github.com/Suro-One/auro-zera_Erdos-Straus_proof/issues/2). The example here adds a certified prime and explicit solutions. We make no priority or minimality claim. We reimplement the arithmetic below without importing or executing third-party code. Other routines and revisions are outside this test.

## Reproduce the result

Run from the repository root with Python 3.12. Only the standard library is needed.

~~~sh
python -B computations/prime_window.py
python -B computations/prime_window.py --csv > triples.csv
~~~

The first command prints the full prime and a summary. The second emits all 284 triples in numeric lexicographic order. The SHA-256 of the ASCII text with LF line endings, header `x,y,z` and a final newline is
`5265ed330365f74aa84a0de052353e52e1a7932ec8c64fafb7e6b65459f10205`.
A shell that changes the encoding or line endings can change the hash of the redirected file.

## Construct and certify the input

Let $M=\operatorname{lcm}(1,\ldots,512)$, let $Q$ be the product of all primes in $(512,1300]$, and put $H_0=4004087$. Each modular reduction below takes the least nonnegative residue. Set

$$
A=1+MQ(Q^{-1}\bmod M),\qquad B=M^2Q,
$$

$$
p=A+B\left(((-1-A)B^{-1}\bmod H_0)+9046H_0\right).
$$

The checker verifies $p\equiv1\pmod{840}$, $H_0\mid p+1$ and the following certificate. The fully factored part $F=(M/512)Q$ divides $p-1$ and satisfies $F^2>p$. For each of its 210 distinct prime factors $q$, some $a$ among $2,3,4,5$ satisfies

$$
a^{p-1}\equiv1\pmod p,\qquad
\gcd(a^{(p-1)/q}-1,p)=1.
$$

For any prime $r\mid p$, the order of this $a$ modulo $r$ divides $p-1$ and does not divide $(p-1)/q$. Its $q$-part therefore contains the full $q$-part of $p-1$. Since the order divides $r-1$, we obtain $F\mid r-1$ by combining all the prime powers. Every prime factor of $p$ exceeds $\sqrt p$, proving primality. Splitting the list of factors recursively in `certified_prime` merely shares modular exponentiations.

## Why the loop misses

The input takes the general branch. Put $x_0=(p+3)/4$. In each of the 1000 rows set

$$
x=x_0+i,\quad 0\le i<1000,\qquad H=4x-p=3+4i,\qquad N=px.
$$

The second denominator is $y=\lceil N/H\rceil+j$ for **$1\le j\le1000$**. The ceiling itself is skipped. An integer third denominator requires $D=Hy-N$ to divide $Ny$. Multiplying by $H$ gives $D\mid N(D+N)$, hence $D\mid N^2$. In all million cells the checker verifies $0<D<p$ and $D\nmid x^2$. Since $p$ is prime and $N=px$, this rules out every hit.

The fallback returns $(t,pt,p^2t)$ with $t=(p+1)/2$. Its reciprocal sum is

$$
\frac{2(p^2+p+1)}{p^2(p+1)}<\frac4p.
$$

## Recovering solutions outside the window

For a fixed row the identity $(Hy-N)(Hz-N)=N^2$ suggests a partial divisor search. Write $x=sr$ where $s$ contains all powers of the primes below two million dividing $x$. We leave $r$ intact. Try $D=a r^i p^j<N$ with $a\mid s^2$, $0\le i\le2$ and $0\le j\le1$. Keep integral values

$$
y=(N+D)/H,\qquad z=(N+N^2/D)/H.
$$

Each retained triple is checked independently by strict order and $4xyz=p(xy+xz+yz)$. Exactly 44 of the tested first denominators yield triples by this procedure, all with $y>\lceil N/H\rceil+1000$. There are 181 with one multiple of $p$ and 101 with two.

Two more first denominators lie beyond the original 1000 rows. With $b=(p+1)/H_0$, $c=(p+H_0)/4$ and $d=(H_0+1)/4$, check $(c,cb,pcb)$ and $(db,pd,pdb)$. Their values of $4x-p$ are $H_0$ and $b+1$. Deduplicating full triples gives 182 of Type I and 102 of Type II. The partial factorization and the restricted first denominators give a lower bound only. This finite computation is independent of the [Type II counting proof](../papers/type-ii.md).
