## Proof of the main theorem and an example {#necklace-2pq-completion}

The cyclotomic classification proves that the polynomial in (M2) is the complete cyclotomic part, with every cyclotomic root simple. The reciprocal-exclusion argument proves that there are no other reciprocal factors, and this remains true after every substitution \(X\mapsto X^s\).

If \(q\ge131\), theorem L1 gives factor-reversal uniqueness for every \(s\). Its consequence identifies exactly one nonreciprocal irreducible factor, counted with multiplicity. Since the entire remaining factor is \(R_{2pq}(X^s)\), this proves the assertion in that range.

Suppose next that \(q<131\). When the support is collision-free, eight-mark reconstruction proves the same conclusion after every dilation. Otherwise \(p\le4q\), and the pair belongs to the complete 53-pair list. If \(q\ge67\), theorem L2 proves seed irreducibility; if \(q<67\), the complete modular degree certificates prove it. In either case the corresponding simple-root noncube witness, the norm and Mahler-measure arguments, and Capelli's criterion prove irreducibility after every positive substitution power.

These cases exhaust all distinct odd primes \(p>q\ge5\). There is no remaining bounded or unbounded window. The residual is nonconstant: the support of \(F_s\) has first gap \(s\) and last gap \(spq\), so it is not invariant under reflection and cannot be a product of reciprocal polynomials alone.

The seed residual is irreducible in characteristic zero, hence has simple roots. It shares no root with the cyclotomic part, whose roots are already simple, and the zero root is simple. This also proves squarefreeness of \(P_{2pq}\). The root-order argument giving the cyclotomic factorization of \(\Phi_m(X^s)\) proves (M6), including all multiplicities. The identity for indices with radical \(2pq\) then proves the stated corollary. \(\square\)

**Example outside the previously complete ranges.** Take \((p,q)=(17,13)\), so \(2pq=442\). Then

\[
 C_{442}(X)=\frac{(X^{16}-1)(X^{12}-1)}{X^4-1},
\]

and

\[
 R_{442}(X)=
 \frac{(X^4-1)
 \bigl(X^{442}-X^{221}-X^{34}-X^{26}+X^{17}+X^{13}+X^2-X\bigr)}
 {X(X^{16}-1)(X^{12}-1)}.
\]

This is a monic integer polynomial of degree \(417\). The theorem proves that \(R_{442}(X^s)\) is irreducible over \(\mathbb Q\) for every \(s\ge1\). Its degree is \(417s\), and the other factors of \(P_{442}(X^s)\) are exactly the zero factor and the cyclotomic factors specified by (M6).

### Mathematical and computational provenance

The elementary cyclotomic classification, the explicit Laurent lifting bounds, the two reciprocal eliminations and the all-power deduction are proved in this note. The factor-reversal method has classical precedents, cited below. The proof uses established external theorems for the quantitative house bound, eight-mark reconstruction, the nonreciprocal Mahler-measure lower bound and the binomial irreducibility criterion. Historical priority for the final assembled theorem is not asserted solely from a literature search.

The finite computations are part of the proof. The bounds in the written arguments reduce the remaining work to the exact lists supplied here. Every required reciprocal gcd, every finite seed factorization, every degree intersection, and every local noncube witness was replayed. The verification uses exact integer and finite-field arithmetic; it is not a Lean formalization or an independent human peer review.

The Galois-group column retains its earlier scope. In particular, this note proves no uniform symmetric-group classification for the residuals and no uniform direct-product formula for the splitting field of the full polynomial. The larger arbitrary-index necklace irreducibility problem also remains outside this theorem.

**Acknowledgement.** The author acknowledges support from the Morningside Center of Mathematics, Chinese Academy of Sciences. This research note was developed with AI assistance; its mathematical dependencies and reproducible finite certificates are specified explicitly.

## References and the exact inputs used {#necklace-2pq-references}

1. **V. Dimitrov**, *A proof of the Schinzel–Zassenhaus conjecture on polynomials*, arXiv:1912.12545v1, Theorem 1. [Author preprint](https://arxiv.org/pdf/1912.12545v1). The monic irreducible polynomial of degree \(d>1\) has a conjugate of modulus at least \(2^{1/(4d)}\), unless it is cyclotomic. The [Annals article page](https://annals.math.princeton.edu/articles/22975) records acceptance in 2026 and states the equivalent reciprocal disk bound.

2. **E. Postpischil and P. Gilbert**, *There are no new homometric Golomb ruler pairs with 12 marks or less*, Experimental Mathematics **3** (1994), 147–152. [Full text](https://emis.de/ft/52010), §3, p. 148. The eight-mark case of their symbolic exhaustive theorem is the reconstruction input. Its coordinates are arbitrary positive real segment lengths; no bound on integer marks is imposed.

3. **C. J. Smyth**, *On the product of the conjugates outside the unit circle of an algebraic integer*, Bulletin of the London Mathematical Society **3** (1971), 169–175. [DOI](https://doi.org/10.1112/blms/3.2.169). The precise bound \(M(\alpha)\ge\theta\), where \(\theta^3-\theta-1=0\), is also stated by the same author in *The Mahler measure of algebraic numbers: a survey*, §5.1, equation (15), [author PDF](https://webhomes.maths.ed.ac.uk/~chris/papers/Smyth240707.pdf).

4. **N. H. Guersenzvaig**, *Elementary criteria for irreducibility of \(f(X^n)\)*, arXiv:1303.5333v2 (2013), §3, Capelli's Theorems 1–2. [Full text](https://arxiv.org/pdf/1303.5333v2). This verifies the composition criterion and the exact exceptional obstruction \(-4K^4\). The notation \(Q\) in that paper denotes an arbitrary fraction field; the theorem applies to the number fields used here.

5. **M. Filaseta**, *On the factorization of polynomials with small Euclidean norm*, in *Number Theory in Progress*, vol. 1 (1999), 143–163. [Author PDF](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf), §2, especially Lemma 1. This is a precedent for factor reversal, preservation of coefficient norm and exponent-matching systems. All explicit constants and lifting steps used here are proved in the present text.

6. **A. Schinzel**, *Reducibility of lacunary polynomials I*, Acta Arithmetica **16** (1969), 123–160. [DOI](https://doi.org/10.4064/aa-16-2-123-160). General historical background for lacunary-factor classification; the needed argument is supplied here, with Filaseta's exposition checked directly.

7. **L. Christie, K. J. Dykema and I. Klep**, *Classifying minimal vanishing sums of roots of unity*, arXiv:2008.11268v2 (16 December 2025), Theorem 3.3 and Table 1. [Versioned text](https://arxiv.org/pdf/2008.11268v2). The weight-at-most-eight parity list corroborates the elementary proof included in the cyclotomic section. No conjectural higher-weight computation in that paper is used.

8. **H. B. Mann**, *On linear relations between roots of unity*, Mathematika **12** (1965), 107–117. [DOI](https://doi.org/10.1112/S0025579300005210). The required relative-order reduction is proved directly here. Its classical statement is also recorded in J.-H. Evertse, *The number of solutions of linear equations in roots of unity*, [author text](https://pub.math.leidenuniv.nl/~evertsejh/98-roots.pdf), introduction.

9. **T. Hyde**, *Cyclotomic factors of necklace polynomials*, Acta Arithmetica **204** (2022), 287–316. [Author text](https://pages.vassar.edu/thyde/files/2023/08/Hyde-Cyclotomic-factors-of-necklace-polynomials.pdf). Background on the arithmetic of necklace polynomials; the exact \(2pq\) classification used in this note is proved independently above.
