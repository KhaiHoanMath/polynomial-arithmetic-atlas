# Classical Lommel polynomials with powers of the order and argument

<span id="lommel-native-power-groups-theorem"></span>

## The family and theorem

Let \(k\) have characteristic zero, \(T\) be transcendental, \(\gamma,\eta\in k^\times\) and \(b\in\mathbb Z\setminus\{0\}\). Use the recurrence
\[
 h_{-1}=0,\qquad h_0=1,\qquad
 h_{j+1}(X;a)=2X(a+j)h_j(X;a)-h_{j-1}(X;a).
\]
For \(n=2m+\varepsilon\ge2\), \(\varepsilon\in\{0,1\}\), and \(d\ge1\), put \(r=2d\). Then
\[
 \frac{h_n(\gamma X^d;\eta T^b)}{X^{d\varepsilon}}
\]
is irreducible of degree \(rm\) over \(\overline{k}(T)\). The geometric group is \(C_r\wr S_m\). The arithmetic group over \(k(T)\) is \(C_r^m\rtimes(S_m\times\operatorname{Gal}(k(\zeta_r)/k))\), with constants \(k(\zeta_r)\). Before division the odd member has zero of multiplicity \(d\). The residuals at \(n=0,1\) are units.

## The cycles and the reflected pole

The [free-order proof](lommel-free-order-complete-groups.html) proves by recurrence that
\[
 h_n(X;a)=\sum_{j=0}^m(-1)^j\binom{n-j}{j}
 (a+j)_{n-2j}(2X)^{n-2j}.
\]
At \(a=1-h,\ 1\le h\le m\), the highest \(h\) coefficients in the folded variable \(X^2\) vanish simply. Reindexing gives
\[
 h_n(X;1-h)=(-1)^h h_{n-2h}(X;h+1).
\]
For positive \(v=h+1\) the monic recurrence coefficient multiplying the preceding lower-degree term with a minus sign is \(1/(4(v+j-1)(v+j))>0\) for \(j\ge1\). The usual induction on the signs at consecutive roots gives simple, interlacing real zeros. Parity leaves a single zero only in odd degree. Thus the remaining folded roots are simple and nonzero. The [reciprocal cluster argument](native-parameter-cover-method.html#local-cycles) gives the \(h\)-cycle. For \(h\ge2\) each witness \(1-h\) is nonzero, so all these cycles survive \(a=\eta T^b\), yielding the folded group \(S_m\).

The isolated pole at \(h=1\) lies at \(a=0\), where powers may ramify. Reversing the \(n-2j\) factors in each rising factorial gives the identity
\[
 h_n(X;1-n-a)=(-1)^n h_n(X;a).
\]
It carries the isolated simple folded pole to \(a=1-n\ne0\), where the power map is unramified. The change by \(\gamma\) divides the folded roots by \(\gamma^2\) and preserves their valuations. Thus one obtains \((-1,0,\ldots,0)\) even when \(m=1\). The [radical block argument](native-parameter-cover-method.html#radical-blocks) proves the theorem without adjoining any additional constant for \(\gamma\) or \(\eta\).

[Kim and Stanton, *Three families of \(q\)-Lommel polynomials*, Definition 2.1](https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf) gives the related monic normalization in the variable \(2X\).
