# Adversarial audit: graph, matroid, matching, rook, and independence groups

**Review date:** 12 December 2026.

**Result:** The reviewed all-family group statements are supported in the precise independent-parameter scopes below. No unresolved logical gap or counterexample was found after checking the proofs against both attachment versions, reconstructing the decisive arguments, inspecting and replaying the relevant diagnostics, and consulting the primary literature. Seven corrected, separate family/method chapters have been prepared. Five existing catalogue rows can change their Galois status from “Not determined” to “Proved,” without counting those updates as five additional records.

The most delicate new result is the arbitrary unequal-weight independence theorem. Its proof is graph-specific, and its use of topology, two coherent cyclic centralizers, norm intersections, and arithmetic constants has been checked separately. The earlier attachment's general multiaffine \(A_4\) example does not refute it; it correctly rules out a tempting broader shortcut.

## 1. Sources examined and version correspondence

The earlier bundle was read at:

* atlas/notes/torus_power_galois_criterion.md
* atlas/notes/combinatorial_graph_schrodinger_full_groups.md
* atlas/notes/combinatorial_graph_rational_composition_groups.md
* atlas/notes/sparse_tutte_all_coordinate_groups.md
* atlas/notes/combinatorial_matching_all_coordinate_groups.md
* atlas/notes/arithmetic_graph_independent_audit.md
* atlas/notes/arithmetic_matching_independent_audit.md
* atlas/notes/combinatorial_weighted_independence_boundary.md

The newer bundle was read at:

* whole/whole_family_sources_2026-12-12/agents/combinatorial/whole_family_group_proofs.md
* whole/whole_family_sources_2026-12-12/agents/combinatorial/weighted_independence_complete.md
* whole/whole_family_sources_2026-12-12/agents/combinatorial/final_audit_record.md
* the weighted-independence verification script and output
* the catalogue completion manifest for stable row/scope correspondence

The independent-audit records in the attachments were treated as provenance and checklists, not as replacements for reading the proofs.

The newer manuscript supplies simpler coordinate-unramifiedness proofs for graph and Tutte families, and a complete unequal-weight independence proof absent from the older bundle. The older rational-graph chapter additionally supplies the exact powered-singleton intersection criterion and a careful arithmetic fiber-product description. The prepared notes combine these supported statements with explicit boundaries.

## 2. Exact supported scopes

| Existing stable ID | Exact supported group conclusion | Required boundary |
|---|---|---|
| graph-schrodinger-all-coordinate-powers | Connected symmetric support, \(N\ge2\): \(C_d\wr S_N\), every spectral power and every independent potential power | Disconnected product; nonzero-diagonal singleton \(C_d\); zero-diagonal singleton \(C_{d/\gcd(d,b)}\); empty determinant unit |
| graph-schrodinger-independent-potentials-rational-compositions | For fixed reduced rational \(G\), exact \(H_G\wr S_N\), where \(H_G\) is the map's own monodromy | The original unpowered row includes every singleton. Extra powers retain the full group for \(N\ge2\); powered singletons use the explicit cyclic-intersection kernel |
| multivariate-tutte-arbitrary-coordinate-powers | Connected matroid, at least two elements, positive rank \(r\): \(C_d\wr S_r\), all independent activity powers | Rank one included; loops are units; coloops have exact binomial gcd groups and sign-dependent constants; direct sums factor |
| matching-residual-arbitrary-coordinate-powers | \(m=2d\): \(G(m,h,\nu)\), with \(h=1\) for nonunique maximum matching and \(h=\gcd(m,(a_e)_{e\in M_0})\) for a unique one | Loopless graph; parallel edges allowed with independent variables; connected at least two edges gives irreducibility; all one-edge, component, zero-root, and empty cases explicit |
| weighted-independence-arbitrary-coordinate-powers | \(D\) maximum independent-set weight, \(g=\gcd w_v\), \(n=D/g\): \(G(g,h,n)\), with the exact unique-maximum norm divisor \(h\) | All positive spectral weights and activity powers; connected simple graphs with at least two vertices irreducible; components and isolated vertices classified |

The unsigned rook family has its own prepared chapter. Its geometric formula is the matching formula with \(m=d\), but its arithmetic norm sign is different. It need not be counted as a new record simply to achieve separate family presentation.

The Tutte note also proves the rational-map extension \(H_G\wr S_r\), including arbitrary independent activity powers. As in the graph theorem, the monodromy of \(G\) is an explicit input. No theorem here claims to classify the monodromy groups of every rational function.

## 3. Common torus/Kummer criterion

The norm-and-discriminant theorem is correct under its stated hypotheses: a monic \(S_n\)-polynomial, nonconstant squarefree root norm \(N\), \(\gcd(N,\Delta)=1\), and no coordinate divisor of \(\Delta\).

The key point is stronger than merely proving that a discriminant remains nonsquare. Before the coordinate powers, a simple norm divisor gives a valuation vector \((1,0,\ldots,0)\) in the splitting field; transitivity supplies all such vectors, and Kummer theory gives the full radical kernel. The wreath abelianization is \(C_r\times C_2\). An odd noncoordinate discriminant divisor away from the norm has inertia precisely in the sign direction. Thus every mixed sign/norm character is also excluded from the intersection with the coordinate-power cover.

Only the norm character can remain. A noncoordinate squarefree norm factor is totally ramified in the cyclic norm extension, giving trivial intersection. A monomial norm gives exactly the gcd intersection and the sum-of-rotations subgroup. The \(n=1\) case has no sign character and is handled explicitly.

A second valid sufficient tool is coordinate unramifiedness: a finite Galois cover unramified at every coordinate hyperplane has trivial intersection with every coordinate-power cover. Every nontrivial abelian intersection would contain a prime-degree monomial Kummer subextension ramifying at at least one coordinate. This is the efficient proof used in the graph and Tutte notes.

The valuation-lattice alternative is also correct, provided valuations are normalized in the actual splitting field. Gcd one among all within-row differences supplies the augmentation lattice; gcd one among row sums supplies the remaining primitive direction. Together they give all of \(\mathbb Z^n\), hence every power's full radical kernel.

The prepared method chapter retains the arithmetic distinction between full wreath groups and monomial norm restrictions. It does not absorb a constant sign over \(\mathbb Q\).

## 4. Graph Schrödinger audit

The irreducibility argument uses symmetry exactly where needed: the coefficient omitting two diagonal variables is \(a_{ii}a_{jj}-a_{ij}^2\). A multiaffine factorization partitions variables, forcing every cross-edge square to vanish. No real, positive, or generic edge assumption is needed; fixed complex nonzero edge entries are allowed.

The base group \(S_N\) follows from a connected principal deletion and one potential tending to infinity. Hensel lifting gives the deletion's \(S_{N-1}\) fixing the unbounded root; transitivity forces \(S_N\).

The newer translation argument correctly proves both coordinate-discriminant nonvanishing and coprimality of norm and discriminant. A translation-invariant nonzero discriminant cannot be divisible by any coordinate. If it contained the irreducible determinant, it would contain infinitely many nonassociate translates. This is impossible. Pullback along a finite étale torus map preserves the reduced norm divisor and its separation from the discriminant.

The older proof independently constructs a torus double eigenvalue and a simple zero eigenvalue via a Schur complement. The two-by-two Jacobian is \(2ia_{12}\ne0\). Its formal Laurent point proves nonemptiness of the relevant algebraic open locus. These constructions agree with, and corroborate, the simpler proof.

For rational maps, the common translation writes the eigenvalues as \(s+\theta_i\). No difference \(\theta_i-\theta_j\) is constant, as witnessed by independent large diagonal slopes. The inverse-image covers therefore have disjoint finite branch sets. Their intersection can branch only at infinity, and Riemann–Hurwitz rules it out. This gives \(H_G^N\), and the symmetric quotient gives the wreath product. The coordinate branch/degree-loss loci are correctly exhausted by the folded discriminant, preimages of finite branch values, and the value at infinity; none is a coordinate divisor for \(N\ge2\).

The powered-singleton boundary is exact. Killing inertia away from \(\{c,\infty\}\) gives the maximal cyclic quotient \(C_q\); intersection with \(Y-c=z^b\) has degree \(\gcd(q,b)\). The surviving kernel and its orbits give the precise group, factor count, and degrees. This boundary must not be replaced by an unconditional full \(H_G\) assertion.

The arithmetic rational group is the fiber product of the \(N\) copies of the map's arithmetic monodromy over their shared constant quotient, extended by the block permutations. Its exact sequence is not asserted to split. The geometric lower bound and forced constants attain the root-label upper bound.

## 5. Tutte audit

The primary input is Bohn–Cameron–Müller, Theorem 1, in the exact rank-normalized convention. Their theorem gives \(S_r\) for connected positive-rank matroids over any constant field. The prepared proof uses this theorem and its first deletion–contraction proof. Algebraic independence of coefficient functions alone is not used as a shortcut to a group over a larger parameter field.

Specializing to a basis gives \(\prod(q+v_e)\). It provides the full cyclic kernel for powers, or \(H_G^r\) for a rational map, over genuinely independent basis variables. Since a connected matroid with at least two elements has no coloop, a basis avoiding each specified element exists. The same specialization on its coordinate hyperplane proves full degree and separability; the coordinate-power lemma then preserves the entire group.

This includes rank one. A singleton loop is a unit in the coefficient field and has no root. A coloop is the signed binomial \(X^d+z^a\); the exact arithmetic constants can grow to \(k_0(\mu_{\operatorname{lcm}(d,2\gcd(d,a))})\). The direct-sum formula and shared arithmetic constant action are necessary.

## 6. Matching and rook audit

The folded matching group \(S_\nu\) follows from the connected line graph and a complete common-weight independence induction. Parallel edges become distinct adjacent vertices, so they cause no exception.

The maximum-matching enumerator is homogeneous and squarefree multiaffine. Its every irreducible factor separates from the discriminant: restrict to one maximum matching, where each factor becomes a nonzero homogeneous monomial; zero one of its variables and retain the other matching weights distinct and nonzero. This makes that norm factor zero while the folded polynomial has distinct roots, with one zero root. Deleting a single edge lowers the matching number by at most one, which similarly rules out coordinate discriminant factors.

The exact torus-power criterion now gives the unique/nonunique maximum distinction. The sum-zero reflection group remains transitive when \(\nu\ge2\), even at the maximal gcd. For \(\nu=1\), a connected graph with at least two edges necessarily has several maximum matchings, so the group is full cyclic. Thus all asserted connected residuals are irreducible.

The signed matching norm has coefficient \(+1\). Its arithmetic group therefore keeps the zero rotation-sum congruence and has constants \(k_0(\mu_{2d})\). The unsigned rook norm has sign \((-1)^\nu\), so the odd case can instead force \(\mu_{2h}\) and the congruence \(\sum b_i=(u-1)/2\pmod h\). A separate rook chapter is mathematically useful as well as organizationally appropriate.

All binomial factors of a single edge or cell share one splitting field. Their geometric groups must not be multiplied as though the factors were independent. Disconnected components do have independent variable sets and product geometric groups; their arithmetic cyclotomic action is common.

## 7. Unequal-weight independence audit

The proof covers all positive weights, not merely a finite list or equal weights.

The leaf case has two separate ingredients. Eliminating the leaf activity in the ordered-pair incidence gives a primitive irreducible polynomial linear in the neighboring activity. Coprimality of the component independence polynomials excludes missing components on \(Q=0\). A vertical root ratio gives a component only when it belongs to the common weight-root-of-unity group. This proves transitivity of a point stabilizer on roots outside its scalar block.

The rational leaf pencil has simple finite critical points with distinct critical values. Differentiating along a generic critical branch proves simplicity. Differentiating an alleged equality of critical values forces the ratio of critical points to be a common root of unity of every spectral weight; after dividing by the gcd this ratio is one. The remaining possible degree-one case is now spelled out explicitly in the prepared note: \(\psi'\equiv0\) forces equal leaf/neighbor weights and \(Q=R=1\), hence the equal-weight two-vertex edge. The resulting local loop is one block reflection, away from every coordinate hyperplane.

For no-leaf graphs, the graph-theoretic claim about two non-cut vertices outside a maximum-weight independent set is valid using leaf blocks of the block-cut tree. Both deletions retain degree. Their monodromy groups embed at one full-degree separable common basepoint as centralizers of coherent cyclic scalar actions.

The centralizer-generation lemma is valid. I strengthened its exposition by replacing the brief hypergraph/3-cycle sentence with the exact Jordan criterion: when the two coprime cyclic orders are both at least two, their product divides the quotient degree, so that degree is at least six; the constructed 3-cycle fixes at least three points. Jones, Theorem 1.1 then applies. The quotient is \(S_M\), and the two indicator-vector sizes have gcd one, supplying the entire phase kernel.

The sign-detecting loop survives every coordinate-power cover because all coordinate winding numbers are zero. Its norm character is trivial and its block sign is odd. This explicitly excludes mixed sign/norm characters in the abelian intersection. The remaining norm character has exactly the nonmonomial/unique-maximum gcd behavior stated in the theorem.

The arithmetic constants and action are also supported. With \(g,h,n\) as in the theorem,
\[
 M=g\quad(n\text{ even}),\qquad M=\operatorname{lcm}(g,2h)\quad(n\text{ odd}).
\]
The constants are precisely \(k_0(\mu_M)\). In the odd case the rotation sum is \((u-1)/2\pmod h\), not zero. The action is faithful, including the only potential redundant-conductor case \(M=2g\). Forced constants and geometric order exactly attain the root-label upper bound. Arbitrary fixed nonzero complex multipliers are included only geometrically; the coefficient-one arithmetic formula is not silently extended to them.

The earlier multiaffine example
\[
 1+aT+bT^3+\tfrac14abT^4
\]
has geometric \(A_4\), confirmed by its square discriminant after normalization and its three ramification-3 branch points. It is not a graph independence polynomial. The prepared note retains this example as the precise boundary explaining why a generic multiaffine shortcut would fail.

## 8. Primary literature checked

1. **Bohn, Cameron, Müller:** [arXiv:1006.3869v4](https://arxiv.org/pdf/1006.3869v4), Theorem 1, Lemma 3, Proposition 4, and first proof. Journal reference: J. Algebraic Combin. 36 (2012), 223–230, DOI 10.1007/s10801-011-0332-2. Correct first author is Adam Bohn; the older repository reference has the incorrect initial “J.”
2. **Leake, Ryder:** [primary journal record](https://www.numdam.org/articles/10.5802/alco.63/) and [PDF](https://www.numdam.org/article/ALCO_2019__2_5_781_0.pdf), Algebraic Combinatorics 2 (2019), 781–802. Definitions and line-graph correspondence only; no attribution of the new Galois formulas.
3. **Jones:** [arXiv:1209.5169](https://arxiv.org/pdf/1209.5169), Theorem 1.1. Exact Jordan condition used in the corrected finite-group argument.
4. **Milne:** [Fields and Galois Theory, version 5.10](https://www.jmilne.org/math/CourseNotes/FT.pdf), Theorem 5.30 and Remark 5.32 for Kummer theory.
5. **Esterov, Lang:** [primary EMS paper](https://ems.press/content/serial-article-files/52687), online first 2026, DOI 10.4171/JEMS/1788. The abstract and theorem setup explicitly require genericity with respect to support. This is related literature, not a proof of fixed independence-polynomial coefficient relations.
6. **Bacher:** [primary journal record](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v22i4p40), EJC 22(4) (2015), P4.40, DOI 10.37236/5183. Independent-diagonal convention only.

No historical-priority claim has been made.

## 9. Replayed diagnostics and publication checks

The scripts were inspected before execution. The following exact runs passed:

* Weighted independence: 42 arithmetic permutation-formula cases, testing counts and faithfulness plus sampled closure checks, and 11 exact rational specialized Galois-group computations.
* Graph powers: the symbolic two-vertex determinant, factorable constant term, double-root equations and Jacobian, plus three exact arithmetic specializations for spectral exponents 1, 2, 3, with group orders 2, 8, 36.
* General multiaffine boundary: independently checked discriminant \(-27B^2(4B+1)^2/16\), derivative \(12(X+2)^2/(X^4(X+4)^2)\), and critical value \(-1/4\).

These computations are diagnostics. None is used to infer an infinite theorem from a bounded numerical range.

All 1,067 mathematical expressions extracted from the seven prepared notes were rendered with the repository's KaTeX 0.19.1 without errors. This is a rendering check, distinct from the mathematical proof audit.

## 10. Prepared integration deliverables

The directory prepared/combinatorial contains:

* torus-power-galois-criteria.md — shared method, outside “New results at a glance”
* graph-schrodinger-power-groups.md — all powers, all component and arithmetic boundaries
* graph-schrodinger-rational-groups.md — rational maps, exact arithmetic fiber product, powered singleton criterion
* multivariate-tutte-power-groups.md — powers, rational maps, all direct sums and singleton boundaries
* matching-independent-power-groups.md — signed matching residuals, zero factors, unique maxima
* rook-independent-power-groups.md — independent cell family in unsigned normalization
* weighted-independence-complete-groups.md — complete unequal-weight proof and exact arithmetic action
* integration-metadata.json — slugs, titles, existing family-guide IDs, five stable row patches, source URLs, certificate hashes, and integration cautions
* certificates/ — inspected verifier scripts and replayed outputs

The old mixed notes should become compact indexes or compatibility links where appropriate, while these family notes become canonical. Existing uniform criteria, numerical equal-activity specializations, and unrelated open group problems must keep their distinct scopes. The five stable IDs should be updated rather than duplicated.

Shared methods belong in the methods area. Whole independent-parameter family results can be highlighted as complete function-field classifications, with their exact independent-variable hypotheses visible. Graph power and rational-map conclusions can share one family card to avoid duplicate emphasis. The broad generic \(H_G\) notation must always retain its explanation as an input monodromy.
