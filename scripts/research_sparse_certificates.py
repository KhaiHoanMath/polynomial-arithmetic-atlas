#!/usr/bin/env python3
"""Exact proof inputs and algebra checks for the 7 December sparse-family notes.

The four split primes are finite certificates used by the uniform Kummer proof.
The other checks verify the stated seeds, identities, and initial recurrences;
no bounded computation is treated as a proof for unbounded parameters.
"""
from math import prod
import sympy as sp

X = sp.Symbol('X')
SEEDS = [
    (7, X**3+X+1, -31, 2, 521, [8,78,435], [1,-1,-1]),
    (9, X**4+X**2+X+1, 257, 3, 4201, [103,265,1273,2560], [1,-1,-1,1]),
    (11, X**5+X**4+X**3+X+1, 3889, 2, 3001,
     [251,1676,1976,2433,2666], [1,-1,1,1,-1]),
    (15, X**7+X**3+X+1, -1291*1733, 3, 179969,
     [4268,16690,21645,52709,77530,87269,99827], [-1,-1,1,-1,1,1,-1]),
]

def power_mod(base, exponent, modulus):
    q = modulus.get_modulus()
    result = sp.Poly(1, X, modulus=q)
    while exponent:
        if exponent & 1:
            result = (result * base).rem(modulus)
        base = (base * base).rem(modulus)
        exponent >>= 1
    return result


def irreducible_certificate(expression, q):
    f = sp.Poly(expression, X, modulus=q)
    x = sp.Poly(X, X, modulus=q)
    n = f.degree()
    frobenius = [x]
    for _ in range(n):
        frobenius.append(power_mod(frobenius[-1], q, f))
    assert (frobenius[n]-x).rem(f).is_zero
    for r in sp.factorint(n):
        assert sp.gcd(f, frobenius[n//r]-x).degree() == 0


def stern_values(n):
    values = [0]*(n+1)
    if n:
        values[1] = 1
    for k in range(2,n+1):
        values[k] = values[k//2] if k%2 == 0 else values[k//2]+values[k//2+1]
    return values


def stern_coefficient(n):
    s = stern_values(n+1)
    return sp.Poly.from_list(s[1:n+2], X, domain=sp.ZZ)


def check():
    for seed, expression, discriminant, irr_prime, split_prime, roots, signs in SEEDS:
        irreducible_certificate(expression, irr_prime)
        assert sp.discriminant(expression,X) == discriminant
        assert all(e == 1 for e in sp.factorint(abs(discriminant)).values())
        assert any(p != 2 for p in sp.factorint(abs(discriminant)))
        assert sp.isprime(split_prime) and split_prime % 8 == 1
        assert len(roots) == sp.degree(expression,X) and len(set(roots)) == len(roots)
        assert sp.Poly(prod(X-r for r in roots)-expression,X,modulus=split_prime).is_zero
        actual = [1 if pow(r,(split_prime-1)//2,split_prime)==1 else -1 for r in roots]
        assert actual == signs
        weight = actual.count(-1)
        assert 0 < weight < len(roots) and weight % 2 == 0
        print(f'Seed {seed}: irreducibility, squarefree discriminant, and split-prime signs verified.')

    d = sp.Poly(0,X,domain=sp.ZZ)
    for m in range(1,10):
        d = sp.Poly(1+(1+X+X**2)*d.as_expr().subs(X,X**2),X,domain=sp.ZZ)
        assert d == stern_coefficient(2**m-2)
    for q, m in [(7,6),(7,12),(49,42)]:
        phi = sp.Poly(sp.cyclotomic_poly(q,X),X,domain=sp.ZZ)
        d = sp.Poly(0,X,domain=sp.ZZ)
        for _ in range(m):
            d = sp.Poly(1+(1+X+X**2)*d.as_expr().subs(X,X**2),X,domain=sp.ZZ).rem(phi)
        assert d.is_zero
    print('Stern coefficient recurrence and the stated initial cyclotomic cases verified.')

    for p in [5,7,11,13]:
        for s in [1,2]:
            b = (p-1)**((p-1)//2)*s**p
            expected = (-1)**((p-1)//2)*p**p*(1+b*b)
            for epsilon in [1,-1]:
                assert sp.discriminant(X**p+p*s*s*X+epsilon,X) == expected
            a = -2*p*(p-2)*s*s
            b = 2**((p+3)//2)*(p-2)**(p-1)*s**p
            expected = 2**(p-1)*p**p*(1+b*b)
            assert abs(sp.discriminant(X**p-2*(a*X-1)**2,X)) == expected
    print('Perron and Mignotte discriminant identities verified at eight parameter pairs.')
    print('All sparse-family proof certificates passed.')

if __name__ == '__main__':
    check()
