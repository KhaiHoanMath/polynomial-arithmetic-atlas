"""Exact diagnostics for the complete even-index unit-seed theorem.

The proof is unbounded; these checks independently diagnose its identities
and representative arithmetic conclusions, without inferring the theorem
from a finite sample.
"""
from pathlib import Path
from math import gcd, factorial
import json

from flint import fmpz_poly, nmod_poly
import sympy as s


def main():
    x = s.symbols('X')
    e = [s.Integer(1), x]
    for n in range(2, 81):
        e.append(s.expand(x*e[-1]-e[-2]))
    local = []
    for n in range(6, 81, 2):
        f = s.Poly(e[n]-2*e[n-1], x)
        c = (-1)**(n//2)
        assert f.TC() == c
        h2 = s.Poly(e[n//2]+e[n//2-1], x, modulus=2)
        f2 = s.Poly(f.as_expr(), x, modulus=2)
        assert f2 == h2**2 and s.gcd(h2, h2.diff()).degree() == 0
        a = 2*n+2
        F = x**a-2*x**(a-1)+2*x-1
        critical = x*(x-2)*s.diff(F,x)-(a*x-2*(a-1))*F
        assert s.expand(critical+2*(a-1)*x*x-(5*a-8)*x+2*(a-1)) == 0
        if n <= 30:
            lifted = s.expand(x**n*(x*x-1)*f.as_expr().subs(x,x+1/x))
            assert s.expand(lifted-F) == 0
        q, b = 2*n+1, 0
        while q % 3 == 0:
            q //= 3
            b += 1
        row = {'n':n, 'norm':c, 'v3_2n_plus1':b, 'cofactor':q,
               'local_gcd_route_suffices':q != 1}
        if b:
            pp = 3**b
            expected = s.Poly((x+1)*(x**q-1)**pp,x,modulus=3)
            assert s.Poly(F,x,modulus=3) == expected
            f3 = nmod_poly([int(t)%3 for t in reversed(f.all_coeffs())],3)
            fac = f3.factor()[1]
            endpoint = nmod_poly([1,1],3)  # Y-2 = Y+1
            end_exp = [r for g,r in fac if g == endpoint]
            assert end_exp == [(pp-1)//2]
            other = [(g,r) for g,r in fac if g != endpoint]
            assert all(r == pp for g,r in other)
            if q > 1:
                assert other and gcd(pp,(pp-1)//2) == 1
            else:
                assert not other
            if b >= 2:
                v = int(f.eval(2)); v3 = 0
                while v % 3 == 0:
                    v //= 3; v3 += 1
                assert v3 == 1
        local.append(row)
    assert [r['n'] for r in local if not r['local_gcd_route_suffices']] == [40]

    powers = []
    for n in [2,6,8,10,12,14,16,40]:
        for eps in [1,-1]:
            f = s.Poly(e[n]-2*eps*e[n-1],x)
            for m in [1,2,3,4,5,6]:
                coeffs = [0]*(n*m+1)
                for k,t in enumerate(reversed(f.all_coeffs())):
                    coeffs[k*m] = int(t)
                factorization = fmpz_poly(coeffs).factor()[1]
                assert len(factorization) == 1
                g, multiplicity = factorization[0]
                assert g.degree() == n*m and multiplicity == 1
                powers.append({'n':n,'epsilon':eps,'m':m,'degree':n*m})

    f6 = s.Poly(e[6]-2*e[5],x)
    assert s.discriminant(f6.as_expr(),x) == 64*240289
    assert all(exponent == 1 for exponent in s.factorint(240289).values()) and 240289 % 4 == 1
    groups = []
    for n in [2,6]:
        for eps in [1,-1]:
            for m in ([1,2,3] if n == 2 else [1]):
                f = s.Poly((e[n]-2*eps*e[n-1]).subs(x,x**m),x)
                g,_ = s.polys.numberfields.galois_group(f)
                expected = 2*m*int(s.totient(2*m))//(2 if m%4==0 else 1) if n == 2 else factorial(6)
                assert g.order() == expected
                groups.append({'n':n,'epsilon':eps,'m':m,'order':int(g.order())})
    excluded,_ = s.polys.numberfields.galois_group(s.Poly(e[4]-2*e[3],x))
    assert excluded.order() == 8
    assert 2**5*factorial(6)*int(s.totient(4)) == 46080
    assert 4**5*factorial(6)*int(s.totient(8)) == 2949120
    assert 2**7*factorial(8) == 5160960

    result = {'status':'passed','local_identity_checks':local,
              'exact_irreducible_power_substitutions':powers,
              'independent_small_seed_groups':groups,
              'note':'Bounded diagnostics only. The unbounded fractional-trace obstruction, Hilbert90 descent, and exact arithmetic group are proved in even_second_kind_unit_powers.tex.'}
    Path(__file__).with_name('even_second_kind_checks.json').write_text(
        json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'passed','local_indices_checked':len(local),
                      'irreducibility_checks':len(powers),
                      'actual_seed_groups':len(groups)},indent=2))


if __name__ == '__main__':
    main()
