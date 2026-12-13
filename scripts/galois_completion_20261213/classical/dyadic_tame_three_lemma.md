# A dyadic quotient lemma at upper break ten thirds

## Statement

Let \(M/\mathbb Q\) be a finite Galois extension unramified at every
finite prime except two. Suppose its last upper break at two is at most
\(10/3\), and its tame inertia order divides three. Then
\(\operatorname{Gal}(M/\mathbb Q)\) is a 2-group.

This lemma completes the degree-valuation-five case for the
coefficient-sixteen Perron polynomial once combined with the preceding
exact quadratic obstruction.

## Proof

Write \(N=[M:\mathbb Q]\) and \(h\) for its inertia order.
If \(h=1\), Minkowski gives \(M=\mathbb Q\).
Otherwise \(h=2^a\) or \(h=3\cdot2^a\), and the upper-filtration integral
gives
\[
 \operatorname{rd}(M)
 \le 2^{(13/3)(1-1/h)}<2^{13/3}<20.329.
 \tag{1}
\]
The rightmost column of Odlyzko's unconditional Table 2, row 600,
therefore gives \(N<600\). The description (ii) of those tables says
explicitly that the rightmost bound applies to all signatures and all
degrees at least the displayed degree.

Assume \(N\) is not a power of two. Harbater's Theorem 2.25 gives
\(N\ge272\). Since \(h\mid N\), the remaining possibilities are narrowed
as follows; every numerical comparison is a strict rational-power
inequality, checked exactly by raising to its denominator.

| Inertia \(h\) | Bound for exponent in (1) | Odlyzko row and bound | Residual non-2 degree \(N\ge272\) |
|---|---|---|---|
| \(2^a\le32\) | \(403/96\) | \(200:\ 18.379\) | None |
| \(64\) | \(273/64\) | \(300:\ 19.237\) | None: the only non-2 multiple below 300 is 192 |
| \(128\) | \(1651/384\) | \(400:\ 19.742\) | 384 |
| \(2^a\ge256\) | Initial \(N<600\) | Divisibility | None: allowed multiples 256, 512 are powers of two |
| \(3\cdot2^a\le48\) | \(611/144\) | \(260:\ 18.955\) | None |
| \(96\) | \(1235/288\) | \(360:\ 19.567\) | 288 |
| \(192\) or \(384\) | \(4979/1152\) | \(480:\ 20.023\) | 384 |

This table exhausts \(h<600\). Thus \(N\) would be 288 or 384.

Both orders involve only the primes two and three, so Burnside's
\(p^a q^b\) theorem makes \(G=\operatorname{Gal}(M/\mathbb Q)\)
solvable. Every proper quotient of \(G\) has order at most \(N/2<272\).
It too occurs as a Galois group unramified outside two, so Harbater
makes every proper quotient a 2-group.

Choose a minimal nontrivial normal subgroup \(A\) of the solvable group
\(G\). It is elementary abelian of prime-power order. As \(G/A\) is a
2-group while \(G\) is not, that prime must be three, and \(A\) must
contain the entire three-part of \(G\). Therefore
\[
 (|A|,|G/A|)=(9,32)\quad\hbox{or}\quad(3,128).
\]
Let \(P\) be a Sylow 2-subgroup of \(G\). Since \(A\) is the full
normal three-part, \(G=AP\) and \(A\cap P=1\).

The action of \(P\) on \(A\) must be faithful. Indeed its kernel
\(C_P(A)\) is normal in \(P\) and commutes with \(A\), hence is normal
in \(G=AP\). If nontrivial, quotienting by it would give a proper
quotient in which the nontrivial odd group \(A\) still injects,
contrary to the preceding paragraph. Thus
\[
 P\hookrightarrow\operatorname{Aut}(A).
\]
For \(A=C_3^2\), the automorphism group is
\(\operatorname{GL}_2(\mathbb F_3)\), of order
\((3^2-1)(3^2-3)=48\), whose two-part is 16; it cannot contain
\(|P|=32\). For \(A=C_3\), its automorphism group has order two
and cannot contain \(|P|=128\). Both remaining degrees are impossible.

This proves the lemma.

## Application to coefficient sixteen and \(v_2(n)=5\)

In the previously proved local calculation, \(q=2^{5-3}=4\).
The top q-root normal closure has tame degree \(q-1=3\);
the intermediate bases are three quadratic extensions.
After passing to a common maximal unramified base, the tame cubic
extension is unique. Conjugate composita and descending those wild
quadratic bases therefore preserve tame inertia dividing three.

The exact upper bound is
\[
 \varphi_1(\varphi_3(\varphi_7(29/3)))=10/3.
\]
The lemma applies to the transposition quotient. Since \(n\ge32>26\),
the complete coefficient-budget obstruction already excludes
\(\mathbb Q(\sqrt2)\) from the root field. The transposition subgroup
is therefore transitive, and the group is \(S_n\).

Thus the coefficient-sixteen theorem extends to every \(n\ge2\)
with \(v_2(n)\ne4\), equivalently \(n\not\equiv16\pmod{32}\).
The remaining degree-valuation-four case is unchanged.

## Inspected sources

- A. M. Odlyzko, *Discriminant bounds*, 29 November 1976,
  unconditional Table 2, rightmost column, rows 200, 260, 300, 360, 400,
  480,600:
  <https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.table2>.
  The all-signature and all-larger-degree interpretation is stated in
  description (ii):
  <https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.tables.txt>.
  Both original files were directly inspected.
- D. Harbater, *Galois groups with prescribed ramification*,
  Theorem 2.25, preprint p. 23:
  <https://www2.math.upenn.edu/~harbater/amsppre.pdf>.
- W. Burnside, *On groups of order \(p^\alpha q^\beta\)*,
  Proc. London Math. Soc. (2) 1 (1904), 388–392.
  The full three-page proof in A. Putman, *Burnside's \(p^a q^b\)-theorem*,
  Theorem A, was directly inspected:
  <https://academicweb.nd.edu/~andyp/notes/BurnsidePQ.pdf>.
  Attribution to Burnside is retained; the historical paper itself
  was not inspected.


## Exact replay

The seven strict inequalities and every remaining inertia/degree pair are
checked using integer and rational arithmetic by:

    python scripts/galois_completion_20261213/classical/verify_dyadic_tame_three.py

The resulting dyadic_tame_three_checks.json is the standalone exact
certificate. The solvable-group elimination is the written argument above.
