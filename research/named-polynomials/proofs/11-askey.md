# Generic groups in the Askey schemes

Here $n\ge1$ is fixed. The spectral variable is the argument in which the polynomial has degree $n$. In families written $R_n(x(x+s))$ or $W_n(x^2)$ this is $Y=x(x+s)$ or $Y=x^2$. A generic endpoint $N$ of a finite lattice means the rational continuation of its coefficients with $N$ a parameter. In the basic scheme the independent parameter is $q^{-N}$. Numerical values of an endpoint or of $q$ require separate treatment. The groups below are arithmetic groups over rational parameter fields.

**Specialization.** A monic polynomial over a characteristic-zero discrete valuation ring with separable reduction of the same degree has unramified splitting over the completion. Hensel lifting identifies the reduction group with a subgroup of the generic group on the same number of roots. Invertible affine changes and common scalars preserve the generic action. For several parameters one can first restrict to a family with nonzero discriminant: the finite étale splitting cover restricts to a union of covers with groups contained in the original monodromy group. A tabulated $q^a$ at $q=1+t$ means the binomial series $(1+t)^a$ over the rational function field in $a$. If the spectral argument in a limit is $b(t)+s(t)(X+O(t))$, the affine argument $b(t)+s(t)X$ gives the same coefficient limit. Evaluate the degree-$n$ polynomials at $n+1$ values with distinct reductions in the normalized spectral coordinate and invert the Vandermonde matrix, whose determinant remains a unit. For a quadratic lattice, use $n+1$ distinct values of its degree-two coordinate in this argument.

**Classical limits.** Ordinary $L_n$ has $S_n$ by Schur. Its splitting field is real, so adjoining $i$ preserves that group. The following coefficient limits give irreducibility and $S_n$ in the indicated coordinate.

- Jacobi: put $\alpha=0$, $\beta=B$, $x=1-2Z/B$ and let $B\to\infty$. In its terminating hypergeometric series $(n+B+1)_j/B^j\to1$, giving $L_n(Z)$.
- Hahn: its three upper parameters are $-n,n+\alpha+\beta+1,-X$ and the lower ones are $\alpha+1,-N$. Put $X=Nz$ and let $N\to\infty$. The quotient $(-Nz)_j/(-N)_j$ tends to $z^j$, giving Jacobi. For Krawtchouk take the terminating Gauss series with upper parameters $-n,-X$, lower parameter $-N$ and argument $1/p$. At $N=-1$, $X=-pZ$ and $p\to\infty$ this becomes $L_n(Z)$. The latter specialization is permitted for the rationally continued cutoff.
- Dual Hahn: write $s=\gamma+\delta+1$. The paired factors $(-x)_j(x+s)_j$ give $\prod_{l=0}^{j-1}(l(l+s)-Y)$, $Y=x(x+s)$. Set $\gamma=0$, $Y=NZ$ and let $N\to\infty$. Division by $(-N)_j$ yields $Z^j$, hence $L_n(Z)$. For Racah let $\beta\to\infty$: $(n+\alpha+\beta+1)_j/(\beta+\delta+1)_j\to1$. What remains is dual Hahn with $\alpha+1=-N$.
- Continuous dual Hahn: $(a+ix)_j(a-ix)_j=\prod_{l=0}^{j-1}((a+l)^2+Y)$ for $Y=x^2$. Set $a=0,b=1,c=B,Y=BZ$. Dividing by $(a+c)_j$ gives $Z^j$ in the limit, hence $L_n(Z)$. Sending the fourth Wilson parameter to infinity gives continuous dual Hahn by cancellation of the two rising factorials containing it.
- Continuous Hahn in $a+ix$ is Hahn under $-X=a+ix$, $\alpha=a+c-1$, $\beta=b+d-1$, $-N=a+d$. The coefficient parameters can be independently prescribed. For Meixner–Pollaczek put $2\lambda=1$, $z=e^{i\phi}$, $w=1-z^{-2}$ and $\lambda+ix=Z/w$. As $z\to1$ the terminating Gauss series reduces to $L_n(Z)$. All changes make sense over $\mathbb Q(i,z,\lambda)$.
- Meixner and Charlier have separate proofs in the discrete-family chapter. In particular their generic groups can serve as terminal groups in the basic scheme.

**Basic families with symmetric group.** Chapter 5 of Koekoek–Swarttouw gives coefficient limits at $q=1$. Specialization to each named target with group $S_n$ gives $S_n$ upstream, since the degree remains $n$. The section numbers identify the precise parameter change.

| Family | Limiting family | Section |
|:--|:--|:--|
| Askey–Wilson; $q$-Racah | Wilson; Racah | 5.1, 5.2 |
| Continuous dual $q$-Hahn; continuous $q$-Hahn | Continuous dual Hahn; continuous Hahn | 5.3, 5.4 |
| Big $q$-Jacobi; $q$-Hahn; dual $q$-Hahn | Jacobi; Hahn; dual Hahn | 5.5–5.7 |
| Al-Salam–Chihara; $q$-Meixner–Pollaczek | Meixner–Pollaczek | 5.8, 5.9 |
| Continuous $q$-Jacobi | Jacobi | 5.10 |
| Big $q$-Laguerre; little $q$-Jacobi | Laguerre; Jacobi | 5.11, 5.12 |
| $q$-Meixner | Meixner | 5.13 |
| Quantum, ordinary, affine and dual $q$-Krawtchouk | Krawtchouk | 5.14–5.17 |
| Continuous $q$-Laguerre; little $q$-Laguerre (Wall); $q$-Laguerre | Laguerre | 5.19–5.21 |
| Alternative $q$-Charlier; $q$-Charlier | Charlier | 5.22, 5.23 |
| Al-Salam–Carlitz I and II | Charlier | 5.24, 5.25 |

For angular forms one may first adjoin $i$ and angular multipliers. The limits through Jacobi, Laguerre or Meixner–Pollaczek give $S_n$ even after adjoining $i$. For the Charlier target, its splitting field over $\mathbb Q(a)$ embeds into $\mathbb Q((a))$ since its roots at $a=0$ are distinct rational integers. Its algebraic constant field is $\mathbb Q$; adjoining $i$ preserves the group.

**Continuous big $q$-Hermite.** In the monic coordinate $Y=2x$ its recurrence is
$$B_{j+1}=(Y-aq^j)B_j-(1-q^j)B_{j-1},\qquad B_0=1,\quad B_1=Y-a.$$
Set $q=1-\lambda t^2$, $a=1/(\lambda t)$ and $Y=a-t(Z-\lambda)$. Divide $B_j$ by $(-t)^j$. Since $(aq^j-a)/t\to-j$ and $(1-q^j)/t^2\to j\lambda$, this gives the monic Charlier recurrence. Thus the group over $\mathbb Q(q,a)$ is $S_n$.

**Intrinsic pairings.** Continuous and both discrete $q$-Hermite polynomials have parity $n$. Their limits in §§5.26, 5.28 and 5.29 give the physicists’ $H_n$ with rational scaling after a local change of parameter. In §5.26 use $(1-q)/2=t^2$. In §§5.28–5.29 use $1-q^2=t^2$ and $q=(1-t^2)^{1/2}$. After removing $x$ in odd degree the group contains $W_{\lfloor n/2\rfloor}$ and is contained in that group by parity. For continuous $q$-ultraspherical (Rogers) polynomials, §5.10.1 with $\beta=q^\lambda$ specializes to generic Gegenbauer, with the same conclusion. Every positive-degree residual here is irreducible.

For Stieltjes–Wigert write the polynomial, up to a scalar, as $\sum_{j=0}^n{n\brack j}_q(-1)^jq^{j^2}x^j$. Substitution $x=q^{-n}Z$ gives coefficients $a_{n-j}=(-1)^n a_j$. In odd degree $Z=1$ is forced. The other roots occur in reciprocal pairs. Indeed $Z=-1$ never vanishes identically, as evaluation at $0<q<1$ shows. The limit of §5.27 at $q=1-2t^2$ uses an affine coordinate centered within $O(t^2)$ of $x=1$, with scale of order $t$ and rational leading coefficient. Its reduction, up to scalar, is $H_n$ with a rational affine rescaling. The forced root $x=q^{-n}$ tends to zero in this coordinate. After its removal in odd degree the specialization gives $W_{\lfloor n/2\rfloor}$. In even degree $Z=1$ is not a generic root, since reduction would give the non-root 0 of $H_n$. Thus reciprocity supplies the matching upper bound. The Rogers–Szegő polynomial $\sum_j {n\brack j}_q X^j$ is the same family under $q\mapsto q^{-1}$ and $X=-q^n x$ by inversion of Gaussian binomials. Its forced odd-degree root is $-1$.

Sources: R. Koekoek and R. F. Swarttouw, [formulas in chapters 1–5](https://arxiv.org/abs/math/9602214) and [individual limits in chapter 5](https://fa.ewi.tudelft.nl/~koekoek/askey/ch5/ch5.html). NIST [DLMF §18.19](https://dlmf.nist.gov/18.19) and [§18.26](https://dlmf.nist.gov/18.26). Schur’s [ordinary Laguerre result](https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0165/LOG_0009.pdf).

**Routh–Romanovski polynomials.** Use the DLMF normalization $i^{-n}P_n^{(-N-1+i\nu,-N-1-i\nu)}(iX)$ with independent $N,\nu$. Jacobi reflection and conjugation fix this expression, so its coefficients lie in $\mathbb Q(N,\nu)$. After adjoining $i$, the two Jacobi parameters are independent by an invertible affine change, and multiplying $X$ by $i$ preserves the permutation action. The earlier Laguerre specialization gives $S_n$ even over the constant field $\mathbb Q(i)$ because the Laguerre splitting field is real. The same upper bound over the smaller field gives equality. [DLMF §18.3](https://dlmf.nist.gov/18.3).
