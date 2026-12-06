# Independent arithmetic audit — 6 December 2026

## Scope and conclusion

This review checked the supplied arguments for Brioschi quintics, first-order binary Reed–Muller weight enumerators and their extended Hamming duals, and the generic Adler–Moser family. It checked the mathematical deductions, the stated base fields, small or singular cases, and the cited antecedents. It does not certify every one of the 461 catalogue entries.

**No counterexample or unresolved logical gap was found in the three all-parameter arguments audited.** The most useful revisions are an explicit signed discriminant calculation for Adler–Moser, a simpler citation for the needed arithmetic-progression prime, and two missing Brioschi bibliography entries. The words “proved in the companion” should continue to identify deductions supplied in the Atlas; a literature citation to the polynomial's definition must not imply that the source proves the companion's arithmetic theorem. No priority claim is justified by the present search.

Audited catalogue IDs:

- `brioschi-generic`
- `brioschi-rational`
- `first-order-reed-muller-weights`
- `extended-binary-hamming-weights`
- `adlermoser-burchnallchaundy-generic-kdv-integration-constants`

Audited proof passages: `proofs/31-brioschi.md`; the Reed–Muller section of `proofs/35-codes.md`; the Adler–Moser section of `proofs/13-special.md`.

## 1. Brioschi quintics

For
\[
B_c(X)=X^5-10cX^3+45c^2X-c^2,
\]
the claim that every nonzero integer parameter gives an irreducible quintic with splitting group \(S_5\) survives the audit. The argument works for negative as well as positive integers. Its two genuinely different steps are exclusion of factors and exclusion of the affine transitive group of order 20.

### Factor exclusion

The root correspondence
\[
u=5-X^2/c,\qquad X=(u^2+20)^{-1},\qquad
(5-u)(u^2+20)^2=1/c
\]
is exact. The rational-root obstruction uses the coprime factor \(A^2+20B^2>1\) in the denominator, with \(B>0\). It has no omitted case at infinity because the transformed equation is a polynomial equation.

For a rational quadratic factor, the sum/product conic and its stated parametrization are correct. The chart \(t=\infty\) must be retained; the proof does retain it by allowing \((A,B)=(1,0)\). Writing
\[
U=3A^2+10AB+10B^2,\qquad H=A^2-5B^2,
\]
integrality implies that every prime divisor of \(U\) divides \(H\). The modular elimination of all primes except 5 is valid; when 5 divides \(U\), its valuation is exactly one. Hence \(U\in\{1,5\}\), contradicted by
\[
3U=(3A+5B)^2+5B^2.
\]
A reducible quintic has a rational factor of degree one or two. Thus the argument proves irreducibility without using computational factorization.

### The sextic and the group

The cover
\[
(v^2+10v+5)^3=Jv,\qquad J=1728-1/c,
\]
does give the six-sheeted action on Sylow 5-subgroups. The branch partitions and the branch-triple uniqueness argument were checked. Triviality of the common centralizer makes the geometric cover isomorphism unique, so it descends to \(\mathbb Q\); this last point is necessary for the rational-root test.

If \(v=A/B\) is rational, then
\[
c=-\frac{AB^5}{(A^2+4AB-B^2)^2(A^2+22AB+125B^2)}.
\]
The first quadratic form is coprime to \(AB\); integrality therefore forces it to be \(\pm1\). This gives \(|A|<5B\). The second form is coprime to \(B\), is positive, and is greater than \(|A|\), so it cannot divide \(A\). This excludes the sextic's rational root.

The discriminant is exactly
\[
5^5c^8(1728c-1)^2,
\]
whose rational square class is 5 at every separable rational parameter. Combining irreducibility, absence of an invariant Sylow 5-subgroup, and this nonsquare discriminant proves \(S_5\). The rational specialization classification into seven groups also survives the audit. In particular, the quartic distinction between \(C_4\) and \(D_8\) correctly uses factorization over \(\mathbb Q(\sqrt5)\).

The singular parameters must stay separate: \(c=0\) gives \(X^5\), and \(c=1/1728\) has a triple linear factor and a quadratic splitting field \(\mathbb Q(\sqrt{-15})\). The generic arithmetic group is \(S_5\), while the generic geometric group is \(A_5\).

### Literature correction

Two published papers should be added to the Brioschi bibliography:

1. Blair K. Spearman, **Solvable Brioschi Resolvents**, *Applicable Algebra in Engineering, Communication and Computing* **13** (2003), 447–452. DOI: [10.1007/s00200-002-0108-y](https://doi.org/10.1007/s00200-002-0108-y). The [publisher page](https://link.springer.com/article/10.1007/s00200-002-0108-y) verifies the bibliographic data and states that solvability gives a rational-function parametrization of the Brioschi parameter. Full text was not accessible in this audit.
2. Michele Elia, **Solvable Brioschi quintics over \(\mathbb Q\)**, *JP Journal of Algebra, Number Theory and Applications* **6**, no. 1 (April 2006), 117–127. The [publisher's issue contents](https://www.pphmj.com/journals/articles/61.htm) verifies title, author, issue and pages. The linked [article page](https://www.pphmj.com/abstract/412.htm) was inaccessible. Do not attribute an exact theorem to it until its full text is checked.

Frank Grosshans's 24 June 2014 [lecture slides](https://www.math.rwth-aachen.de/~Graduiertenkolleg/slides/slides_2014-06-24_grosshans.pdf), slide 9, cite Elia beside the integer-parameter example, but the slide says “solvable” where the supplied proof and direct calculation show nonsolvability. This apparent missing negation must not be copied into the Atlas. It is evidence of relevant antecedents, not a usable theorem statement.

For a short check of that discrepancy, take \(c=1\). Modulo 2 the polynomial factors as \((X^2+X+1)(X^3+X^2+1)\), giving an element whose cube is a transposition. Its reduction modulo 19 is irreducible. Consequently its rational group is a primitive subgroup of degree five containing a transposition, hence \(S_5\). This single case already disproves the literal statement on the slide.

The existing Doyle–McMullen, Dummit, Duke–Tóth and Piezas references remain relevant. The new bibliography entries do not change the independently established theorem; they prevent the historical discussion from silently omitting earlier work on exactly this family.

## 2. First-order binary Reed–Muller and extended Hamming enumerators

For \(m\ge2\), put \(w=2^{m-1}\). The supplied classification of
\[
W_m(X)=X^{2w}+(4w-2)X^w+1
\]
is correct: it is irreducible over \(\mathbb Q\) exactly when \(m\notin\{3,7\}\). In each exception it has two irreducible factors of degree \(w\). This is a statement about the Galois group of the roots, not the group of linear or fractional-linear symmetries of a weight enumerator.

### Irreducibility

The reduction to \(X^w-z\) over
\[
K=\mathbb Q(\sqrt{w(w-1)}),\quad
\beta=\sqrt w+\sqrt{w-1},\quad z=-\beta^2
\]
is valid because \(K\subseteq\mathbb Q(r)\) for every root \(r\) of \(W_m\). The Vahlen–Capelli criterion reduces failure of irreducibility to \(\beta/2\) being a square in \(K\), once the negative element \(z\) is excluded from \(K^2\).

For even \(m\ge4\), \(\beta\notin K\) because \(\sqrt2\notin K\), so failure is impossible. For odd \(m\), let \(s=\sqrt w\). The exact identity
\[
\sqrt{\beta/2}=\frac{\sqrt{s+1}+\sqrt{s-1}}2
\]
reduces the question to one of \(s-1,s+1\) being a square. Their odd coprime square classes justify the converse as well as the implication. The only powers of two with that property are \(s=2,8\), giving \(m=3,7\).

The cited Vahlen–Capelli statement is correctly located on p. 149 of A. Schinzel, **Solved and unsolved problems on polynomials**, *Banach Center Publications* **34** (1995), 149–159. The primary repository's indexed text reproduces the criterion, although a direct PDF open returned an access error during this audit: [paper](https://bibliotekanauki.pl/articles/1359644.pdf).

### Splitting fields and exact actions

The field \(D=K(\zeta_w)\) has degree \(2\varphi(w)\), since \(K\) is distinct from the unique real quadratic subfield \(\mathbb Q(\sqrt2)\) of a 2-power cyclotomic field. The supplied radical generators give:

| Index | Extension degree \([L:D]\) | Rational splitting-field degree |
|---|---:|---:|
| \(m=2\) | 2 | 4 |
| \(m=3\) | 1 | 4 |
| \(m=7\) | 16 | 1024 |
| Other \(m\ge4\) | \(w/2\) | \(w\varphi(w)\) |

The nonsquare arguments are sound. In particular, a positive real element with a negative conjugate cannot have a square root in an abelian extension of \(\mathbb Q\): if such a real square root belonged to an abelian extension, all its conjugates would remain real because complex conjugation commutes with every automorphism. This is the step that excludes further degree drops for even \(m\), and at \(m=7\) after the first square root.

The formula
\[
(\sigma,k)\longmapsto(\epsilon\sigma,bk+\sigma j),\quad
\zeta_w^{ej}V^\epsilon=h(V)
\]
with \(h(z)=z^\epsilon\), \(h(\zeta_w)=\zeta_w^b\) gives the exact root action, including both reducible cases. It is stronger than merely specifying the group order. The labels are distinct since \(z\ne z^{-1}\). Every admissible lift occurs because \(X^e-V\) is the minimal polynomial over \(D\).

The exceptional products are correct:
\[
W_3=\bigl((X^2+1)^2+2X(X^2-1)\bigr)
     \bigl((X^2+1)^2-2X(X^2-1)\bigr),
\]
and, writing \(T=X^{16}\),
\[
W_7=(T^4+18T^2+1+6T(T^2+1))
     (T^4+18T^2+1-6T(T^2+1)).
\]
The proof that each factor of \(W_7\) has degree 64 and has the full splitting field is valid. The ratio argument really gives a primitive 64th root of unity: a sixteenth power equal to \(\pm i\) forces the exponent to be odd.

Finally, the MacWilliams fractional-linear substitution preserves all roots, multiplicities, factor degrees and splitting fields here: neither polynomial has a root at \(-1\), and the transformed polynomial retains full degree. The dual extended Hamming claims therefore follow exactly. The range \(m\ge2\) must remain explicit; \(m=1\) is a different degenerate code case.

## 3. Generic Adler–Moser polynomials

The argument gives the asserted geometric \(A_{T_n}\) and arithmetic \(S_{T_n}\) over the rational function fields with all integration constants independent. It must not be applied automatically to numerical specializations such as Yablonskii–Vorob'ev polynomials.

The crucial monodromy induction is valid. Primitivity of the previous alternating action makes equality of critical values an equivalence relation with either one class or singleton classes. The one-class option contradicts the degree because \(3T_j>T_{j+1}\) for \(j\ge2\). The finite branch cycles are therefore individual 3-cycles. A transitive group generated by 3-cycles is primitive in this situation: any 3-cycle moving a block of size at least two would move at least six points. Jordan's theorem then gives the alternating group.

The discriminant paragraph can be made substantially more precise. With \(F=A_{j+1}\), \(B=A_{j-1}\), \(C=A_j\), the bilinear identity gives the exact formula
\[
\frac{\operatorname{disc}(A_{j+1})}{\operatorname{disc}(A_{j-1})}
=(-1)^j(2j+1)^{2j+1}
\left(
\frac{\operatorname{Res}(A_{j+1},A_j)}
     {\operatorname{Res}(A_{j-1},A_j)}
\right)^2.
\]
Use \(\operatorname{disc}(1)=1\), or handle \(A_2=X^3+q_3\) separately. Hence
\[
[\operatorname{disc}(A_n)]
=\prod_{\substack{1\le j<n\\j\equiv n-1\pmod2}}
[(-1)^j(2j+1)]
\quad\text{in }K_n^\times/K_n^{\times2}.
\]
The derivation, proposed replacement prose and a short independent verifier are supplied beside this report.

The required prime lemma can also be shortened. Cullinan–Hajir explicitly state on the first page that, for \(x\ge7\), each nonzero odd residue class modulo 4 has a prime in \((x,2x]\). Their Theorem 1 and Table 1 give the stronger short-interval bound from \(x\ge887\) when the modulus is 4. Thus a sieve through 106705 is unnecessary for this particular consequence. For \(n\ge7\), choose \(n<p<2n\) with \(p\equiv2n-1\pmod4\); the endpoint \(2n\) is even. That prime occurs once in the product. For \(n=3,4,6\), use \(p=5,7,11\). At \(n=5\), use the factor 5 in \(5\cdot9\); at \(n=2\), the class is \(-3\). This proves nonsquareness for every \(n\ge2\).

Primary source: John Cullinan and Farshid Hajir, **Primes of prescribed congruence class in short intervals**, [author-hosted paper](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf), p. 1, Theorem 1 and Table 1. This simplification also applies to the preceding Yablonskii–Vorob'ev discriminant-squareclass paragraph, but does not by itself replace that chapter's separate modulo-3 prime lemma.

## Checks actually executed

The supplied verifiers were run successfully:

```text
review/core/verify_brioschi.py check
  4096 integral specializations with independent S5 witnesses;
  rational factor degrees and group orders in all seven strata verified.

review/core/verify_brioschi_heights.py
  six subgroup covers and all three sharp-denominator sequences verified.

review/core/verify_reed_muller.py
  factorizations for m=2,...,9;
  dual enumerators for m=2,...,7;
  both exceptional products verified.
```

The separate script `verify_arithmetic_audit.py` checks the signed resultant recurrence on exact Wronskian Adler–Moser polynomials of indices 1 through 6, checks the elementary prime cases up to the sharper threshold 887, and verifies the two exceptional Reed–Muller products. These finite checks support the algebraic derivation; they do not replace the all-index proofs.

## Recommended catalogue treatment

Keep the five audited rows' mathematical determinations, base fields and ranges. Add the two Brioschi antecedents with access limits. Keep “Independent Atlas proof” or “derived in the companion” explicit for the companion's own deductions. Replace the Adler–Moser unsigned resultant paragraph by the exact formula supplied here. Do not upgrade an inaccessible paper's abstract or a lecture-slide statement to a checked theorem citation.
