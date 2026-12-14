## Collision-free supports and the complete finite seed list {#necklace-2pq-seeds}

### Reconstruction from eight marks

We use the following theorem of Postpischil and Gilbert: a set of eight real points whose positive pairwise distances are all distinct is determined by those distances, up to translation and reflection. Their paper proves the statement for seven through twelve marks; the exact statement is in §3, p. 148. The source describes an exhaustive symbolic search of linear systems, rather than a search restricted to bounded integer coordinates.

Suppose that the eight support points of \(F_s=P_{2pq}(X^s)/X^s\) have 28 distinct positive differences. A monic integer polynomial \(G\), with the same endpoints and \(GG^\iota=F_sF_s^\iota\), has coefficient-square sum \(8\), hence at most eight nonzero coefficients. The 28 nonzero positive autocorrelation lags require at least eight support points. Thus it has exactly eight coefficients, all \(\pm1\), and all 28 of its positive differences are distinct. Its distance set is the same as that of \(F_s\).

The eight-mark theorem identifies the support up to translation and reflection. After aligning the supports, each unique lag identifies the product of the two coefficients at its endpoints. These pair products determine all signs up to a common sign: fix one endpoint sign and recover every other sign from its product with that endpoint. Monicity fixes the common sign. Thus \(G=F_s\) or \(G=F_s^\#\). The factor-reversal argument in the uniform lifting section now proves that \(F_s\) has exactly one nonreciprocal irreducible factor, counted with multiplicity. Since every reciprocal factor is cyclotomic, this is precisely the required irreducibility of \(R_{2pq}(X^s)\).

### Why only a bounded list can collide

Let \(B=\{1,2,q,2q\}\). The support of \(P_{2pq}\) is \(B\cup pB\). If \(p>4q\), the six internal differences of \(B\) are the distinct numbers

\[
 1,\ q-2,\ q-1,\ q,\ 2q-2,\ 2q-1.
\]

The internal differences of \(pB\) are their multiples by \(p\), all larger than the differences of \(B\). Each mixed difference \(pa-b\), for \(a,b\in B\), is positive and at least \(p-2q>2q\). It cannot equal an internal difference of \(B\), and it cannot equal an internal difference of \(pB\), because \(0<b<p\) makes it nonzero modulo \(p\). Finally,

\[
 pa-b=pc-d\quad\Longrightarrow\quad p(a-c)=b-d,
 \qquad |b-d|<p,
\]

so \(a=c\) and \(b=d\). Thus all 28 differences are distinct. Translation and dilation by \(s\) preserve this property.

For \(q<131\), it therefore suffices to enumerate the primes \(q<p\le4q\). Direct enumeration of these finitely many primes and all 28 differences gives exactly 53 pairs with a collision. The list is reproduced in the certificate appendix. Of these, 35 have \(q<67\); the other 18 are covered by the uniform seed theorem L2. The verification programs regenerate this scope independently and require an exact match with the certificate records.

### A strict lower bound on every possible rational factor degree

Let \(U\) be a noncyclotomic irreducible factor of \(P_{2pq}/X\), of degree \(e\). Its roots are algebraic units. Degree one would give the rational units \(\pm1\), already cyclotomic, so \(e>1\). Dimitrov's house bound and the upper root bound proved in the reciprocal section imply

\[
 2^{pq/(4e)}\le |z|^{pq}<4,
 \qquad\text{hence}\qquad 8e>pq.
\tag{S1}
\]

Consequently, if \(R_{2pq}\) of degree \(D\) were reducible, every proper factor and its complementary factor would have degree at least

\[
 b_{p,q}=\lfloor pq/8\rfloor+1.
\tag{S2}
\]

Every possible proper factor degree therefore lies in \([b_{p,q},D-b_{p,q}]\). The strict inequality in (S1) is retained in the integer cutoff.

### The modular proof for all 35 remaining seeds

The verifier constructs \(F=P_{2pq}/X\) over \(\mathbb Z\), computes its monic reciprocal gcd, divides exactly, and obtains \(R\). The earlier reciprocal exclusion shows that this gcd is precisely the cyclotomic part. For each recorded prime \(\ell\), the certificate supplies the entire factorization

\[
 \overline R=\prod_j h_j^{a_j}\quad\text{in }\mathbb F_\ell[X],
\tag{S3}
\]

including every coefficient of every monic irreducible \(h_j\) and every multiplicity \(a_j\). The independent replay verifies primality of \(\ell\), irreducibility of each \(h_j\), and exact equality of the product in (S3) with \(\overline R\).

A monic integral rational factor preserves its degree upon reduction at every prime. Its degree must therefore be a subset sum of the degrees \(\deg h_j\), with each degree available \(a_j\) times. The replay intersects those subset-sum sets over the recorded primes, starting with

\[
 \{0,D\}\cup\bigl([b_{p,q},D-b_{p,q}]\cap\mathbb Z\bigr).
\tag{S4}
\]

At every one of the 35 seeds the final intersection is exactly \(\{0,D\}\). Thus no proper rational factor exists. This argument does not require squarefree reduction; all modular multiplicities are retained.

The complete replay checked 64 modular prime certificates containing 447 irreducible finite-field factors. The largest residual degree is 22,105, and the largest certificate prime is 17. Generation used `nmod_poly.factor`; the separate replay used `fmpz_mod_poly.is_irreducible`, exact products and independently repeated degree intersections. Complete factor coefficients are retained in the compressed JSON certificates. These counts describe proof inputs, not a numerical approximation to an unbounded claim.

The 18 remaining collision pairs have \(67\le q<131\), so theorem L2 proves their seed irreducibility without additional modular seed certificates. Every one of the 53 pairs has a local noncube witness, which is used in the next section to pass from the seed to all powers.
