# Independent audit: all input powers for power-of-two Littlewood polynomials

14 December 2026 UTC / 15 December 2026 Asia–Shanghai. No mathematical gap was found in the binary argument, its integer lift, or the strong-irreducibility corollary.

## The binary lemma

Put N=2^k and D=N−1. Suppose g in F_2[X] has degree rD, constant coefficient 1, weight at most N, and gg*=(X^r+1)^(2D). Reversal uses actual degree, preserved by the nonzero endpoints.

First let r be odd. The right side has multiplicity 2D at 1, so reversal gives v_(X+1)(g)=D. The remainder modulo (X+1)^N=X^N+1 is exactly (X+1)^D: it is the unique nonzero multiple of that polynomial of degree below N. It is the sum of all N monomials of degrees 0 through N−1. Consequently g has at least one monomial in every residue class modulo N. Weight at most N forces weight exactly N and exactly one exponent n_j in each class j.

At any nonzero zeta in an algebraic closure of F_2, the first N Hasse derivatives on these monomials have matrix

    M_(i,j)=binomial(n_j,i) zeta^(n_j−i), 0<=i,j<N.

Lucas's theorem makes binomial(n_j,i)=binomial(j,i) modulo 2. Thus M is the product of invertible diagonal matrices with entries zeta^(−i), zeta^(n_j), and the triangular Pascal matrix [binomial(j,i)], whose diagonal is 1. Multiplicity at least N would put the nonzero coefficient vector of g in this matrix's kernel. Hence every nonzero root has multiplicity at most D.

Every root of g is an r-th root of unity. Its multiplicity plus that of its inverse is 2D. Since each is at most D, both are D. Therefore g=(X^r+1)^D. This also covers self-inverse roots.

For general r=q s with q=2^a and s odd, multiplicity at 1 is qD. The remainder modulo X^(qN)+1=(X+1)^(qN) has the form

    (X+1)^(qD)b(X)=(sum_(j=0)^(N−1) X^(qj))b(X), deg b<q.

The N coefficient blocks are disjoint. Thus the remainder's weight is N times the weight of b. Reduction cannot increase weight, so b=X^t for some 0<=t<q. Equality in the weight bound forces exactly one monomial of g in each of these N residue classes and none elsewhere. All its exponents are t modulo q; its constant coefficient forces t=0. Hence g=h(X^q). Reversal commutes with this substitution, and injectivity gives hh*=(X^s+1)^(2D). The odd case proves the result.

## Integer phase-mate bijection

Let F be any Littlewood polynomial of degree D=N−1. An integer G with GG*=F(X^r)F(X^r)* has signed endpoints, degree rD, and coefficient-square sum N, by its autocorrelation. Reduction modulo 2 satisfies the binary lemma, since F reduces to (X+1)^D. There are exactly N odd coefficients at exponents 0,r,...,rD. Their squares exhaust the entire sum N, forcing them to be signs and every other coefficient to be zero. Thus G=H(X^r) for a Littlewood H. Injective substitution yields HH*=FF*. Conversely any such H gives a mate G. No rigidity hypothesis on F is needed for this bijection.

## Strong irreducibility of every nonreciprocal irreducible factor

Let A be a nonreciprocal irreducible factor of F over Q. Gauss's lemma and F's signed endpoints ensure signed unit endpoints for all integral factors below. Suppose A(X^r)=UV properly. Since A and A* are coprime, substituted Bezout gives gcd(A(X^r),A*(X^r))=1, hence gcd(V,V*)=1.

Reverse V in the factorization of F(X^r). The resulting integer mate G must equal H(X^r), so

    V*/V=H(X^r)/F(X^r) belongs to Q(X^r).

Write H(T)/F(T)=C(T)/B(T) in lowest terms. Substitution preserves coprimality by Bezout. Uniqueness of the reduced denominator gives V, up to a rational scalar, equal to B(X^r). Polynomial division in T then implies B divides A, and degrees make B a proper nonconstant factor, a contradiction.

Consequently A(X^r) is irreducible for every positive r. Nonreciprocity is essential in the reduced-denominator argument; the statement does not cover reciprocal factors. The trivial lengths N=1,2 cause no difficulty, since the nonreciprocal assertion there is vacuous. Historical priority has not been established. Lucas's congruence can be replaced by the elementary expansion of (1+T)^(n_j) modulo T^N in characteristic two.
