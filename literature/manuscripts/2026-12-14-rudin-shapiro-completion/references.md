# References and source audit {#rudin-shapiro-references}

**[BC70]** John Brillhart and Leonard Carlitz, *Note on the Shapiro polynomials*, Proceedings of the American Mathematical Society **25** (1970), no. 1, 114–118. DOI: [10.1090/S0002-9939-1970-0260955-6](https://doi.org/10.1090/S0002-9939-1970-0260955-6). [Scanned article](https://oeis.org/A001782/a001782.pdf).

The article supplies the classical reciprocal identity and binary coefficient framework. The available primary excerpt and the identities reproduced in the appendix of [BLM76] were checked. Complete direct access to the 1970 text was not available in this audit. Every identity needed here is also verified directly from the recurrence.

**[B73]** John Brillhart, *On the Rudin–Shapiro polynomials*, Duke Mathematical Journal **40** (1973), no. 2, 335–353. DOI: [10.1215/S0012-7094-73-04028-3](https://doi.org/10.1215/S0012-7094-73-04028-3).

This is historical background for the recurrence and structural properties. No inaccessible theorem in this paper is used as a proof input here.

**[BLM76]** John Brillhart, John S. Lomont, and Patrick Morton, *Cyclotomic properties of the Rudin–Shapiro polynomials*, Journal für die reine und angewandte Mathematik **288** (1976), 37–65. DOI: [10.1515/crll.1976.288.37](https://doi.org/10.1515/crll.1976.288.37). [Digitized volume](https://gdz.sub.uni-goettingen.de/id/PPN243919689_0288).

The original article was checked from the digitized volume, including Theorem 4.2 and Corollary 4.3, which exclude other roots of unity. Its gcd consequences concerning \(P_k,Q_k\) and \(P_k(X),P_k(-X)\) are different from the reciprocal gcd determined here. The present proof does not assume a rational factorization theorem from this reference.

**[ACDES19]** Jean-Paul Allouche, Stephen Choi, Alain Denise, Tamás Erdélyi, and Bahman Saffari, *Bounds on autocorrelation coefficients of Rudin–Shapiro polynomials*, Analysis Mathematica **45** (2019), no. 4, 705–726. DOI: [10.1007/s10476-019-0003-4](https://doi.org/10.1007/s10476-019-0003-4). [Author-hosted article](https://www.sfu.ca/~schoia/paper/rudin1.pdf).

This source provides analytic context for finite autocorrelation. The recurrence and autocorrelation definition were checked in the primary text. Its quantitative estimates are not invoked in the proof of Theorem M.

**[Atlas-N]** Khai-Hoan Nguyen-Dang, *The complete local factor degrees at two*, in the Rudin–Shapiro section of the Polynomial Arithmetic Atlas, edition preceding the present completion. [Earlier proof chapter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/euler.html#proof-euler--rudin-shapiro-polynomials).

The complete local-polygon proof is reproduced and checked in Theorem N above, so the present manuscript has no dependency on an evolving web proof.

**[E20]** Tamás Erdélyi, *On the oscillation of the modulus of the Rudin–Shapiro polynomials on the unit circle*, Mathematika **66** (2020), no. 1, 144–160. DOI: [10.1112/mtk.12004](https://doi.org/10.1112/mtk.12004). [Author version](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf).

Problem 2.13 asks for the exact unit-circle zero sets now determined by Corollary F1. The problem statement was checked in the author version. Its nearby questions about zeros inside the unit disk are distinct and are not settled by the present result.

**[BF04]** Peter B. Borwein and Ronald A. Ferguson, *A complete description of Golay pairs for lengths up to 100*, Mathematics of Computation **73** (2004), no. 246, 967–985. DOI: [10.1090/S0025-5718-03-01576-X](https://doi.org/10.1090/S0025-5718-03-01576-X). [Institutional copy](https://www.norbertwiener.umd.edu/crowds/documents/borwein_ferguson.pdf).

Proposition 2.1 gives the classical modulo-four reflection constraint, credited there to Golay. The finite classification is not used as an input to the unbounded proof.

**[SS03]** Bahman Saffari and Harold S. Shapiro, *Complementary pairs of multilinear polynomials*, informal research report (2003), 17 pages. [KTH-hosted report](https://www.math.kth.se/math/forskningsrapporter/saffari.shapiro).

The report supplies multivariate irreducibility and uniqueness statements. Its Theorem 1.5 announces a stronger univariate folding classification; page 11 expressly defers its proof. That announcement is relevant historical context, not a proved premise of the present argument.

**[XW23]** Erzhong Xue and Zilong Wang, *The q-ary Golay arrays of size \(2\times2\times\cdots\times2\) are standard*, Designs, Codes and Cryptography **91** (2023), 2769–2778. DOI: [10.1007/s10623-023-01230-8](https://doi.org/10.1007/s10623-023-01230-8). [Primary preprint](https://arxiv.org/abs/2207.04374).

The published abstract explicitly distinguishes the open binary-sequence standardness question from the array classification proved in the paper. This prevents the 2003 announcement from being used here as an established proof of the global sequence statement.

**[F99]** Michael Filaseta, *On the factorization of polynomials with small Euclidean norm*, in *Number Theory in Progress*, volume 1, de Gruyter, Berlin, 1999, 143–163. DOI: [10.1515/9783110285581.143](https://doi.org/10.1515/9783110285581.143). [Author manuscript](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf).

Theorem 3, on manuscript page 4, proves strong irreducibility for irreducible nonreciprocal Newman polynomials. Lemma 3 and the proof of Theorem 3, on manuscript pages 11–12 and 18–19, were checked directly. They use coefficient norm, evaluation at one, positivity, and descent of support for integer autocorrelation mates. This is a substantive predecessor of the monomial-substitution argument here. The binary support lemma supplies the different support argument needed for dyadic-length Littlewood polynomials. The present factor theorem also treats individual nonreciprocal factors and repeated base factors through an exact count of mates.

**[BSHKP25]** Lior Bary-Soroker, David Hokken, Gady Kozma, and Bjorn Poonen, *Irreducibility of Littlewood polynomials of special degrees*, International Mathematics Research Notices **2025** (2025), no. 21, article rnaf326. DOI: [10.1093/imrn/rnaf326](https://doi.org/10.1093/imrn/rnaf326). [Author manuscript, dated 26 December 2023](https://math.mit.edu/~poonen/papers/littlewood.pdf).

Theorem 1.2 includes the degrees \(2^k-1\), where the probability of irreducibility is at least \(1-(2^k-1)^{-c}\) for an absolute \(c>0\). The four-page author manuscript was read in full; its dyadic proof uses a translated \(2\)-adic Newton polygon together with a prior random-polynomial factor-degree estimate. This published theorem supplies the probabilistic input to (D17). It does not state the deterministic monomial-substitution theorem D2.

The search and source audit distinguish classical structural identities, earlier atlas calculations, and the additional proofs given here. No assertion of priority is based on the absence of a search result.


**[CMSS91]** Guy Castagnoli, James L. Massey, Philipp A. Schoeller, and Niklaus von Seemann, *On repeated-root cyclic codes*, IEEE Transactions on Information Theory **37** (1991), no. 2, 337–342. [Institutional copy](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf).

Section II gives the Hasse derivative test for repeated factors and the associated parity-check matrix. These are classical tools behind Lemma W1. Its reciprocal-product equality and exact support conclusion are proved directly here. No claim of historical priority is inferred from the present literature search.

**[M20]** James S. Milne, *Algebraic Number Theory*, version 3.08, 19 July 2020. [Author's course notes](https://www.jmilne.org/math/CourseNotes/ANT.pdf).

Chapter 6 supplies the standard ring-of-integers and ramification facts for prime-power cyclotomic fields used in Theorem W2. Chapter 7 supplies the unramified and Eisenstein extension facts used in the separate arithmetic supplement. The support and strong-factor arguments are given in full in this manuscript.
