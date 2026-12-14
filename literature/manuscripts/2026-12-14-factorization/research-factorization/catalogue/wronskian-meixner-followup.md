# Whole-scope follow-up: Wronskians, Okamoto, and the second Meixner line

14 December 2026. This is a research audit, not a claim that no future proof can exist. The question is whether the **entire original factorization scope** can be completed. No such completion was established in this follow-up. No catalogue files were edited.

## Exact scope comparison

| Original row | Whole scope | What the checked results actually establish | Remaining arithmetic question |
|---|---|---|---|
| Wronskian Hermite, general partitions | Every partition and its nonzero residual, in the stated normalization | General coefficient and Newton-polygon tools; complete selected shapes; many simplicity statements | Determine every rational irreducible factor for an arbitrary partition, including reducible residuals |
| Wronskian Hermite, two-row partitions | Every pair n>=k>=1 | The Atlas already treats k=n and k<=6, including the power claims as stated in those ranges; the published Grosu–Grosu results are narrower | The unrestricted residual factorization in the off-diagonal region n>k>=7 |
| Painlevé-IV Hermite rectangles | Both positive sides a,b arbitrary | All roots are simple; side-two families and the finite box already classified by the Atlas | Residual irreducibility/factorization for arbitrary rectangle sides, outside those existing ranges |
| Generalized Okamoto | Both nonnegative indices m,n arbitrary | Exact root counts and simplicity; the Atlas finite box m,n<=12 | Rational irreducibility/factorization of every nonzero residual, without an index bound |
| Meixner M_n(X;2,1/2) | Every index n and residual after the specified rational roots | Elementary forced linear factors; finite residual certificates through 1000 | Exclude or classify all higher-degree proper factors in every remaining degree |

## 1. Wronskians: what the primary arithmetic theorem says

Codrut Grosu and Corina Grosu, *The irreducibility of some Wronskian Hermite polynomials*, Indagationes Mathematicae 32 (2021), 456–497, DOI [10.1016/j.indag.2020.12.004](https://doi.org/10.1016/j.indag.2020.12.004), [author preprint](https://arxiv.org/pdf/2007.00065), give these exact introductory statements:

- Theorem 1: the residual for the diagonal partition (n,n) is irreducible when n+1 is a square.
- Theorems 2–3: the residuals for (n,1) and (n,2) are irreducible in the stated ranges.
- Theorems 7–8: general Newton-polygon slope bounds and a Schur congruence, with explicit hypotheses on a prime or modulus and the Vandermonde of the degree sequence.

Their unbounded all-partition tools are not themselves an all-partition irreducibility theorem. The introduction explicitly records reducible residuals, including partitions of weight nine; the proposition on staircase tails also gives the residual X^2-9 at (6,3,2,1). The two nonzero roots of this residual are simple, so this example directly separates root simplicity from rational irreducibility. The paper's two-row computations through total weight 1000 are evidence, not an unrestricted theorem.

The Atlas's existing diagonal and k<=6 improvements are stronger than those published introductory theorems. None of the checked newer primary papers removes the remaining condition on the second row.

### Exact parity transformation and its limitation

The standard formulas

    He_(2r)(X) = (-1)^r 2^r r! L_r^(-1/2)(X^2/2),
    He_(2r+1)(X) = (-1)^r 2^r r! X L_r^(1/2)(X^2/2)

convert Hermites to ordinary Laguerres. But applying them inside a general two-input Wronskian yields a **Wronskian or a bilinear derivative expression in Laguerres**, not one ordinary Laguerre polynomial. For example, if A=A(Y), B=B(Y), Y=X^2/2, then

    Wr_X(A(Y),B(Y)) = X Wr_Y(A,B),
    Wr_X(XA(Y),XB(Y)) = X^3 Wr_Y(A,B).

If the parities differ, then

    Wr_X(A(Y),X B(Y)) = A(Y) B(Y)+2Y Wr_Y(A,B).

These identities follow directly by differentiating Y. They explain why Schur's irreducibility theorem for a single ordinary Hermite or Laguerre polynomial does not settle arbitrary two-row Wronskians. There is no legitimate step replacing the displayed Wronskian by an ordinary Laguerre without another identity and a proof of its precise hypotheses.

The paper [*Irreducibility of generalized Hermite–Laguerre polynomials III*](https://doi.org/10.1016/j.jnt.2016.01.003) of Laishram–Shorey concerns ordinary generalized Laguerre polynomials at certain rational shape parameters and their substitutions. Its use of “generalized Hermite–Laguerre” is a different family from the Painlevé-IV consecutive Wronskians. The [authors' abstract](https://www.isid.ac.in/~statmath/index.php?Action=ViewAbs&PreprintId=311&module=Preprint) explicitly states the shapes ±1/3, ±2/3, ±1/4, ±3/4. Treating that title as a theorem about arbitrary rectangles would change the polynomial family.

## 2. Rectangles and recent root-geometry results

Antonio J. Durán, [*A proof of the Veselov Conjecture for segments*](https://arxiv.org/pdf/2001.08464), Theorems 1.1 and 2.2, proves that the Wronskian of consecutive positive Hermite degrees has simple roots. The accompanying assertions are coprimality of neighboring segment Wronskians. They do not prove that one segment Wronskian has a single rational irreducible factor. In particular, knowing that adjacent polynomials are coprime supplies no factorization classification of either one.

Giovanni Felder, Alexander P. Veselov and Nikita Nekrasov, [*Harmonic Locus and Calogero-Moser Spaces*](https://doi.org/10.1007/s00220-025-05522-z), Communications in Mathematical Physics 407, article 22 (published 12 January 2026), identifies the harmonic locus with fixed points in a Calogero–Moser space and solves an inverse Wronskian problem for its multiplicity-free part. The introduction and stated results concern the partition recovered from a complex root configuration and the spectrum of a corresponding matrix. They do not assert transitivity of the arithmetic Galois action on that configuration.

Alexey Kuznetsov and Minjian Yuan, [*Mehler Formula for Wronskians of Hermite Polynomials*](https://sigma-journal.com/2026/111/), SIGMA 22 (2026), 111 (published 11 November 2026), proves a bilinear generating-function identity. I read the main statements and the four conjectures in the [19-page published PDF](https://sigma-journal.com/2026/111/sigma26-111.pdf). They concern the polynomial multiplier of a Mehler kernel, its coefficients, and special identities. There is no rational irreducibility theorem in those statements or a use of the word irreducibility in that PDF.

The search also located Chengfa Wu and Guangxiong Zhang, *Zeros of the generalized Wronskian-Hermite polynomials*, arXiv:2607.29027. The primary arXiv page and PDF were inaccessible through the available retrieval tool, so this report does **not** represent it as a fully read source. Its indexed abstract concerns arithmetic-progression degree sets and zero geometry; no checked statement from it supplies the missing factor theorem. Search-result descriptions alone are not grounds for a promotion.

## 3. Okamoto: distinguish irreducible curves from polynomial factors

Pieter Roffelsen and Alexander Stokes, [*On real and imaginary roots of generalised Okamoto polynomials*](https://doi.org/10.1112/jlms.70329), Journal of the London Mathematical Society (2025), [author preprint](https://arxiv.org/pdf/2402.15887), gives exact formulas for the numbers of real and imaginary roots. Remark 2.5 records simplicity of the roots, and Remark 2.6 explicitly describes changes of indexing and normalization in earlier papers.

The occurrences of “irreducible” in the retrieved article concern curves on blown-up Painlevé surfaces. For example, Proposition 4.7 discusses components of a curve defined in coordinates (f,g) and its proper transforms. This is not a statement that the one-variable Okamoto polynomial is irreducible over Q. Substituting the latter statement for the former would conflate geometric irreducibility of a different object with arithmetic factorization.

The original Atlas row uses the degree lists

    1,4,...,3m-2   and   2,5,...,3n-1

inside a Wronskian of physicists' Hermites. Its degree is

    d=m^2+n^2-mn+n.

This follows by adding the listed degrees and subtracting (m+n)(m+n-1)/2. In the standard 2-core formula, the difference between the numbers of odd and even listed degrees is (m mod 2)-(n mod 2), so the possible zero factor is X precisely when m is odd and n is even, and is absent otherwise. These elementary identities identify the residual exactly; they do not establish its irreducibility. The differently indexed polynomials in Roffelsen–Stokes have degree m^2+mn+n^2+m+n, so indices cannot be copied between the two conventions without the explicit transformation.

## 4. Meixner: exact identities and the failure of a fixed-parameter shortcut

Use the [DLMF finite hypergeometric definition](https://dlmf.nist.gov/18.20) or the [CAOP formula](https://www.caop.org/polynomials/meixner):

    M_n(X;2,1/2) = sum_(j=0)^n (-1)^j binom(n,j) binom(X,j)/(j+1).

Multiplying by n+1 gives the exact coefficient identity

    (n+1) M_n(X;2,1/2)
       = sum_(j=0)^n (-1)^j binom(X,j) binom(n+1,j+1)
       = [t^n](1-t)^X(1+t)^(n+1).                       (1)

The equality is a polynomial identity in X, by the binomial expansion. This provides a short proof of all the already specified universal linear factors:

- For n=2r+1, set X=n+1. The expression becomes the odd coefficient [t^n](1-t^2)^(n+1), hence zero.
- For n=2r, set X=n-1. The expression becomes [t^(2r)](1-t^2)^(2r-1)(1+t)^2. Its two even contributions are (-1)^r binom(2r-1,r) and (-1)^(r-1) binom(2r-1,r-1), which cancel.

Thus the root is r_n=n+(-1)^(n+1) in both parities. The self-duality M_n(j;2,1/2)=M_j(n;2,1/2) follows directly from symmetry of the two terminating upper hypergeometric parameters when both are nonnegative integer indices. Since the degree-two polynomial has roots 1 and 6, it explains the additional root 2 in degree six.

Equation (1) resembles a binary Krawtchouk coefficient

    [t^n](1-t)^X(1+t)^(N-X),

but here the equality requires **N=n+1+X**. The total parameter varies with the polynomial variable. Therefore it is not a substitution into a theorem whose hypothesis fixes an integer N while varying X. Conversely, the elementary Pfaff transformation gives

    M_n(X;2,1/2)=2^n 2F1(-n,X+2;2;1/2),

which also does not turn the problem into fixed-parameter ordinary Laguerre irreducibility. Hypergeometric parameter transformations preserve their complete dependence on X; they do not permit treating a variable parameter as a constant.

Another exact relation is [DLMF 18.22.23](https://dlmf.nist.gov/18.22.E23):

    M_(n+1)(X+1;1,1/2)-M_(n+1)(X;1,1/2)
       = -(n+1)M_n(X;2,1/2).

It can also be proved by applying the binomial identity binom(X+1,j)-binom(X,j)=binom(X,j-1) to the terminating sum. This realizes the second line as a forward difference of the first line, but irreducibility is not preserved by forward differences. A new factor theorem for these differences would still be required, even if the beta=1 conjecture were proved.

For an entirely integral formulation set F_n=(-1)^n(n+1)! M_n. Then

    F_0=1, F_1=X-2,
    F_(n+1)=(X-3n-2)F_n-2n(n+1)F_(n-1).              (2)

The beginning of (2) gives

    F_2=(X-1)(X-6),
    F_3=(X-4)(X^2-11X+6),
    F_4=(X-3)(X^3-23X^2+122X-40),
    F_5=(X-6)(X^4-34X^3+311X^2-614X+120),
    F_6=(X-5)(X-2)(X^4-50X^3+775X^2-3750X+504).

These agree with the existing finite catalogue. The residual in degree five is not an even polynomial after its unique possible centering: with X=Y+17/2 it is

    Y^4-(245/2)Y^2-240Y+27369/16.

Thus a putative uniform reduction of these residuals to a quadratic folding by affine centering already fails in degree five. This does not exclude every conceivable transformation; it excludes that specific shortcut.

Laurent Habsieger, [*Explicit Asymptotics for Signed Binomial Sums and Applications to the Carnevale–Voll Conjecture*](https://cs.uwaterloo.ca/journals/JIS/VOL23/Habsieger/habs3.pdf), Journal of Integer Sequences 23 (2020), article 20.6.7, explicitly states Conjecture 23 on page 31 for the **beta=1** Meixner line. It is an irreducibility conjecture supported by finite calculations. It is neither a proved general theorem nor a theorem about beta=2. His asymptotic nonvanishing results concern integer evaluations and do not exclude proper factors of higher degree.

Thomas Stoll's [*Diophantine equations for orthogonal polynomials*](https://www.rivmat.unipr.it/fulltext/2004-3s/pdf/21.pdf) (2004) explains the different role of composition/indecomposability in equations P(x)=Q(y). The referenced Stoll–Tichy paper [*Diophantine equations involving general Meixner and Krawtchouk polynomials*](https://doi.org/10.2989/16073600509486118) treats such equations. An indecomposability result excludes F=G composed with H; rational irreducibility excludes F=AB. Neither one implies the other in general. The latter reference's full text was not independently recovered here, so no stronger theorem is attributed to it.

Even accepting the supplied manuscript's claimed exhaustive rational-root theorem would eliminate only degree-one proper factors. For n sufficiently large the residual can still, in principle, be a product of two factors of degrees at least two. This is the exact missing step. No standard transformation checked here removes it.

## Result of the follow-up

There are **zero newly established deterministic whole-scope completions** among these rows. This is a positive boundary on what the review supports, not an impossibility claim. The existing complete subfamilies remain valid at their existing scopes. The six random-family probability deductions elsewhere in the research are separate full-scope implications from the external universal zero-free theorem and do not change this deterministic count.
