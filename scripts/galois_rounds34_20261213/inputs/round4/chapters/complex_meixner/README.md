# Complex Meixner and fixed-cutoff Krawtchouk Galois groups

Main deliverable: complex_meixner_krawtchouk.pdf, with its complete standalone source complex_meixner_krawtchouk.tex.

## Completed mathematical scopes

The seed is Q_(n,a)(Y,p)=sum_(j=0)^n binom(n,j) Y^(falling j) (a+j)_(n-j) p^(n-j), with (a)_n nonzero.

- Every admissible complex seed has a doubly transitive geometric group.
- Every fixed-cutoff Krawtchouk seed a=-N, N>=n>=2 has group S_n.
- The same holds for a=1-n-gamma with gamma>0 and gamma>=max(0,(n-3)/(2n+1)).
- Every admissible complex shape in degrees 2 through 5 has group S_n.
- In these ranges, every input power at either distinguished shift B=0 or B=-a, and both direct and transformed parameter powers, has its exact geometric group, arithmetic action, constant field, and irreducibility proved.
- At every strict Krawtchouk cutoff N>n>=2, all complex shifts B and all input/parameter powers are completely determined.
- For every admissible complex shape in degrees 2 through 5, all nongrid shifts and both kinds of parameter powers have the full wreath-product geometric group and the exact arithmetic action.
- For every admissible complex shape in degree two, every complex shift and all powers are completely classified. Besides the distinguished shifts, the sole extra norm-deficit case is a=-2, B=1 under transformed parameter powers, with J=gcd(m,2,r) and scalar 2D/A^2.

The manuscript states the negative-shape bound exactly; it includes every a<=1/2-n. Its final section gives the complete proof for all shifts at strict Krawtchouk cutoffs.

## Exact certificates

Run exact_meixner_certificates.py with Python and SymPy. It reconstructs the degree-four and degree-five polynomials, verifies the endpoint, reflection, difference, and differential identities, and produces the explicit integer Bezout certificates in degree_4_certificate.json and degree_5_certificate.json. The machine-readable status is verification_result.json.

Run verify_nongrid_small_degrees.py with Python, SymPy, and python-flint. It reconstructs every remainder and resultant in degrees two through four, verifies that the removed factors vanish only at inadmissible shapes, and writes nonexceptional_small_degree_certificates.json. The displayed gcds are a(a+1), a^16(a+1)^3, and a^81(a+1)^25(a+2)^3, respectively. The degree-five nongrid conclusion has a uniform proof in the manuscript and needs no finite resultant certificate.

Both verifiers have completed successfully. All certificate calculations use exact integer or rational arithmetic. They certify the stated symbolic identities and finite algebraic steps; the uniform group arguments are proved in the manuscript.

To compile, run Tectonic on complex_meixner_krawtchouk.tex. The source includes its own preamble and bibliography.

## Honest boundaries

No all-complex S_n theorem is asserted in degrees six and above outside the proved real range. The companion saturated-cutoff appendix in the qfamilies folder extends the result to every nongrid shift at N=n, every interior grid shift with gcd(gcd(n,j),6)=1, and every interior shift in degrees at most ten. Consequently every complex shift is classified whenever n<=10 or gcd(n,6)=1. The remaining saturated cases have n>10 and an interior shift whose common divisor with n is divisible by two or three. Generic function-field groups do not assert that every numerical probability specialization has the same arithmetic group. Cullinan studies binary probability p=1/2 with the cutoff as an indeterminate over Q(t), as well as rational cutoff specializations. That variable-cutoff problem and its specialization conjectures are distinct from the fixed-cutoff, variable-probability problem proved here.

The independent companion-certificate audit audit_saturated_mod101.py reconstructs the saturated polynomials over F_101, computes Sylvester-determinant discriminants at all 101 field elements in degrees two through ten, and checks the modular Bezout identities. All checks pass. Since every parameter degree is below 101, these exact evaluations certify the complete polynomial reductions. The input path is relative to the sibling qfamilies folder, so the audit is portable with the bundle.

## Independent audits

The audit files record checks of the classical-pencil manuscript, the all-shape Laguerre extension, the Wall rational-composition and quadratic manuscripts, the zero-shape big q-Laguerre manuscript, the new third-kind Chebyshev fractional-trace/small-house proof, and the saturated-cutoff Krawtchouk appendix. The Laguerre audit identifies a real missing quadratic sign relation and gives the exact repair; root incorporated that repair into the main package, and the repaired chapter passed a second audit.
