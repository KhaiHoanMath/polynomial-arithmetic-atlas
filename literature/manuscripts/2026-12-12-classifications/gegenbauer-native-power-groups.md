# Gegenbauer polynomials with powers of both shape and argument

<span id="gegenbauer-native-power-groups-theorem"></span>

## The parity residual

Let \(k\) have characteristic zero, \(T\) be transcendental and \(\lambda=\eta T^b\) with \(\eta\in k^\times\), \(b\in\mathbb Z\setminus\{0\}\). For \(n=2m+\varepsilon\ge2\), \(\varepsilon\in\{0,1\}\), and \(d\ge1\), set \(r=2d\). Then
\[
 \frac{C_n^{(\lambda)}(X^d)}{X^{d\varepsilon}}
\]
is irreducible of degree \(rm\) over \(\overline{k}(T)\). Its geometric and arithmetic groups are
\[
 C_r\wr S_m,\qquad C_r^m\rtimes\bigl(S_m\times\operatorname{Gal}(k(\zeta_r)/k)\bigr)
\]
with arithmetic base \(k(T)\) and exact constants \(k(\zeta_r)\). In odd degree the original polynomial has precisely the additional factor \(X^d\). At \(n=0,1\) the residual is a unit.

## Poles of the folded roots

By [DLMF 18.5.10](https://dlmf.nist.gov/18.5.E10),
\[
 C_n^{(\lambda)}(X)=\sum_{j=0}^m
 \frac{(-1)^j2^{n-2j}(\lambda)_{n-j}}{j!(n-2j)!}X^{n-2j}
 =X^\varepsilon B(X^2,\lambda).
\]
For \(1\le h\le m\), set \(\lambda=-(n-h)\). Precisely the terms with \(j<h\) vanish, each simply. Thus the folded degree drops by \(h\), with nonzero constant coefficient. Since \(2(n-h)\ge n\), the endpoint value \(C_n^{(\lambda)}(1)=(2\lambda)_n/n!\) is nonzero, and so is the value at \(-1\) by parity. At any other point the [Gegenbauer differential equation](https://dlmf.nist.gov/18.8)
\[
 (1-X^2)y''-(2\lambda+1)Xy'+n(n+2\lambda)y=0
\]
excludes a multiple root. The remaining folded roots are therefore distinct and nonzero.

In the reciprocal polynomial the missing \(h\) roots give an Eisenstein cluster, as in the [independent-shape calculation](gegenbauer-generic-complete-groups.html). Since \(n-h\ge1\), every preimage of this parameter under \(T\mapsto\eta T^b\) is unramified. All [supported cycles](native-parameter-cover-method.html#local-cycles) survive, giving \(S_m\). The \(h=1\) fiber at \(1-n\) has a single folded pole of order one, with every other folded root a unit. Applying the [radical block argument](native-parameter-cover-method.html#radical-blocks) to \(B(X^{2d},\lambda)\) gives both groups and the exact constants. This argument includes \(m=1\).
