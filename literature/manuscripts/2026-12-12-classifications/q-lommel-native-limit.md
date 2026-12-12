# A Lommel limit compatible with powers of the parameters

<span id="q-lommel-native-limit-theorem"></span>

## A criterion for a monic parity recurrence

Let \(c,q\) be independent parameters over a characteristic-zero field \(k\). Consider a recurrence
\[
 P_0=1,\quad P_1=Y,\quad P_{j+1}=YP_j-\lambda_j(c,q)P_{j-1},
 \qquad j\ge1.
\]
Assume that for a further indeterminate \(u\), at \(c=1-u\delta,\ q=1-\delta\), one has
\[
 \delta^2\lambda_j(1-u\delta,1-\delta)
 =\frac1{(u+j-1)(u+j)}+O(\delta)
\]
as a formal series in \(\delta\), for every \(1\le j<n\). For \(n=2m+\varepsilon\ge2\), \(\varepsilon\in\{0,1\}\), and \(d\ge1\), the residual
\[
 P_n(X^d;c,q)/X^{d\varepsilon}
\]
has geometric group \(C_{2d}\wr S_m\) after any dominant integral monomial substitution in \(c,q\). Its exact arithmetic action is the [cyclotomic action on the \(m\) radical blocks](native-parameter-cover-method.html#radical-blocks), with constant field \(k(\zeta_{2d})\).

## A specialization with unchanged residue field

It suffices to take \(c=C^a,\ q=Q^b\) for all \(a,b\ge1\), by the [monomial change theorem](native-parameter-cover-method.html#monomial-covers). Write \(\Omega=\overline{k}\), take \(\delta=T^d\), and choose
\[
 C=(1-uT^d)^{1/a},\qquad Q=(1-T^d)^{1/b}
\]
with constant coefficient one in \(\Omega(u)[[T]]\). The two series are algebraically independent, since \(T^d=1-Q^b\) and \(u=(1-C^a)/(1-Q^b)\). The field \(\Omega(u,T,C,Q)\subseteq\Omega(u)((T))\) is finite over \(\Omega(C,Q)\). Its residue field is precisely \(\Omega(u)\), since it contains \(\Omega(u)\) and lies in the displayed Laurent series field.

Put \(\widehat P_j(Z)=\delta^jP_j(Z/\delta;C^a,Q^b)\). The newly scaled recurrence coefficients are \(\delta^2\lambda_j\), regular at \(T=0\). Thus the specialized sequence is
\[
 M_j(Z;u)=\frac{h_j(Z/2;u)}{(u)_j},\qquad
 M_{j+1}=ZM_j-\frac{M_{j-1}}{(u+j-1)(u+j)}.
\]
Here \(h_j\) is the [classical free-order Lommel family](lommel-free-order-complete-groups.html), and \(M_j\) has the [monic convention of Kim and Stanton, Definition 2.1](https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf).

## Preserving the input power

The identity
\[
 \frac{\widehat P_n(X^d)}{X^{d\varepsilon}}
 =T^{d(n-\varepsilon)}
 \left.\frac{P_n(Y^d;C^a,Q^b)}{Y^{d\varepsilon}}\right|_{Y=X/T}
\]
shows why the choice \(\delta=T^d\) matters. The variable change is defined over the chosen field. The left side is monic and reduces to \(M_n(X^d;u)/X^{d\varepsilon}\), separable of the same degree \(2dm\), with full group \(C_{2d}\wr S_m\) by the classical theorem at scale \(1/2\). The [specialization principle](native-parameter-cover-method.html#local-cycles) puts that group inside the generic group after the extension, hence also before the extension. Parity bounds the generic group by precisely this wreath product, giving equality.

The [classical \(q\)-Lommel](q-lommel-classical-native-groups.html) and [even–odd \(q\)-Lommel](q-lommel-evenodd-native-groups.html) recurrences verify the hypothesis with their different coefficient numerators. The [type R-I recurrence](q-lommel-type-ri-native-groups.html) uses a different limit.
