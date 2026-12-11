"""Reconstruct portrait polynomials and certify the manuscript's finite examples.

Integer recurrences/divisions and finite-field factorization use python-flint.
Each factor is then independently checked by the Frobenius/gcd criterion.
These checks establish the displayed finite examples, not uniform irreducibility.
"""
import json
from pathlib import Path
from flint import fmpz_poly, nmod_poly

if not __debug__:
    raise RuntimeError('Mathematical checks require assertions; run without Python -O.')


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def prime_divisors(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def mobius(n):
    out = 1
    for p in prime_divisors(n):
        n //= p
        out *= -1
        if n % p == 0:
            return 0
    return out


def divide_exact(a, b):
    q, r = divmod(a, b)
    assert not r
    return q


def iterates(degree, count):
    c = fmpz_poly([0, 1])
    a = [fmpz_poly()]
    for j in range(count):
        a.append(a[-1]**degree+c)
    return a


def portrait(degree, m, n):
    """Full rational portrait using geometric sums over the branches."""
    r = m-1
    a = iterates(degree, r+n)
    num, den = fmpz_poly([1]), fmpz_poly([1])
    for d in divisors(n):
        mu = mobius(n//d)
        if not mu:
            continue
        u, v = a[r+d], a[r]
        collision = sum((u**(degree-1-j)*v**j for j in range(degree)), fmpz_poly())
        if n and r % n == 0:
            collision = divide_exact(collision, a[d]**(degree-1))
        if mu == 1:
            num *= collision
        else:
            den *= collision
    return divide_exact(num, den)


def verify_factor(f, p):
    x = nmod_poly([0, 1], p)
    d = f.degree()
    assert x.pow_mod(p**d, f) == x % f
    for ell in prime_divisors(d):
        assert f.gcd(x.pow_mod(p**(d//ell), f)-x).degree() == 0


def certify(poly, p, expected):
    f = nmod_poly([int(c) % p for c in poly.coeffs()], p)
    assert f.gcd(f.derivative()).degree() == 0
    coeff, factors = f.factor()
    product = nmod_poly([int(coeff)], p)
    rows = []
    for factor, multiplicity in factors:
        assert multiplicity == 1
        verify_factor(factor, p)
        product *= factor
        rows.append({'degree':factor.degree(), 'coefficients_low_to_high':[int(c) for c in factor.coeffs()]})
    assert product == f
    rows.sort(key=lambda r:r['degree'])
    assert [r['degree'] for r in rows] == expected
    return {'prime':p, 'degrees':expected, 'squarefree':True, 'factors':rows}


def subset_sums(degrees):
    sums = {0}
    for d in degrees:
        sums |= {s+d for s in sums}
    return sums


def gleason(degree, n):
    a = iterates(degree, n)
    num, den = fmpz_poly([1]), fmpz_poly([1])
    for d in divisors(n):
        mu = mobius(n//d)
        if mu == 1:
            num *= a[d]
        elif mu == -1:
            den *= a[d]
    return divide_exact(num, den)


def main():
    cases = [
        (6,3,96,[(13,[6,7,10,73]),(3,[16,18,62])]),
        (6,4,192,[(13,[4,6,23,24,26,109]),(11,[7,85,100])]),
        (6,5,465,[(7,[5,6,8,16,18,65,347]),(5,[11,25,53,68,141,167])]),
        (7,3,189,[(3,[24,53,112]),(41,[1,188])])
    ]
    report = []
    for m,n,N,rows in cases:
        f=portrait(2,m,n)
        assert f.degree() == N
        checked=[certify(f,p,expected) for p,expected in rows]
        # The published local factor restriction implies that rational
        # factor degrees are sums of E times the residue-factor degrees.
        residue = nmod_poly([int(c)%2 for c in gleason(2,n).coeffs()],2)
        unit, residue_factors = residue.factor()
        local_degrees=[]
        E=2**(m-1)-int((m-1)%n==0)
        for g,mult in residue_factors:
            assert mult==1
            verify_factor(g,2)
            local_degrees.append(E*g.degree())
        possible=set(s for s in subset_sums(local_degrees) if 0<s<=N//2)
        possible &= subset_sums(rows[0][1])
        assert not possible
        report.append({'m':m,'n':n,'degree':N,'irreducibility':{'local_factor_degrees_at_2':sorted(local_degrees),'remaining_proper_degrees_after_first_reduction':sorted(possible),'published_input':'Goksel, A note on Misiurewicz polynomials (2020), Theorem 1.4 and proof'},'reductions':checked})
        print(f'Certified M_{{{m},{n}}}, degree {N}: {[r["degrees"] for r in checked]}',flush=True)
    f=portrait(3,2,2)
    h=fmpz_poly([1,0,3,2,3,3,1])
    assert f==h(fmpz_poly([0,0,1]))
    assert h.discriminant()==-(3**6)*43
    print('Reduced sextic identity and discriminant verified.',flush=True)
    out=Path(__file__).with_name('portrait_certificates.json')
    out.write_text(json.dumps({'quadratic_examples':report,'reduced_sextic':{'p':3,'m':2,'n':2,'coefficients_low_to_high':[1,0,3,2,3,3,1],'discriminant':-(3**6)*43}},indent=2)+'\n')


if __name__=='__main__':
    main()
