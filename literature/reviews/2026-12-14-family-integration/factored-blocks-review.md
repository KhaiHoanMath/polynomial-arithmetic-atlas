# Review of the Meixner, Carlitz, alternative q-Charlier and quadratic Newton blocks

Review date: 14 December 2026. Sources: the supplied Factored_Atlas_Galois_sources_2026-12-14(1).zip, extracted under incoming/factored/factor_research.

## Outcome and integration decision

No false theorem or required mathematical correction was found in the six assigned principal scopes after reading the written arguments and retained Meixner dependencies, checking classical normalizations against primary references, and replaying seven exact verification programs from an isolated copy. This is an independent mathematical review, not a formal proof certification or a claim of literature novelty.

The new records should remain **separate proved scopes**:

| Family | New complete scope | Scope to keep distinct |
|---|---|---|
| Singular Meixner | Every nonpositive integral shape after its grid factorization, rational affine data, both parameter-power conventions, exact signed constants and joint action | Arbitrary complex shapes and arbitrary complex affine arithmetic data |
| Al-Salam–Carlitz I and II | Every primitive order, all shifts and both powers for the full block with its degree-one residual block | Earlier degree-two and degree-three residual results at zero shift; general higher residual degrees |
| Alternative q-Charlier, \(q=-1\) | Every index, shift and both powers, including two exceptional intersections | Higher roots, whose disjointness theorem fails at order two |
| Higher-root alternative q-Charlier | Every order \(\ell\ge3\), all shifts and both powers for residues zero and one | Residues \(2,\ldots,\ell-1\) |
| Quadratic Newton boundary | All nonzero rational coefficients and positive powers in \((AX^{2d}+Bt^m)^2-CX^{2d}\) | Arbitrary Newton data or arbitrary composition |

The grid-only Meixner note is an explanatory specialization of the rational-affine theorem and needs no duplicate catalogue entry. Its metadata has an empty entries array. The Carlitz proof is shared, while I and II should retain separate family introductions and records.

### Existing atlas scopes inspected

The 13 December records al-salam-carlitz-i-low-residual-joint-root-unity-groups and al-salam-carlitz-ii-low-residual-joint-root-unity-groups cover \(r=1,2,3\), \(r<\ell\), at \(B=0\). The new all-shift proof supplies \(r=1\). These are complementary; retain the earlier \(r=2,3\) assertions. The older alternative q-Charlier linear-residual record only covers \(B=0\), and the new all-shift result extends it. The broad complex-shape Meixner and broad Newton-composition rows retain their existing Galois status.

### Editorial corrections made during integration

The degenerate Meixner case \(j=m=B=0\) gives the **nonzero pure power \(AX^d\)**, whose only root is zero. It is not the zero polynomial. Metadata now uses this wording and explicitly includes shape zero by saying nonpositive integral shapes. The higher-root Charlier metadata now labels its joint groups for \(n=m\ell+1\) and separately gives the full-block groups for \(n=m\ell\). The order-two joint table is explicitly restricted to odd \(n\ge3\); the unit, linear and even cases are stated separately.

## 1. Singular Meixner and signed rational Kummer constants

### Exact normalization and factorization

The monic normalization is

\[
Q_{n,a}(Y,p)=\sum_{r=0}^n\binom nrY^{\underline r}(a+r)_{n-r}p^{n-r}.
\]

For \(j\ge0,n\ge j+1,m=n-j-1\), direct coefficient cancellation gives

\[
Q_{n,-j}(Y,p)=Y^{\underline{j+1}}Q_{m,j+2}(Y-j-1,p).
\]

Thus the fixed factors after \(Y=AX^d+B\) are \(AX^d+B-r\), \(0\le r\le j\). The moving factor has positive shape \(a=j+2\) and shifted coordinate \(B'=B-j-1\). Its distinguished shifts \(B'=0,-a\) become **\(B=j+1,-1\)**. Applying the original positive-shape labels without this translation would be incorrect.

If \(B\) lies in the integer grid, zero has multiplicity \(d\); every other fixed root is simple. The moving roots cannot be identically fixed grid roots: their spectral positions at \(p=0\) are \(j+1,\ldots,n-1\), disjoint from the grid. The native convention means \(p=Dt^b/(Dt^b-1)\), equivalently \(c=p/(p-1)=Dt^b\). It is distinct from direct \(p=Dt^b\).

For \(m>0\), the exact norm data are:

| Shift | Convention | \(J\) | \(\kappa\) |
|---|---|---:|---|
| \(B\notin\{-1,j+1\}\) | Either | \(1\) | \(1\) |
| \(B=j+1\) | Native | \(\gcd(d,m)\) | \((-1)^m(a)_m/A^m\) |
| \(B=-1\) | Native or direct | \(\gcd(d,m)\) | \((a)_m/A^m\) |
| \(B=j+1\) | Direct | \(\gcd(d,bm)\) | \((-1)^m(a)_mD^m/A^m\) |

The moving geometric group is

\[
G_J(d,m)=\{(w,\sigma)\in(\mathbb Z/d)^m\rtimes S_m:
\sum_iw_i\equiv0\pmod J\},\qquad |G_J|=d^m m!/J.
\]

For \(m\ge2\) it is transitive: the differences \(e_i-e_j\) rotate any chosen block and \(S_m\) permutes the blocks. For \(m=1\), the only geometric factorization boundary is direct \(B=j+1\), where \(X^d=\kappa t^b\) has \(\gcd(d,b)\) irreducible binomial factors with coprime remaining exponents.

### Exact joint constants and actions

For rational \(A,D\ne0,B\), choose \(\lambda^J=\kappa\). Then

\[
K=\mathbb Q\left(\zeta_d,
\sqrt[d]{(r-B)/A}\ (0\le r\le j,r\ne B),\lambda\right)
\]

is the exact constant field. For \(m=0\), omit \(\lambda\). In the sole no-nonzero-root case \(j=m=B=0\), the splitting field is just \(\mathbb Q(t)\), and \(\zeta_d\) must not be adjoined.

For \(\tau\in\operatorname{Gal}(K/\mathbb Q)\), let \(u\) be its cyclotomic multiplier, \(\nu_r\) its fixed-radical phases, and \(\chi\in\mathbb Z/J\) its \(\lambda\)-phase. All and only joint arithmetic permutations are

\[
(r,k)\mapsto(r,uk+\nu_r),\qquad
(i,k)\mapsto(\sigma(i),uk+w_i),\qquad
\sum_iw_i\equiv\chi\pmod J.
\]

This respects the actual common constant field. Multiplying separate fixed-grid and moving arithmetic group orders would in general overcount, since the norm constant can depend on grid radicals.

### Signed Kummer relation calculation

For \(d\mid N\), rational radicands define columns in \((\mathbb Z/d)^P\) for odd \(d\), and in \(\mathbb Z/2\oplus(\mathbb Z/d)^P\) for even \(d\), with a sign coordinate. In the even case, every kernel vector has prime coordinates \(0,d/2\), corresponding to a positive squarefree \(h\). A positive-sign relation holds exactly when its quadratic conductor \(D(h)\) divides \(N\). A negative-sign relation holds under the same condition when \(2d\mid N\); otherwise it holds when \(D(h)\mid2N\) but \(D(h)\nmid N\).

The latter condition follows from the nontrivial involution of \(\mathbb Q(\zeta_{2N})/\mathbb Q(\zeta_N)\): it must negate both \(\zeta_{2d}\) and the required square root. This correctly treats \(-4=(1+i)^4\) in \(\mathbb Q(i)\), while \(4\) is not a fourth power there. The proof cannot discard the sign coordinate.

If \(\mathcal B\) is generated by the radicand columns and \(\mathcal R\) is the complete relation subgroup, the degree is

\[
[K:\mathbb Q]=\varphi(N)|\mathcal B|/|\mathcal B\cap\mathcal R|,
\]

equivalently the stated Smith-normal-form quotient of lattice indices. The Meixner input consists of nonzero grid radicands plus \(\kappa^{d/J}\) when \(J>1\). Its \(d\)-th root generates the same field as \(\lambda\) once \(\mu_d\) is present. Restriction and deduplication of the auxiliary cyclotomic/positive-prime-radical automorphisms yields the exact smaller-field action.

For the integer-grid specialization \(A=1,B\in\{0,\ldots,j\}\), set \(M=\max(B,j-B)\), \(N=d\) if \(B=0\), and \(N=2d\) otherwise. The constant field is \(\mathbb Q(\zeta_N,p^{1/d}:p\le M\text{ prime})\), except in the pure-power case. The closed conductor-rank degree agrees with the signed theorem. Negative grid entries require the \(2d\)-th root of unity.

### Retained positive-shape dependencies checked

The two signed-Kummer appendices were read and the following substantial inputs checked:

* Eisenstein at \(Y\), viewing \(Q\) as a polynomial in \(p\), proves seed irreducibility.
* The positive hypergeometric connection formula and its strict logarithmic concavity produce an isolated transposition. The translated-density variance comparison has equal mass/mean and a valid two-crossing argument. The difference equation counts all remaining roots, excluding a second collision in that fiber.
* A hypothetical system of \(h>1\) blocks produces an invariant polynomial of degree at most \(h\) with vanishing order at least \(h+1\). It is nonzero because the total trace is nonconstant. Hence the seed action is primitive and, with a transposition, is \(S_n\).
* The parameter ODE excludes affine singularities away from the endpoints. Endpoint fibers are simple and positive-shape Laguerre slopes give distinct unramified points at infinity. The resulting bounded-pole function lemma is justified by removing a leading multiple of the curve equation.
* The ratio-power central extension splits by involutory adjacent lifts, commuting disjoint lifts, and Coxeter relations. For \(n=4,\ell=2\), the special equal-fixed-block-sign argument supplies the necessary commutator relation.
* Nongrid norm divisors force a polynomial identity incompatible with the falling factorial's critical points or critical values; the possible diagonal quadratic relation is separately excluded.
* At distinguished shifts the trace obstruction uses a nonvanishing radical sum, proved by a private prime from Bertrand's theorem. The remaining linear twist would force a reducible or singular plane curve. Degree two is handled by a rational parametrization and exact divisors.
* Cyclic parameter covers are excluded at an unramified endpoint. The direct distinguished-shift case is checked separately: the central character on ordered root pairs cannot create a ratio radical, while the norm index becomes exactly \(\gcd(d,bm)\). The quadratic case is independently checked in its rational parameter.

The \(n=2,3,4\) nongrid elimination certificate is a genuine finite proof input. It was replayed exactly with every discarded factor certified nonzero for positive shape.

## 2. Al-Salam–Carlitz I and II at roots of unity

### Normalization and residue scope

The monic type-I recurrence is

\[
U_{j+1}=(Y-(a+1)q^j)U_j+a q^{j-1}(1-q^j)U_{j-1},
\]

with \(U_0=1,U_1=Y-a-1\). Type II is \(V_j(Y;a,q)=U_j(Y;a,q^{-1})\), giving the coefficient \(-a q^{1-2j}(1-q^j)\) in its forward recurrence. These signs agree with Koekoek–Swarttouw §§3.24–3.25.

For primitive order \(\ell\ge2\),

\[
U_{m\ell+1}=V_{m\ell+1}=(Y^\ell-a^\ell-1)^m(Y-a-1).
\]

After \(Y=AX^d+B,a=Dt^s\), denote this by \(P^mR\). The full block \(P\) is geometrically irreducible. At \(B=1\), the residual factor \(R=AX^d-Dt^s\) has \(g=\gcd(d,s)\) geometric factors, whose remaining powers are coprime. Their arithmetic factorization follows from the constant factors of \(Z^g-D/A\).

### Joint geometric fields

Put \(h=\gcd(d,s\ell)\), \(g=\gcd(d,s)\), and
\(H=\{v\in(\mathbb Z/d)^\ell:\sum v_j=0\pmod h\}\).

| Shift | Joint geometric group | Order |
|---|---|---:|
| \(B=0\) | \(C_{\ell d}\times C_d\) | \(\ell d^2\) |
| \(B\ne0,B^\ell\ne1\) | \((C_d\wr C_\ell)\times C_d\) | \(\ell d^{\ell+1}\) |
| \(B^\ell=1,B\ne1\) | \((H\rtimes C_\ell)\times C_d\) | \(\ell d^{\ell+1}/h\) |
| \(B=1\) | \(\{(v,b,w):w=0\pmod g,\ \sum v_j=\ell w\pmod d\}\) | \(\ell d^\ell/g\) |

The last group sits inside \(((\mathbb Z/d)^\ell\rtimes C_\ell)\times C_d\). Its full/residual field intersection has degree \(d/h\); all other intersections are trivial. The proof computes the field after adjoining a residual root and then imposes the product relation. It does not assume a product group from the individual groups.

At exceptional \(B\ne1\), the residual zero is private. The apparent obstruction would have \(B^\ell=1\) and \((B-1)^\ell=-1\). The two unit circles force \(B=e^{\pm\pi i/3}\) and \(6\mid\ell\), which instead gives \((B-1)^\ell=1\). The obstruction is correctly excluded.

### Exact constants and arithmetic action

The four constant fields are

\[
k(\zeta_{\ell d}),\quad k(\zeta_d,\zeta_\ell),\quad
k(\zeta_d,\zeta_\ell,\eta),\quad
k(\zeta_d,\zeta_\ell,\delta,\kappa),
\]

where

\[
\eta^h=(-1)^{\ell+1}D^\ell/A^\ell,\quad
\delta^g=D/A,\quad \kappa^d=(-1)^{\ell-1}.
\]

Choose \(\kappa=1\) for odd \(\ell\), and \(\kappa=\zeta_{2d}\) for even \(\ell\). In the last case the complete character conditions are

\[
\zeta_g^w=\tau\delta/\delta,\qquad
\zeta_d^{\sum v_j-\ell w}=\tau\kappa/\kappa.
\]

The constants of the joint field can exceed the compositum of the individual constant fields. For \(\ell=2,d=4,s=1,A=D=B=1\), the geometric group is \(D_8\times C_4\), order 32, but the joint constants are \(\mathbb Q(\zeta_8)\), yielding arithmetic order 128. Both individual constant fields are only \(\mathbb Q(i)\). Explicit permutation closure confirms this example.

## 3. Alternative q-Charlier

### Canceled definition

The polynomial is defined coefficientwise by

\[
K_n(Y;a,q)=\sum_{j=0}^n(-1)^j q^{\binom j2-(n-1)j}
{n\brack j}_q(-aq^n;q)_jY^j.
\]

Root-of-unity substitution occurs after cancellation, consistently with the terminating definition in Koekoek–Swarttouw §3.22.1. At order two,

\[
K_{2m+r}=\bigl(1-(1-a^2)Y^2\bigr)^m
\bigl(1-(1-a)Y\bigr)^r,\quad r=0,1.
\]

For \(\ell\ge3\), put \(u=-qa=-qDt^s\). Then

\[
K_{m\ell}=(-1)^mF^m,\qquad K_{m\ell+1}=(-1)^mF^mR,
\]

with \(F=(1-u^\ell)Y^\ell-1\), \(R=1-(1-u)Y\). The factor \(-q\) is essential in the residual factor even though it disappears from \(u^\ell\). Hence the arithmetic base must contain \(C=-qD\), or sufficiently \(q,A,B,D\).

### Order two: two genuine field intersections

Write \(W=C_d\wr C_2\), \(h=\gcd(d,2)\), and

\[
J_d=\{(v_0,v_1,b)\in W:v_0+v_1=b\pmod h\}.
\]

The full-block group is \(C_{2d}\) at zero, \(W\) at nonzero shifts other than \(\pm1\), and \(J_d\) at \(B=\pm1\). The residual group is \(C_d\) for every shift. For odd indices at least three, the joint group is the direct product except for:

* \(B=1/2,d\) even: \(w=b\pmod2\), with quadratic intersection.
* \(B=1,4\mid d\): \(v_0-v_1+b-2w=0\pmod4\), with quadratic intersection.

The latter calculation uses

\[
a=\frac{v^2-1}{v^2+1},\quad z=\frac{v^2+1}{2v},\quad
\alpha_0=\frac{(v-1)^2}{2Av},\quad
\alpha_1=-\frac{(v+1)^2}{2Av},\quad
r=\frac{v^2-1}{2A}.
\]

Their divisor matrix has Smith diagonal \((1,1,4)\), giving Kummer degree \(d^3/\gcd(d,4)\) over the conic field. This detects the four-divisibility condition exactly.

At the half shift, additional constants satisfy \(\epsilon^2=2A\), with character \((-1)^{w-b}=\tau\epsilon/\epsilon\). At the unit shift with \(4\mid d\), use \(\epsilon^2=2iA\), giving

\[
i^{v_0-v_1+b-2w}=\tau\epsilon/\epsilon.
\]

Here the field also equals \(k(\zeta_d,\sqrt A)\), but this \(\epsilon\) gives the correct action normalization. At the ordinary exceptional shifts, \(i\) gives the condition \((-1)^{v_0+v_1-b}=\tau i/i\) for even \(d\). In particular \(J_2=C_4\), so replacing the group by a split extension would be false.

For nonzero \(B\), the full joint field is unramified at \(a=\infty\); for \(B=0\) it is unramified at \(a=0\). Every nontrivial subfield of the cyclic power cover ramifies there. This justifies every parameter power, and the degree comparison preserves the exact arithmetic constants.

### Higher roots: disjointness and nonsplit action

For \(\ell\ge3\), all shifts give geometrically disjoint full and residual splitting fields. The full groups at zero, ordinary nonzero and exceptional shifts \(B^\ell=1\) are respectively

\[
C_{\ell d},\qquad C_d\wr C_\ell,\qquad
J_{\ell,d}=\{(v,b):\sum v_j=b\pmod{\gcd(d,\ell)}\}.
\]

For \(n=m\ell+1\), take their direct product with \(C_d\). For \(n=m\ell\), use only the full group.

The exceptional argument is more than a count of branch points. With \(a=(e_0,0)\), \(t=(e_0,1)\), the ordered seed inertias are \(t_k=a^kta^{-k}\). Two adjacent inertias in a normal subgroup give \(e_0-e_1\), hence all augmentation vectors under conjugation. Modulo augmentation, \(J_{\ell,d}\) is cyclic and generated by the image of \(t_k\); killing it kills every common quotient.

At \(B=1\), an adjacent private pair exists for every \(\ell\ge3\). At \(B^\ell=1,B\ne1\), a residual zero can meet a seed point only for primitive sixth-root shifts and \(6\mid\ell\); the remaining private points still contain an adjacent pair. At ordinary shifts, private coordinate inertia kills the Kummer kernel and private seed inertia kills the cyclic quotient.

The exact exceptional constants are \(k(\zeta_d,\zeta_\ell)\) for odd \(\ell\), and \(k(\zeta_d,\zeta_\ell,\zeta_{2h})\), \(h=\gcd(d,\ell)\), for even \(\ell\). The product normalization gives

\[
\zeta_h^{\sum v_j-b}=\tau\kappa/\kappa,\qquad
\kappa=1\ \text{or}\ \zeta_{2h},
\]

with residual phase free in the joint case. The top rotation contributes to the product phase; unlike the direct Carlitz group, this exceptional extension need not split.

## 4. Quadratic Newton boundary

Let \(A,B,C\in\mathbb Q^\times,d,m\ge1\), \(h=\gcd(d,m)\), \(\kappa=B/A\), and \(c^2=C\). The two geometric factors

\[
AX^{2d}\pm cX^d+Bt^m
\]

are irreducible of degree \(2d\) and have the same splitting field. Over \(\mathbb Q(t)\), the entire polynomial is irreducible exactly when \(C\) is nonsquare. All \(4d\) roots are distinct and nonzero.

Take quadratic roots \(y_1+y_2=c/A\), \(y_1y_2=\kappa t^m\). With \(a=c/A\), the cyclic presentation \(t^m=y(a-y)/\kappa\) shows that \(y^e(a-y)^f\) is a \(d\)-th power precisely when \(e=f\pmod d\) and \(d\mid me\). A radical eigenvector has the form \(S(y)t^r\), and valuations at \(0,a\) give these conditions. The relation module has order \(h\). A swap lift respecting the normalized product then gives

\[
G_h=\{(w_1,w_2)\in(\mathbb Z/d)^2:w_1+w_2=0\pmod h\}\rtimes S_2,
\qquad |G_h|=2d^2/h.
\]

The exact constants are \(K=\mathbb Q(\zeta_{2d},\sqrt C,\sqrt[h]{\kappa})\). Root ratios recover \(\zeta_{2d}\), the factor equation recovers \(\sqrt C\), and the product recovers the \(h\)-th radical. The upper degree bound over \(K(t)\) equals the geometric degree, excluding further constants.

### Closed constant degree and full root action

Set \(N=2d\), \(g=\gcd(h,\{v_p(|\kappa|)\})\), \(H=h/g\), and \(R=|\kappa|^{1/g}\); use \(g=h,H=R=1\) when \(|\kappa|=1\). Let \(D(q)\) be the fundamental discriminant of the rational squareclass \(q\), with \(D(q)=1\) for a square. Put \(\epsilon=2\) if \(H\) is even and \(|D(R)|\mid N\), and one otherwise. Put \(\epsilon_C=1\) if \(|D(C)|\mid N\), or if \(H\) is even, \(\epsilon=1\) and \(|D(CR)|\mid N\); otherwise put \(\epsilon_C=2\). Then

\[
[K:\mathbb Q]=\varphi(N)(H/\epsilon)\epsilon_C.
\]

The delicate \(\epsilon=2,4\mid H\) case is handled correctly. The unique new quadratic subfield of the remaining radical extension would come from \(R^{1/4}\). It cannot be a rational quadratic extension of the cyclotomic base: otherwise this positive fourth root lies in an abelian extension of \(\mathbb Q\), forcing its square to be rational, contrary to the primitive valuation data. There is no omitted rational quadratic dependence.

For all roots \(\zeta_{2d}^j\beta_i\), a constant automorphism with cyclotomic multiplier \(u\), sign \(\delta\) on \(c\), and radical phase \(\nu\) acts by

\[
(i,j)\mapsto(\pi(i),uj+c_\delta+2w_i),\quad
c_\delta=(1-\delta)/2,\quad
c_\delta+w_1+w_2=\nu\pmod h.
\]

The parity term is what exchanges the two geometric factors when \(C\) is nonsquare. The small cases \(d=1\) and \(h=d\) agree with this formula without relying on ambiguous low-order dihedral naming.

## 5. Exact replay evidence

All scripts were read before execution. The source directories graph, signed_kummer, tutte and newton were copied into /workspace/scratch/3f00b64ebfd6/recheck-factored-blocks. Every program ran from that copy; the uploaded TeX and programs were not changed. Fifteen original/copy source hashes were compared after execution and agreed; see factored-blocks-source-hashes.json.

Runtime: Python 3.12.16, SymPy 1.14.0, python-flint 0.9.0. Every process exited with code zero. The following commands were run from the isolated directory:

| Exact command | Outcome |
|---|---|
| python tutte/verify_carlitz_joint.py | 165 recurrence identities over cyclotomic quotient rings; 184 symbolic identities; 126 joint groups; the \(\mathbb Q(\zeta_8)\) example has geometric order 32 and arithmetic order 128 |
| python tutte/verify_alternative_q_charlier.py | 31 canceled finite-series identities; divisor Smith diagonal \((1,1,4)\); modular divisor checks through \(d=24\); 27 geometric cases; three arithmetic examples |
| python tutte/verify_alternative_q_charlier_higher.py | 56 finite-series identities; 64 inertia groups with every adjacent pair checked; six arithmetic groups; 62 branch exclusions |
| python newton/audit_newton_joint_groups.py | 168 exact permutation-group and factor-orbit checks; 15 independent primitive-element constant degrees |
| python signed_kummer/verify_signed_rational_meixner.py | 256 relation-basis comparisons; 16 signed compositum/action checks plus six named negative-boundary field checks; ten full Meixner examples; 48 norm/factor identities |
| python signed_kummer/verify_nonexceptional_small_degrees.py | Exact degree-two, degree-three and degree-four elimination certificates, with every discarded normalizing factor certified nonzero for positive shape |
| python graph/verify_meixner_singular_joint.py | 91 singular factor identities; 10,240 conductor-rank checks; 1,292 cyclotomic Gauss-sum/character checks; 784 root-orbit comparisons with exact rational factorization |

The three retained Meixner resultant gcds were reconstructed exactly as

\[
a(a+1),\qquad a^{16}(a+1)^3,\qquad
a^{81}(a+1)^{25}(a+2)^3.
\]

They are nonzero under precisely the required condition \(a>0\). The terminal output is preserved in factored-blocks-replay.json. These finite computations validate normalizations, finite elimination inputs and concrete actions. Unlimited parameter claims rely on the written proofs reviewed above. The replay does not transform a diagnostic sample into a general proof.

## 6. Primary sources and attribution

1. [Koekoek–Swarttouw, The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue (1998)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf). Checked §1.9 for the Meixner normalization and positive orthogonality, §3.22.1 for alternative q-Charlier, and §§3.24.3/3.25.3 for both Carlitz recurrences. These establish classical definitions and identities, not the new joint-group classifications.
2. [Al-Salam–Carlitz, Some Orthogonal q-Polynomials, Math. Nachr. 30 (1965), 47–61](https://doi.org/10.1002/mana.19650300105). The publisher record was checked for original family attribution.
3. [NIST DLMF §18.22](https://dlmf.nist.gov/18.22), especially Tables 18.22.1 and 18.22.2. Checked the Meixner recurrence and spectral difference-equation coefficients. [DLMF §18.20](https://dlmf.nist.gov/18.20) records the finite representations.
4. [J. S. Milne, Fields and Galois Theory, v5.10 (2022)](https://www.jmilne.org/math/CourseNotes/FT.pdf), Theorem 5.30 and Remark 5.32. Checked the general Kummer correspondence and perfect pairing. The family-specific relation lattices are proved in the supplied manuscripts.
5. [Pieter Moree, On the distribution of the order and index of g modulo p over residue classes III, J. Number Theory 120 (2006), 132–160](https://arxiv.org/abs/math/0405527). Checked Lemmas 1–2 in the [author preprint](https://arxiv.org/pdf/math/0405527), which give quadratic conductors and the Kronecker-symbol action inside cyclotomic fields.
6. [Perucca–Sgobba–Tronto, Explicit Kummer theory for the rational numbers, Int. J. Number Theory 16 (2020), 2213–2231](https://orbilu.uni.lu/handle/10993/39282), DOI [10.1142/S1793042120501146](https://doi.org/10.1142/S1793042120501146). The primary institutional record and abstract confirm prior explicit rational Kummer-degree theory. The PDF endpoint did not open successfully in this review, so no particular internal theorem from that paper is represented as independently checked.

The supplied classification statements remain attributed to Khai-Hoan Nguyen-Dang. Literature searching verified definitions and established inputs; it was not used to infer new groups from titles or abstracts. This review makes no claim that the results are previously unpublished.

## 7. Metadata authored for integration

Only the following six metadata files were written by this reviewer inside the shared repository, under content/named-updates/2026-12-14-factored-atlas/:

* meixner-singular-joint-grids.json
* meixner-rational-affine-joint-groups.json
* carlitz-root-blocks-all-shifts.json
* alternative-q-charlier-minus-one-joint.json
* alternative-q-charlier-root-blocks-joint.json
* newton-quadratic-joint-groups.json

All parse successfully. Each proof file exists, and every nonempty record uses its agreed slug followed by -theorem as the section anchor. The main Meixner record is meixner-singular-rational-affine-joint-groups. The two Carlitz IDs are al-salam-carlitz-i-all-shifts-linear-residual-joint-groups and al-salam-carlitz-ii-all-shifts-linear-residual-joint-groups. The remaining IDs are alternative-q-charlier-minus-one-all-shifts-joint, alternative-q-charlier-higher-root-all-shifts-joint and newton-quadratic-boundary-joint-groups.

The broad existing records, family registries, chapter organization, highlights, rendered HTML and publication are owned by the integrating parent agent.
