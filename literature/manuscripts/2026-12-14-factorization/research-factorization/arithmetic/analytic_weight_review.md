# Independent review of the smoothed prime-ideal estimate

Reviewed 14 December 2026 against `research-factorization/common_transfer.tex`.
This is a review of the deduction from the explicit hypothesis
\(\mathrm{ZF}_\delta\), not a verification of that hypothesis for every number
field. No extra analytic preprint theorem is required in this deduction.

## Conclusion

The argument proves, uniformly over number fields \(K\) of degree \(d\) and
absolute discriminant \(D\), for \(0<\delta\le1/2\) and \(x\ge4\),

\[
\frac1x\sum_p P_K(p)\log p\,w(p/x)
=1+O_\delta\left((\log D+d)x^{-\delta/2}
                  +d x^{-1/2}\log x\right),
\]

where \(w(u)=48(u-1/2)(1-u)\mathbf1_{[1/2,1]}(u)\),
provided \(\zeta_K(s)\ne0\) for \(\Re s>1-\delta\), \(s\ne1\).
The constants are independent of \(K\), \(d\), and \(D\).

## Hadamard constant and the weighted zero sum

The classical completed function

\[
\Xi_K(s)=s(s-1)D^{s/2}
\Gamma_{\mathbb R}(s)^{r_1}\Gamma_{\mathbb C}(s)^{r_2}\zeta_K(s)
\]

is entire of order one, nonzero at zero and one, and satisfies
\(\Xi_K(s)=\Xi_K(1-s)\). Its Hadamard logarithmic derivative is

\[
\frac{\Xi_K'}{\Xi_K}(s)
=B_K+\sum_\rho\left(\frac1{s-\rho}+\frac1\rho\right).
\]

Evaluation at zero and one, followed by the functional equation, gives

\[
2\Re B_K+
\sum_\rho\Re\left(\frac1{1-\rho}+\frac1\rho\right)=0.
\]

The zero symmetry \(\rho\mapsto1-\rho\) and absolute convergence of
these real-part sums therefore imply
\(\Re B_K=-\sum_\rho\Re(1/\rho)\). This is the exact cancellation
needed for the identity at \(2+it\); no uncontrolled Hadamard constant
remains. The clarification was inserted into the manuscript with the
parent author's authorization.

For \(\rho=\beta+i\gamma\), \(0<\beta<1\), one has

\[
\Re\frac1{2+it-\rho}
=\frac{2-\beta}{(2-\beta)^2+(t-\gamma)^2}
\ge \frac1{4(1+(t-\gamma)^2)}.
\]

The Euler product on \(\Re s=2\) bounds
\( |\zeta'_K/\zeta_K(2+it)|\le d\sum_m\Lambda(m)m^{-2}\).
The gamma factors contribute \(O(d\log(|t|+3))\), and the
discriminant contributes \(\tfrac12\log D\). Consequently

\[
\sum_\rho\frac1{1+(t-\gamma)^2}
\ll \log D+d\log(|t|+3).
\]

This bound also covers \(K=\mathbb Q\), where \(\log D=0\), because
the degree term remains positive.

## Uniform logarithmic derivative in the contour strip

Put \(\sigma_0=1-\delta/2\). Under the hypothesis every nontrivial
zero has \(\beta\le1-\delta\). For
\(\sigma_0\le\sigma\le2\), \(u=t-\gamma\),

\[
|\sigma+it-\rho|\ge(\delta/2)\sqrt{1+u^2},\qquad
|2+it-\rho|\ge\sqrt{1+u^2}.
\]

Subtracting the two Hadamard derivatives cancels their constants and
reciprocal-zero terms. The remaining zero summand is
\(O_\delta((1+u^2)^{-1})\), absolutely summable. After removing the
gamma and elementary pole terms this gives

\[
|\zeta'_K/\zeta_K(\sigma_0+it)|
\ll_\delta \log D+d\log(|t|+3).
\]

The same bound holds uniformly on the horizontal contour segments
\(\sigma_0\le\Re s\le2\), \(|\Im s|\ge1\). The restriction on
height avoids the elementary pole at one; the final vertical line stays
a fixed distance from it even at height zero.

## Mellin inversion and contour shift

The weight is continuous, compactly supported, and piecewise smooth, with
\(0\le w\le3\) and \(\int w=1\). Its Mellin transform is entire.
Two integrations by parts give
\(\widehat w(\sigma+it)=O((1+|t|)^{-2})\), uniformly on
\(3/4\le\sigma\le2\). The first boundary term vanishes; the second
uses bounded one-sided derivatives. No globally continuously
differentiable extension at the support endpoints is assumed.

Mellin inversion on \(\Re s=2\) is absolutely convergent. Its exchange
with the Dedekind logarithmic-derivative Dirichlet series is justified by
the same absolute convergence. The contour moves to \(\sigma_0\),
crossing only the pole at one, with normalized residue
\(\widehat w(1)=1\). The horizontal integrals vanish by the uniform
strip bound and quadratic Mellin decay. The remaining vertical integral
is bounded by

\[
O_\delta\left(x^{-\delta/2}
 \int_{\mathbb R}\frac{\log D+d\log(|t|+3)}{1+t^2}\,dt\right)
=O_\delta((\log D+d)x^{-\delta/2}).
\]

## Prime powers, including ramified primes

For every rational prime \(p\), with residue degrees \(f_i\),

\[
\Lambda_K(p^j)/\log p=\sum_{f_i\mid j}f_i\le d,
\qquad \Lambda_K(p)=P_K(p)\log p.
\]

The inequality remains valid at ramified primes because
\(\sum_i e_i f_i=d\). The terms of exponent at least two contribute
at most

\[
\frac{3d}{x}\sum_{p\le\sqrt x}
\sum_{2\le j\le\log x/\log p}\log p
\le 3d x^{-1/2}\log x.
\]

Thus removing prime powers requires no separate ramification error. The
later polynomial factor-count argument separately treats primes dividing
the squarefree polynomial discriminant; that is an algebraic comparison,
not a missing term in the analytic estimate.

## Attribution and scope

Hu–Tang, Lemma 3.2, states the same smoothed estimate. Its citation is
retained as attribution, while the present proof derives the estimate
from the explicitly declared zero-free hypothesis and classical
Dedekind-zeta theory. The only nonclassical analytic hypothesis in this
deduction is \(\mathrm{ZF}_\delta\). The separate status of the external
Cureton–Thorner input and its proposed Lemma 8.1 repair is unchanged.
