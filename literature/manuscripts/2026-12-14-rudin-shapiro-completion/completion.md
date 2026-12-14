# Completion of the rational factorization {#rudin-shapiro-completion}

We now combine the two arguments, with all parameter ranges unchanged.

**Proof of Theorem M.** For \(k\ge2\), Corollary R2 says that \(P_k\) has exactly one nonreciprocal irreducible rational factor and that it occurs once. Every other irreducible factor is reciprocal. A reciprocal irreducible factor of \(P_k\) divides \(P_k^*\), with the same multiplicity, and therefore divides the gcd in (C21).

When \(k\) is even, that gcd is \(1\). Hence the single nonreciprocal factor is all of \(P_k\), up to a constant, and \(P_k\) is irreducible.

When \(k\) is odd, the gcd is \(X+1\), with multiplicity one. Thus the complete factorization is
\[
P_k=(X+1)F_k,
\qquad F_k\ \text{irreducible over }\mathbb Q.
\tag{F1}
\]
The polynomial \(F_k\) has degree \(2^k-2\). The relation
\[
Q_k(X)=(-1)^kX^{2^k-1}P_k(-1/X)
\tag{F2}
\]
preserves irreducibility of nonconstant polynomials with nonzero constant coefficient. At odd levels it sends the factor \(X+1\) to a nonzero constant multiple of \(X-1\); it sends \(F_k\) to the degree-\(2^k-2\) residual of \(Q_k\). This proves the asserted factorization and irreducibility for \(Q_k\) as well. The cases \(k=0,1\) follow from the defining recurrence. \(\square\)

## Further exact consequences

**Corollary F1 (the only roots on the unit circle).** The polynomials \(P_{2m}\) and \(Q_{2m}\) have no complex root of absolute value one. At odd levels the only unit-circle roots are \(-1\) for \(P_{2m+1}\) and \(1\) for \(Q_{2m+1}\), each simple.

**Proof.** If a real-coefficient polynomial \(A\) vanishes at a complex number \(\alpha\) of absolute value one, it also vanishes at \(\overline\alpha=\alpha^{-1}\). Hence \(A^*(\alpha)=0\). Apply the exact reciprocal gcd. \(\square\)

This gives an affirmative answer to the question posed as Problem 2.13 in Erdélyi [E20]. It determines zeros on the unit circle; it makes no claim about the different questions in that paper concerning asymptotic proportions of zeros inside the disk.

**Corollary F2 (uniqueness from finite autocorrelation).** For every \(k\), the finite coefficient string of \(P_k\), and likewise that of \(Q_k\), is determined among integer strings of the same length by its entire aperiodic autocorrelation, up to simultaneous sign change and reversal.

**Proof.** The autocorrelation coefficients are the coefficients of \(P_kP_k^*\), shifted by its degree. Theorem R1 proves the assertion for \(P_k\). Reversal and \(X\mapsto-X\) transfer it to \(Q_k\). \(\square\)

**Corollary F3 (a general factor-reversal criterion).** Let \(A\in\mathbb Z[X]\) have leading and constant coefficients in \(\{1,-1\}\), and suppose that \(A\) is not reciprocal. Assume that every integer polynomial \(B\) of degree \(\deg A\) satisfying \(BB^*=AA^*\) lies in \(\{\pm A,\pm A^*\}\). Then \(A\) has exactly one nonreciprocal irreducible factor, occurring once, and
\[
\frac{A}{\gcd(A,A^*)}
\tag{F3}
\]
is irreducible over \(\mathbb Q\), up to a nonzero constant.

**Proof.** Apply the reversal-class counting argument in the proof of Corollary R2 to the irreducible factors of \(A\). Exactly one nonreciprocal reversal class occurs, with total multiplicity one. Every remaining factor is reciprocal and lies in the gcd with its entire multiplicity. \(\square\)

This separates two reusable tasks: prove uniqueness from an integral autocorrelation, and compute the reciprocal gcd. Lemma C1 gives a uniform way to carry out the second task for suitable recursive polynomials.

## What is, and is not, completed

The theorem covers every recurrence level in the original Rudin–Shapiro entry. There is no degree cutoff, unresolved exceptional index, density qualification, or hypothesis about a lower-level residual.

The proof determines all rational factors and every local factor degree over \(\mathbb Q_2\). The all-level Galois-group classification is a separate question. The previously recorded finite results, including the exceptional degree-six action at \(k=3\), are not enlarged by the present argument. The atlas accordingly changes this entry's factorization status to **Proved** while retaining its **Partial** Galois-group status.

Other Partial entries, including the terminating Bateman family, the unrestricted Stern families, and the Lanneau–Thiffeault family, are not completed by this note. Their original parameter scopes remain recorded separately.
