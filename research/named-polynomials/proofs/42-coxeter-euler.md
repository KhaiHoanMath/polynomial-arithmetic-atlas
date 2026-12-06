# Coxeter–Narayana and Euler families

Prepared 6 December 2026. All fields in this note are of characteristic zero. A Galois group acts on the distinct roots; repeated factors do not create extra permutation points.

## Coxeter–Narayana polynomials of exceptional types {#proof-new-review--coxeternarayana-polynomials-of-exceptional-types}

Let \(N_W(X)=\sum_i\operatorname{Nar}(W,i)X^i\) be the ordinary Coxeter–Narayana polynomial (Fuss parameter \(k=1\)). In crystallographic types these coefficients also count antichains of positive roots by cardinality. The coefficient lists below are those of Panyushev, §6, following (6.2), and Armstrong, Theorem 3.5.6 and Figure 3.4. We claim no novelty for those lists. The Galois determinations here follow from the explicit elementary certificates below.

Write \(W_m=C_2\wr S_m\), in its action on \(m\) opposite or inverse pairs. Remove \(X+1\) in the two odd ranks and write the remaining reciprocal polynomial as
\[
 f_W(X)=X^m q_W(X+X^{-1}).
\]

| Type | Coefficients of \(N_W(X)\), in ascending order |
|---|---|
| \(F_4\) | \(1,24,55,24,1\) |
| \(E_6\) | \(1,36,204,351,204,36,1\) |
| \(E_7\) | \(1,63,546,1470,1470,546,63,1\) |
| \(E_8\) | \(1,120,1540,6120,9518,6120,1540,120,1\) |
| \(H_3\) | \(1,15,15,1\) |
| \(H_4\) | \(1,60,158,60,1\) |

The trace polynomials are
\[
\begin{aligned}
q_{F_4}(Y)&=Y^2+24Y+53,\\
q_{E_6}(Y)&=Y^3+36Y^2+201Y+279,\\
q_{E_7}(Y)&=Y^3+62Y^2+481Y+862,\\
q_{E_8}(Y)&=Y^4+120Y^3+1536Y^2+5760Y+6440,\\
q_{H_3}(Y)&=Y+14,\\
q_{H_4}(Y)&=Y^2+60Y+156.
\end{aligned}
\]

| Type | Forced factor | Full group on the distinct roots |
|---|---|---|
| \(F_4,H_4\) | none | \(W_2\), order \(8\) |
| \(E_6\) | none | \(W_3\), order \(48\) |
| \(E_7\) | \(X+1\) | \(W_3\), fixing \(-1\) |
| \(E_8\) | none | \(W_4\), order \(384\) |
| \(H_3\) | \(X+1\) | \(C_2\), fixing \(-1\) |

Each \(f_W\) is irreducible over \(\mathbb Q\). Thus the table gives the complete rational factorization: the whole polynomial is irreducible in the four even ranks, and has precisely the two displayed irreducible factors in the two odd ranks. Type \(G_2=I_2(6)\) is included in the dihedral family below, not counted twice.

**Pair-flip lemma.** Suppose \(f(X)=X^m q(X+X^{-1})\in\mathbb Q[X]\) is separable and \(f(1)f(-1)\ne0\). If \(\operatorname{Gal}(q/\mathbb Q)=S_m\), and the Galois group of \(f\) contains a transposition, then \(\operatorname{Gal}(f/\mathbb Q)=W_m\), so \(f\) is irreducible.

*Proof.* Inversion partitions the roots into \(m\) pairs, so \(G=\operatorname{Gal}(f/\mathbb Q)\le W_m\). Its induced pair action is the Galois action on the roots of \(q\), hence maps onto \(S_m\). A transposition preserving this pair partition must interchange the two elements of one pair: exchanging roots in two different pairs would also have to exchange their partners. Conjugating this single-pair flip by elements of \(G\) gives all \(m\) individual flips. Thus \(G\) contains the full kernel \(C_2^m\), and its projection is \(S_m\), proving \(G=W_m\). This action is transitive. ∎

**Exact certificates.** At a prime where a monic integral polynomial reduces squarefreely, the degrees of its irreducible factors give a cycle type in its rational Galois group. The following trace factorizations certify \(S_m\). A single irreducible quadratic suffices for \(m=2\). For \(m=3\), irreducibility and a transposition give \(S_3\). For \(m=4\), irreducibility, a 3-cycle and an odd permutation give \(S_4\): the group order is divisible by both \(4\) and \(3\), so a proper possibility has order \(12\) and must be \(A_4\), excluded by the odd permutation.

| Type | Trace factorization certificates (each nonlinear factor irreducible in the indicated finite field) |
|---|---|
| \(F_4\) | \(q\bmod17=Y^2+7Y+2\) |
| \(E_6\) | \(q\bmod2=Y^3+Y+1\); \(q\bmod11=(Y-1)(Y^2+4Y-4)\) |
| \(E_7\) | \(q\bmod3=Y^3-Y^2+Y+1\); \(q\bmod37=(Y-1)(Y^2-11Y-11)\) |
| \(E_8\) | \(q\bmod13=Y^4+3Y^3+2Y^2+Y+5\); \(q\bmod41=(Y-4)(Y^3+Y^2-18Y-11)\); \(q\bmod3=(Y+1)(Y-1)(Y^2+1)\) |
| \(H_3\) | \(q=Y+14\), so the pair group is trivial |
| \(H_4\) | \(q\bmod11=Y^2+5Y+2\) |

A transposition on the residual roots is certified by these squarefree factorizations, each having exactly one irreducible quadratic and otherwise only linear factors:

\[
\begin{array}{c|r|l}
 W&p&f_W(X)\bmod p\\\hline
 F_4&11&(X+3)(X+4)(X^2-5X+1)\\
 E_6&113&(X+2)(X+4)(X-56)(X-28)(X^2+X+1)\\
 E_7&229&(X+39)(X+47)(X+77)(X-113)(X^2+12X+1)\\
 E_8&101&(X+33)(X+49)(X-48)(X-40)(X-27)(X-15)(X^2-34X+1)\\
 H_3&5&X^2+4X+1\\
 H_4&13&(X+5)(X-5)(X^2-5X+1).
\end{array}
\]

These factorizations also certify separability. Direct substitution checks \(f_W(\pm1)\ne0\). The pair-flip lemma proves all assertions. The standard-library program `check_coxeter_narayana.py` independently checks the integer identities, every finite-field product, squarefreeness, and irreducibility of each listed factor via Frobenius powers and polynomial gcds. Its input is `coxeter_narayana_certificates.json`.

## Coxeter–Narayana polynomials of dihedral type {#proof-new-review--coxeternarayana-polynomials-of-dihedral-type}

For \(I_2(m)\), \(m\ge3\), Armstrong's formula at Fuss parameter \(k=1\) gives
\[
 N_{I_2(m)}(X)=X^2+mX+1.
\]
Its discriminant is \(m^2-4\). Since
\[
 (m-1)^2<m^2-4<m^2\qquad(m\ge3),
\]
it is a positive nonsquare integer. Thus \(N_{I_2(m)}\) is irreducible over \(\mathbb Q\), with splitting field \(\mathbb Q(\sqrt{m^2-4})\) and group \(C_2\). This includes \(A_2=I_2(3)\), \(B_2=I_2(4)\), and \(G_2=I_2(6)\). These are overlap identities, not additional rows.

## Diagonal higher-order Euler polynomials {#proof-new-review--diagonal-higher-order-euler-polynomials}

Define
\[
 \left(\frac{2}{e^t+1}\right)^r e^{Xt}
   =\sum_{n\ge0}E_n^{(r)}(X)\frac{t^n}{n!},
 \qquad D_n(X)=E_n^{(n)}(X).
\]
The ordinary Euler sequence has order \(r=1\); the diagonal sequence here has \(r=n\). These are different arithmetic families.

**Published irreducibility criterion.** Filaseta–Luckner, Theorem 1, proves that for a positive even integer \(m\) and an **odd prime** \(p\),
\[
 D_{mp}(X)\text{ is in }p\text{-Eisenstein form}
 \quad\Longleftrightarrow\quad
 p\nmid m(2^m-1)B_m.
\]
The quantity on the right is an integer. In particular, \(D_{2p}\) and \(D_{4p}\) are irreducible for every odd prime \(p\), since the respective integers are \(1\) and \(-2\). Their Theorem 2 gives lower density at least \((\log2)/2\) among all positive degrees for those in Eisenstein form. It does not prove irreducibility for every even degree, nor determine an all-degree exact Galois group.

**Reflection and small cases.** Substituting \(-t\) in the generating series gives
\[
 E_n^{(r)}(r-X)=(-1)^nE_n^{(r)}(X).
\]
Thus \(D_n(n-X)=(-1)^nD_n(X)\), and \(X-n/2\) divides \(D_n\) whenever \(n\) is odd. Every odd degree \(n\ge3\) is therefore reducible. The noncentral distinct roots occur in reflection pairs, so the Galois action lies in \(C_2\wr S_s\), where \(s\) is their number of distinct pairs. This structural upper bound is not an equality claim.

For an explicit warning against removing just the central root and assuming irreducibility, direct expansion gives
\[
 D_2(X)=X^2-2X+\tfrac12,
 \qquad
 D_3(X)=X(X-\tfrac32)(X-3).
\]
Hence their groups are \(C_2\) and the trivial group, respectively. The first follows from discriminant \(2\); the second splits over \(\mathbb Q\). The status for the family is **partial**, in both columns.

## Primary references {#proof-new-review--primary-references}

1. Dmitri I. Panyushev, *ad-nilpotent ideals of a Borel subalgebra: generators and duality*, Journal of Algebra **274**(2) (2004), 822–846. DOI: [10.1016/j.jalgebra.2003.09.007](https://doi.org/10.1016/j.jalgebra.2003.09.007). [Author preprint](https://arxiv.org/pdf/math/0303107), §6, (6.2) and the displayed exceptional coefficient list immediately after it (preprint printed p. 21).
2. Drew Armstrong, *Generalized Noncrossing Partitions and Combinatorics of Coxeter Groups*, Memoirs of the American Mathematical Society **202** (2009), no. 949. [Author preprint, arXiv:math/0611106v2](https://arxiv.org/pdf/math/0611106), Theorem 3.5.6 and Figure 3.4 (preprint printed p. 62), at \(k=1\). This supplies the dihedral and noncrystallographic coefficient formulas.
3. Michael Filaseta and Thomas Luckner, *On nth order Euler polynomials of degree n that are Eisenstein*, Indagationes Mathematicae **35**(1) (2024), 76–86. DOI: [10.1016/j.indag.2023.09.001](https://doi.org/10.1016/j.indag.2023.09.001). [Author preprint, arXiv:2305.09227v2](https://arxiv.org/pdf/2305.09227), Theorems 1–2, printed p. 2; §1, printed pp. 2–3 distinguishes the odd-degree obstruction, density theorem, and heuristic.

## Three infinite Eulerian irreducibility families {#proof-new-review--three-infinite-eulerian-irreducibility-families}

Let
\[
A_n(Z)=\sum_{\sigma\in S_n}Z^{\operatorname{des}(\sigma)},\qquad
R_n(Z)=
\begin{cases}
A_n(Z),&n\text{ odd},\\
A_n(Z)/(Z+1),&n\text{ even}.
\end{cases}
\]
For every odd prime \(p\), the polynomials \(R_p,R_{p+1},R_{2p-1}\) are irreducible over \(\mathbb Q\).

**Proof.** The standard generating identity is
\[
\frac{A_n(Z)}{(1-Z)^{n+1}}=\sum_{j\ge0}(j+1)^nZ^j.
\]
For \(n\ge1\), Fermat's congruence applies also when \(p\mid j+1\), and gives
\[
A_{n+p-1}(Z)\equiv(1-Z)^{p-1}A_n(Z)\pmod p.
\]
Since \(A_1=1\) and \(A_2=Z+1\), this implies
\[
A_p\equiv(1-Z)^{p-1},\quad
A_{p+1}\equiv(Z+1)(1-Z)^{p-1},\quad
A_{2p-1}\equiv(1-Z)^{2p-2}\pmod p.
\]
Reciprocity supplies the exact factor \(Z+1\) in even index; division is valid in \(\mathbb Z[Z]\) and commutes with reduction because the divisor is monic. Each translated residual \(R_n(X+1)\), for \(n=p,p+1,2p-1\), is therefore monic and congruent to its leading monomial modulo \(p\). Its constant term is respectively
\[
p!,\qquad (p+1)!/2,\qquad (2p-1)!,
\]
each of \(p\)-adic valuation exactly one. Eisenstein's criterion proves the assertion. \(\square\)

This also proves that the splitting group contains a cycle of the full residual degree: the Eisenstein extension at \(p\) is totally ramified and tame, because the degrees are \(p-1,p-1,2p-2\). It does **not** by itself identify the full group \(C_2\wr S_{\deg R_n/2}\).

The first family is contained in Sharma–Straus, Theorem 6 with \(r=1\), *Canadian Mathematical Bulletin* **17** (1974), 265–273, DOI [10.4153/CMB-1974-052-x](https://doi.org/10.4153/CMB-1974-052-x), [primary PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C8F1019355B9DAEDF0FC0F60677DEAC7/S0008439500070818a.pdf/div-class-title-on-the-irreducibility-of-a-class-of-euler-frobenius-polynomials-div.pdf). Heidrich's factorization paper is a further historical reference: *Journal of Number Theory* **18** (1984), 157–168, DOI [10.1016/0022-314X(84)90050-7](https://doi.org/10.1016/0022-314X(84)90050-7). The proof above is supplied in full and makes no priority claim.

For the Fubini polynomial
\[
F_n(X)=\sum_{k=0}^n k!{n\brace k}X^k
=X(1+X)^{n-1}A_n\!\left(\frac{X}{1+X}\right),
\]
the invertible rational substitution transfers the same three irreducibility families after removing \(X\) and, in even index, \(2X+1\).

## Delannoy as an affine Legendre normalization {#proof-new-review--delannoy-as-an-affine-legendre-normalization}

The terminating hypergeometric formula $P_n(Y)={}_2F_1(-n,n+1;1;(1-Y)/2)$ gives $P_n(2X+1)=\sum_k(-n)_k(n+1)_k(-X)^k/(k!)^2=\sum_k\binom nk\binom{n+k}kX^k$. The affine map $X\mapsto2X+1$ is an automorphism of $\mathbb Q[X]$, and maps the roots bijectively by a rational affine transformation; this preserves factors and splitting fields. Removing the root $Y=0$ corresponds to removing $X=-1/2$. No Legendre manuscript claim is promoted to a proved theorem.

[Guo, §1, printed p. 2](https://arxiv.org/pdf/1412.7724).
