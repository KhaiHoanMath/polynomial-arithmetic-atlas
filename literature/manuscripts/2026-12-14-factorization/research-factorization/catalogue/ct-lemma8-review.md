# Audit of the Cureton–Thorner Lemma 8.1 repair

14 December 2026. This review concerns one identified gap and its separate repair. It does not claim to reconstruct the full proof of the uniform zero-free theorem, or to compile the authors' entire Lean dependency graph.

## Sources and exact provenance

* Official version: Dean Cureton and Jesse Thorner, *A quasi-Riemann hypothesis for Dedekind zeta functions*, Hexagon 2610.00200v2, Theorem 1.1 and Lemma 8.1: <https://hexagonmath.org/pdf/2610.00200v2>.
* Separate revision: <https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/DedekindZeta-v2-local-revised.tex>.
* Revision provenance: <https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/DedekindZeta-v2-local-revised.provenance.json>.
* Kazhdan–Patterson, *Metaplectic forms*, Publications Mathématiques de l'IHÉS 59 (1984), 35–142: <https://www.numdam.org/article/PMIHES_1984__59__35_0.pdf>. The relevant pages are 104, 114, and 118, containing Theorem I.6.4(c), Theorem II.1.4, and Theorem II.2.1 with its preceding paragraph.

The provenance file identifies the official source SHA-256 as `f54808ad0f967b5429c7ac30d7b27ff25671e02d7fb43cf753b2b826c9d35df4`, the revised source SHA-256 as `25def85209d508f3884cbef989f81a278b140e4a63e812234ba5a9fffab07b7a`, and the replaced original lines as 862–869. The only other declared edit is a provenance paragraph before the bibliography. The revised manuscript expressly says that its replacement was developed with Codex and reviewed using GPT-6-Astra through Rethlas-OSV, and that the original authors' account of AxiomProver and Lean concerns the published version. Accordingly the repair must not be described as an upstream formal proof update.

## The issue in the official argument

The official Lemma 8.1 establishes continuity of an automorphic residue map from a complex local smooth representation to automorphic functions, including uniform convergence of all derivatives on compact subsets. Its proof obtains local Sobolev bounds on the inducing section and its residue constant term. It then invokes KP Theorem II.1.4, describing the residual inner product as finitely many integrals over compact cusp parameters of finite total measure.

KP's actual formula on p.114 contains integration over the full adelic upper unipotent group, not its compact rational quotient. That domain is noncompact. Compact supremum bounds on the factors therefore do not, by themselves, bound the integral or prove the stated L² estimate. This is an omitted analytic justification in the displayed proof; it is not a counterexample to the continuity statement.

## The replacement and why it works

Fix all local factors except one complex place. Let V_fin be the algebraic sum of spherical harmonic types in the local compact model on S². Let J be the standard intertwiner into this model. It acts on the type of degree l by the positive scalar

    a_l/a_0 = product_{j=1}^l (j-1/3)/(j+1/3),   a_0>0.

Funk–Hecke and Rodrigues give this identity; the inequality

    (j+1/3)/(j-1/3) <= (j+1)/j

gives a_l^{-1} <= a_0^{-1}(l+1).

The pulled-back automorphic form

    B(u,v) = <Theta(u),Theta(v)>_{L²}

is positive semidefinite and invariant under the compact group and real Lie algebra. Its existence and invariance follow from the unitary global residual realization and restricted tensor product in KP II.2.1 and the preceding paragraph. This uses only K-finite vectors, so it does not presuppose the smooth continuity being proved.

The two opposite normalized inducing representations have an invariant compact-picture pairing. Consequently

    Q(u,v) = <J^{-1}u,v>_{L²(S²)}

is an invariant positive definite form on the target local module. Positivity follows from the positive eigenvalues above. Compact types have multiplicity one, hence are orthogonal for both forms. On each finite-dimensional type write B(u,v)=Q(Tu,v). Taking their algebraic direct sum defines an endomorphism T of V_fin. Infinitesimal invariance gives

    Q(TXu,v) = B(Xu,v) = -B(u,Xv)
              = -Q(Tu,Xv) = Q(XTu,v),

for every element X of the real Lie algebra. Nondegeneracy of Q therefore gives TX=XT. The same holds for the compact subgroup. On the one-dimensional spherical type, T is scalar. The local representation is irreducible by KP I.6.4(c) in the applicable case r=2, cover degree n=3, F=C; thus that spherical vector generates the (g,K) module. It follows that T=cI, with c>=0. No bounded-operator or continuity assumption on T is needed for this algebraic argument.

Therefore

    ||Theta(u)||² = c sum_l a_l^{-1}||u_l||²
                  <= (c/a_0) sum_l (l+1)||u_l||²
                  <= (c/a_0) p_1(u)².

The same argument works for simultaneous variation at the complex places, by using the product form and the tensor of spherical vectors. Right differentiation applies continuous local differential operators and changes only finitely many fixed factors. It gives Sobolev estimates for every derivative. Ordinary Sobolev embedding on finitely many compact coordinate charts of the fixed-level automorphic quotient proves the original compact supremum estimate. Thus the replacement proves exactly the missing continuity lemma with constants allowed to depend on the field, compact set, derivatives, and fixed local data, as the original lemma requires.

## Verdict and implication for polynomial deductions

I find the replacement argument sound relative to the cited classical representation-theoretic inputs. It repairs the identified local norm gap without changing the zero-free statement or introducing a new analytic hypothesis. The theorem being used remains the external 2026 preprint theorem that every Dedekind zeta function has no nontrivial zero in Re(s)>31/32. Its provenance should identify the official v2 together with this separate repair.

The present check neither certifies all other steps of the preprint nor reconciles the repair with the authors' formalized proof. An upstream Lean build, if independently verified, is separate evidence: the existence of the prose gap does not automatically invalidate a genuinely different formal proof, and successful compilation does not automatically identify its semantics with every revised prose argument. No claim of an independently rebuilt formal proof is made here.

Hu–Tang's prime-ideal estimate uses only the resulting zero-free statement. The elementary transfer to multiplicative Rademacher polynomials is therefore unaffected by the local proof replacement once that external theorem is accepted with its exact provenance.
