# Literature-coverage audit and new proof notes

Prepared 6 December 2026. This report supports the private atlas revision. The 461-entry recovered catalogue was checked for duplicate names, aliases, and scopes before these additions were prepared. Fifteen new scoped rows are ready to import; this is a targeted extension, not an assertion that every named polynomial has been enumerated.

## Import and proof manifest

All files listed here are in `research/coverage/`. `coverage_manifest.json` records the exact IDs, statuses, proof files, checks, and SHA-256 digests. `all_coverage_additions.json` combines the seven row files below; import either the combined file or the component files, never both.

| Row file | Rows | Main content |
|---|---:|---|
| `literature_additions.json` | 3 | Exceptional Coxeter–Narayana, dihedral Coxeter–Narayana, diagonal higher-order Euler |
| `multiple_orthogonal_additions.json` | 3 | Multiple Laguerre I, multiple Laguerre II, Jacobi–Piñeiro |
| `minus_one_askey_additions.json` | 4 | Little/big −1 Jacobi, Bannai–Ito, complementary Bannai–Ito |
| `chihara_addition.json` | 1 | Chihara, including the named generalized Gegenbauer specialization |
| `dual_minus_one_hahn_addition.json` | 1 | Dual −1 Hahn with an explicitly independent continued cutoff |
| `apery_additions.json` | 2 | Both standard Apéry polynomial families, with open universal conjectures |
| `pollaczek_addition.json` | 1 | Pollaczek types 2–3, including associated Pollaczek |

Among the new rows, twelve have proved irreducibility/factorization and proved exact groups in their stated scopes; diagonal Euler is partial in both columns; the two Apéry rows retain explicit open irreducibility conjectures and partial group determinations. `dunkl_hermite_alias_update.json` adds the classical generalized/Dunkl–Hermite names to the existing squared-Laguerre row, rather than creating a duplicate entry. The unrelated Painlevé-IV generalized Hermite family remains distinct.

## Exact mathematical additions

| Family and scope | Irreducibility/factorization | Galois group |
|---|---|---|
| Exceptional Coxeter–Narayana, Fuss parameter 1 | Irreducible in even ranks; precisely one rational linear factor and one irreducible residual for E7,H3 | W2 for F4,H4; W3 for E6,E7; W4 for E8; C2 for H3 |
| Dihedral I2(m), m≥3 | X²+mX+1 irreducible | C2 |
| Diagonal Euler D_n=E_n^(n) | Exact Filaseta–Luckner Eisenstein criterion; positive-density irreducibility; every odd n≥3 reducible | Paired-root upper bound; n=2 gives C2; n=3 splits |
| Multiple Laguerre I, fixed positive multi-index, independent shape parameters | Irreducible | Arithmetic and geometric S_N |
| Multiple Laguerre II, fixed positive multi-index, independent shape/rate parameters | Irreducible | Arithmetic and geometric S_N |
| Jacobi–Piñeiro, fixed positive multi-index, independent parameters | Irreducible | Arithmetic and geometric S_N |
| Little and big −1 Jacobi, independent parameters | Irreducible in every positive degree | Arithmetic and geometric S_n |
| Bannai–Ito, standard four independent parameters | Irreducible in every positive degree | Arithmetic and geometric S_n |
| Complementary Bannai–Ito, generic parameters | Even polynomial irreducible; odd degree has its known linear factor and one irreducible residual | Arithmetic and geometric W_m on 2m residual roots |
| Chihara, generic parameters; generalized Gegenbauer at γ=0 | Even polynomial irreducible; odd degree has the forced factor and one irreducible residual | Arithmetic and geometric W_m |
| Dual −1 Hahn, either parity formula continued in independent α,β,N | Same even/odd residual classification | Arithmetic and geometric W_m |
| ζ(2) Apéry a_n | Irreducible for n=(p−1)p^r, any prime p,r≥0; also every 1≤n≤60 | S_n in every 1≤n≤60 |
| ζ(3) Apéry A_n | Irreducible for n=(p−1)p^r, p≡3 mod4; also every 1≤n≤60 | S_n in every 1≤n≤60 |
| Pollaczek types 2–3, independent parameters | Irreducible in every positive degree | Arithmetic and geometric S_n |

Here W_m=C2 wr S_m in its action on 2m paired roots. Generic means precisely the rational function field displayed in the row, not every numerical specialization.

### Proof strategy and independent review

`new_review_proofs.md` supplies the six exceptional coefficient polynomials, trace polynomials, exact finite-field factorizations, and the signed-permutation group argument. G2 is included only in the dihedral row at m=6. A factorization certificate is used to prove residual irreducibility, not to presume it.

`multiple_orthogonal_proofs.md` uses the source Rodrigues formulas to collapse the multiple systems to ordinary generic Laguerre or Jacobi. It proves regularity on each specialization and states the finite-étale-cover specialization inclusion valid even on a subvariety of higher codimension. It includes an explicit coefficient formula for the Jacobi-to-Laguerre limit. Riley independently checked all three normalizations against the original paper.

`minus_one_askey_proofs.md` proves little −1 Jacobi by a regular generalized-Hermite limit providing all pair flips, combined with an n-cycle at α=−n in odd degree and an (n−1)-cycle from a reciprocal pole cluster at α+β=−n−2 in even degree. Big −1 Jacobi specializes regularly to little −1 with swapped parameters. A direct regular operator limit settles canonical Bannai–Ito. Complementary Bannai–Ito reduces to Wilson in a squared argument. Riley independently checked the local arguments and both limits.

`chihara_proof.md` and `dual_minus_one_hahn_proof.md` use explicit terminating hypergeometric formulas and regular squared-Laguerre limits. Riley checked all affine maps, normalizations, and scope restrictions. The dual −1 Hahn result deliberately uses the independent-cutoff continuation; the boundary polynomial at a fixed finite cutoff splits into grid factors.

`apery_proofs.md` gives elementary proofs of both infinite irreducibility families, including wild p-adic cases. The proof for A_n reduces a hypothetical factorization to two equal-degree factors and then forces −1 to be a square modulo p. The finite S_n proof uses an irreducible reduction, an (n−1)-cycle, and an isolated transposition. Riley independently replayed all 120 certificates successfully. Both all-degree irreducibility conjectures remain open in the row statuses. A recent independent research project reports the same infinite families; the notes acknowledge it and make no novelty-priority claim.

`pollaczek_proof.md` gives a regular limit of the exact monic recurrence to a rational affine transform of generic Laguerre. It covers the independent three- and four-parameter Pollaczek families, and explicitly separates them from Meixner–Pollaczek and the fixed-parameter type 1 restriction. Riley independently verified the primary recurrence, every transformed coefficient, the Laguerre shift, and the two regular specialization steps; the audit passed without amendment.

Riley's audit files are under `research/riley/`, including `additional-family-audit.md` and its certificate. The root agent is independently integrating and reviewing the deductions.

## Verification completed

- `check_coxeter_narayana.py`: all six exact exceptional-family certificates pass. Standard library only.
- `check_minus_one_identities.py`: exact recurrence/eigenvector agreement in degrees 1–6; odd collapse, even simple-pole pattern, and Hermite recurrence limit through index 8 pass. This checks transcription; the theorem is proved for all degrees in prose.
- `check_dual_minus_one_hahn.py`: both continued branch formulas agree exactly with the published recurrences in degrees 1–7.
- `check_apery_certificates.py`: all 120 cases, both families in degrees 1–60, pass independent standard-library modular replay. FLINT was used only by the generator to locate factorizations. The verifier checks primes, polynomial coefficients, factor irreducibility by Frobenius, complete products, and squarefreeness.

The primality helper now uses integer `isqrt`, avoiding even a harmless floating-point square-root bound in the certificate verifier. Copy the latest helper together with the Apéry replay.

## Primary references checked

The proof files give exact theorem/equation locators and clickable references.

1. Panyushev, J. Algebra 274(2) (2004), 822–846, DOI 10.1016/j.jalgebra.2003.09.007, §6 after (6.2); Armstrong, Memoirs AMS 202 (2009), no.949, DOI 10.1090/S0065-9266-09-00565-1, Theorem 3.5.6 and Figure 3.4. Exceptional and dihedral Narayana coefficients.
2. Filaseta–Luckner, Indagationes Mathematicae 35(1) (2024), 76–86, DOI 10.1016/j.indag.2023.09.001, Theorems 1–2. The theorem is a criterion and density statement, not all-even-degree irreducibility.
3. Van Assche–Coussement, J. Comput. Appl. Math. 127(1–2) (2001), 317–347, DOI 10.1016/S0377-0427(00)00503-3, (1.12),(3.24),(3.34),(3.37). Multiple orthogonal Rodrigues formulas and the Jacobi limit.
4. Vinet–Zhedanov, J. Phys. A 44(8) (2011), 085201, DOI 10.1088/1751-8113/44/8/085201, §2. Little −1 Jacobi.
5. Vinet–Zhedanov, Trans. AMS 364(10) (2012), 5491–5507, DOI 10.1090/S0002-9947-2012-05539-5, (2.18)–(2.22), after (4.9). Big −1 Jacobi.
6. Tsujimoto–Vinet–Zhedanov, Adv. Math. 229(4) (2012), 2123–2158, DOI 10.1016/j.aim.2011.12.020, (2.11)–(2.13), (5.18)–(5.20), §11. Bannai–Ito and its complementary family. The monic normalizations were derived from leading terms, avoiding a repeated-parameter typo in one printed prefactor.
7. Genest–Vinet–Zhedanov, Proc. AMS 144 (2016), 5217–5226, DOI 10.1090/proc/13141. Exact identification of non-symmetric Wilson with Bannai–Ito.
8. Genest–Vinet–Zhedanov, SIGMA 10 (2014), 038, DOI 10.3842/SIGMA.2014.038, Definition 3.1, (3.5), §7.1. Chihara and generalized Gegenbauer.
9. Tsujimoto–Vinet–Zhedanov, Proc. AMS 141(3) (2013), 959–970, DOI 10.1090/S0002-9939-2012-11469-8, §3–4. Dual −1 Hahn. The preprint's (4.9) has an evident 2m/2m+1 label typo, corrected explicitly and checked against recurrence.
10. Z.-W. Sun, comments dated 21 March 2013 in OEIS A005258 and A005259; Guo–Zeng, J. Number Theory 132(8) (2012), 1731–1740, DOI 10.1016/j.jnt.2012.02.004, §1. Apéry definitions and conjectures.

11. Charris–Ismail–Monsalve, Pacific J. Math. 163(2) (1994), 237–267, §5, (5.35), p.257, and NIST DLMF §18.35. Defining Pollaczek recurrences and the type 2/type 3 relationship.

The papers in items 3–9 and 11 supply the definitions and identities. The exact generic Galois deductions are the proofs in this revision and are not misattributed to those papers.

## Article update and bounded-access follow-up

`touchard_article_update.json` supplies a ready section and bibliography record for Campbell's August 2026 preprint *The finitude of the fibers of the complementary Bell numbers*, arXiv:2608.00575, Theorem 1, pp.10–11. The manuscript proves finite fibers for every fixed integer value. It explicitly does not settle the last possible Wilf zero. The catalogue already mentions the result, but the article only describes the 2016 corrected proof. Direct arXiv requests failed; canonical metadata was retrieved through search, and the complete primary manuscript was read from https://borowiecki.dev/pdf/2608.00575.

`extended_bessel_followup.json` records a newly located publication: Jindal–Khanduja, *On the irreducibility of extended Bessel polynomials*, DOI 10.1142/S0219498827501970. The publisher-provided first-page preview identifies online publication on 16 April 2026 and the 2027 article number 2750197, 29 pp. Direct publisher abstract/PDF requests failed, and the available preview contains only the first page. No precise theorem or new catalogue scope has been inferred from its abstract. It is a bibliography follow-up, not a proved-status update.

The existing classical Bessel row is correctly supported by Filaseta–Trifonov plus Grosswald's group theorem, corroborated by Banerjee–Bera's 2020 introduction. The older 1965 seminar alone still leaves degrees 11 and 12 and is therefore insufficient as the sole all-degree group citation. No group theorem for arbitrary coefficient modifications has been imported.

Finally, Caruso–Fürnsinn–Vargas-Montoya–Zudilin, Bull. Aust. Math. Soc. 114(1) (2026), 65–78, DOI 10.1017/S0004972725100932, treats algebraic generating series over finite-field function fields. It does not determine the characteristic-zero groups of the two Apéry polynomial families; the notes make that distinction explicit.


## Additional named alias: Delannoy

`delannoy_legendre_alias_update.json` maps the commonly used Sun–Guo Delannoy polynomial $D_n(X)=\sum_k\binom nk\binom{n+k}kX^k$ to the existing Legendre row by $D_n(X)=P_n(2X+1)$. Guo, arXiv:1412.7724, §1, printed p. 2, states the identity, and the patch includes its one-line hypergeometric proof. Rational affine substitution preserves irreducibility and splitting fields; the odd forced factor is $2X+1$. This adds searchable names without another counted row or any change to the Legendre claims. The definition is explicit because other Delannoy-polynomial normalizations also occur in the literature.
