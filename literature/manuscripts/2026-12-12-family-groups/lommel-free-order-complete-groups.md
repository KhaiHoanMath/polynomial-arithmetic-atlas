# Free-order Lommel polynomials: exact groups for every input power

<span id="lommel-free-order-complete-groups-theorem"></span>

## Complete theorem

Let \(k\) be any characteristic-zero field, let \(a\) be transcendental over \(k\), and define the classical Lommel polynomials by

\[
h_{-1}=0,\qquad h_0=1,\qquad
h_{n+1}(X;a)=2X(a+n)h_n(X;a)-h_{n-1}(X;a).
\tag{1}
\]

For every \(n\ge2\), \(d\ge1\), and \(\gamma\in k^*\), put \(m=\lfloor n/2\rfloor\), \(\varepsilon=n\bmod2\), \(r=2d\). Then the parity residual

\[
\mathcal H_{n,d,\gamma}(X;a)
=\frac{h_n(\gamma X^d;a)}{X^{d\varepsilon}}
\tag{2}
\]

has exact geometric group

\[
\boxed{\operatorname{Gal}(\mathcal H_{n,d,\gamma}/\overline{k}(a))
=C_{2d}\wr S_m,}
\tag{3}
\]

and exact arithmetic group

\[
\boxed{\operatorname{Gal}(\mathcal H_{n,d,\gamma}/k(a))
=C_r^m\rtimes\bigl(S_m\times\operatorname{Gal}(k(\zeta_r)/k)\bigr).}
\tag{4}
\]

The symmetric group permutes cyclic coordinates, and the cyclotomic group acts on all of them by its usual common unit. The exact constant field is \(k(\zeta_r)\). Every residual (2) is irreducible. The indices \(n=0,1\) have unit residuals and trivial splitting groups.

The free order is indeterminate throughout. The raw odd polynomial has exactly the central factor \(X^d\); its remaining factor is the irreducible residual (2), of degree \(2dm\).

## 1. A reflection identity at all needed parameter values

Induction in (1) gives the coefficient formula

\[
h_n(X;a)=\sum_{j=0}^{\lfloor n/2\rfloor}
(-1)^j\binom{n-j}{j}(a+j)_{n-2j}(2X)^{n-2j}.
\tag{5}
\]

For example, comparing the coefficient at index \(j\) in the recurrence reduces to Pascal's identity and

\[
j\binom{n-j}{j}
=(n-2j+1)\binom{n-j}{j-1};
\]

the endpoint coefficients follow directly from the recurrence. Thus (5) is a polynomial identity in \(a\).

For each \(1\le h\le m\), set \(a=1-h\). Every coefficient in (5) with \(j<h\) has a simple zero in the parameter; every coefficient with \(j\ge h\) is nonzero. Reindexing \(j=h+\ell\) and comparing factorials gives the useful exact identity

\[
\boxed{h_n(X;1-h)=(-1)^h h_{n-2h}(X;h+1).}
\tag{6}
\]

Indeed the coefficient comparison is

\[
\binom{n-h-\ell}{h+\ell}(1+\ell)_{n-2h-2\ell}
=\binom{n-2h-\ell}{\ell}(h+1+\ell)_{n-2h-2\ell}.
\tag{7}
\]

Both sides equal

\[
\frac{(n-h-\ell)!(n-2h-\ell)!}
{(h+\ell)!\,\ell!\,(n-2h-2\ell)!}.
\]

Identity (6) will certify every remaining finite root of the degenerate fibers.

## 2. Simplicity at positive order

For a positive real order \(b\), the monic normalization

\[
H_j(X;b)=\frac{h_j(X;b)}{2^j(b)_j}
\]

satisfies

\[
H_{j+1}=XH_j-\frac{1}{4(b+j-1)(b+j)}H_{j-1},\qquad j\ge1.
\tag{8}
\]

Every recurrence coefficient is strictly positive. Consequently every \(H_j\) has distinct real roots, and consecutive polynomials strictly interlace. Here is the elementary induction: at each root of \(H_j\), the value of \(H_{j+1}\) is a negative positive-scalar multiple of \(H_{j-1}\); its signs alternate along the roots of \(H_j\). This gives one root in each interior gap. Monicity and the endpoint signs give one additional root on each exterior side. These are all \(j+1\) roots, and all are simple. The induction begins with \(H_0=1\), \(H_1=X\).

Parity in (1) gives exactly one zero root in odd degree and none in even degree. Removing that forced zero and passing to squares therefore leaves distinct nonzero roots. Apply this with \(b=h+1\) in (6). These specialized polynomials have rational coefficients, so their nonzero discriminants and constant terms remain nonzero over every characteristic-zero constant field.

Write

\[
h_n(X;a)=X^\varepsilon F_n(X^2,a).
\tag{9}
\]

Then \(F_n\) has degree \(m\) in its first variable. At \(a=1-h\), it has degree exactly \(m-h\), and all its remaining roots are distinct and nonzero. Its leading coefficient has a simple parameter zero, as do exactly its highest \(h\) coefficients. Its constant coefficient is nonzero at these fibers: in even degree it is \((-1)^m\), and in odd degree it is

\[
2(-1)^m(m+1)(a+m),
\]

whose value at \(a=1-h\) is nonzero for \(h\le m\).

## 3. All cycle lengths and the base symmetric group

Work over algebraically closed constants, set \(t=a+h-1\), and reverse the folded polynomial:

\[
R(W,t)=W^mF_n(W^{-1},1-h+t).
\tag{10}
\]

At \(t=0\), exactly \(h\) roots collide at \(W=0\), while all other roots are simple units. Its constant coefficient has valuation one, its coefficients below degree \(h\) are divisible by \(t\), and its degree-\(h\) coefficient is a unit. The cluster factor is therefore Eisenstein, with Newton segment \((0,1)\) to \((h,0)\).

After \(t=u^h\), \(W=uV\), the initial equation is \(V^h+c=0\), with \(c\ne0\). Its distinct roots Hensel-lift over the field of Laurent series in \(u\); the automorphism \(u\mapsto\zeta_hu\) is an \(h\)-cycle on that cluster. All other roots lift in the original parameter \(t\) and are fixed. Thus the folded generic group contains a supported \(h\)-cycle for every \(1\le h\le m\).

For \(m\ge3\), the \(m\)-cycle gives transitivity, the \((m-1)\)-cycle gives a transitive point stabilizer, and the two-cycle gives a transposition. Double transitivity conjugates this transposition to every transposition, proving \(S_m\). For \(m=2\), the two-cycle suffices; for \(m=1\), the statement is trivial. Hence

\[
\operatorname{Gal}(F_n/\overline{k}(a))=S_m.
\tag{11}
\]

The arithmetic group is also \(S_m\): it acts on the same \(m\) roots and contains the geometric group. Thus the folded splitting field is regular over \(k\).

## 4. Every input power and arbitrary constant scaling

At \(a=0\), the case \(h=1\), precisely one folded root has a simple pole and the others are nonzero units. The folded splitting field is unramified at this place, because the reversed polynomial has only simple roots. Label the folded roots \(\rho_i\) so that

\[
v(\rho_1)=-1,\qquad v(\rho_i)=0\quad(i>1).
\tag{12}
\]

Equation (9) makes the residual (2), up to the scalar \(\gamma^\varepsilon\), equal to

\[
F_n(\gamma^2X^r,a),\qquad r=2d.
\]

Its root blocks satisfy \(X^r=\rho_i/\gamma^2\). Since \(\gamma\in k^*\), the valuations in (12) are unchanged by division by \(\gamma^2\). Over algebraically closed constants, the radicals of every unit are locally unramified, while the radical of the single simple pole gives cyclic inertia of full order \(r\). This rotates one coordinate and fixes all other root blocks.

The full group lies in \(C_r\wr S_m\), and its quotient on the folded roots is \(S_m\). Conjugating the one-coordinate inertia by lifts of \(S_m\) gives all \(m\) independent coordinate rotations. This proves (3), for every \(r=2d\), including composite exponents. In particular no root of the constant \(\gamma\) is adjoined separately.

## 5. Arithmetic group and constants

Let \(L\) be the regular folded splitting field over \(k(a)\), let \(K=k(\zeta_r)\), and choose \(\beta_i^r=\rho_i/\gamma^2\). The splitting field is

\[
E=LK(\beta_1,\ldots,\beta_m).
\]

It contains \(K\) because the ratios of roots within a block give \(\mu_r\). Regularity gives \([LK:k(a)]=m![K:k]\). The radical degree is at most \(r^m\), and after extending constants to \(\overline{k}\) it already equals \(r^m\) by (3). Therefore

\[
[E:k(a)]=r^m m![K:k].
\tag{13}
\]

Every automorphism acts as

\[
\zeta_r\mapsto\zeta_r^u,\qquad
\beta_i\mapsto\zeta_r^{c_i}\beta_{\sigma(i)}.
\]

This embeds the group into (4), and its order equals (13), so equality follows. The arithmetic-to-geometric degree ratio is \([K:k]\); since \(K\subset E\), the constant field is exactly \(K\). The geometric wreath product is transitive, proving irreducibility throughout the full stated family.

## Source and normalization

J. S. Kim and D. Stanton, *Three families of q-Lommel polynomials*, Séminaire Lotharingien de Combinatoire **87B**, article 8 (2023), Definition 2.1, use the monic normalization

\[
M_n(Z;a)=\frac{h_n(Z/2;a)}{(a)_n},\qquad
M_{j+1}=ZM_j-\frac{M_{j-1}}{(a+j-1)(a+j)}.
\]

Primary text: <https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf>.

The coefficient identity, negative-order fibers, local cycles, all-power radical kernel, and arithmetic constants are proved in this chapter. The proof has no finite computational dependency.
