# Targeted review of the last steps of the zero-free argument

14 December 2026. Sources: Cureton–Thorner, [official v2](https://hexagonmath.org/pdf/2610.00200v2), Sections 5–7, 11–13; [separate local revision](https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/DedekindZeta-v2-local-revised.tex). The revision changes only the local norm argument described in `ct-lemma8-review.md`, so these final steps agree in the two versions.

## What was checked

The target is an open zero-free half-plane, uniform in its boundary but not in the implied constants of intermediate estimates. Each number field F containing the twelfth roots of unity is fixed first. The smoothing functions and arithmetic data are then fixed independently of the arbitrarily small exponent losses. This order of quantifiers is sufficient; no estimate uniform in all number fields is needed at this stage.

Write alpha=67/100, beta=151/400, h=33/100. The theta bound has exponent alpha+beta/2-1/2=287/800. The principal residue produces

    I_Z = c_0 f(Z) + O(Z^(717/2000)),  c_0 != 0,

where

    f(Z) = (1/(2 pi i)) integral_(Re s=2)
             Z^(s-61/100) exp((s-5/6)^2) H(s)/zeta_F^S(s) ds.

The Poisson error exponent 717/2000 is strictly smaller than 287/800. Thus the two estimates give f(Z)=O_epsilon(Z^(287/800+epsilon)) for every epsilon>0, with the same f. This sameness is essential and is explicitly stated in the source.

### Numerical margins

The contour exponent is E(x,y,z)=alpha/2+x-1+h z+beta(y-1). Measuring savings from 39/100 gives exactly:

| Contribution | Exact saving |
|---|---:|
| Theta side | 1/32 |
| Principal w remainder | 37749867/1000000000 |
| Principal z remainder | 384999/10000000 |
| Small frequencies | 471999/10000000 |
| Exceptional intermediate frequencies | 2617/80000 |
| Good intermediate central integrals | 7949/250000 |
| Large frequencies | 1481/2500 |

The minimum Poisson saving is 7949/250000=0.031796. Subtracting the permitted aggregate loss 1/4000 gives 0.031546, greater than 63/2000=0.0315 and greater than 1/32=0.03125. Consequently the stated error exponent 39/100-63/2000=717/2000 follows from these bounds. There is no arithmetic rounding failure in the final margin.

The lowest nonprincipal corner (0.8801,0.12,0.4) satisfies all displayed Euler-correction convergence inequalities, including the narrow margin x+y-1=0.0001. The principal remainder corners and large-frequency right shift satisfy them too. The field-dependent height exponent is fixed before choosing the small height parameter rho; increasing the order of Schwartz decay changes estimates, not the already chosen weights. I found no loss of the fixed-function quantifier in these last steps.

### Noncancellation and Mellin continuation

The principal local factor has the form

    H_p(s) = (1-Q^-2)
        [1-(1-Q^-1)Q^-s-theta(p)^6 Q^(2-6s)]
        /[(1-theta(p)^6 Q^(3-6s))(1-Q^-s)].

For sigma>1/2 both denominator terms have modulus strictly less than one, and the modulus of the nonconstant numerator part is bounded above by

    (1-Q^-1)Q^-sigma + Q^-1 Q^(3-6sigma)
       <= (1-Q^-1)Q^-1/2 + Q^-1 < 1.

For sigma>=sigma_0>2/3, the sum over prime ideals of Q^-2+Q^(-1-sigma_0)+Q^(3-6sigma_0) converges. This gives normal convergence of H and uniform bounds for H and its inverse on each such closed half-plane. The finitely many initial factors have a positive uniform lower bound there, so they do not spoil the inverse bound. This excludes cancellation of a reciprocal-zeta pole by H.

At zero, moving the defining contour right gives f(Z)=O_A(Z^A) for every A>0. At infinity the all-epsilon upper bound gives local uniform convergence of

    T(s) = integral_0^infinity f(Z) Z^(-s+61/100) dZ/Z

throughout Re(s)>61/100+287/800=31/32. On a compact subset choose epsilon below its positive distance to the boundary. Logarithmic derivatives of the integrand remain integrable, so T is holomorphic.

Writing Z=exp(t), ordinary Fourier inversion on the original vertical line identifies T(s) with exp((s-5/6)^2)H(s)/zeta_F^S(s). Analytic continuation gives the identity throughout the new half-plane. The numerator never vanishes, so a zero of zeta_F^S away from its pole would contradict holomorphy of T. The pole at one produces a zero of the reciprocal, not an obstruction. Restoring finitely many Euler factors is harmless since their zeros are on Re(s)=0.

## Descent to arbitrary number fields

For an arbitrary K put F=K(zeta_12). Restriction embeds Gal(F/K) into Gal(Q(zeta_12)/Q), so F/K is abelian with degree at most four. Class field theory gives

    zeta_F(s) = zeta_K(s) product_(chi != 1) L(s,chi,K).

Every nonprincipal finite-order Hecke factor is entire. Thus a zero of zeta_K away from one is also a zero of zeta_F. The established zero-free half-plane for F therefore descends to K. This needs no assumption that K/Q is normal, no CM hypothesis, and no higher-dimensional Artin holomorphy theorem.

For the stated finite-order Hecke corollary, use the cyclic extension associated with the kernel of the character. Away from one the same zero-persistence argument applies. At one, the ratio of the nonzero residues of the two Dedekind zeta functions is the product of the nonprincipal Hecke values, hence none of those values is zero. Imprimitive Euler factors again have zeros only on Re(s)=0.

## Scope of approval and editorial advice

I found no severe gap in the quantitative-to-Mellin-to-descent implications just reviewed. This approval is conditional on the earlier theta/reflection, quadratic-sieve, Poisson, and local calculations proving the stated two estimates over every F containing mu_12. The invariant-form repair verifies one identified issue in that earlier chain; this review is not a complete independent verification of that whole chain.

The new polynomial deductions can be presented as fully proved implications from the precise uniform zero-free theorem, with that external input identified. A claim that all conditional probabilistic conjectures are now unconditionally settled requires accepting the external preprint theorem at its current evidentiary status. The Atlas's question taxonomy distinguishes **Claimed** for preprints from **Settled** for published proofs, so its question register should retain **Claimed** for such an external-preprint resolution. A catalogue **Proved** label for an explicitly qualified theorem implication is a different statement from promoting the unconditional question to **Settled**.

The official preprint reports formalization and successful comparison. The separate repaired manuscript expressly does not claim its changed proof is the original Lean proof. Inspecting a target declaration and a passing CI result is useful evidence but is not the same action as rebuilding and checking the target together with its complete imports and axioms. Any stronger claim of formal verification should state exactly which of those actions was actually carried out.

### Evidence independently inspected by the parent reviewer

The parent reviewer inspected the upstream [AxiomMath/DedekindZetaZeroFree repository](https://github.com/AxiomMath/DedekindZetaZeroFree) at commit `15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4`, its target statement, imports, comparator configuration, and [CI run 45776663660](https://github.com/AxiomMath/DedekindZetaZeroFree/actions/runs/45776663660), job `139761842649`. The recorded 26 November 2026 run successfully compiled the library, Challenge, and Solution. The inspected Solution imports HeckeCorollary rather than Challenge. The comparator's permitted axiom list is propext, Quot.sound, and Classical.choice. This paragraph records the parent's inspection, not a second independent inspection by the present subreviewer.

The build-log retrieval was closed, no downloadable build artifacts were supplied, and no local full dependency replay was performed. These limits remain explicit. The separate Tang repair is a mathematically reviewed replacement for the local argument and is not represented as a replay of the original upstream formal proof.

For the private patch the agreed editorial policy is: keep the original unconditioned probability rows at proposed status **Claimed** while presenting the complete implication from the external zero-free theorem as proved in the notes. This avoids changing the proposition under the original row when assigning its evidentiary status. The original baseline statuses remain recorded separately in the audit.
