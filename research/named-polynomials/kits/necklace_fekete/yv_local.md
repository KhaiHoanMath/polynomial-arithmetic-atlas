# Complete factor-degree profiles at 2 for the Yablonskii–Vorob’ev residual

Use $D=n(n+1)/2$, $m=2n+1$, $\epsilon=D\bmod3$, and the scaled normalization $U_n(t)=t^\epsilon V_n(t^3)$ obtained from $Q_n$ by $u^3=4$, $U_n(t)=u^{-D}Q_n(ut)$. The accompanying proof identifies $\overline U_n(x^4+x)$ with the odd division polynomial $\psi_m(x)$ of $E:y^2+y=x^3$ over $\mathbb F_2$. The bars denote reduction modulo two. Both reductions are separable. The following deduction gives the exact factor degrees at this prime, as well as the entire unramified local splitting group of the folded polynomial $R_n(Y)=4^{\lfloor D/3\rfloor}V_n(Y/4)$.

For each $h\ge1$, write $N_h(P)$ for the number of roots of $P$ in $\mathbb F_{2^h}$ and $g=\gcd(m,3)$. Define two functions $S_h,T_h$ of odd positive integers as follows. When $h$ is odd let $a=(-2)^{(h-1)/2}$ and $b=2^h+1$. Then

$$S_h(s)=4\gcd(s,b)+2\gcd(s,b-2a)+2\gcd(s,b+2a),\qquad T_h(s)=3S_h(s).$$

When $h$ is even let $a=(-2)^{h/2}$ and $b=a^2+1$. Then

$$S_h(s)=\gcd(s,a-1)^2+\gcd(s,a+1)^2+6\gcd(s,b),$$
$$T_h(s)=S_h(s)+8\gcd(s,b-a)+8\gcd(s,b+a).$$

**Proposition.** The required counts are

$$N_h(\overline U_n)=\frac{S_h(m)-8}{8},\qquad N_h(\overline V_n)=\frac{T_h(m)-T_h(g)}{24}.$$

For either polynomial $P$, the number of irreducible factors of degree $h$ over $\mathbb F_2$ is $h^{-1}\sum_{j\mid h}\mu(h/j)N_j(P)$. If $k$ is the least positive exponent with $2^k\equiv\pm1\pmod m$ (take $m>1$), only divisors of $2k$ need be tested. The group of $R_n$ over $\mathbb Q_2$ is cyclic of order equal to the least common multiple of the degrees occurring for $\overline V_n$. For example, $n=4$ gives $m=9$, $\overline V_4$ irreducible of degree 3 and consequently a cyclic cubic local splitting field. The rational irreducibility and group at arbitrary index are separate questions.

**Proof.** Write $\pi$ for the 2-Frobenius endomorphism. The curve has three rational points over $\mathbb F_2$, so $\pi^2=[-2]$. The following 24 automorphisms fix its identity:

$$\gamma_{\lambda,A,B}(x,y)=(\lambda x+A,\; y+\lambda A^2x+B),\qquad \lambda\in\mathbb F_4^\times,\ A,B\in\mathbb F_4,\ B^2+B=A^3.$$

Substitution in the cubic verifies the formula. The maps form a group $\Gamma$, as composition shows. The eight maps with $\lambda=1$ form a subgroup $H$. Frobenius normalizes both. The polynomial $t=x^4+x$ is invariant under $H$, and $\gamma$ sends it to $\lambda t$. Each nonzero odd-torsion $x$-coordinate has two lifts $P,-P$, which are distinct. Every fiber of $x^4+x$ has four distinct geometric points, permuted by the translations $x\mapsto x+A$ with $A\in\mathbb F_4$. The division-polynomial identity therefore identifies the roots of $\overline U_n$ with the free $H$-orbits on $E[m]\setminus\{O\}$. The roots with $t=0$ correspond precisely to $E[m]\cap E[3]\setminus\{O\}$ by $\psi_3=x^4+x$. Since each nonzero $t^3$ has three possible $t$-values related by $\lambda$, the roots of $\overline V_n$ are the free $\Gamma$-orbits on $E[m]\setminus E[g]$.

A Frobenius-fixed free orbit has exactly one solution of $\pi^h P=\gamma P$ for the group element $\gamma$ when $P$ is fixed in that orbit. The number of such orbits is therefore the sum over $\gamma$ of the numbers of solutions, divided by the group size. Let $M_h(s,\gamma)=|\ker(\pi^h-\gamma)\cap E[s]|$ for odd $s$. We compute $S_h(s)=\sum_{\gamma\in H}M_h(s,\gamma)$ and $T_h(s)=\sum_{\gamma\in\Gamma}M_h(s,\gamma)$. Removing $O$ or $E[g]$ then gives the displayed formulas.

For even $h$, $\pi^h=[a]$. The elements of $H$ are $\pm1$ and six automorphisms of order four, since every noncentral map with $\lambda=1$ squares to $-1$. Their traces on the Tate module are respectively $2,-2$ and $0$. The sixteen remaining maps have cube equal to $\pm1$, with eight of order 3 and eight of order 6 by pairing $\gamma$ and $-\gamma$. Their traces are $-1$ or $1$. A noncentral $\gamma$ gives $M_h(s,\gamma)=\gcd(s,a^2-a\operatorname{tr}(\gamma)+1)$. Indeed, for odd primes $\ell$ its matrix is nonscalar modulo $\ell$ when the characteristic polynomial discriminant ($-4$ or $-3$) is prime to $\ell$. For $\ell=3$ and an order-three element, $\det(1-\gamma)=3$, so $\gamma$ cannot be the identity modulo 3. The trace excludes the other scalar possibilities. Apply the same argument to $-\gamma$ for order 6. Hence $aI-\gamma$ has some entry that is a unit modulo $\ell$, and its kernel size on $(\mathbb Z/\ell^e)^2$ is the gcd of its determinant with $\ell^e$ by Smith normal form. For $\gamma=\pm1$ the kernel size is $\gcd(s,a\mp1)^2$. Summing proves the even case.

For odd $h$, $\pi^h=[a]\pi$. Put $\beta=\gamma^{-1}\pi$. Its norm is 2. The endomorphism $1-\beta$ is separable and has degree $3-\operatorname{tr}(\beta)$, so one can find the trace by counting geometric solutions of $\pi P=\gamma P$. Besides $O$, such points have $x^2=\lambda x+A$ and $x^3=\lambda A^2x+B$. Eliminating $x^3$ gives

$$(\lambda^2+A+\lambda A^2)x=B+\lambda A.$$

For each $\lambda$, if $A=0$ or $A=\lambda^2$, each admissible $B$ gives exactly one $x$ and hence two affine points, giving trace zero. If $A=\lambda^2z$ with $z^2+z+1=0$, the coefficient of $x$ vanishes: one admissible $B=\lambda A$ gives both roots of the first quadratic and trace $-2$. The other gives none and trace $2$. Thus for each $\lambda$ the trace multiplicities at $0,2,-2$ are $4,2,2$. The discriminant of the characteristic polynomial of $\beta$ is $-8$ or $-4$, prime to every odd $\ell$. The same Smith argument applied to $a\beta-I$ gives $M_h(s,\gamma)=\gcd(s,2^h+1-a\operatorname{tr}\beta)$. This proves the odd case. The bound on degrees follows from $\pi^{2k}=[(-2)^k]=\pm1$ on $E[m]$, and the local field assertion follows from separable reduction and Hensel lifting. ∎

The accompanying Python checker computes the counts by these gcd formulas. Its optional finite check regenerates both reductions by their recurrence, factors them over $\mathbb F_2$, and compares all factors and point counts through chosen bounds. The factor and local-group formulas above hold for every index.
