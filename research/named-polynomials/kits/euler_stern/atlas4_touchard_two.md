# Every Touchard polynomial at two

Let $T_n(X)=\sum_k{n\brace k}X^k$ and $Q_n=T_n/X$ for $n\ge1$. Write $N=2n-1$. For every $n\ge2$, $Q_n$ is square-free modulo two. For each $d>1$ dividing $N$, define $h_d=\min\{j\ge1:2^j\equiv\pm1\pmod d\}$. The reduction has exactly $\varphi(d)/(2h_d)$ irreducible factors of degree $h_d$ contributed by each order $d$. Its splitting field is $\mathbb F_{2^{h_N}}$. In particular
$$
 Q_n\text{ is irreducible over }\mathbb F_2
 \quad\Longleftrightarrow\quad
 N=p\text{ is prime and }\langle2,-1\rangle=(\mathbb Z/p\mathbb Z)^\times .
$$
Every such $Q_n$ is irreducible over $\mathbb Q$. This includes every index $n=q+1$ with $q$ and $2q+1$ both odd primes: for $2q+1>3$, the order of $2$ modulo that prime is $q$ or $2q$. The general problem of infinitude of the indicated primes is not needed for this criterion.

**Proof.** In characteristic two the operator $X(D+1)$ taking $T_n$ to $T_{n+1}$ satisfies $[X(D+1)]^2=X(D+1)+X^2$ as an operator on this polynomial ring: applying it twice to a polynomial $h$ gives $X(h'+h)+X^2(h''+h)$, and $h''=0$. Thus
$$
 T_{n+2}=T_{n+1}+X^2T_n\pmod2.
$$
This is the characteristic-two case of Touchard's polynomial congruence. Put $v=1+u$ and $X=uv$ in $\mathbb F_2[u]$. The two roots of the characteristic equation for the recurrence are $u^2,v^2$, because their sum is one and product is $X^2$. Initial values $T_0=1,T_1=X$ identify the solution as $T_n=v u^{2n}+u v^{2n}$. Therefore $Q_n=u^{2n-1}+v^{2n-1}$. The nontrivial $N$-th roots of unity $z=u/v$ give precisely the possible values
$$
 X=\frac z{(1+z)^2}.
$$
Two such $z$ give the same $X$ exactly when they are equal or reciprocals, since $u,v$ are the two roots of $t^2+t+X=0$. Inversion fixes none of the nontrivial roots, so these give exactly $(N-1)/2=n-1$ distinct roots, the whole degree. Frobenius raises $z$ to its square. On inversion pairs of primitives of order $d$ its orbit length is exactly $h_d$, proving the factor formula and the splitting-field assertion ($d=N$ occurs and every $h_d$ divides $h_N$). For irreducibility there must be just one order $d>1$, hence $N$ must be prime. The single-orbit condition at that prime is the asserted generator condition. [Touchard congruence](https://ajc.maths.uq.edu.au/pdf/89/ajc_v89_p116.pdf)

**The rational discriminant.** Square-free reduction means $2$ is unramified in the splitting field and the factor degrees determine the Frobenius permutation. Label inversion pairs by $j=1,\ldots,m$, $m=n-1$, representing $\{j,-j\}$ modulo $2m+1$. Doubling lists the even representatives increasingly, and then the odd representatives decreasingly. If $m=2r$, this permutation has $r(r+1)/2$ cross inversions and $r(r-1)/2$ inversions within the odd entries, totaling $r^2$. For $m=2r+1$ the counts are both $r(r+1)/2$. Thus it is odd exactly at $n\equiv3\pmod4$. The square root of the discriminant transforms by the sign character. Since an odd integral discriminant is $1$ modulo four and its square root defines either the split or unramified quadratic extension at two, the exact congruence is
$$
 \operatorname{disc}(Q_n)\equiv
 \begin{cases}
 5\pmod8,&n\equiv3\pmod4,\\
 1\pmod8,&n\not\equiv3\pmod4.
 \end{cases}
$$
It also holds for $\operatorname{disc}(T_n)$ because $T_n=XQ_n$ and $Q_n(0)=1$. In particular the rational group contains an odd permutation in every index $n\equiv3\pmod4$. [Initial discriminants](https://oeis.org/A139000)

**Connection with ordinary Euler polynomials.** The even-index Euler calculation in the accompanying notes gives $E_{2n}(t)/(t(t-1))\equiv(t+1)^{2n-1}+t^{2n-1}\pmod2$. The formula for $Q_n$ with $u=t$, $v=t+1$ therefore identifies
$$
 E_{2n}(t)/(t(t-1))\equiv Q_n\bigl(t(t+1)\bigr)\pmod2 .
$$
In particular the same splitting calculation describes the Frobenius action on the reflection pairs of the Euler residual, including the sign formula at the end of the previous paragraph.

**One beyond prime powers.** The cyclic-partition argument in the main notes gives $T_{p^a}(X)\equiv L(X)=\sum_{i=0}^a X^{p^i}\pmod p$. Since $Q_{p^a+1}=T_{p^a}'+T_{p^a}$, its reduction is $1+L$. The zeros form the trace-$-1$ affine hyperplane of $\mathbb F_{p^{a+1}}$, and the derivative equals one. Put $h=a+1$. The full splitting field is $\mathbb F_{p^h}$ for every $a\ge1$. For $h\ge3$ its $p^{h-1}$ elements cannot lie in a proper subfield. For $h=2$ and odd $p$, only one base-field point has trace $-1$, and for $p=2$ there are none. For $d\mid h$ the number of roots in $\mathbb F_{p^d}$ equals $p^{d-1}$ if $p\nmid h/d$ and zero otherwise. Möbius inversion gives the exact number of degree-$d$ factors. The reduction is irreducible only at $(p,a)=(2,1)$, because otherwise $p^a$ exceeds $a+1$.
