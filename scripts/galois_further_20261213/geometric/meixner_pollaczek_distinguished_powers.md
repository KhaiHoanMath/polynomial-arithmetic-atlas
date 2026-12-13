# Meixner–Pollaczek: complete groups at the distinguished shifts

## Attribution and relation to the stronger Meixner theorem

This is an explicit corollary of the Atlas
[2,198-shape Meixner theorem](meixner-2198-shapes-all-powers.html)
and the exact classical transformation below. The companion
[parallel Meixner proof](meixner-distinguished-powers.html#meixner-parallel-work-comparison)
independently establishes the displayed smaller scopes and evaluates
all rational arithmetic constants. This note does not claim a separate
new Meixner geometric range or replace the stronger 2,198-shape result.
Its present Pollaczek statement keeps the explicitly listed 182-shape
subrange, the uniform parity range, and the degree-dependent condition.

## Exact statement {#meixner-pollaczek-distinguished-powers-theorem}

The angular coordinate is the indeterminate \(T=e^{i\varphi}\).
Fix \(\lambda>0\), \(A\in\mathbb C^*\), and positive integers
\(n,d,b\). Consider either of the standard Meixner–Pollaczek
polynomials
\[
 P_n^{(\lambda)}\bigl(i(AX^d+\lambda);T^b\bigr),\qquad
 P_n^{(\lambda)}\bigl(i(AX^d-\lambda);T^b\bigr).             \tag{P1}
\]
As \(A\) ranges over \(\mathbb C^*\), these include every
nonzero spectral scale at the two shifts \(\pm i\lambda\).

Assume at least one of the following, separately quantified conditions:

1. \(n\le20\), or \(n\) is odd, or \(d\) is odd.
2. \(2\lambda=u/v\), in lowest positive terms, with
   \(u+20v\le110\). These are 182 shape values \(2\lambda\),
   including every integer from one through ninety.
3. \(2\lambda=u/v\), in lowest positive terms, with
   \(n\ge21\), \(v\le n/2\), and
   \(4\{u+(n-1)v\}<n^2\).

Put \(J=\gcd(n,d)\). Both polynomials in (P1) are irreducible
over \(\mathbb C(T)\), and their exact geometric group is
\[
 \boxed{G_{n,d,J}=\{(v,\sigma)\in(\mathbb Z/d)^n\rtimes S_n:
                              \sum_i v_i=0\pmod J\}.}       \tag{P2}
\]
It has order \(n!d^n/J\), with root action
\((i,j)\mapsto(\sigma(i),j+v_i)\). This includes the linear
index \(n=1\), where \(J=1\) and the group is \(C_d\).

For rational \(\lambda,A\), both polynomials have coefficients
in \(\mathbb Q(T)\). Their exact constants are
\[
 K=\mathbb Q(\zeta_d,\theta),\qquad\theta^J=\kappa,
 \quad
 \kappa=\begin{cases}
 (-1)^n(2\lambda)_n/A^n,&\text{the plus sign in (P1)},\\
 (2\lambda)_n/A^n,&\text{the minus sign in (P1)}.
 \end{cases}                                                 \tag{P3}
\]
The exact arithmetic action is
\[
 (i,j)\mapsto(\sigma(i),u j+v_i),\qquad
 \zeta_J^{\sum_i v_i}=\tau(\theta)/\theta,
 \quad\tau(\zeta_d)=\zeta_d^u.                               \tag{P4}
\]
The [explicit rational-radical table in the Meixner proof](meixner-distinguished-powers.html#meixner-rational-constants)
evaluates \([K:\mathbb Q]\) and every allowed pair \((u,\sum v_i)\)
in (P4) using only the rational prime valuations of \(\kappa\)
and one quadratic Kronecker character. No auxiliary Galois group or
relation rank remains to be found.

## Proof by the exact Meixner identity

Write
\[
 Q_{n,a}(Y,p)=\sum_{j=0}^n\binom nj
             Y^{\underline j}(a+j)_{n-j}p^{n-j}.
\]
The terminating hypergeometric definitions give
\[
 P_n^{(\lambda)}(Z;T)=
 \frac{(T^2-1)^n}{n!T^n}
 Q_{n,2\lambda}\left(-\lambda-iZ,
                            \frac{T^2}{T^2-1}\right).       \tag{P5}
\]
For the plus sign in (P1), the spectral argument on the right is
\(AX^d\); for the minus sign it is \(AX^d-2\lambda\).
Replacing \(T\) by \(T^b\) gives the native Meixner parameter
power \(c=T^{2b}\). The scalar in (P5) is a nonzero element of
the parameter field, so it changes neither roots nor splitting field.

The [Meixner perfect-power-fiber theorem](meixner-distinguished-powers.html#meixner-distinguished-shift-odd-powers-theorem)
and its [182-shape and explicit degree-range corollary](meixner-distinguished-powers.html#meixner-rational-shape-completion)
apply with \(a=2\lambda\), \(D=1\), and native exponent \(2b\).
They give exactly (P2), and their norm constants give (P3) and (P4).
Since the right side of (P5) has rational coefficients when
\(\lambda,A\) are rational, this also proves the claimed coefficient
field without adjoining \(i\). Every asserted irreducibility and
arithmetic conclusion therefore follows over the stated field.

## Scope and sources

The earlier Atlas positive-shape Pollaczek theorem already determined
the symmetric seed and every spectral shift except \(\pm i\lambda\).
This note completes those two distinguished shifts in the three
explicit scopes above. It does not promote the broad arbitrary-complex-
shape entry to a complete classification, or assert the remaining
even-index and even-power cases for every positive real shape.

The standard definitions and identity (P5) are supplied by NIST DLMF
[18.20.7](https://dlmf.nist.gov/18.20.E7) and
[18.20.10](https://dlmf.nist.gov/18.20.E10). The Galois
deductions are applications of the credited Meixner theorem, with a
parallel proof in the linked supplement: the Wronskian
obstruction excludes all odd perfect-power fibers, the degree-twenty
square-fiber certificates are exact polynomial identities, and the
upper-half-prime lemma supplies the unbounded rational-shape scope.
No historical-priority claim is made.
