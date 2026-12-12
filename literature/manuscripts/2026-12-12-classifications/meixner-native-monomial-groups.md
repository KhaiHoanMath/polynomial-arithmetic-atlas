# Meixner polynomials under monomial parameter maps

<span id="meixner-native-monomial-groups-theorem"></span>

## The family and the result

Let \(k\) have characteristic zero. For independent \(T_1,T_2\), take
\[
 \beta=\eta_1T_1^pT_2^s,\qquad c=\eta_2T_1^rT_2^t,\qquad
 \eta_i\in k^\times,\quad p,s,r,t\in\mathbb Z,\quad pt-rs\ne0 .
\]
The [Meixner normalization](https://dlmf.nist.gov/18.20.E7) is
\[
 M_n(Y;\beta,c)={}_2F_1(-n,-Y;\beta;1-1/c).
\]
For every \(n,d\ge1\), the polynomial \(M_n(X^d;\beta,c)\) is irreducible of degree \(nd\) over \(\overline{k}(T_1,T_2)\). The geometric group and arithmetic group over the corresponding function fields are
\[
 C_d\wr S_n,\qquad C_d^n\rtimes\bigl(S_n\times\operatorname{Gal}(k(\zeta_d)/k)\bigr).
\]
The constant field over \(k(T_1,T_2)\) is exactly \(k(\zeta_d)\). Index zero gives \(1\).

The [general Meixner composition theorem](meixner-rational-composition-groups.html) proves this for every fixed rational map of the input, with the map's own monodromy on each block. It uses [inertia at the first grid point](newton-pencil-composition-groups.html#first-grid-point) for the shape substitution in degrees at least two. For the powers \(X^d\), a direct proof by a Laguerre limit explains why simultaneous powers of both shapes preserve every radical block.

## The scaled Laguerre limit

By the [monomial change theorem](native-parameter-cover-method.html#monomial-covers) it suffices to take \(\beta=A^a,\ c=Q^b\) for independent \(A,Q\) and \(a,b\ge1\). Write
\[
 F_n(Y;\beta,z)=(\beta)_n M_n(Y;\beta,c)
 =\sum_{j=0}^n\binom nj(\beta+j)_{n-j}Y^{\underline j}z^j,
 \qquad z=1-Q^{-b}.
\]
Here \(Y^{\underline j}=\prod_{i=0}^{j-1}(Y-i)\). Scaling the variable to \(W=zY\) gives a monic polynomial in \(W\),
\[
 F_n(W/z;\beta,z)=
 \sum_{j=0}^n\binom nj(\beta+j)_{n-j}\prod_{i=0}^{j-1}(W-iz).
\]
At \(Q=1\) it reduces to \(n!L_n^{(A^a-1)}(-W)\), by [DLMF 18.5.12](https://dlmf.nist.gov/18.5.E12).

The [Laguerre cycle calculation](laguerre-native-power-groups.html) produces a single \(h\)-cycle at shape \(-h\). For the shifted shape \(A^a-1\), these occur at \(A^a=1-h\), all nonzero for \(2\le h\le n\). Hence the same cycles persist, giving \(S_n\). The [specialization principle](native-parameter-cover-method.html#local-cycles) proves this full base group for the Meixner polynomial. Scaling a base root by \(z\) does not change its splitting field. We handle the radical step in the original variable, so no \(d\)-th root of \(z\) enters the argument.

## An isolated zero in the original variable

For \(n\ge2\) the value \(\beta=1-n\) is nonzero and
\[
 F_n(Y;1-n,z)=z^n\prod_{i=0}^{n-1}(Y-i).
\]
Here the constant coefficient \((\beta)_n\) vanishes to first order, and exactly one of the distinct roots is zero. At each preimage of \(1-n\) under \(A\mapsto A^a\) the root valuation vector is \((1,0,\ldots,0)\). For \(n=1\), the root \(A^aQ^b/(1-Q^b)\) has a simple pole at \(Q=1\). In both cases the [radical block criterion](native-parameter-cover-method.html#radical-blocks) gives the asserted full group and constants. This proof uses the independence of the two parameters throughout.
