# Independent review: immanants, alpha-permanents, and sparse cycle weights

Date: 13 December 2026. Reviewed source baseline: `06e90f10eba1bcbb95a2dd0412c652c9572027e2`.

## Scope and conclusion

This review compares Section 5 of the attached continuation report with the actual proofs and catalogue records in:

- `content/named-updates/2026-12-13-classical-omissions/immanant-groups.html`;
- `content/named-updates/2026-12-13-classical-omissions/immanantal-polynomial-groups.json`;
- `content/named-updates/2026-12-13-classical-omissions/alpha-permanent-fermionant-groups.html`;
- `content/named-updates/2026-12-13-classical-omissions/alpha-permanent-fermionant-groups.json`.

The supplied proofs support the stated classifications in their precise scopes. No theorem-status downgrade was needed. In particular, the all-characteristic statement is about an actual nonzero field-valued class function and its actual support. The ordinary-character and monomial-character corollaries remain in characteristic zero. Independent diagonal variables are essential in the sparse spectral theorem.

The revision makes two boundaries explicit with examples and strengthens the presentation of the joint sparse Galois group. These changes add no family records. Fermionants remain a named normalization of the alpha-permanent. The examples belong in the family notes and should not become separate headline results.

## 1. The generic polynomial monodromy lemma

The relevant assertion concerns

\[
f(X)-U,\qquad f(X)=\prod_{i=1}^{n}(X-a_i),
\]

over \(k(a_1,\ldots,a_n)(U)\), with the \(a_i\) independent. Its geometric group relative to \(U\) is \(S_n\), including characteristic two and the case in which the characteristic divides \(n\).

The proof has two independent ingredients.

**Generic indecomposability.** A decomposition of a monic degree-\(n\) polynomial into degrees \(a,b\geq2\), \(ab=n\), can be normalized with the inner polynomial monic and with zero constant term. The dimension is \(a+b-1<n\). Taking the closure of each composition image and then the finite union over factor pairs proves geometric indecomposability of the generic monic polynomial. This normalization uses affine changes of the intermediate coordinate, without division by a characteristic-dependent integer. An intermediate field for a polynomial cover is rational by Lüroth; the unique pole allows its intermediate coordinate to be chosen so that both maps are polynomial. Thus the monodromy is primitive.

**A finite transposition.** The incidence counts correctly take place first in the full vector space of polynomials of degree at most \(n\). The conditions \(f'(t)=f^{[2]}(t)=0\) have rank two. The conditions \(f'(s)=f'(t)=0\), \(f(s)=f(t)\) for distinct points have rank three, by the two first-order jets and the Chinese remainder theorem. Their projected closures are proper; scalar invariance then permits passage to the monic slice. This order of argument handles the small degree-three cases.

At a generic critical value there is exactly one double root. Hensel factorization leaves one quadratic and all other roots in the local base field. The shifted quadratic has constant term of valuation one and linear term divisible by the local parameter, hence is Eisenstein. It is separable because the original generic cover is separable. A separable quadratic extension is Galois in characteristic two as well, so local inertia acts as precisely one transposition. Primitivity and this transposition give \(S_n\). Degrees one and two are handled separately in the note.

The critical distinction from a direct appeal to Geyer's global Morse theorem is correct. [Geyer's Appendix, Definition 4.1 and Proposition 4.2](https://www.cs.tau.ac.il/~jarden/Articles/paper74.pdf) formulate nondegeneracy with the second Hasse derivative and require tame poles for the global generation argument. A degree-\(n\) polynomial has pole order \(n\). The supplied indecomposability argument supplies the additional step needed when that pole is wild. The source is credited as a predecessor, not as a theorem already containing the entire extension.

Passing from independent coefficients to ordered independent roots does not undo the conclusion: their coefficient fields have the same algebraic closure. The geometric group already equals the largest possible arithmetic permutation group. Therefore the arithmetic group is also \(S_n\), and no algebraic constants are added.

## 2. Central immanants: factors, degree, and root labels

Let

\[
I_c(A)=\sum_{\sigma\in S_n}c(\sigma)\prod_i a_{i,\sigma(i)},
\qquad P_c(T)=I_c(TI-A).
\]

### Matrix irreducibility

Separate row and column degree-one homogeneity implies that a factor uses a row set \(U\) and a column set \(W\), with every supported permutation satisfying \(\sigma(U)=W\). A nonidentity conjugacy class cannot have a fixed image \(W\) for a nonempty proper \(U\) when \(n\geq3\). Conjugation by the stabilizer of \(U\) reduces the possibilities to \(W=U\), or to the complementary half-sized set. Conjugation by all permutations rules out the first case, and a subset containing both a point and its image rules out the second. The size-two exceptions are real and correctly retained.

This argument depends on support, not on characteristic or coefficient signs. It remains valid after extending constants. The affine substitution in the diagonal variables then transfers matrix irreducibility to positive-degree spectral irreducibility.

### Nonzero identity coefficient

A supported permutation of minimum nonidentity moved support has no supported proper nonempty subunion of its cycles. Retaining just those cycle arcs produces the stated diagonal product times \(\prod_{i\in S}(T-a_{ii})+\gamma u\). The generic-polynomial lemma gives the full symmetric group on the chosen support.

The common-label argument is necessary and is present. Setting one distinguished cycle arc to zero while varying the remaining retained arcs keeps the polynomial equal to the diagonal product. Along this connected affine locus the roots are the same labeled diagonal entries. Transport from the diagonal base point therefore puts every specialized symmetric group on its specified subset of one common root set. Conjugacy gives every subset of that size, so these subgroups contain all transpositions.

### Zero identity coefficient

For minimum moved support \(m\), the degree is exactly \(D=n-m\): distinct permutation terms have distinct off-diagonal monomials. The interpolation section replaces one moved vertex by each member of a set of \(D+1\) vertices. Every surviving permutation with support at least \(m\) uses exactly one such replacement and has the selected cycle type. The resulting polynomials

\[
\prod_{i\ne j}(T-t_i)
\]

form the Lagrange basis of all polynomials of degree at most \(D\). Distinct \(t_i\) may be chosen after algebraically closing constants, so a finite original field causes no problem. This gives the exact geometric and arithmetic group \(S_D\). When \(D=0\), the nonzero result is a coefficient-field unit, with no spectral roots.

## 3. Modular reductions must be read before assigning the degree

The characteristic-zero monomial-immanant argument uses [Stembridge, Proposition 1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BF9D7F4B5D9C91583371C35D4C210B26/S0008414X00011949a.pdf/some-conjectures-for-immanants.pdf): coefficients are signed counts of spanning directed-path subgraphs of a permutation's cycle graph. This proves minimum moved support \(n-m_1(\lambda)\) for \(\lambda\ne(1^n)\). A nonzero integer count need not remain nonzero after reduction.

The following exact small examples have been added to the proof note. The values are ordered by cycle types \(1^3,21,3\).

| Class function | Integer values | Reduction and spectral outcome |
|---|---|---|
| Ordinary \(\chi^{(2,1)}\) | \((2,0,-1)\) | In characteristic two: support only on three-cycles, degree zero |
| Monomial \(\phi^{(2,1)}\) | \((0,2,-3)\) | Degree one in characteristic zero; degree zero in characteristic two |
| Monomial \(\phi^{(3)}\) | \((0,0,3)\) | In characteristic three: identically zero class function and polynomial |

The first row follows from the character of the permutation representation minus the trivial character. The other two rows were recomputed by enumerating path subgraphs; they also agree with Stembridge's size-three table. In characteristic two the first two spectral polynomials are the nonzero constant

\[
a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}.
\]

This is different from the zero polynomial in the third row. It is also compatible with absolute irreducibility as a polynomial in the matrix entries: the coefficient ring and the polynomial variable have changed.

## 4. Alpha-permanents and the two polynomial variables

The normalizations in the note agree with [Frenkel's alpha-permanent paper](https://arxiv.org/abs/0912.1018) and with equation (1) of [Chandrasekharan–Wiese's fermionant paper](https://arxiv.org/pdf/1108.2461). These references establish the classical definitions; they are not used as references for the supplied Galois-group theorems.

For every nonzero fixed parameter, both the identity and transposition coefficients are nonzero. The central-immanant theorem therefore applies directly, over every field. At parameter zero the alpha-permanent and fermionant are zero for positive matrix size, while the alpha-determinant is the diagonal product.

When the parameter itself is the polynomial variable, the identity

\[
\operatorname{per}_U(A)=U C_A(U)
\]

has a residual of degree \(n-1\). The companion-pattern section retains exactly one permutation for each possible cycle count and yields \(\sum_{j=1}^{n} b_jU^{j-1}\). This is the fully generic polynomial. Inverting the leading coefficient before the monic specialization prevents factor-degree collapse. Primitivity in the matrix entries follows because the diagonal leading monomial and the off-diagonal constant coefficient have gcd one. The group is \(S_{n-1}\), with exact constants \(k\). The alpha-determinant is the reciprocal polynomial, and the fermionant is a scalar and parameter change. The empty and singleton cases require the exceptions already stated in the note.

## 5. Sparse cycle weights and the complete joint group

The factorization is controlled by the hypergraph of active directed cycles, with independent diagonal variables and one-cycle weight one. Every supported permutation is a union of active cycles and fixed points. This proves the factorization over hypergraph components. The nonzero diagonal monomial forces a factor's row and column sets to agree; an active cycle cannot cross such a factor partition. Connectedness therefore gives absolute irreducibility of each matrix factor.

The revised proof also makes the joint group explicit. A cycle section supplies a symmetric group on that cycle's diagonal labels and fixes every label outside it. Within each component these transpositions connect all vertices. Taken together, the subgroups therefore generate the full direct product of the component symmetric groups inside one root action. The distinct diagonal root sets show that the component factors are pairwise coprime; the factorization supplies the matching direct-product upper bound. This avoids leaving joint independence implicit in a claim that the projection onto each component is surjective.

The independent diagonal hypothesis has a concrete boundary. For a directed triangle, set all diagonals to zero, two arc entries to one, and the remaining entry to \(u\), with cycle weight one. The spectral polynomial is \(T^3-u\). Over algebraically closed constants its geometric group is cyclic of order three outside characteristic three, and it is inseparable in characteristic three. Connected active-cycle support alone is therefore insufficient after imposing this extra constraint.

## 6. Rational pullbacks and constants

For a separable rational map \(R=A_0/B_0\), the proof treats its geometric group \(H_R\), arithmetic group \(G_R\), and constant field \(C_R\) as given input. It is an exact transfer theorem, not an independent classification of arbitrary rational maps.

The split diagonal section, or the generic-coefficient interpolation/companion section, supplies independent inner covers. This gives the full geometric wreath subgroup, including wild ramification. The root field of the outer polynomial is purely transcendental over \(k(\beta)\): one can solve its equation for a used matrix entry. For central immanants, a used diagonal entry exists because simultaneous diagonal translation differentiates to the nonzero spectral derivative. For the cycle-count polynomial, irreducibility makes the two coefficients of a used entry coprime. Consequently the complete inner splitting extension survives and its constants are contained in the total splitting field. Together with the common-constant upper bound, this proves the exact arithmetic group and excludes extra constants.

For the unreduced parameter pullback there is also the forced numerator factor \(A_0\). Its splitting field \(C_0\) can be inseparable even when \(R\) is separable. The stated formulas correctly distinguish the full splitting field \(LC_0\), its constants \(C_RC_0\), the maximal separable subextension \(LC_{0,s}\), and purely inseparable degree \([C_0:C_{0,s}]\). Regularity over \(C_R\) and separable generation give the needed disjointness. The distinct-root automorphism group is the fiber product over the common separable constant intersection; the full extension is called Galois only when \(C_0/k\) is separable.

## 7. Exact finite checks and their limits

The independent checks below were executed on 13 December 2026. They examine finite combinatorial steps, not the infinite Galois assertions. Those assertions rely on the proofs reviewed above.

| Check | Exhaustive range | Result |
|---|---|---|
| Minimum-support interpolation graph | Every nonidentity cycle type for sizes 2 through 7 | 37 sections agree |
| Cycle-count companion pattern | Sizes 2 through 7 | 6 sections agree |
| Fixed-image obstruction for a conjugacy class | Every nonidentity cycle type and every nonempty proper row subset, sizes 3 through 6 | 868 checks agree |
| Monomial character values | Partitions \((2,1)\), \((3)\) on all three size-three cycle types | \((0,2,-3)\), \((0,0,3)\) |

The following standard-library Python reproduces these checks without a computer algebra system.

```python
from itertools import permutations, combinations
from collections import Counter

def parts(n, upper=None):
    if n == 0:
        yield ()
        return
    for j in range(min(n, upper or n), 0, -1):
        for rest in parts(n - j, j):
            yield (j,) + rest

def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        c, x = [], i
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = p[x]
        out.append(tuple(c))
    return out

def representative(part):
    p, offset = [], 0
    for size in part:
        p.extend([*range(offset + 1, offset + size), offset])
        offset += size
    return tuple(p)

sections = companion = obstructions = 0
for n in range(2, 8):
    perms = list(permutations(range(n)))
    for part in parts(n):
        sigma = representative(part)
        moved = {i for i in range(n) if sigma[i] != i}
        if not moved:
            continue
        m, v = len(moved), min(moved)
        C = moved - {v}
        W = set(range(n)) - C
        a, b = sigma.index(v), sigma[v]
        arcs = {(i, sigma[i]) for i in C if sigma[i] != v}
        arcs |= {(a, j) for j in W} | {(j, b) for j in W}
        allowed = [p for p in perms
                   if all(p[i] == i or (i, p[i]) in arcs for i in range(n))
                   and sum(p[i] != i for i in range(n)) >= m]
        assert len(allowed) == len(W)
        for p in allowed:
            assert tuple(sorted(map(len, cycles(p)), reverse=True)) == part
            assert len({j for j in W if p[j] != j}) == 1
        sections += 1

    arcs = {(i, i + 1) for i in range(n - 1)} | {(n - 1, j) for j in range(n)}
    seen = Counter()
    for p in perms:
        if all((p[i] == i and i < n - 1) or (i, p[i]) in arcs for i in range(n)):
            seen[(p[n - 1] + 1, len(cycles(p)))] += 1
    assert seen == Counter({(j, j): 1 for j in range(1, n + 1)})
    companion += 1

    if 3 <= n <= 6:
        by_type = {part: [] for part in parts(n)}
        for p in perms:
            by_type[tuple(sorted(map(len, cycles(p)), reverse=True))].append(p)
        for part, conjugacy_class in by_type.items():
            if part == (1,) * n:
                continue
            for size in range(1, n):
                for u in combinations(range(n), size):
                    images = {frozenset(p[i] for i in u) for p in conjugacy_class}
                    assert len(images) > 1
                    obstructions += 1

print(sections, companion, obstructions)  # 37 6 868

def path_cover_count(p, lam):
    n, count = len(p), 0
    edges = list(enumerate(p))
    for mask in range(1 << n):
        # A closed directed cycle is forbidden in a union of directed paths.
        if any(all(mask >> i & 1 for i in c) for c in cycles(p)):
            continue
        parent = list(range(n))
        def root(x):
            while parent[x] != x:
                x = parent[x]
            return x
        for i, j in edges:
            if mask >> i & 1:
                parent[root(i)] = root(j)
        sizes = tuple(sorted(Counter(root(i) for i in range(n)).values(), reverse=True))
        count += sizes == lam
    return count

for lam in [(2, 1), (3,)]:
    values = []
    for part in [(1, 1, 1), (2, 1), (3,)]:
        p = representative(part)
        sign = (-1) ** (len(lam) + len(cycles(p)))
        values.append(sign * path_cover_count(p, lam))
    print(lam, values)
# (2, 1) [0, 2, -3]
# (3,)   [0, 0, 3]
```

## Changes made by this review

1. Added the actual-support examples to the immanant proof and its catalogue metadata.
2. Made the cycle-count residual's exact constant field explicit in its theorem statement.
3. Replaced an implicit joint-independence sentence in the sparse proof with the full labeled-generator argument and the coprime-factor upper bound.
4. Added the zero-diagonal triangle boundary inside the sparse family note.
5. Updated review descriptions without changing the proved theorem scopes, family counts, or headline-result counts.

This review does not claim historical priority for the supplied classifications, and its scope does not include numerical matrices, symmetric-matrix constraints, arbitrary character reductions with unchanged degree, or all other families in the attachment.
