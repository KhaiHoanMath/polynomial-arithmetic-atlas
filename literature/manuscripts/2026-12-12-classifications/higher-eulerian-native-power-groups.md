# Higher-order Eulerian polynomials with simultaneous powers

<span id="higher-eulerian-native-power-groups-theorem"></span>

## The theorem

For \(k\) of characteristic zero use the recurrence
\[
 C_1(X;r)=1,\qquad
 C_{n+1}(X;r)=(1+rnX)C_n(X;r)+X(1-X)\partial_X C_n(X;r).
\]
This normalization counts internal descents for positive integral \(r\). Indeed, inserting the block of \(r\) new largest letters into a word with \(j\) descents gives \(j+1\) insertion sites preserving the count and \(rn-j\) increasing it by one. For the multivariate convention including the terminal descent, see [Haglund and Visontai, §3.2, equation (19)](https://doi.org/10.1016/j.ejc.2011.10.007).

Let \(T\) be transcendental over \(k\), and take \(a,b\ge1\). For \(n\ge3\), put \(D=n-1\). Then \(C_n(X^a;T^b)\) is irreducible of degree \(aD\) over \(\overline{k}(T)\) and \(k(T)\), with respective groups
\[
 C_a\wr S_D,\qquad
 C_a^D\rtimes\bigl(S_D\times\operatorname{Gal}(k(\zeta_a)/k)\bigr).
\]
The exact constant field is \(k(\zeta_a)\). At \(n=1\) the polynomial is \(1\). At \(n=2\) its factorization and exact constants depend on the common divisor of \(a,b\), as described below.

## Why the symmetric action persists

The [generic base theorem](higher-order-eulerian-combinatorial.html#proof-combinatorial--generic-symmetric-all-degrees--coefficients-linear-in-the-parameter) gives \(S_D\) on the roots of \(C_n(X;r)\). Its [transposition argument](higher-order-eulerian-combinatorial.html#proof-combinatorial--a-geometric-transposition-in-every-positive-non-linear-degree) is important here. At \(r=-1/2\) there is just one double root, at \(X=1\), all other roots are simple, and
\[
 C_n(1;r)=\prod_{j=1}^D(1+jr)
\]
has a simple zero there. Thus geometric inertia is a transposition. These assertions persist over every algebraically closed field of characteristic zero by extension of constants from \(\overline{\mathbb Q}\).

Over algebraically closed constants the cyclic extension \(r=T^b\) ramifies only at zero and infinity. Its intersection with the base splitting field gives an abelian quotient of \(S_D\). For \(D\ge2\) the only possible nontrivial quotient of this kind is the sign quotient, ramified at \(r=-1/2\) by the transposition. Hence the intersection is trivial, and the base group after \(r=T^b\) remains \(S_D\).

## A simple pole independent of both exponents

Induction gives
\[
 C_n(0;r)=1,\qquad
 [X^D]C_n(X;r)=\prod_{j=1}^D(1+(r-1)j).
\]
Put \(r_0=1-1/D\). The successive leading multipliers \(1-j/D\) are positive for \(1\le j<D\). Thus \(C_D(X;r_0)\) has degree \(D-1\) with simple negative roots. In detail, at a previous negative root \(x\) the new value is \(x(1-x)\) times the old derivative. These values alternate in sign. The constant term is one and the leading coefficient is positive, forcing an interlacing root in each gap and one on each outer side of the previous roots, all on the negative ray. The induction starts with \(1+r_0X\).

In the final recurrence step the leading multiplier vanishes, leaving degree at most \(D-1\). The same signs force one negative root in each of the \(D-2\) interior gaps and one between the greatest preceding root and zero. These \(D-1\) distinct finite roots exhaust the degree. The coefficient of \(X^D\) has a simple zero in the parameter, so the reciprocal polynomial has one simple root moving through zero to first order. The root valuation vector is
\[
 (-1,0,\ldots,0).
\]
Since \(r_0\ne0\), the map \(T\mapsto T^b\) preserves this fiber without ramification. The [radical block argument](native-parameter-cover-method.html#radical-blocks) gives the claimed groups, constants and irreducibility for every \(a\).

## The binomial at index two {#eulerian-index-two}

Write \(g=\gcd(a,b)\), \(a=gs\), \(b=gt\). Over \(\overline{k}(T)\),
\[
 C_2(X^a;T^b)=1+T^bX^a
 =\prod_{\xi^g=-1}(T^tX^s-\xi).
\]
Each factor is irreducible, since at \(T=0\) its root valuation \(-t/s\) has denominator \(s\) in lowest terms. All roots lie in \(\overline{k}(T^{1/s})\), so the geometric group is \(C_s\). Over \(k(T)\), multiply together the factors in each Galois orbit of \(\xi\) over \(k\). Each product is irreducible because a root \(x\) gives the constant \(\xi=T^tx^s\) and has degree \(s\) over \(k(\xi)(T)\). In particular the rational factorization is
\[
 1+T^b X^a=\prod_{\substack{e\mid 2g\\e\nmid g}}\Phi_e(T^t X^s).
\]

Let \(\ell=\operatorname{lcm}(a,2g)\) and \(K=k(\zeta_\ell)\). Use compatible roots of unity obtained by taking powers of \(\zeta_\ell\), and choose \(\beta^s=\zeta_{2g}T^{-t}\). The arithmetic splitting field is \(E=K(T,\beta)\). The roots are \(\zeta_a^j\beta\), and conversely their ratios and \(T^t\beta^s\) supply \(\zeta_a\) and \(\zeta_{2g}\). Its degree over \(K(T)\) is \(s\) by valuation. To see the constants directly, choose integers \(u,v\) with \(us-vt=1\), and put \(z=\beta^vT^u\). Then
\[
 z^s=\zeta_{2g}^{v}T,\qquad \beta z^t=\zeta_{2g}^{u}.
\]
Thus \(E=K(z)\), with exact constants \(K\).

Write \(\Gamma_\ell(k)=\operatorname{Gal}(K/k)\) as a subgroup of the units modulo \(\ell\). The arithmetic group is
\[
 \bigl\{(j,w)\in(\mathbb Z/a\mathbb Z)\rtimes\Gamma_\ell(k):
         2j+1\equiv w\pmod{2g}\bigr\}.
\]
It acts by \(\beta\mapsto\zeta_a^j\beta\), \(\zeta_\ell\mapsto\zeta_\ell^w\). The congruence expresses preservation of \(\beta^sT^t=\zeta_{2g}\). For each \(w\) exactly \(s\) choices of \(j\) satisfy it, attaining the field degree \(s[K:k]\).

In particular \(b=1\) gives \(g=1\). Then \(k(\zeta_{\operatorname{lcm}(a,2)})=k(\zeta_a)\), and every pair \((j,w)\) satisfies the congruence. Thus with independent order the full wreath formula holds for every \(n\ge2\), including \(S_1\) on the single block when \(n=2\).

## Why rational order substitutions have a separate scope {#eulerian-rational-order}

The [reciprocal Eisenstein theorem](higher-eulerian-generic-powers.html) shows that \(C_n(X^a;R(t))\) is irreducible for \(n\ge2\) whenever a discrete valuation trivial on \(k\) gives \(v(R)=1\). The full wreath group can decrease. For \(n=3,\ a=2\), set
\[
 R(t)=\frac{t^2+1}{2(t^2-1)}.
\]
After clearing denominators one obtains
\[
 (t^2+1)X^4+2(t^4-1)X^2+(t^2-1)^2.
\]
The reversal is Eisenstein at a simple zero of \(t^2+1\) even over \(\overline{k}\). Put \(v=t^2-1\), \(s_0^2=t^2+1\). The squared roots are \(\alpha=-v+tv/s_0\) and \(\gamma=-v-tv/s_0\). Choose \(x^2=\alpha\). Then \(s_0=tv/(x^2+v)\) lies in \(k(t,x)\), and \(y=v/(s_0x)\) satisfies \(y^2=\gamma\). Hence the entire splitting field has degree four. The automorphism \(x\mapsto y\) sends \(s_0\) to \(-s_0\), so its square sends \(x\) to \(-x\). The group is \(C_4\) both geometrically and arithmetically. This example leaves the larger rational-parameter group problem separate from the complete simultaneous-power theorem.
