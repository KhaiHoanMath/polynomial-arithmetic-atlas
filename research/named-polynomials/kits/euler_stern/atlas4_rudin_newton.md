# Rudin–Shapiro polynomials

Let $P_0=Q_0=1$, $P_{k+1}=P_k+X^{2^k}Q_k$, $Q_{k+1}=P_k-X^{2^k}Q_k$. Both have degree $2^k-1$. Induction gives $Q_k(X)=(-1)^kX^{2^k-1}P_k(-1/X)$. Hence their irreducible factor degrees and splitting fields coincide. At every odd level $P_k$ has the root $-1$ and $Q_k$ the root $1$. At even levels neither has either root. This follows by substituting $\pm1$ into the recurrence. Brillhart–Lomont–Morton rule out all other roots of unity. [Cyclotomic properties](https://doi.org/10.1515/crll.1976.288.37)

## The complete local factor degrees at two

For $k=2m\ge2$, the polynomial $P_k$ has exactly $m$ irreducible factors over $\mathbb Q_2$, of degrees $3,12,\ldots,3\cdot4^{m-1}$. For $k=2m+1\ge3$, the only rational linear factor of $P_k$ is $X+1$. Its complement has exactly $m$ irreducible factors over $\mathbb Q_2$, of degrees $6,24,\ldots,6\cdot4^{m-1}$. The corresponding statement holds for $Q_k$ with the factor $X-1$ in odd levels. In particular every rational factor degree of a residual polynomial is a subset sum of the indicated numbers. One irreducible rational factor has degree at least the largest indicated number. These local calculations also prove that all four sequences of residual polynomials are separable.

Write $Y=X-1$. The exact lower Newton vertices for $P_{2m}(1+Y)$ are $(4^j-1,m-j)$, $0\le j\le m$. Those for $P_{2m+1}(1+Y)/(Y+2)$ are $(2(4^j-1),m-j)$. At a side of height one and width $d$, every root it represents has 2-adic valuation $1/d$ and there are exactly $d$ such roots. The ramification index of a root field is divisible by $d$. Hence the side supplies exactly one irreducible degree-$d$ factor. Different sides give disjoint irreducible factors.

**Proof of the polygons.** For $0<t<1$ let $v_t(\sum c_jY^j)=\min_j(v_2(c_j)+jt)$ denote the Gauss valuation. A rational substitution sending $Y$ to $-(Y+2)/(1+Y)$ preserves $v_t$ because the new variable has the same valuation $t$ and the substitution is an involution. The preceding reciprocal formula therefore gives $v_t(P_k(1+Y))=v_t(Q_k(1+Y))$. The linear divisors at odd levels each have valuation $t$. We need the two envelopes
$$
 h_m(t)=\min_{0\le j\le m}\{m-j+(4^j-1)t\},
 \qquad b_m(t)=h_m(2t).
$$
We show that $v_t(P_{2m})=h_m(t)$ and $v_t(P_{2m+1}/(X+1))=b_m(t)$ for $0<t<1$, always evaluating at $X=1+Y$. The case $m=0$ starts with $P_0=1$ and $P_1/(X+1)=1$. The recurrence gives
$$
 P_{k+2}=2P_k+(X^{2^{k+1}}-1)Q_{k+1}.
$$
Whenever $L$ is a positive power of two, the coefficients of $(1+Y)^L-1$ below degree $L$ are even and its leading term has coefficient one. Thus its valuation is $Lt$ for $0<t<1/L$ and at least one for $t\ge1/L$. The same conclusion at $t=1/L$ is equality.

First go from $2m-2,2m-1$ to $2m$ and put $M=4^{m-1}$. The exponent of $X$ in the last displayed recurrence is $2M$. For $0<t\le1/(2M)$, the last vertices of both earlier polygons are active, so the summands in the recurrence have valuations $1+(M-1)t$ and $(4M-1)t$. Their minimum switches at $t=1/(3M)$. For $1/(2M)\le t<1$ the second summand has valuation at least $1+t+b_{m-1}(t)>1+h_{m-1}(t)$ by monotonicity of $h_{m-1}$. The first summand therefore determines the valuation there. This gives the required envelope $h_m(t)$. At an isolated equality point use continuity of both piecewise linear functions.

Next go from $2m-1,2m$ to $2m+1$ and divide by $X+1$. The two summands have valuations
$$
 1+b_{m-1}(t),\qquad v_t(X^{4M}-1)-t+h_m(t).
$$
For $0<t\le1/(4M)$ both earlier envelopes use their last vertices, and the two values are $1+2(M-1)t$ and $(8M-2)t$. The switch occurs at $t=1/(6M)$. For $1/(4M)\le t<1$, the second summand instead has valuation at least $1-t+h_m(t)>1+b_{m-1}(t)$. For the strict inequality compare the $j=0$ line in $h_m$ with $t+(m-1)$ and compare each $j\ge1$ line with the line of index $j-1$ in $t+b_{m-1}$. Thus the first summand determines the envelope elsewhere, giving $b_m(t)$. Again continuity settles the switch.

For $t$ close to zero each envelope is given by its leading term, while for $t$ close to one it is given by the constant term. This recovers all Newton sides from valuations on $0<t<1$. It also shows that the removed linear factors in odd levels are simple, since their residual evaluated at $Y=-2$ or $Y=0$ is nonzero by the unique constant-term minimum. This completes the proof.

## The exceptional group in level three

At $k=3$,
$$
 P_3(X)/(X+1)=(X^3-X^2+X)^2+1.
$$
Put $g=X^3-X^2+X$, $K=\mathbb Q(i)$. Both $g-i$ and $g+i$ are irreducible over $K$. Indeed, at the inert prime $3$, write $x=a+bi$ in $\mathbb F_9$. Then $g(x)=2a-a^2+b^2-2ab\,i$. To attain imaginary part $\pm1$ both $a$ and $b$ must be nonzero, but then the real part is $2a\ne0$. The cubics have no root in the residue field.

Their discriminants are $24+14i$ and $24-14i$, each of norm $4\cdot193$, a nonsquare rational number. Each cubic therefore has group $S_3$ over $K$. The product of the discriminants is also nonsquare in $K$, so their quadratic subfields are distinct. Their intersection is Galois over $K$. A nonidentity common quotient of two copies of $S_3$ must be $C_2$ or $S_3$, both of which would force a common quadratic subfield. Thus the two splitting fields intersect in $K$ and the compositum has degree 36 over $K$. Over $\mathbb Q$ the degree is 72, so the group is the full $S_3\wr C_2$ on two blocks of three roots. The polynomial is irreducible since any one of its roots generates $i$ or $-i$ by application of $g$, and has degree three over $K$.

For $k=2,4,5,6,7,8,9$ the group on the residual is $S_d$, $d=2^k-1$ for even $k$ and $d=2^k-2$ for odd $k$. In particular the degree-510 member at $k=9$ has a 510-cycle at $1289$, a 509-cycle at $1627$, and a Frobenius power that is one transposition at $151$. The three conditions prove it has the full symmetric group. The two polynomials at each level have the same splitting fields by the rational reciprocal transformation. The degree-6 calculation shows why a family-wide full symmetric answer requires exceptions.

At $k=10$, the degree-1023 residual (the full polynomial in this even level) has $S_{1023}$, witnessed by primes $3079$ (irreducible), $4789$ (degrees $1,1022$) and $71$ (degrees $2,3,11,15,17,975$). The factor-degree verifier recovers the asserted degrees using Frobenius powers and greatest common divisors.
