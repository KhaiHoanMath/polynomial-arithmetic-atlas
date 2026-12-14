# Literature and provenance of the completed scopes

14 December 2026. This note records the role of primary sources, rather
than treating an Atlas status as proof that a problem is historically open.

## Definitions and earlier family work

- R. Koekoek and R. F. Swarttouw, *The Askey-scheme of hypergeometric
  orthogonal polynomials and its q-analogue*, Delft report 98-17 (1998).
  The earlier 1996 text is available at
  <https://arxiv.org/pdf/math/9602214>; the author's report page is
  <https://tudelft.roelofkoekoek.nl/askey.html>.
  These give the finite-series definitions and the transformations used
  for the named conic transfers. The independent verification expands
  those finite sums exactly and checks the nonzero parameter-only units.
- NIST DLMF, §§18.20 and 18.27,
  <https://dlmf.nist.gov/18.20> and <https://dlmf.nist.gov/18.27>.
  These provide an additional standard normalization reference.
- H. S. Cohl, R. S. Costas-Santos and W. Xu, *The orthogonality of
  Al-Salam-Carlitz polynomials for complex parameters*, author manuscript
  dated 30 September 2015,
  <https://www.rscosan.com/documents/paper_18.pdf>.
  Its §2.1 already discusses root-of-unity bases. Thus consideration of
  those bases is not itself a novelty of the present work. The present
  chapters address the joint splitting groups of the shifted powered
  full and residual factors, with exact arithmetic constants.
- J. Cullinan, *On the irreducibility of the Krawtchouck polynomials*,
  Journal of the Ramanujan Mathematical Society 39 (2024), 323–335,
  <https://www.mathjournals.org/jrms/2024-039-004/2024-039-004-002.html>;
  preprint <https://arxiv.org/abs/2212.07539>.
  Its variable-cutoff, fixed-binary-parameter problem is different from
  the fixed-cutoff reciprocal degree-two composition here. This dossier
  does not claim to resolve that paper's reduced-polynomial conjecture.

## Group-theoretic and covering inputs

- L. Bary-Soroker, *Hardy–Littlewood tuple conjecture over large finite
  fields*, IMRN 2014, no. 2, 568–575,
  <https://arxiv.org/pdf/1206.3930>.
  Lemma 3.4 is the symmetric-field disjointness criterion from independent
  discriminant squareclasses. It explicitly credits the earlier version
  in *Irreducible values of polynomials*, Advances in Mathematics 229
  (2012), 854–874. The present dossier includes the elementary proof and
  applies it to multiplicatively scaled rational covers. That criterion
  is not claimed as a new theorem.
- J.-P. Serre, *Topics in Galois Theory*, especially Chapter 3 and
  §§4.4–4.5. The author-hosted notes by H. Darmon are at
  <https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf>.
  These supply the standard Hilbert-irreducibility and monodromy inputs
  and antecedents for alternating single-cover constructions. The
  simultaneous scaled product statements require the joint-field
  arguments given in this dossier.
- R. M. Guralnick, P. Müller and J. Saxl, *The rational function analogue
  of a question of Schur and exceptionality of permutation
  representations*, Memoirs AMS 162 (2003), no. 773,
  <https://arxiv.org/pdf/math/0201069>.
  The Rédei discussion is a classical antecedent for the nonsplit
  cyclic rational maps and their constant fields. The dossier separates
  that single-cover input from its joint scaling/power classification.
- D. Shanks, *The simplest cubic fields*, Mathematics of Computation
  28 (1974), 1137–1152, DOI 10.1090/S0025-5718-1974-0352049-8.
  The cubic example is attributed to Shanks; its simultaneous scaled
  function-field use is explained separately.

## Arithmetic radicals and effective computation

- J. S. Milne, *Fields and Galois Theory*,
  <https://www.jmilne.org/math/CourseNotes/FT.pdf>.
  Standard Kummer theory is used after the divisor relation lattices
  have been explicitly calculated.
- A. Perucca, P. Sgobba and S. Tronto, *Explicit Kummer theory for the
  rational numbers*, International Journal of Number Theory 16 (2020),
  2213–2231, DOI 10.1142/S1793042120501146.
  Author repository copy:
  <https://orbilu.uni.lu/bitstream/10993/39282/1/PeruccaSgobbaTronto-Kummer-rational.pdf>.
- F. Hörmann, A. Perucca, P. Sgobba and S. Tronto, *Explicit Kummer
  theory for quadratic fields*, JP Journal of Algebra, Number Theory
  and Applications 50 (2021), 151–178,
  <https://orbilu.uni.lu/handle/10993/42266>.
  The rational and quadratic Kummer references are compared with the
  explicit signed valuation matrices and the specialized unit-shift
  reduction; the latter is labeled an effective classification.
- B. M. Trager, *Algebraic factoring and rational function integration*,
  Proceedings of the 1976 ACM Symposium on Symbolic and Algebraic
  Computation, 219–226,
  <https://www.cecm.sfu.ca/personal/monaganm/teaching/TopicsinCA13/TragerFactor.pdf>.
  Its shift-and-norm method provides a terminating number-field
  factorization step. The Krawtchouk supplement needs one specified
  binomial over a specified cyclotomic quadratic field; it does not
  leave an unknown Galois group as an oracle input.

## Scope and priority

The audit is pinned to Atlas commit
`dc68dc08948a508e7aefd8cd78d92d72fb92613c`. Its “Not determined” labels
describe that catalogue snapshot. They do not by themselves establish
worldwide open status. The search and comparisons above support the
stated attributions, but are not an exhaustive proof of historical
priority for every joint-field deduction or explicit example.

The two `retained/` chapters are unchanged earlier work needed to make
the all-index third- and fourth-root conclusions self-contained.
Their source hashes and provenance are recorded. All new exact scopes
are separately listed in the JSON ledger. Finite exact certificates
support the algebra and permutation computations; the text proofs
establish the infinite parameter ranges.
