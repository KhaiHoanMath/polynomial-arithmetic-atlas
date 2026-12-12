# Sparse arithmetic families: mathematical and integration audit

Date: 12 December 2026.

## Outcome

The four family theorems below pass an independent mathematical audit in their exact stated ranges. The complete arguments, rather than a bounded coefficient search, support promoting their existing catalogue Galois statuses to **Proved**. The two Kummer criteria also pass under their explicit hypotheses and belong in a shared-method note. They are not additional completed catalogue families.

| Existing record | Accepted scope | Accepted conclusion |
|---|---|---|
| `integral-sparse-quartic-complete` | Every pair \((a,t)\in\mathbb Z^2\) | Complete irreducible factorization and whole-polynomial splitting group, including all repeated cases |
| `integral-reciprocal-form-octic-complete` | Every \(A\in\mathbb Z\) | Complete irreducible factorization and exact splitting group, including every exceptional parameter |
| `dilcher-stolarsky-stern-at-most-five-terms` | Every positive index with at most five terms and every additional positive power substitution | Complete factors and exact arithmetic group, including all cyclotomic intersections |
| `necklace-level-three-two-three-indices` | \(P_{2^a3^b}(X^u)-3\), every \(a,b,u\ge1\) | Complete factors and exact simultaneous group; the residual-alone group is also determined |

No substantive mathematical counterexample or unrepaired gap was found in these newer statements. Editorial and verification improvements were made: the quartic note now contains the descent framework it uses; the octic note explains the quadratic subfield of a root field and all permutation actions; the Stern verifier explicitly rejects truncated kernel records and duplicate factorization records; source and cross-note references were cleaned up. The former dyadic Stern simplifications are not imported into the all-exponent theorem.

## 1. Integral sparse quartics

For
\[
Q_{a,t}(X)=X^4-tX^3+aX^2+1,
\]
the elementary factorization argument is exhaustive. Rational roots are \(\pm1\). A factorization into monic integral quadratics has constant coefficients both \(1\) or both \(-1\); the vanishing linear coefficient then forces the cubic coefficient to vanish. Consequently, for \(t\ne0\), reducibility is equivalent to \(t=\pm(a+2)\). For \(t=0\), the two reducible loci are exactly \(a=2-r^2\) and \(a=-2-r^2\), \(r\ge0\).

The two repeated boundaries are accounted for: \(a=-2,t=0\) gives \((X-1)^2(X+1)^2\) and trivial group; \(a=2,t=0\) gives \((X^2+1)^2\) and group \(C_2\). All other reducible even cases have a common quadratic splitting field. An irreducible even member has the four roots \(\alpha,-\alpha,\alpha^{-1},-\alpha^{-1}\) and group \(V_4\).

The non-even reducible branch has an irreducible cubic. Writing \(T=a+2\), its discriminant is
\[
-T(4T^2-13T+32).
\]
For \(T>0\) it is negative. For \(T=-n<0\), squarehood maps to the elliptic curve
\[
y^2=x^3+13x^2+128x,
\qquad (x,y)=(4n,4z).
\]
The complete descent gives only the six rational points
\[
O,(0,0),(4,\pm28),(32,\pm224).
\]
Thus the cyclic cubic exceptions are precisely \((a,|t|)=(-3,1),(-10,8)\). All other reducible members with \(t\ne0\) have group \(S_3\).

For an irreducible non-even member, the discriminant and resolvent are
\[
\Delta=16a^4-4a^3t^2-128a^2+144at^2-27t^4+256,
\qquad R(Z)=(Z-a)(Z^2-4)-t^2.
\]
The usual quartic criterion leaves a potential \(C_4\) case. Its exclusion is proved, not assumed. For an integral resolvent root \(r\), put \(h=r-a\) and \(N=h^2-4rh+16\). Then
\[
t^2=h(r^2-4).
\]
The pair-product quadratic field has squareclass \(h\), and the discriminant quadratic field has squareclass \(N\). A cyclic quartic would force \(hN\) to be square. For \(h<0\), its unique quadratic field would be imaginary, impossible for a cyclic quartic extension. For \(h>0\), every odd prime in \(h\) has even valuation because \(N\equiv16\pmod p\). If \(v_2(h)\) is even, \(h\) itself is square, contradicting the impossibility of an integral square \(r^2-4\) with \(r\ne\pm2\). If \(v_2(h)=1\), then \(v_2(N)=2\); if \(v_2(h)\ge3\) is odd, then \(v_2(N)=4\). In both remaining cases \(hN\) has odd 2-adic valuation. This exhausts the possibilities.

Therefore the resolvent/discriminant table really gives exactly \(S_4,A_4,D_4,V_4\), with no unresolved number-field square test. Searching signed divisors of \(4a-t^2\), or taking the known root zero when that coefficient vanishes, is a terminating exact arithmetic criterion.

The standard quartic criterion was checked against [Conrad, Theorem 3.6](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquartic.pdf). The special elliptic curve is also treated in [Halbeisen–Hungerbühler, §9](https://people.math.ethz.ch/~halorenz/publications/pdf/Hesse.pdf); the attached and prepared notes independently include the full short descent needed here.

## 2. Integral octics and the descents

For \(K_A=(X^4+1)^2-AX^6\), the decisive identity is
\[
M_A=\operatorname{Spl}(K_A)=L_A(\sqrt A),\qquad
L_A=\operatorname{Spl}(Y^4-AY^3+2Y^2+1),\quad A\ne0.
\]
It follows explicitly from
\[
Ay=((y^2+1)/y)^2,
\qquad x=\frac{y^2+1}{y\sqrt A},\quad x^2=y.
\]
This gives root-field equality as well as splitting-field equality. No inference from membership in a splitting field to membership in a root field is silently made.

Outside \(A=0,\pm4\), the quartic below the octic is irreducible. Its discriminant has squareclass \(256-27A^2\), always nonsquare for nonzero integral \(A\). Its resolvent has an integral root exactly on
\[
A=\pm s(s^2-4),\quad s\ge1,\ s\ne2.
\]
On this locus its group is \(D_4\), with the three quadratic squareclasses
\[
s^2-4,\quad16-3s^2,\quad(s^2-4)(16-3s^2).
\]
The first two are distinct and nontrivial by their opposite signs and the elementary nonsquare test for \(s^2-4\). Off that locus the quartic group is \(S_4\).

The required rational-point exclusions use complete two-isogeny descents, not searches in height. The signed-squarefree-divisor cover and rank formula agree with [Dujella, §15.5, equations (15.29)–(15.31)](https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf). Every candidate squareclass is accounted for:

| Curve | Descent image | Dual image | Good-reduction counts | All rational points |
|---|---|---|---|---|
| \(y^2=x^3-3x\) | \(\{1,-3\}\) | \(\{1,3\}\) | \(2\) at 5, \(8\) at 7 | \(O,(0,0)\) |
| \(y^2=x^3-27x\) | \(\{1,-3\}\) | \(\{1,3\}\) | \(10\) at 5, \(8\) at 7 | \(O,(0,0)\) |
| \(y^2=x^3-4x\) | \(\{1,-1,2,-2\}\) | \(\{1\}\) | \(4\) at 3, \(4\) at 5 | \(O,(0,0),(\pm2,0)\) |
| \(y^2=x^3+13x^2+128x\) | \(\{1,2\}\) | \(\{1,-7\}\) | \(6\) at 3, \(6\) at 5 | The six points listed above |

For the first two curves, 3-adic arguments exclude the two unwanted original classes. On their duals the excluded quartic covers have residues \(\{2,6,8\}\pmod{16}\). For the third dual the residues are \(\{2,8,10\}\). For the fourth dual the excluded covers have residues \(\{7,12,15\}\). None is a square modulo sixteen. Primitive pairs cover the boundary possibilities where one coordinate vanishes. The two good primes in each row bound every primary torsion component, including torsion at either residue characteristic. Thus the descent really determines the entire rational point set.

The three substitutions into these rank-zero curves have the correct signs and denominators. They exclude every unwanted equality between \(\mathbb Q(\sqrt A)\) and the quadratic subfields above. The only additional-square-root collapses are precisely positive-square \(A\), or \(A=w^6-4w^2\). The resulting seven-case group table is valid for every integer parameter. At \(A=-4\), the cubic discriminant field is \(\mathbb Q(\sqrt{-11})\), so adjoining \(i\) is independent and gives \(S_3\times C_2\); the sextic is irreducible because its root field is a cubic field composed with \(\mathbb Q(i)\). At \(A=4\), the reflected cubics share an \(S_3\) splitting field. At zero, \(\Phi_8^2\) gives \(V_4\).

## 3. Stern: the all-exponent extension is justified

The newer note is genuinely stronger than the older dyadic manuscript, and its stronger conclusion has a complete proof. It covers exactly
\[
n=2^h b,\qquad b\in\{1,3,5,7,9,11,13,15,17,31\},\quad h\ge0,
\]
followed by every positive input power. The coprime adjacent-pair recursion gives all these indices, with the unit seed handled separately.

The positive few-term factor-flip proof is valid for repeated support distances. For five points the largest distances and total distance sum determine the two outer anchors; comparing the second and third moments of the four remaining distances determines the middle point up to reflection. The reciprocal gcds then remain one after arbitrary power substitution by substituting into a Bezout identity. This proves all-power irreducibility of all seven residuals. The published five-term input was checked in the primary paper [Filaseta–Solan, Theorem 1](https://journals.msp.org/mscand/article/download/968/967/999). The recurrence and seven seed polynomials agree with [Dilcher–Ericksen, pp. 77–80 and Table 1](https://dml.cz/manakin/bitstream/handle/10338.dmlcz/143908/ActaOstrav_22-2014-1_7.pdf).

The finite seed certificates supply transitivity, the necessary long cycles/transpositions and thirteen nonconstant Kummer vectors. Their arithmetic was independently replayed without a CAS. A nonconstant vector in an invariant permutation module yields augmentation by subtracting a transposition conjugate. The square-kernel coinvariant argument is valid even when the splitting and cyclotomic fields share the discriminant quadratic field: the subgroup fixing the splitting field remains central in the fiber-product group. This rules out new nonconstant square relations in every cyclotomic enlargement.

For odd primes not dividing the seed degree, strong irreducibility excludes individual root powers, and augmentation plus the diagonal would otherwise yield every relation. For odd primes dividing the degree, the six additional Frobenius witnesses establish augmentation directly. The abelian-radical lemma preserves nonpowers under cyclotomic extension. Comparing a proposed higher-power relation with a transposition conjugate reduces it to a power of \(\alpha_i/\alpha_j\); the available roots of unity then give the required saturation. Thus the relation module is exactly diagonal for every positive exponent, not merely for tested exponents.

The exact arithmetic group is the constrained affine group in the prepared note. Its two constraints must be retained: the discriminant character when \(|D_b|\mid M\), and the norm sum condition. The older dyadic split-extension simplification need not hold for general exponents. In particular, the whole polynomial at seed 17 uses \(M=5d\); its group must not be described uniformly as a residual group times \(C_4\). The prepared note states the simultaneous action on the quartic-derived and cyclotomic roots.

## 4. Necklace level three and the two general methods

The necklace identity and factorization are exact:
\[
P_{2^a3^b}(X^u)-3=\Phi_6(X^d)(X^{4d}+X^{3d}-2X^d-3),
\quad d=2^{a-1}3^{b-1}u.
\]
Every positive \(d\) occurs. The residual seed has norm \(-3\), group \(S_4\), and prime discriminant \(-4027\). The norm argument proves the residual irreducible under every positive power. Four unramified valuations at 3 isolate the four roots. The local ramification factor after adjoining \(\zeta_{6d}\) is \(2\cdot3^{v_3(d)}\), with exactly one factor of two; this controls every higher 2-primary relation. The unique quadratic relation is the product \(-3\), while odd-prime relations are excluded by the abelian-radical lemma.

The whole group therefore has exactly the discriminant constraint at \(4027\mid d\) and norm-parity constraint at even \(d\). Its order is
\[
\frac{24\varphi(6d)d^4}{\gcd(d,2)\eta_d},
\qquad\eta_d=2\text{ if }4027\mid d,\quad1\text{ otherwise}.
\]
For the residual alone the cyclotomic base is \(\mathbb Q(\zeta_d)\), and the parity constraint occurs only at \(6\mid d\). When \(d\) is even but \(3\nmid d\), the residual splitting field acquires \(\sqrt{-3}\) through the root product; this is a free parity character, not a constraint on a quadratic constant already in the base.

The prime-norm method is valid for prime norm \(\pm p\), \(p\nmid\operatorname{disc}(f)\), symmetric base group, and imaginary discriminant field different from \(\mathbb Q(\sqrt{-3})\). Its argument that a fourth root of \(\pm p\) cannot enter the base compositum is sound: such an inclusion would force a \(D_4\) quotient, while the compositum's commutator subgroup is \(A_r\), which has no quotient \(C_2\). This also covers \(p=2\). The imaginary-field hypothesis is used to extend every quadratic character from the cyclotomic intersection subgroup; it must not be dropped without a new argument.

The unit-norm method is also valid, including its finite nonconstant-kernel hypotheses at primes dividing \(2r\), its separate strong-irreducibility input for odd primes not dividing \(r\), and its field-containment formulation for \(\mu_{2d}\). The latter correctly includes the redundant-conductor equality \(\mathbb Q(\zeta_{2d})=\mathbb Q(\zeta_d)\) for odd \(d\). Standard finite Kummer duality was checked against [Lenstra, Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf); cyclotomic and local inputs against the author's [Milne notes, version 3.08, §§6–7](https://www.jmilne.org/math/CourseNotes/ANTc.pdf).

## 5. Replayed checks and their proper role

The supplied scripts were inspected before execution and run in an isolated scratch copy. The original attachment files were not modified. Results:

| Replay | Exact result | Role |
|---|---|---|
| `verify_stern_certificates.py` | 7 seeds; 25 finite-field factorizations; 57 irreducible factors; 13 nonconstant Kummer witnesses; all passed | Finite proof inputs checked by integer arithmetic, Rabin irreducibility tests and explicit Bezout identities |
| `verify_quartic_octic.py` | 1,095 quartic cases; 1,031 octic parameters; all symbolic identities, mod-16 cover residues and good-reduction counts passed | Exact identities and local proof ingredients, together with finite diagnostics |
| `verify_necklace_level_three.py` | 40 cyclotomic identities; 12 power irreducibility diagnostics; 1,000 character-law checks; all passed | Exact base ingredients and supplementary finite diagnostics |

The prepared Stern replay additionally checks every seed degree and leading/constant coefficient, rejects duplicate factorization records, and requires the kernel cycle list and resulting vector to have the complete certified lengths. It was rerun successfully with the same mathematical totals. The arbitrary-exponent conclusions are supplied by the written relation-module proofs, not these finite totals.

## 6. Prepared deliverables and website integration

All files below are under `attachment-review/prepared/sparse/`:

- `integral-sparse-quartic-groups.md`: standalone complete two-integer proof, with the descent framework and every root action.
- `integral-octic-groups.md`: standalone all-integer proof, complete descents and explicit permutation actions.
- `stern-at-most-five-terms-groups.md`: complete all-power proof with the precise conductor and norm constraints.
- `necklace-level-three-groups.md`: whole-polynomial and residual-alone groups, with complete factorization.
- `arithmetic-kummer-methods.md`: the two proved general criteria, separated from catalogue-family counting.
- `catalogue-updates.json`: the four stable IDs, status/text patches, canonical slugs/anchors, old-to-new supersessions and highlight recommendations.
- `certificates/`: Stern certificate and generator/replay, the two arithmetic diagnostic scripts, and replay JSON outputs.
- `sha256.json`: hashes of the prepared files.

The four existing records should be updated in place; this audit adds zero catalogue records. Remove stale text saying their groups are not determined. Preserve incoming URLs through short migration links or stable anchors. The old mixed quartic/octic note also contains real-cyclotomic pullbacks and norm families: only its integral quartic and octic material is superseded here. Likewise, only the level-three subfamily is extracted from the broader necklace-level note; the other rows must not inherit its group status.

The quartic and octic are whole-family highlights. Under the stricter adopted editorial policy, the at-most-five-term Stern seed list and the fixed-level-three necklace class remain prominent in their family guides rather than being added to the top highlights. Their mathematical scopes are complete as stated. The generic prime/unit-norm criteria belong with methods, not in a count of new completed named families. The ordinary Stern recurrence is separate from the Dilcher–Stolarsky recurrence and must remain a different family.

The meaningful mandatory replay gate is the pure-Python Stern certificate verifier. The two exact arithmetic scripts should also run when their formula/local-input files change. Their finite parameter sweeps must continue to be labelled as diagnostics. No extra bounded search can replace or strengthen the infinite proofs already audited.
