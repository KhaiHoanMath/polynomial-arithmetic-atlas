# Whole-scope triage of the numerical arithmetic families

**14 December 2026.** Baseline: `atlas-factorization`, commit `a56765b`,
and `research-factorization/baseline.json` (56 original irreducibility-Partial
rows). This note records which attempted routes do and do not cover entire
original rows. No row in this note has been promoted.

## 1. Exponential Pade: an explicitly unresolved finite remainder

The original two-index row is equivalent to
\[
H_{n,s}(X)=\sum_{j=0}^n\binom nj(s)_jX^{n-j},
\qquad n\ge1,\quad s\ge1,
\]
because `H_(n,s)=n! F_(n,s-1)`. Thus every positive integral pair is part
of its original scope.

The directly checked primary source, Nguyen-Dang, *Uniform irreducibility
and Galois groups of generalized Laguerre polynomials*,
<https://hexagonmath.org/pdf/2611.00087v1>, Theorem 1.1 and Corollary 1.2
(p. 2), asserts an effective absolute degree threshold and an effectively
computable finite exceptional set. It explicitly states that this set has
not been enumerated and is not proved empty. Consequently this source,
even accepted in full, cannot by itself settle the original all-pair
irreducibility conjecture. The Atlas's five complete diagonals and finite
triangles do not identify or cover that unenumerated remainder.

The published predecessor is Hajir, *Algebraic properties of a family of
generalized Laguerre polynomials*,
<https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/algebraic-properties-of-a-family-of-generalized-laguerre-polynomials/0E2DDA7A33FA3B483679E4693D093D36>.
Its abstract states the all-pair irreducibility conjecture and gives only
the stated restricted ranges.

## 2. Positive-parameter Laguerre transfers: matching and rook rows

The original matching and rook scopes retain arbitrary nonnegative `r`.
Their identities are
\[
\mu(K_{n,n+r};X)
=X^r(-1)^n n!L_n^{(r)}(X^2),
\]
and
\[
\sum_{j=0}^n j!\binom nj\binom{n+r}jX^j
=n!X^nL_n^{(r)}(-1/X).
\]
The rook transformation preserves the base factorization problem exactly.
The matching row also requires the square substitution, already treated
in its existing bounded-offset results. Extending the strip `r<=2160`
would not meet the request to classify the entire original row.

Filaseta–Lam's primary paper
<https://people.math.sc.edu/filaseta/papers/laguerrepap0202.pdf>, Theorem 1,
proves eventual irreducibility for each fixed rational parameter outside
the negative integers. Its quantifiers do not give all nonnegative pairs.
The recent Das–Dutta–Laishram–Nair preprint
<https://arxiv.org/abs/2610.10614> is another bounded-parameter extension;
its search-indexed abstract concerns `a<=1000`, not the unrestricted
parameter plane. It adds no full-scope completion beyond the current
Atlas bounds.

## 3. Integral Jacobi, Gegenbauer, and Zernike

The baseline has all unequal nonnegative integral Jacobi parameters, all
positive integral Gegenbauer parameters, all positive half-integral
Gegenbauer parameters, and all integral Zernike azimuthal orders. These
are genuinely unbounded arithmetic scopes. The existing endpoint bands
and fixed-parameter eventual statements do not classify them.

The lowest residual degrees already exhibit unbounded exceptional
parameter sets. For example
\[
C_2^{(\lambda)}(X)
=\lambda\bigl(2(\lambda+1)X^2-1\bigr).
\]
At positive integral `lambda`, this residual splits precisely when
`lambda=2u^2-1` for an integer `u>=1` (within the row `lambda>=2`, take
`u>=2`). At `lambda=r+1/2`, it splits precisely when `2r+3` is an odd
square, giving the infinite sequence `r=3,11,23,...`. A universal answer
therefore needs an actual parameterized exception theory, not just a
larger finite band or an assertion of eventual irreducibility.

Zernike's identity
\[
R_{a+2k}^{a}(r)/r^a=P_k^{(0,a)}(2r^2-1)
\]
does not remove the unresolved unrestricted endpoint-Jacobi parameter.

## 4. Bateman Fourier: a failed uniform local strategy

The Fourier Bateman polynomial is
\[
F_n(X)={}_3F_2(-n,n+1,(X+1)/2;1,1;1).
\]
The primary normalization, continuous-Hahn connection, and orthogonality
were checked in Koelink, *On Jacobi and continuous Hahn polynomials*,
Proceedings AMS **124** (1996), 887–898,
<https://pure.uva.nl/ws/files/4434751/1701_19046y.pdf>, especially (1.1),
(1.2), and (2.7). That analytic transformation does not assert preservation
of rational irreducibility.

Its monic normalization satisfies
\[
P_0=1,\quad P_1=X,\qquad
P_{n+1}=XP_n+\frac{n^4}{4n^2-1}P_{n-1}.
\]
A tempting route would be to prove every noncentral residual irreducible
over `Q_2`. It fails already in degree four. Namely
\[
P_4(X)=X^4+\frac{26}{7}X^2+\frac{27}{35},
\]
and
\[
\frac{P_4(1+2T)}{16}
=T^4+2T^3+\frac{17}{7}T^2+\frac{10}{7}T+\frac{12}{35}
\equiv T^2(T+1)^2\pmod2.
\]
The two displayed factors are coprime in `F_2[T]`. Hensel lifting gives
two factors of degree two over `Q_2`. This is compatible with rational
irreducibility, but rules out that uniform local proof. No all-index
rational irreducibility theorem was located in the primary literature
searches undertaken here.

## 5. Sylvester: exact prime-index reduction and its limitation

For
\[
S_n(X)=\sum_{j=0}^n\binom nj(X)_jX^{n-j},
\]
the primary normalization appears in Cohl–Costas-Santos–Wakhare,
*Some generating functions for q-polynomials*, Symmetry **10** (2018),
758, Section 2:
<https://www.mdpi.com/2073-8994/10/12/758> and
<https://pmc.ncbi.nlm.nih.gov/articles/PMC9793654/>.

For every odd prime `p`, all interior binomial coefficients vanish modulo
`p`, and `(X)_p=X^p-X` there. Therefore
\[
S_p(X)/X\equiv2X^{p-1}-1\pmod p.
\]
If `z` is any root, then `z^p=z/2`. Its Frobenius orbit length is exactly
`ord_p(2)`. Consequently every irreducible factor of this reduction has
degree `ord_p(2)`, and it is irreducible exactly when two is primitive
modulo `p`. For example the reduction at `p=7` has two cubic factors,
not one degree-six factor. Thus prime-index reduction does not supply
the missing all-index theorem. No full rational residual classification
was located in this review.

## 6. Other arithmetic candidates

The terminating Bateman `2F2` and both Apery rows have many rigorous
unbounded subfamilies in the baseline. Their current proofs retain
restrictions on prime powers, offsets, binary widths, or cofactor data.
Combining the listed scopes does not cover every positive index. The
Meixner `(beta,c)=(2,1/2)` row has its explicit rational factors, but a
uniform proof of irreducibility for the remaining residual was not found.

These observations are feasibility findings, not proofs that the open
questions cannot be solved. They explain why no numerical arithmetic
row was upgraded on the strength of a restricted theorem or finite
calculation. The successful whole-scope direction investigated next is
the original probabilistic scope of the Kac and Littlewood rows; its
complete deduction is in `kac_littlewood_complete_probability_proof.md`.
