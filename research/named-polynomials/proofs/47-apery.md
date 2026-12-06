# Apéry polynomial irreducibility and groups

## Apéry polynomials: two infinite irreducibility families and exact finite groups {#proof-apery--apery-polynomials-two-infinite-irreducibility-families-and-exact-finite-groups}

For $n\ge1$, define the two Apéry polynomial families
\[
 a_n(X)=\sum_{k=0}^n\binom nk^2\binom{n+k}{k}X^k,
 \qquad
 A_n(X)=\sum_{k=0}^n\binom nk^2\binom{n+k}{k}^2X^k.
\]
Their values at $X=1$ are the familiar Apéry numbers for $\zeta(2)$ and $\zeta(3)$, respectively. Zhi-Wei Sun recorded the conjectured irreducibility of every positive-degree member of each family on 21 March 2013 in OEIS A005258 and A005259. We retain both all-degree assertions as open. The results here settle explicit infinite subfamilies and a finite range; they do not settle those conjectures.

### Infinite irreducibility families {#proof-apery--infinite-irreducibility-families}

**Theorem.** Let $r\ge0$ and $n=(p-1)p^r$.

1. For every prime $p$, the polynomial $a_n$ is irreducible over $\mathbb Q_p$, hence over $\mathbb Q$.
2. If $p\equiv3\pmod4$, then $A_n$ is irreducible over $\mathbb Q_p$, hence over $\mathbb Q$.

**Coefficient valuations.** Write
\[
 u_k=\binom nk,\qquad v_k=\binom{n+k}{k}.
\]
In $\mathbb F_p[T]$, the identity $(1+T)^n=(1+T^{p^r})^{p-1}$ shows that $p\mid u_k$ if $p^r\nmid k$, while $u_{jp^r}\equiv\binom{p-1}{j}\equiv(-1)^j\pmod p$. If $k=jp^r$ with $1\le j\le p-1$, counting the multiples of each prime power in the three factorials gives
\[
 v_p(v_k)=\sum_{h\ge1}\left(\left\lfloor\frac{n+k}{p^h}\right\rfloor-
 \left\lfloor\frac n{p^h}\right\rfloor-\left\lfloor\frac k{p^h}\right\rfloor\right)=1:
\]
only $h=r+1$ contributes. In particular, for all $1\le k\le n$,
\[
 v_p(u_k^2v_k)\ge1,\qquad
 v_p(u_k^2v_k^2)\ge2,
\]
and the leading coefficients have valuations exactly $1$ and $2$, respectively. Both constant coefficients are $1$.

**Proof for $a_n$.** Its reciprocal $X^na_n(1/X)$ is monic; every nonleading coefficient is divisible by $p$, and its constant coefficient has valuation exactly $1$. It is Eisenstein at $p$.

**Proof for $A_n$.** Put $n=2e$ and $F(X)=X^nA_n(1/X)$. Its Newton polygon consists of the single edge from $(0,2)$ to $(2e,0)$. Thus every root has valuation $1/e$. The constant coefficient is $p^2c^2$ with $c\in\mathbb Z_p^\times$, because it equals $\binom{2n}{n}^2$.

Suppose $F$ were reducible over $\mathbb Q_p$. In any monic factor, the valuation of the constant coefficient is its degree divided by $e$, and must be an integer. The only possible nontrivial factorization is therefore into two monic degree-$e$ factors. Each of their nonleading coefficients is divisible by $p$: the coefficient of $X^j$ is a sum of products of $e-j$ roots, so its valuation is at least $(e-j)/e>0$. Write the factors as
\[
 F(X)=(X^e+pG(X))(X^e+pH(X)),\qquad \deg G,\deg H<e.
\]
Their constant terms $g=G(0)$ and $h=H(0)$ are units. Comparing the coefficient of $X^e$ modulo $p^2$ gives $g+h\equiv0\pmod p$; comparing constants gives $gh\equiv c^2\pmod p$. Hence $-g^2\equiv c^2\pmod p$, impossible when $p\equiv3\pmod4$. This proves irreducibility. The argument remains valid when $p\mid e$; it uses no tame-inertia assumption. $\square$

### Exact Galois groups in degrees one through sixty {#proof-apery--exact-galois-groups-in-degrees-one-through-sixty}

**Certified result.** For each $1\le n\le60$, both $a_n$ and $A_n$ are irreducible over $\mathbb Q$ with Galois group $S_n$.

The file `apery_certificates.json` contains exact finite-field factorizations for all 120 polynomials. For $n\ge3$, three witnesses suffice:

- an irreducible reduction of degree $n$;
- a squarefree reduction with factor degrees $1,n-1$;
- a squarefree reduction whose only even factor degree is a single $2$.

The first witness proves irreducibility over $\mathbb Q$ and transitivity. The second supplies an $(n-1)$-cycle fixing one root; its point stabilizer is transitive on the others, so the group is doubly transitive. In the third, a power equal to the least common multiple of the odd factor degrees kills every odd cycle and preserves the two-cycle. Thus the group contains a transposition. Double transitivity conjugates it to every transposition, proving $S_n$. Degree two needs only its irreducible reduction; degree one is immediate.

`check_apery_certificates.py` independently checks every coefficient against the binomial formula, every prime, every factor product, squarefreeness, and irreducibility of every recorded finite-field factor using the Frobenius criterion. It uses Python's standard library and the elementary modular arithmetic functions in `check_coxeter_narayana.py`; it does not call a number-field Galois routine or rely on numerical roots. The certificate generator uses FLINT only to locate the finite-field factorizations.

### References and attribution {#proof-apery--references-and-attribution}

- Z.-W. Sun, comments of 21 March 2013 in [OEIS A005258](https://oeis.org/A005258) and [OEIS A005259](https://oeis.org/A005259): the two polynomial definitions and all-positive-degree irreducibility conjectures. The conjectures remain listed in the records retrieved on 6 December 2026.
- V. J. W. Guo and J. Zeng, *Proof of some conjectures of Z.-W. Sun on congruences for Apéry polynomials*, Journal of Number Theory **132**(8) (2012), 1731–1740, DOI [10.1016/j.jnt.2012.02.004](https://doi.org/10.1016/j.jnt.2012.02.004), [author preprint](https://arxiv.org/pdf/1101.0983), §1, for the standard $A_n$ definition and its arithmetic literature. Its congruence theorems are not all-degree irreducibility theorems.
- Arthur Collé's research project pages [A005258](https://mathematics.distributed.systems/problems/open-analytic-algebraic-nt.html) and [A005259](https://mathematics.distributed.systems/problems/open-polynomial-galois-supercongruences.html), retrieved 6 December 2026, also report the two infinite families proved above, among other assertions. The elementary proofs here have been checked independently; no novelty priority is claimed. The broader formalization claims on those pages are not used in these conclusions.

X. Caruso, F. Fürnsinn, D. Vargas-Montoya and W. Zudilin, *Galois groups of Apéry-like series modulo primes*, Bulletin of the Australian Mathematical Society **114**(1) (2026), 65–78, DOI [10.1017/S0004972725100932](https://doi.org/10.1017/S0004972725100932), §1, concerns algebraic generating series over $\mathbb F_p(t)$. Those groups are not the characteristic-zero splitting-field groups of the polynomials $a_n(X)$ and $A_n(X)$ and cannot be substituted for them.
