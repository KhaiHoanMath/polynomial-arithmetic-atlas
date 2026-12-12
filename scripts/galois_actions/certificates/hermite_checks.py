"""Exact arithmetic checks for Articles 1 and 2. No external packages.

The determinant comparisons are regression tests. The proofs of the
identities used here hold in arbitrary degrees and are in Article 1.
"""
from math import factorial, prod
from verify_wronskian import discriminant, folded, prime

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def squarefree(m):
    b = 1
    p = 2
    while p * p <= m:
        if m % (p * p) == 0:
            m //= p * p
        elif m % p == 0:
            b *= p
            m //= p
            p += 1
        else:
            p += 1
    return m*b


def q(m, delta):
    s = 2*m+delta
    return [(-1)**(m-j) * factorial(s) // (factorial(m-j)*factorial(2*j+delta))
            for j in range(m+1)]


def interval_primes():
    lists = (
        (8, (13,17,29,53,101,197,389,773,1493,2969,5897,11789,
             23561,47093,94169,188333)),
        (4, (7,11,19,31,59,107,211,419,827,1627,3251,6491,
             12979,25951,51899,103787,207563))
    )
    for delta, (start, ps) in enumerate(lists):
        m = start
        for p in ps:
            j = (p+1-2*delta)//2
            assert prime(p) and m < p <= 2*m+delta
            assert j % 2 and j < m
            m = p
        assert m > 106706
    for m,delta,p in ((4,0,5),(2,1,3)):
        j = (p+1-2*delta)//2
        assert prime(p) and m < p <= 2*m+delta and j < m and j % 2


def hermite_seeds():
    for m,delta,p,roots,bad in [(1,0,3,[2],2), (2,0,5,[3,4],3),
                               (3,0,23,[4,12,14],14), (1,1,7,[6],6),
                               (3,1,241,[145,166,213],213)]:
        assert prime(p) and len(set(roots)) == m
        for x in roots:
            assert 0 < x < p
            assert sum(a*x**j for j,a in enumerate(q(m,delta))) % p == 0
            assert pow(x,(p-1)//2,p) == (p-1 if x==bad else 1)
    for m,p,a,b in [(5,7,210,35),(6,7,1155,770),(7,11,30030,110)]:
        assert prime(p) and m < p <= 2*m
        assert ((p+1)//2) % 2 == 0 and (p+1)//2 < m
        assert squarefree(factorial(2*m)//factorial(m)) == a
        assert squarefree(discriminant(q(m,0))) == b
        assert 1 < b != a


def determinant_tests():
    for n in range(1,31):
        a = (n+1)//2
        right = ((-1)**(n//2) * (n+1)**a * prod(range(1,2*a,2))
                 * prod(j**(4*(j//2)) for j in range(1,n+1)))
        assert 2**n * discriminant(folded(n,n)) == right
    for n in range(4,65):
        f = folded(n,4)
        assert f[0]%2 == 1
        for p in (3,5,7,11,13):
            def vp(x):
                if not x:
                    return 10**6
                v=0
                while x%p==0:
                    x//=p
                    v+=1
                return v
            for j,t in enumerate(f[1:],1):
                excess = (vp(t)-vp(f[0]))*(p-1) + 2*j
                assert excess>=0
                if (n+1)%2 or ((n+1)%p==0 and (p==5 or (p==3 and j>=2))):
                    assert excess>0
    assert folded(8,8)==[99225,0,132300,-105840,43470,-8736,924,-48,1]
    assert prime(89) and prime(23) and 2**11-1==23*89


if __name__ == "__main__":
    interval_primes()
    hermite_seeds()
    determinant_tests()
    print("Hermite seed primes, residue tables and discriminant comparisons passed.")
