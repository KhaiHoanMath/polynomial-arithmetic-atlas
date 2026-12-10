"""Arithmetic for the power-of-two case and the proof's scalar constants.

Use Python 3.9+ with its standard library. No floating-point inequalities.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, factorial


def check(b, *details):
    if not b:
        raise ArithmeticError(*details)


def log12(v):
    """Return lower and upper bounds to log(v) for 1 <= v <= 2."""
    w = (v-1)/(v+1)
    check(0 <= w <= F(1, 3))
    approx = 2*sum(w**j / j for j in range(1, 32, 2))
    return approx, approx + 2*w**33 / (33*(1-w*w))


@lru_cache(None)
def logs(v):
    v = F(v)
    check(v >= 1)
    e = 0
    while v >= 2:
        v /= 2
        e += 1
    lo, hi = log12(v)
    a, b = log12(F(2))
    return lo+e*a, hi+e*b


def lo(n):
    return logs(n)[0]


def hi(n):
    return logs(n)[1]


def lower(p, s, r, T=None):
    if r == 1:
        return 1 - (F(p, T) if T else F(1, 3)) - F(1, s)
    j = 0
    while p**(j+1) < s:
        j += 1
    h = 0
    if r == 2 and p >= s:
        h = (1-F(1,p))*(1+F(1,s-1)-F(1,p-1))
    return max(1-F(1, p**(r-1)), r-F(p,p-1)-j, h)-F(r,s)


def check_constants():
    # Upper bounds from the dyadic valuation plus the archimedean bound.
    check(F(8,3)*hi(2)-F(1,3)*lo(3)<F('1.49'))
    check(hi(4)+2*hi(3)/5<F('1.83'))
    check(hi(4)+2*hi(3)/31<F('1.46'))
    bounds = (87,67,68,62,63,42,34,30,28,26,24,22,46,72)
    for s, cent in zip(range(3,31,2), bounds):
        primes = (3,5,7,11,13,17,19,23,29)
        loss = sum(hi(p)*max([0]+[F(r,4)-lower(p,s,r)
                                   for r in range(2,11)]) for p in primes)
        check(loss < F(cent,100), s, loss)
    a = 2**20
    n = a-2
    check(lo(a//2)/4-F('0.87')>F('2.4'))
    for s, target in [(3,F('1.64')), (5,2)]:
        t = 1-F(1,s)
        check(t*(lo(n*t)/4-F('0.87'))-hi(a)/n>target)
    check(hi(30)/lo(3)+2<F(31,5))
    check(F(3,5)*lo(15)>F('1.62'))
    check(min(1-F(1,49)-F(1,5),1-F(1,7)-F(2,31))*lo(7)>F('1.51'))
    for p,r in ((3,12),(5,9),(3,16),(5,6)):
        check((r*(F(1,2)-F(1,31))-F(p,p-1))*lo(p)-hi(2)>F('1.51'))
    check(F('1.51')*F(30,31)-hi(a)/n>F('1.46'))
    print("PASS  Power-of-two estimates and rational log bounds")


def check_moments():
    # Estimates in the prime-sum argument.
    check(151**3>18**5 and 151**9>42**11 and 69**2*2**23<3**23)
    table = [(2,301,242,6),(6,218,140,24),(24,170,90,70),(70,152,75,100)]
    def P(x):
        return sum(x**j/factorial(j) for j in range(10))
    for u, v100, w100, y in table:
        v, w = F(v100,100), F(w100,100)
        check((2*u-1)**u < (u*P(v/2))**(u-1))
        h = 1-1/P(v)
        check(h > v/4)
        check(v-h+sum(max(0,v/(j+1)-h)*(v/5)**j/factorial(j)
                      for j in (1,2)) < w)
        check((5/w)**5 > y*y)
    check(F(20,3)**5 > 100**2 and F(80,3)**39 > 10**40)
    print("PASS  Block product moment estimates")


def finite_sieve():
    # Largest prime divisor of each odd number below 2^20.
    N = 1 << 20
    lf = [0]*N
    for p in range(3,N,2):
        if not lf[p]:
            for z in range(p,N,2*p):
                lf[z] = p

    def factors(x):
        while x>1:
            p, r = lf[x], 0
            while x%p==0:
                x //= p
                r += 1
            yield p,r

    def possible(T,t,k,s):
        if lf[T]==T:
            return t%s==0 and (T-2)%s==0
        for p,r in factors(T):
            g = gcd(t,r)
            if g==1:
                if k%p:
                    return False
                if t>k:
                    d,z = divmod(t+p-2,k)
                    if z or t%d or (p-2)%d:
                        return False
            if T!=p**r and k<p:
                return False
            if t>g*k*(p-2):
                return False
        return True

    hits = []
    for u in range(3,20):
        a = 1<<u
        n = a-2
        for s in range(3, isqrt(4*a-1)+1, 2):
            if n%s:
                continue
            k = n//s
            if k<2:
                continue
            for c in range(1,a//2,2):
                b = a-c
                if lf[b]==b:
                    continue
                if not (possible(c,b,k,s) and possible(b,c,k,s)):
                    continue
                hits.append((a,c))
                check(s==3 and lf[c]==c, a,b,c,s)
                total = 0
                for p,r in factors(b):
                    L = lower(p,s,r,b)
                    total += L*(lo(p) if L>=0 else hi(p))
                check((b*total-hi(c))/n > F('1.84'), a,b,c,s)
    expected = [(8192,c) for c in (317,587,821,1367,1601,2459)]
    expected += [(524288,c) for c in (92639,113717,151769,152819,171341)]
    check(hits==expected, hits)
    print("PASS  All power-of-two cases for 3 <= u < 20")
    print("      Exactly 11 final inequalities, each giving W > 1.84")


if __name__ == "__main__":
    check_moments()
    check_constants()
    finite_sieve()
