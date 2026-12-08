#!/usr/bin/env python3
"""Fixed inputs of the uniform Apéry binary-width proof."""
from pathlib import Path
from math import comb
import json
import sys

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO/'scripts'))
import research_apery_bateman_seventh as old


def center64(a):
    out = [0]*33
    out[32] = 1
    c = a % 16
    if c == 1:
        out[0] = 10
        fours, eights = (28,16,8), (5,4,2)
    elif c in (3,11):
        out[0] = 6
        fours, eights = (30,29,26,20,8), ()
    elif c in (7,15):
        out[0] = 6
        fours, eights = (30,29,26,24,20,16,8), ()
    elif c == 9:
        out[0] = 2
        fours, eights = (28,16,8), (6,5,2)
    else:
        assert c == 13
        out[0] = 2
        fours, eights = (8,), (7,6,4)
    for i in fours:
        out[i] = 4
    for i in eights:
        out[i] = 8
    return out


def check_excluded_class():
    """Exact Hensel inputs for the two classes n=40,168 modulo 256."""
    expected = {40:[20,13,8,13,4], 168:[21,13,8,13,4]}
    checked = 0
    for n, target in expected.items():
        # P_n = X^n A_n(1/X), and pi^4=-4*pi-10.
        coefficients = [comb(n,n-i)**2*comb(2*n-i,n-i)**2 for i in range(n+1)]
        powers = [[1,0,0,0]]
        for _ in range(n):
            a = powers[-1]
            powers.append([-10*a[3],a[0]-4*a[3],a[1],a[2]])
        normalization = 4*old.v2(comb(2*n,n)**2)
        assert normalization == 8*n.bit_count()
        assert all(4*old.v2(c)-normalization+i >= 0
                   for i,c in enumerate(coefficients))
        values = []
        for j in range(5):
            remainder = [sum(coefficients[i]*comb(i,j)*powers[i-j][k]
                             for i in range(j,n+1)) for k in range(4)]
            valuation = min(4*old.v2(c)+k for k,c in enumerate(remainder) if c)
            values.append(valuation-normalization)
            checked += 1
        assert values == target
        scaled = [v+5*j-18 for j,v in enumerate(values)]
        assert scaled[0] >= 2 and scaled[1:3] == [0,0]
        assert min(scaled[3:]) > 0
    # For j>=5 the uniform weighted bound gives 4j-18>=2.
    assert 4*5-18 == 2
    print('Excluded-class exact Taylor certificates:',checked)


def run():
    allowed = [a for a in range(1,32,2) if a % 16 != 5]
    rows = json.loads((REPO/'content/named-updates/2026-12-08-seventh/apery-bateman-binary-certificates.json').read_text())
    identities = doubling = 0
    uniform_centers = 0
    for row in rows:
        q,a = row['q'],row['a']
        if q < 64:
            continue
        m,degree = q//64,q//2
        phi = [0]*(degree+1)
        for i,c in enumerate(center64(a)):
            phi[m*i] = c
        for j in range(m.bit_length()-1):
            if a % 4 == 3:
                for ell in (3,2):
                    phi[degree-ell*2**j] += 4
            else:
                for ell in {1:(3,),9:(3,2),13:(1,)}[a%16]:
                    phi[8*m-ell*2**j] += 8
        assert [(i,c) for i,c in enumerate(phi) if c] == [tuple(x) for x in row['phi']]
        uniform_centers += 1
    for a in allowed:
        row = next(x for x in rows if x['q'] == 64 and x['a'] == a)
        phi = center64(a)
        assert [(i,c) for i,c in enumerate(phi) if c] == [tuple(x) for x in row['phi']]
        coefficients, modulus, bits = old.scaled_coefficients_mod(64*a,64)
        assert coefficients == old.independent_coefficients_mod(64*a,64,modulus,bits)
        identities += len(coefficients)
        doubled, modulus2, bits2 = old.scaled_coefficients_mod(128*a,128)
        assert (modulus2,bits2) == (modulus,bits)
        for i,c in enumerate(doubled):
            reference = coefficients[i//2] if i % 2 == 0 else 0
            error = (c-reference) % modulus
            assert 64*(old.v2(error)-2*bits)+i >= 5*64
            doubling += 1
        hs = []
        while len(coefficients) > 32:
            coefficients, remainder = old.modular_division(coefficients,phi,modulus)
            hs.append(remainder)
        hs.append(coefficients)

        def difference_weight(h, terms):
            h = (h+[0]*32)[:32]
            for i,num,den in terms:
                h[i] = (h[i]-num*(1 << (2*bits))//den) % modulus
            return min((32*(old.v2(c)-2*bits)+i for i,c in enumerate(h) if c),default=10**9)

        for j,h in enumerate(hs):
            assert difference_weight(h,[]) + 32*j >= 0
        if a % 4 == 3:
            assert difference_weight(hs[0],[(29,8,1),(30,8,1)]) >= 4*32
            assert difference_weight(hs[1],[(0,2,1)]) >= 40
        else:
            powers = {1:[13],9:[13,14],13:[15]}[a%16]
            assert difference_weight(hs[0],[(i,16,1) for i in powers]) >= 144
            assert difference_weight(hs[1],[(8,2,1)]) >= 48
        assert difference_weight(hs[2],[(0,1,4)]) >= -32

    minima = [min(1+t.bit_count()+2*(a-t-1).bit_count()
                  -(2*a-t-1).bit_count()-a.bit_count()
                  for a in allowed if a>t) for t in range(6)]
    assert minima == [-1,1,-2,1,-2,1]

    bounds = 0
    for e in range(3,13):
        q = 2**e
        sums = [0]
        for j in range(6*q):
            sums.append(sums[-1]+min(old.v2(q-j),e+1))
        for i in range(6*q):
            h = (i+1)//2
            direct = 4*sums[i]-2*sums[h]-2*h-2*(i-i.bit_count())
            u,v = divmod(h,q)
            if i % 2 == 0:
                if v == 0:
                    formula = (0,0,-4)[u]
                elif v == q//2:
                    formula = -2*u-2
                else:
                    formula = 2*e-4-2*u+4*(v>q//2)-2*old.v2(v)
            elif v == 0:
                formula = 2*e+4-2*u
            else:
                formula = 2*e-2-2*u+4*(v>q//2)
            assert direct == formula
            assert q*formula+2*i >= 0
            bounds += 1

    factorial = 1
    for u in range(128):
        assert factorial % 128 == pow(17,u,128)
        for j in range(1,9):
            factorial = factorial*(16*u+2*j-1) % 128

    telescoping = 0
    for k in range(10):
        m = 2**k
        for ell in (1,2,3):
            exponents = {8*m-ell*2**j for j in range(k)}
            lhs = {2*i for i in exponents} ^ {8*m+i for i in exponents}
            rhs = {16*m-ell} ^ {16*m-ell*m}
            assert lhs == rhs
            exponents = {32*m-ell*2**j for j in range(k)}
            lhs = exponents ^ {2*i-32*m for i in exponents}
            rhs = {32*m-ell} ^ {32*m-ell*m}
            assert lhs == rhs
            telescoping += 2

    print('Fixed width-64 principal-part certificates:',len(allowed))
    print('Closed centers agreeing with existing ledger:',uniform_centers)
    print('Independent seed coefficient identities:',identities)
    print('Supplementary coefficient-doubling checks:',doubling)
    print('Closed precision-formula checks:',bounds)
    print('Telescoping checks:',telescoping)
    check_excluded_class()
    print('All uniform-proof inputs passed.')


if __name__ == '__main__':
    run()
