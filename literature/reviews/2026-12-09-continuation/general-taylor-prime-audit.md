# Independent audit of the general Taylor prime-selection lemma

**Verdict.** Lemma 4.2 and Appendix A.1 of Nguyen-Dang's current Taylor paper pass an independent line-by-line audit. The explicit threshold is sufficient as written. The proof is uniform in every reduced nonintegral rational parameter `s=a/b`, `b>=2`, and every fixed number field. No large-sieve exceptional-degree estimate is needed for this conclusion or for the exact eventual binomial classification.

## Primary source locators

- Nguyen-Dang, *Galois groups of Taylor polynomials*, current v3, §4.1, Lemma 4.2 (printed pp.18–19), §4.5, Appendix A.1 (printed pp.46–48). Local primary text: `research-2026-12-09/sparse/taylor-new/taylor.txt`.
- Bennett–Martin–O'Bryant–Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois J. Math.62 (2018),427–532, DOI https://doi.org/10.1215/ijm/1552442669. Theorem1.2 and equations(1.10)–(1.11), printed p.431. Local PDF/text: `research-2026-12-09/hypergeometric/bmor-primes.pdf` and `.txt`.
- Montgomery–Vaughan, *The large sieve*, Mathematika20 (1973),119–134, DOI https://doi.org/10.1112/S0025579300004708. Theorem2, equation(1.10), printed p.121: arbitrary positive real interval endpoints are allowed; only interval length greater than modulus and a reduced residue class are required. Local PDF/text: `research-2026-12-09/hypergeometric/montgomery-vaughan-large-sieve.pdf` and `.txt`.

## 1. CRT and the special index

Put `M=b rad(b)`, `Q=lcm(M,6)` and take `c=2` precisely when both a and b are odd, otherwise c=1. Since `(a,b)=1`, c is coprime to ab, c<b, and b/c>=3/2. The equation `c rho=a+b (mod M)` therefore defines a reduced class modulo M. The supplemental parity condition when 2 does not divide M and the choice of a nonzero class modulo3 avoiding `c rho=a` when 3 does not divide M are compatible by CRT. This gives `(rho,Q)=1`.

For every selected prime, `j=(cp-a)/b` is integral and equals1 modulo rad(b). The supplemental conditions ensure `(j,6)=1`: if b is odd the parity of c and a makes cp-a odd, and if b is even the class modulo M makes j odd. Thus j avoids every prime divisor of Q. Negative a causes no change.

## 2. The threshold and the count in the main progression

Let `L=log n`, `kappa=b/(8c)`, `W=kappa n`, `U=6W`, `V=7W`, and

`N=ceil(max(exp(max(60,Q)),100 max(3,|a|,b,C+1,R_F)))`.

For n>=N one has L>=max(60,Q), 3/16<=kappa<=Q/8, and U>=9n/8>n. BMOR Theorem1.2 gives

`|theta(x;Q,rho)-x/phi(Q)| < x/(160 log x)`

for x>=8*10^9 if Q<=10^5, and x>=exp(.03 sqrt(Q) log(Q)^3) otherwise. In the second range, `(log Q)^3/sqrt Q` decreases (log Q>6), and at Q=10^5 the quotient multiplied by .03 is <.03*12^3/300<1. Thus U exceeds the required threshold in both ranges.

The inequalities `log Q<=L/10`, `log(600Q)<=L/4`, and `log(6Q)<=L/8` follow by replacing Q with L and checking L=60; every resulting difference increases. Consequently log U>L and log V<=11L/10. Since U+V=13W and phi(Q)<=Q<=L, the weighted prime estimate yields

`|P| > (147/176) W/(phi(Q)L) > (4/5) T`, where `T=W/(phi(Q)L)`.

There is no concealed modulus dependence or asymptotic threshold in this step.

## 3. Both forbidden divisors

Fix n=mr with 2<=m<=r. If a divisor d has a prime in common with aQ, no selected j is divisible by d. For primes dividing Q this was proved above; for a prime dividing a, divisibility of j would imply that prime divides cp, contradicting `(c,a)=1` and p>|a|. Otherwise d is coprime to aQ and c; the condition d|j gives one reduced class modulo Qd.

For the smaller divisor m, the Montgomery–Vaughan interval estimate gives

`#{p in P:m|j} < 2W/(phi(Q) phi(m) log(W/(Qm)))`.

If m<=100, then m>=5 and phi(m)>=4. Moreover log(W/(Qm))>L-log(600Q)>=3L/4. The forbidden count is <=2T/3. If m>100, then m is odd and phi(m)>=sqrt(m)>10; its evenness implies phi(m)>=12. Since m<=sqrt(n), log(W/(Qm))>L/2-log(6Q)>=3L/8, and the count is <=4T/9. Both estimates explicitly verify W>Qm, so Brun–Titchmarsh is applied within its stated domain.

For r>=sqrt(n), direct counting in the progression modulo Qr gives at most W/(Qr)+1 primes. Dividing by T bounds this by

`L exp(-L/2)+6L^2 exp(-L) < 1/100`.

Both terms decrease for L>=60 and the endpoint is much smaller than1/100. Hence the number avoiding both divisors is greater than

`(4/5-2/3-1/100)T = (37/300)T > T/10`.

Finally, `T/(10 sqrt(n)) >= 3 exp(L/2)/(160 L^2)>1`, again monotone from60. The claimed surplus greater than sqrt(n) therefore holds uniformly.

## 4. The local pole is unique and has order one

The prime interval gives p>9n/8>n+C and p>R_F, |a|, b. The index satisfies

`(3/4-1/200)n < j <= (7/8+1/200)n`,

so in particular 7n/10<j<9n/10 and sqrt(n)<n-j<n/2. At the special index, `a+bj=cp` has valuation exactly1 because c is1 or2 and p>n>=N. If p divides another denominator a+bi with 0<=i<=n, then p divides b(i-j); p does not divide b and the interval has length n<p, so i=j. The constant and leading denominators are units, as is a. Every selected prime is unramified in F, so normalized valuations at its completions still have v(p)=1.

For binomial sections, the affine transform has coefficient multiplier `(-1)^j binom(n,j)`. These are all p-units because p>n. Thus the unique-pole local lemma and the two-cycle criterion apply without any additional exclusions.

## 5. The multiplier hypothesis in the current version

Theorem B on printed p.4 explicitly allows triangular multipliers `u_{n,j}`, requiring each to be a p-adic unit for every p>n+C. It therefore does directly apply to `(-1)^j binom(n,j)` with C=0. This is broader than the sufficient fixed-series condition discussed later in §4.7. The new exposition can nevertheless present the local argument directly, thereby separating the containment proof from Theorem B's independent quadratic-large-sieve assertion.
