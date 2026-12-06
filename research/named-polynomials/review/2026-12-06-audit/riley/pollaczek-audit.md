# Independent audit: generic Pollaczek types 2 and 3

Date: 2026-12-06. Audited `research/coverage/pollaczek_proof.md` and `pollaczek_addition.json`. **Verdict: the proof and stated scope are correct.**

## Primary recurrence

I independently inspected [DLMF §18.35](https://dlmf.nist.gov/18.35), equations (18.35.2_2)–(18.35.2_4), and Charris–Ismail–Monsalve, *On sieved orthogonal polynomials. X. General blocks of recurrence relations*, *Pacific J. Math.* **163**(2) (1994), 237–267, [publisher text](https://msp.org/pjm/1994/163-2/pjm-v163-n2-p03-s.pdf), equation (5.35), printed p. 257.

The original recurrence is
\[
2[(j+c+\lambda+a)X+b]P_j
=(j+c+1)P_{j+1}+(j+c+2\lambda-1)P_{j-1}.
\]
Dividing by the leading coefficient, with consecutive leading-coefficient ratio
\(2(j+c+\lambda+a)/(j+c+1)\), gives exactly
\[
d_j=-\frac b{j+c+\lambda+a},\qquad
e_j=\frac{(j+c)(j+c+2\lambda-1)}
{4(j+c+\lambda+a-1)(j+c+\lambda+a)}.
\]
The unused \(e_0Q_{-1}\) creates no initial-value issue. Both sources identify \(c=0\) with ordinary type 2 Pollaczek; DLMF distinguishes the fixed \(\lambda=1/2\) type 1 restriction.

## Regular limit and its normalization

At \(c=0\), restrict to \(b=\lambda+a\), set \(b=t^{-1}\), and define
\[
R_j(Y)=t^{-j}Q_j(-1+tY;\lambda,t^{-1}-\lambda,t^{-1},0).
\]
Then the recurrence coefficients transform to
\[
\frac{d_j+1}{t}=\frac{j}{1+jt},\qquad
\frac{e_j}{t^2}=
\frac{j(j+2\lambda-1)}{4(1+(j-1)t)(1+jt)}.
\]
Each denominator is a unit at \(t=0\). The monic initial data and recurrence therefore prove coefficientwise regularity by induction. The limiting recurrence is
\[
R_{j+1}=(Y-j)R_j-\frac{j(j+2\lambda-1)}4R_{j-1}.
\]
For monic Laguerre,
\[
\widehat L_{j+1}^{(\alpha)}(Z)
=[Z-(2j+\alpha+1)]\widehat L_j^{(\alpha)}(Z)
-j(j+\alpha)\widehat L_{j-1}^{(\alpha)}(Z).
\]
Putting \(\alpha=2\lambda-1\), \(Z=2Y+2\lambda\), and multiplying degree \(j\) by \(2^{-j}\) gives precisely the limiting recurrence and initial data. Thus the displayed limit in the note has the correct shift, scale, and monic normalization.

## Specialization and group conclusion

The restriction \(b=\lambda+a\) is regular at its generic point: the coefficient denominators become nonzero polynomials \(j+b\). Replacing \(b\) by \(t^{-1}\) is a birational parameter change, and the affine variable change is invertible over the fraction field. The normalized limit is separable and has geometric group \(S_n\), because \(2\lambda-1\) remains independent. Good specialization at \(t=0\) therefore puts \(S_n\) in the group of the restricted family. It also proves that the discriminant does not vanish identically on the restriction, justifying the preceding good-specialization inclusion into the fully generic type 2 group.

At \(c=0\), the type 3 recurrence is regular over the generic residue field and reduces to this separable type 2 polynomial. Its generic group therefore also contains \(S_n\). The degree supplies the upper bound in each case. The arithmetic group contains the geometric group and has the same upper bound, so both are \(S_n\), and transitivity proves irreducibility.

No assertion for fixed \(\lambda\), for all numerical parameter tuples, or for a finite orthogonality range is obtained or needed. The proposed entry states these scope restrictions correctly. The sources are used for the named families and their recurrence, while the Galois conclusion is correctly attributed to the companion deduction.
