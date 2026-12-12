"""Finite checks in Lucas_Galois.tex. Use Python >=3.8, without -O.

All arithmetic in these checks is exact. No third-party modules are needed.
The largest loop tests the interval stabilizers for multiples of 30.
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import chain
from math import factorial, gcd, isqrt
from time import monotonic

if not __debug__:
    raise RuntimeError("Run without the -O flag so that assertions are enabled.")

H = (
    -40, -40, -40, -41, -43, -44, -42, -41, -41, -41, -42, -43, -46, -53, -49,
    -40, -34, -30, -26,  28,  27,  26,  25,  24,  23,  22,  21,  19,  17,  16,
     13,  10,   9,   7,   4,   5,   8,  10,  11,  12,  13,  14,  14,  14,  15,
     15,  16,  16,  17,  17,  17,  17,  17,  17,  16,  16,  15,  15,  15,  15,
)

WITNESSES = {
    -1: [(5,41,10), (8,17,15), (12,13,2), (20,41,21), (30,31,17)],
    0: [(3,19,7), (4,41,32), (5,11,4), (11,23,4), (16,17,3),
        (17,137,88), (23,47,14), (30,31,13), (31,311,260),
        (37,149,16), (40,41,28), (50,101,22), (56,113,63),
        (60,61,18), (63,127,81), (130,131,8)],
}


def angles():
    """Rational bounds for pi, the two rho parameters and the Taylor errors."""
    def arctan(q, terms):
        return sum(Fraction((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(terms))

    pi0 = Fraction(3141592653589793, 10**15)
    pi1 = pi0 + Fraction(1, 10**15)
    assert pi0 < 16*arctan(5, 20)-4*arctan(239, 21)
    assert pi1 > 16*arctan(5, 21)-4*arctan(239, 20)

    def cosine(x, terms):
        return sum((-1)**i * x**(2*i) / factorial(2*i) for i in range(terms))

    upper = cosine(Fraction(4, 13)*pi1, 6)  # lower bound for cos(2*pi*2/13)
    lower = cosine(Fraction(8, 25)*pi0, 5)  # upper bound for cos(2*pi*4/25)
    assert (124-54*upper)**2 < 26**2*13 < (124-54*lower)**2
    assert (1+lower)**2*27 < 64 < (1+upper)**2*27
    assert 2*10**7*(pi1**30/factorial(30)+pi1-pi0) < 1
    return [int((2+2*cosine(pi0*j/60, 15))*10**7) for j in range(61)]


def envelope():
    """The polynomial G and the 60 interval upper bounds at shape zero."""
    limits = angles()[::-1]
    assert limits == sorted(limits)
    M, N = 10**5, 10**7
    allowance = 24*N//M + 3
    cap = M**44
    total = 0
    for i in chain(range(-2*M, 0), range(2*M, 12*M//5)):
        s = N*i*(i*i-4*M*M)//(M**3)
        lo = max(0, bisect_left(limits, s-allowance)-1)
        hi = min(60, bisect_right(limits, s+allowance))
        if hi <= lo:
            continue
        a = abs(i*i-2*i*M-M*M)+7*M
        b = abs(i**3-2*i*i*M-3*i*M*M+5*M**3)+31*M*M
        c = abs(i**3-i*i*M-4*i*M*M+2*M**3)+28*M*M
        f = abs(i**3-5*i*M*M-2*M**3)+24*M*M
        z = (a*a*b*c**4*f)**2
        for j in range(lo, hi):
            h = H[59-j]
            assert z << max(0, -h) <= cap << max(0, h)
            total += 1
    print("Verified interval inequalities", total, flush=True)


def residual_orders():
    """Count exceptional d and verify each modular certificate."""
    survivors = {-1: [], 0: []}
    for d in range(3, 6001):
        D = 2*d if d%2 else d if d%4==0 else d//2
        if D > 3000:
            continue
        U = [j for j in range(1, (D+1)//2) if gcd(j, D)==1]
        if 25*sum(25*j<4*D for j in U) >= 11*len(U):
            survivors[-1].append(d)
    B = [sum(H[120*j//n] for j in range((n+1)//2)) for n in range(120)]
    E = [120*b - sum(H)*n for n,b in enumerate(B)]
    assert max(E)-min(E)==8472 and sum(H)==-128
    T = [B[n%120]-128*(n//120) for n in range(33001)]
    for m in range(1, 33001):
        for n in range(2*m, 33001, m):
            T[n] -= T[m]
    survivors[0] = [d for d in range(3,len(T)) if T[d]>=0]
    for a, triples in WITNESSES.items():
        assert sorted([d for d,p,z in triples]+([6] if a==0 else []))==survivors[a]
        for d,p,z in triples:
            assert all(p % j for j in range(2, p))
            assert next(j for j in range(1, d+1) if pow(z,j,p)==1)==d
            assert all(((i-a)*(i*i-4)-2-z-pow(z,-1,p))%p for i in range(p))
        print("Shape", a, "residual orders", survivors[a], flush=True)


def norms():
    """Discriminant norms for the two shapes at orders 5, 7, 9 and their doubles."""
    def determinant(A):
        if len(A)==0:
            return 1
        return sum((-1)**j*A[0][j]*determinant([row[:j]+row[j+1:] for row in A[1:]])
                   for j in range(len(A)))

    def norm(mod, a, sign):
        # mod gives the coefficients of degrees 0,...,n-1 in the monic trace polynomial.
        A = 144 if a==-1 else 256
        B = -140 if a==-1 else 0
        c = [A+2*B-108, sign*(B-108), -27]
        n = len(mod)
        rows = []
        for j in range(n):
            z = [0]*j+c
            z += [0]*max(0, n-len(z))
            while len(z)>n:
                lead = z.pop()
                for i in range(n):
                    z[len(z)-n+i] -= lead*mod[i]
            rows.append(z)
        return abs(determinant(rows))

    P = {5: [-1,1], 7: [-1,-2,1], 9: [1,-3,0]}
    table = {
        (-1,7): (29*43*7643,13**2*38557),
        (-1,9): (1907*15227,3*3139867),
        (0,7): (13*107183,3057011),
        (0,9): (1367*1621,971*7057)
    }
    for (a,d),(u,v) in table.items():
        assert u==norm(P[d],a,1) and v==norm(P[d],a,-1)
        assert isqrt(u*v)**2 != u*v
    for a,sign,N in [(-1,-1,72341), (0,1,17881)]:
        assert N==norm(P[5],a,sign)
        assert isqrt(N)**2 != N and isqrt(5*N)**2 != 5*N
    print("Verified discriminant norms", flush=True)


def wreath():
    """The periodic certificates for the power-of-two wreath products."""
    for q,h,period,condition in [
        (13,1,3,lambda i:i%3!=1),
        (23,1,5,lambda i:i%5!=4),
        (43,0,90,lambda i:i%15==4)
    ]:
        c = (256*pow(27,-1,q))%q
        a,b = q-2,1
        for i in range(h+period):
            if i == h:
                initial = (a,b)
            if i>=1 and condition(i):
                assert pow(a*a-c*b*b,(q-1)//2,q)==q-1
            a,b = (a*a+c*b*b-2)%q, 2*a*b%q
        assert (a,b)==initial
    # Trace polynomial for order 11 at s=+u,-u where u^2=256/27.
    c = Fraction(256,27)
    a,b = -2,1
    f,g = 1,0
    r,t = 2,0
    for _ in range(5):
        f,g = f+a,g+b
        a,b,r,t = -2*a+c*b-r, a-2*b-t, a,b
    N = (-27)**5 * (f*f-c*g*g)
    assert N == -47937292139 and N%23==0 and N%(23**2)!=0
    print("Verified wreath product certificates", flush=True)


def segment_stabilizers():
    """Sieve the units once per modulus to accelerate the proof's gcd loop."""
    count = 0
    for n in range(30, 400000, 30):
        L, H0 = 3*n//20, n//6
        units = bytearray(b'\x01')*(H0+1)
        m = n
        p = 2
        while p*p<=m:
            if m%p==0:
                units[0::p] = b'\x00'*(H0//p+1)
                while m%p==0:
                    m //= p
            p += 1
        if m>1:
            units[0::m] = b'\x00'*(H0//m+1)
        for h in range(7, H0+1, 2):
            if not units[h]:
                continue
            count += 1
            j = H0//h+1
            while j<=L:
                if units[j] and H0<(h*j)%n<n-H0:
                    break
                j += 1
            assert j<=L, (n,h)
    assert count==112569463
    print("Verified stabilizer witnesses", count, flush=True)


if __name__=="__main__":
    start = monotonic()
    envelope()
    residual_orders()
    norms()
    wreath()
    segment_stabilizers()
    print("All checks passed in", round(monotonic()-start,2), "seconds.")
