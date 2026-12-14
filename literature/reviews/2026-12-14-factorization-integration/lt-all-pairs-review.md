# Independent review: all-pairs Lanneau–Thiffeault trace correspondence

Reviewed 14 December 2026 against Atlas commit
a58db545eac722ffc776fc74025d1fe52774d16c.

## Conclusion

The supplied all-pairs structural theorem is correct. The proof applies to
every integer pair \(0<a<b\), including noncoprime parameters, and proves:

- every monic rational irreducible factor of \(L_{a,b}\) is self-reciprocal
  of even degree;
- every monic irreducible trace factor lifts irreducibly;
- distinct factors and their multiplicities are preserved.

This is a complete reduction, not a classification of all remaining trace
factors or Galois groups. The existing record
lanneauthiffeault-polynomials should retain **Partial / Partial**.
The standalone proof chapter belongs in the existing family guide. It
should not be a completed-family card in “New results at a glance”.

## Primary sources independently inspected

1. Filaseta–Solan, *An extension of a theorem of Ljunggren*,
   Math. Scand. 84 (1999), 5–10:
   <https://journals.msp.org/mscand/article/download/968/967/999>.
   Theorem 2 is on printed page 7; the reciprocal convention on page 6
   permits either sign. The theorem really does permit arbitrary signs
   in the five nonzero coefficients. Its absolute reciprocal-product
   coefficient sum is 25. The conclusion concerns every integral
   factorization, rather than merely the existence of some reciprocal
   divisor.
2. Banerjee–Kundu, *Factorization of composition of reciprocal polynomials
   with monomials*, J. Number Theory 256 (2024), 79–96:
   <https://doi.org/10.1016/j.jnt.2023.09.001>.
   The publisher-indexed Theorem 1 states that every irreducible factor
   of \(f(X^m)\) is unimodular, hence reciprocal, when \(f\) is monic,
   irreducible and has a unit-circle root. The direct embedding proof
   in the supplied note proves precisely the needed result independently.
3. Hironaka, *Small dilatation mapping classes coming from the simplest
   hyperbolic braid*, AGT 10 (2010), 2041–2060:
   <https://msp.org/agt/2010/10-4/agt-v10-n4-p06-p.pdf>.
   Page 2042 gives the family normalization for \(0<a<b\).
4. Milne, *Fields and Galois Theory*, v5.10 (2022), Theorem 5.30:
   <https://www.jmilne.org/math/CourseNotes/FT.pdf>.
   Exponent-two Kummer theory gives the splitting-field description added
   to the reader edition. No unknown squareclass rank is replaced by a
   claimed full signed group.

## Proof audit

### 1. The exceptional ratios are exactly \(b=2a,3a\)

Writing \(L=A-B\), where \(A=1+X^{2b}\) and
\(B=X^{b-a}+X^b+X^{b+a}\), gives positive coefficient mass 13 and
negative mass 12 in \(L^2\), before cancellation. The positive exponents
below \(2b\) are \(0,2b-2a,2b-a\), and the negative exponents below \(2b\)
are \(b-a,b,b+a\). Comparing them gives:

\[
\begin{array}{c|cc}
&2b-2a&2b-a\\ \hline
b-a&b=a&b=0\\
b&b=2a&b=a\\
b+a&b=3a&b=2a
\end{array}
\]

Only the two claimed ratios are allowed by \(0<a<b\). Reflection
accounts for every exponent above \(2b\); neither support contributes a
further cross-sign collision at \(2b\). Hence the norm is 25 away from
those ratios. In fact it is 13 at \(b=2a\), and 21 at \(b=3a\).

### 2. The signed criterion forces every irreducible factor to be reciprocal

If \(L=gh\) and \(g\) is not reciprocal, Filaseta–Solan makes \(h\)
reciprocal up to sign. Since \(L^*=L\), cancellation of \(h\) in
\(gh=\epsilon g^*h\) forces \(g=\epsilon g^*\), a contradiction.
Gauss's lemma provides integral factors. Coprimality of \(a,b\) is
irrelevant to this argument.

### 3. The power-substitution step is valid

An irreducible factor \(h\) of \(f(X^m)\) contains a root \(\beta\)
with \(\beta^m=\gamma\), a root of the irreducible polynomial \(f\).
An embedding sending \(\gamma\) to a fixed unit-circle conjugate
extends to \(\mathbb Q(\beta)\). Its image \(\beta'\) is a unit-circle
root of \(h\). Complex conjugation provides the inverse root of \(h\);
irreducibility and the involution on reciprocals imply \(h^*=\pm h\).
No assumption about a common splitting field of all factors is used.

For the two base polynomials, the trace polynomials
\(Y^2-Y-3\) and \(Y^3-4Y-1\) are irreducible and each has a root in
\((-2,-1)\). In that real embedding the discriminant \(y^2-4\) is
negative, so the lift has twice the trace degree. This proves
irreducibility and the unit-circle property of both bases. The argument
therefore treats \(L_{a,2a}\) and \(L_{a,3a}\) for every \(a\ge1\).

### 4. Signs and multiplicities have no missing boundary

The values at \(1,-1\) exclude anti-reciprocal factors, reciprocal
odd-degree factors and the two linear possibilities. In the all-pairs
setting the extra parity case \(a,b\) both even has \(L(-1)=-1\);
the supplied extension includes it correctly.

If an irreducible factor \(h\) of a trace lift has degree \(2r\),
reciprocity writes it uniquely as \(X^rH(X+X^{-1})\) with \(H\)
monic integral of degree \(r\). A root gives a common zero of \(H\)
and the irreducible trace factor \(q\); hence \(q\mid H\).
The degree bound from divisibility of \(h\) into the lift gives
\(\deg H\le\deg q\), so equality holds. This proves irreducibility
of the whole lift, not merely a two-to-one root correspondence.
Distinct trace polynomials have distinct lifts, so multiplicities
are preserved even without imposing a prior squarefreeness assertion.

## Important editorial boundary

The existing catalogue definition is coprime. Its statement that the
only possible cyclotomic factors are \(\Phi_6,\Phi_{10},\Phi_{12}\)
must remain attached to that scope. It would be false to expand the
definition to all positive pairs while retaining that list. For example,

\[
\Phi_{18}(X)=\Phi_6(X^3)\mid L_{3,18}(X),\qquad
\Phi_{30}(X)\mid L_{5,30}(X).
\]

The proposed manifest preserves the old definition and all Galois text.
It explains the wider structural theorem separately, retains the finite
coprime certificate counts, and adds links to the new chapter.

## Exact diagnostics

The independent script lt-all-pairs-checks.py was run successfully.
It checks both rational factorizations for **496 pairs**
\(0<a<b\le32\), including **173 noncoprime pairs**.
For each pair it verifies the trace identity, reciprocal symmetry,
even factor degrees, multiplicity correspondence, the coefficient norm,
and both endpoint values. A separate sparse-support calculation checks
all **124,750 pairs** with \(b\le500\).

The script also checks the coprime-scope counterexamples above and the
base Galois-group orders 8 and 24. These are diagnostics of the proof and
its boundaries. They do not certify an unrestricted family
factorization or Galois classification.

## Reader-edition files

- lt-all-pairs.md and lt-all-pairs.html: the supplied proof, with
  publication-only prose removed, a splitting-field explanation,
  the coprime-scope boundary and a checked example.
- lt-all-pairs.json: proposed existing-record update and primary sources.
- lt-all-pairs-checks.py and lt-all-pairs-checks.json: reproducible
  independent exact diagnostics.

The source attachment has not been modified. No global catalogue,
highlight, family-organization file or remote branch was changed by
this review.
