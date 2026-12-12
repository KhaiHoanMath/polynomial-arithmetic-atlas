# Laguerre polynomials with powers of both shape and argument

<span id="laguerre-native-power-groups-theorem"></span>

## The result

Let \(k\) have characteristic zero and \(T\) be transcendental. For every \(n,d\ge1\), every integer \(b\ne0\) and every \(\eta\in k^\times\),
\[
 L_n^{(\eta T^b)}(X^d)
\]
is irreducible of degree \(nd\) over \(\overline{k}(T)\). The geometric group, arithmetic group over \(k(T)\), and exact constant field are respectively
\[
 C_d\wr S_n,\qquad
 C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k)),\qquad
 k(\zeta_d).
\]
The member of index zero is \(1\). Fixed numerical shapes lead to separate arithmetic questions.

## Why the shape power preserves all cycles

Use the expansion [DLMF 18.5.12](https://dlmf.nist.gov/18.5.E12)
\[
 L_n^{(\alpha)}(Z)
 =\sum_{j=0}^n\frac{(-1)^j(\alpha+j+1)_{n-j}}{j!(n-j)!} Z^j.
\]
At \(\alpha=-h\), \(1\le h\le n\), direct reindexing gives
\[
 L_n^{(-h)}(Z)=(-Z)^h\frac{(n-h)!}{n!}L_{n-h}^{(h)}(Z).
\]
The last factor has nonzero constant term and simple roots. Indeed the [Laguerre differential equation](https://dlmf.nist.gov/18.8) has nonzero leading coefficient away from zero, so a multiple nonzero root would force all derivatives there to vanish. The constant coefficient \((\alpha+1)_n/n!\) has a simple zero in the parameter. Thus the cluster at zero is Eisenstein of length \(h\) while all other roots lift unramified.

Every value \(-h\) is nonzero. At any preimage under \(\alpha=\eta T^b\) the parameter map is unramified, including for \(b<0\). The [local cycle argument](native-parameter-cover-method.html#local-cycles) retains the whole \(S_n\). At \(\alpha=-1\), precisely one root has order one and the others are units, giving the valuation vector \((1,0,\ldots,0)\). The [radical block argument](native-parameter-cover-method.html#radical-blocks) gives the theorem for all \(d\). This includes \(n=1\), where the equation is \(X^d=1+\eta T^b\).

The [earlier input-power proof](generic-laguerre-complete-groups.html) treats the original independent shape. Its ramification witnesses at nonzero fibers explain why introducing an arbitrary shape power adds no exceptions.
