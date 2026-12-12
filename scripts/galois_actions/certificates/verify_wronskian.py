"""Finite certificates in Two-row Hermite Wronskians. Use Python 3.9+.
No packages or network access required. Run with assertions enabled.
Polynomials are coefficient lists in ascending degree.
"""
from math import isqrt, lcm

if not __debug__:
    raise SystemExit("Please run without -O")
certificates = {
    (2, 2): (0, 0, 7),
    (3, 1): (0, 0, 7),
    (3, 2): (0, 0, 17),
    (3, 3): (13, 0, 59),
    (4, 2): (7, 0, 43),
    (4, 4): (7, 11, 13),
    (5, 1): (7, 0, 149),
    (5, 2): (7, 0, 47),
    (5, 5): (17, 7, 59),
    (6, 1): (0, 0, 11),
    (6, 2): (11, 5, 19),
    (6, 6): (23, 13, 11),
    (7, 1): (13, 7, 7),
    (7, 2): (13, 23, 29),
    (7, 7): (11, 43, 31),
    (8, 1): (23, 0, 79),
    (8, 2): (7, 19, 37),
    (8, 8): (83, 23, 0),
    (9, 1): (17, 19, 23),
    (9, 2): (23, 13, 29),
    (9, 9): (11, 29, 83),
    (10, 1): (17, 13, 13),
    (10, 2): (37, 23, 23),
    (10, 10): (67, 17, 17),
    (11, 1): (17, 23, 23),
    (11, 2): (19, 17, 43),
    (11, 11): (53, 29, 67),
    (12, 1): (19, 41, 53),
    (12, 2): (23, 83, 43),
    (12, 12): (59, 47, 47),
    (13, 1): (43, 23, 79),
    (13, 2): (71, 37, 47),
    (13, 13): (149, 17, 71),
    (14, 1): (19, 17, 17),
    (14, 2): (19, 13, 79),
    (15, 1): (23, 17, 79),
    (15, 2): (19, 43, 43),
    (16, 1): (19, 43, 97),
    (16, 2): (19, 109, 73),
    (17, 1): (47, 37, 73),
    (17, 2): (109, 23, 31),
    (17, 17): (131, 83, 47),
    (18, 1): (53, 41, 79),
    (18, 2): (29, 89, 79),
    (19, 1): (19, 41, 59),
    (19, 2): (29, 41, 41),
    (20, 1): (53, 31, 23),
    (20, 2): (37, 157, 67),
    (21, 1): (37, 151, 241),
    (21, 2): (41, 23, 97),
    (22, 1): (29, 31, 89),
    (22, 2): (173, 71, 71),
    (23, 1): (101, 23, 37),
    (23, 2): (29, 53, 41),
    (24, 1): (109, 53, 239),
    (24, 2): (109, 107, 113),
    (25, 1): (37, 67, 41),
    (25, 2): (31, 113, 41),
    (26, 1): (59, 31, 31),
    (26, 2): (197, 101, 101),
    (27, 1): (61, 71, 41),
    (27, 2): (29, 31, 79),
    (28, 1): (61, 109, 67),
    (28, 2): (73, 41, 43),
    (29, 1): (37, 101, 71),
    (29, 2): (37, 31, 41),
    (30, 1): (43, 59, 103),
    (30, 2): (59, 103, 109),
    (31, 1): (43, 31, 41),
    (31, 2): (83, 103, 109),
    (32, 1): (47, 113, 241),
    (32, 2): (103, 149, 43),
    (33, 1): (41, 113, 97),
    (33, 2): (71, 83, 137),
    (34, 1): (41, 139, 37),
    (34, 2): (83, 113, 101),
    (35, 1): (37, 83, 83),
    (35, 2): (79, 37, 37),
    (36, 1): (59, 103, 41),
    (36, 2): (71, 97, 47),
    (37, 1): (53, 103, 229),
    (37, 2): (103, 79, 67),
    (38, 1): (47, 263, 41),
    (38, 2): (47, 41, 139),
    (39, 1): (47, 97, 103),
    (39, 2): (53, 313, 67),
    (40, 1): (43, 97, 67),
    (40, 2): (43, 113, 211),
}

def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f

def add(f, g, a=1, b=1):
    out = [0] * max(len(f), len(g))
    for i, c in enumerate(f):
        out[i] += a * c
    for i, c in enumerate(g):
        out[i] += b * c
    return trim(out)

def mul(f, g):
    out = [0] * (len(f) + len(g))
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] += a*b
    return trim(out)

def hermite(m):
    a, b = [1], [0, 1]
    for i in range(1, m+1):
        a, b = b, add([0]+b, a, b=-i)
    return a

def derivative(f):
    return trim([j * c for j, c in enumerate(f)][1:])

def folded(n, k):
    u, v = hermite(n+1), hermite(k)
    h = add(mul(derivative(u), v), mul(u, derivative(v)), b=-1)
    assert all(c % (n+1-k) == 0 for c in h)
    e = next(j for j, c in enumerate(h) if c)
    assert e == (0 if (n+1-k)%2 else 3 if k%2 else 1)
    assert not any(h[e+1::2])
    return [c // (n+1-k) for c in h[e::2]]

def modulo(f, p):
    return trim([x % p for x in f])

def divrem(f, g, p):
    r = modulo(f,p)
    q = [0] * max(len(f)-len(g)+1, 0)
    t = pow(g[-1], -1, p)
    while len(r) >= len(g):
        k = len(r)-len(g)
        q[k] = r[-1]*t % p
        for j, c in enumerate(g):
            r[j+k] = (r[j+k] - q[k]*c) % p
        trim(r)
    return trim(q), r

def gcd(f, g, p):
    a, b = modulo(f,p), modulo(g,p)
    while b:
        a, b = b, divrem(a,b,p)[1]
    return modulo([c * pow(a[-1],-1,p) for c in a],p)

def xpower(n,f,p):
    t, out = [0,1], [1]
    while n:
        if n % 2:
            out = divrem(mul(out,t),f,p)[1]
        t = divrem(mul(t,t),f,p)[1]
        n //= 2
    return out

def prime(p):
    return p >= 2 and all(p%j for j in range(2,isqrt(p)+1))

def conditions(f,p):
    assert prime(p) and p>2
    F = modulo(f,p)
    assert F[0] and gcd(F,derivative(F),p)==[1]
    d = len(f)-1
    parts = {}
    for j in range(1,d+1):
        if F == [1]:
            break
        g = gcd(F, add(xpower(p**j,F,p), [0,1], b=-1),p)
        if len(g)>1:
            assert (len(g)-1)%j == 0
            parts[j] = g
            F, r = divrem(F,g,p)
            assert r == []
    assert F==[1]
    M = lcm(*parts)
    even = sum(len(g)-1 for j,g in parts.items() if not j%2)
    weight = 0
    for j,g in parts.items():
        if (M//j)%2:
            factor = gcd(g,add(xpower((p**j-1)//2,g,p),[1]),p)
            weight += len(factor)-1
    return even==2, d-1 in parts, weight%2==1 and weight<d

def verify():
    expected = {(n,k) for k in [1,2] for n in range(k,41)
                if len(folded(n,k)) >= 3}
    expected |= {(n,n) for n in list(range(2,14))+[17]}
    assert set(certificates) == expected
    for (n,k),triple in certificates.items():
        f = folded(n,k)
        d = len(f)-1
        for i,p in enumerate(triple):
            if p:
                assert conditions(f,p)[i], (n,k,i,p)
            else:
                assert (i==0 and d==2 or i==1 and d<=3
                        or i==2 and n==k==8)
    f = folded(8,8)
    for a in (-4,-6):
        assert sum(t*a**i for i,t in enumerate(f)) % 31 == 0
        assert sum(t*a**i for i,t in enumerate(derivative(f)))%31
    assert pow(2*pow(3,-1,31),15,31)==30
    for n in range(14,38):
        assert any((n+1) < 2*q and q <= n-3 for q in (11,13,17,19,23))
    for N in range(42,75):
        for k in (1,2):
            e = 0 if (N-k)%2 else (3 if k==1 else 1)
            d = (N-1+k-e)//2
            assert any(3*q>N and 2*q<N-k and 2*q>d and q<=d-3
                       for q in (17,19,23,29))
    chains = {1: [37,61,113,197,389,773,1493,2969,5897,11789,23561,47093,94169,188333],
              3: [31,59,107,211,419,827,1627,3251,6491,12979,25951,51899,103787,207563]}
    for r,ps in chains.items():
        lo = 21
        for p in ps:
            assert prime(p) and p%4==r and lo<p<2*lo-2
            lo=p
        assert lo>106706
    print('All exact checks passed for', len(certificates), 'distinct polynomials.')

if __name__ == '__main__':
    verify()


def discriminant(f):
    """Bareiss determinant of the Sylvester matrix, monic case."""
    n=len(f)-1
    g=derivative(f)
    mat = [[0]*i+f[::-1]+[0]*(n-2-i) for i in range(n-1)]
    mat += [[0]*i+g[::-1]+[0]*(n-1-i) for i in range(n)]
    den = 1
    sign=(-1)**(n*(n-1)//2)
    for i in range(len(mat)-1):
        j=next(j for j in range(i,len(mat)) if mat[j][i])
        if j!=i:
            mat[i],mat[j]=mat[j],mat[i]
            sign *= -1
        a=mat[i][i]
        for j in range(i+1,len(mat)):
            for k in range(i+1,len(mat)):
                num = mat[j][k]*a - mat[j][i]*mat[i][k]
                assert num%den==0
                mat[j][k]=num//den
        den=a
    return sign*mat[-1][-1]

def square(t):
    return t>=0 and isqrt(t)**2==t

def simple_nonzero(f,p):
    if f[0]%p or f[0]%(p*p)==0:
        return False
    r=modulo(f,p)
    while r[0]==0:
        r=r[1:]
    g=gcd(r,derivative(r),p)
    h=divrem(r,g,p)[0]
    return len(gcd(h,g,p)) < len(h)

def powers():
    for n,k in sorted(certificates):
        f=folded(n,k)
        if (n,k)==(2,2):
            continue
        disc=discriminant(f)
        assert not square(-3*disc)
        if n==k and n in (3,5,7,9,11,13):
            cls=[-6,5,-210,21,-2310,2145][(n-3)//2]
            assert square(cls*disc)
        if k<=2 and (n,k) not in [(3,1),(4,2),(5,1)]:
            assert any(simple_nonzero(f,p) for p in [3,5,7,11,13,17]), (n,k)
    cols=[3,5,7,11,13,17,19,23,29,31,37,41]
    for pair,ps in [
        ((3,3),[79,241,29,419,79,103,419,1013,59,683,223,821]),
        ((4,2),[43,131,43,353,131,1259,571,1289,59,3907,1259,739]),
        ((5,1),[43,211,43,1013,937,1871,457,139,1103,1613,149,739]),
        ((3,1),[7,31,71,23,79,103,191,47,233,311,223,1231])]:
        f=folded(*pair)
        assert len(cols)==len(ps)
        for l,p in zip(cols,ps):
            assert prime(p) and (p-1)%l==0 and (discriminant(f)*f[0])%p
            roots=[a for a in range(1,p) if sum(t*a**i for i,t in enumerate(f))%p==0]
            assert len({pow(r,(p-1)//l,p) for r in roots})>=2
    print("Power checks passed, including all 48 residue tests.")

if __name__ == '__main__':
    powers()

def diagonal():
    for n,p in enumerate([5,5,19,11,17,29,19,101,109,13,37,23],2):
        assert prime(p)
        f=modulo(folded(n,n),p)
        x=[0,1]
        assert xpower(p**n,f,p)==x
        for q in range(2,n+1):
            if n%q==0 and prime(q):
                assert gcd(f,add(xpower(p**(n//q),f,p),x,b=-1),p)==[1]
    for n in range(14,151):
        q=max(p for p in range(2,n) if prime(p))
        assert 2*q>n+1
        for b in range(2,n-q+1):
            assert any(prime(p) and n%p<b for p in range(2*b+1,n+1))
    print('All diagonal irreducibility checks passed.')

if __name__ == '__main__':
    diagonal()
