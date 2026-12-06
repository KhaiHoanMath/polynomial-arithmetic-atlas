"""Independent exact checks of the Riley local-reduction lemma.

This is a finite audit, not the proof for all twists or all primes.
Run with python-flint installed: python verify_local_reductions.py [q_bound] [p_bound].
The default tests both signs, 1 <= |q| <= 300, at every prime <= 1000.
"""
import json
import sys
from pathlib import Path
try:
    from flint import fmpz_poly, nmod_poly
except ImportError:
    sys.path.insert(0, str(Path(__file__).parent / 'vendor'))
    from flint import fmpz_poly, nmod_poly


def primes_to(n):
    sieve = bytearray(b'\1') * (n + 1)
    sieve[:2] = b'\0\0'
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i*i:n+1:i] = b'\0' * ((n-i*i)//i + 1)
    return [i for i in range(2, n+1) if sieve[i]]


def polys(bound):
    x = fmpz_poly([0,1])
    a = x*x + 2
    for sign in (1,-1):
        prev = fmpz_poly([1])
        cur = 1-x if sign == 1 else x*x+x+1
        for k in range(1,bound+1):
            yield sign*k,cur
            prev,cur = cur,a*cur-prev


def check_laurent(q,f):
    v = fmpz_poly([0,1]); d=f.degree(); h=4*q-1
    pullback = fmpz_poly([0])
    a = v*v-1
    for i,c in enumerate(f.coeffs()):
        pullback += int(c)*a**i*v**(d-i)
    if q > 0:
        target = (v+1) - (v-1)*v**h
    else:
        target = (v+1)*v**(-h) - (v-1)
    assert (v*v+1)*pullback == target, ('Laurent identity',q)


def main(q_bound=300,p_bound=1000):
    ps=primes_to(p_bound)
    failures=[]; double_examples=[]; checks=0; double_count=0
    x=fmpz_poly([0,1]); exact_count=0; branch_checks=0
    for q,f in polys(q_bound):
        d=f.degree(); h=4*q-1
        assert d==(2*q-1 if q>0 else -2*q)
        assert abs(int(f.leading_coefficient())) == 1
        assert int(f[0])==1
        if abs(q)<=50:
            check_laurent(q,f)
            # An independent polynomial identity from differentiation.
            assert (x*(x*x+4)**2*f.derivative()**2-(h*x+2)**2)%f == 0
            exact_count+=1
        coeffs=list(map(int,f.coeffs()))
        for p in ps:
            g=nmod_poly(coeffs,p)
            gcd=g.gcd(g.derivative())
            assert gcd.degree()<=1, (q,p,str(gcd))
            if p==2 or h%p==0:
                assert gcd.degree()==0,(q,p,'bad excluded prime')
            if gcd.degree()==1:
                a=(-2*pow(h,-1,p))%p
                assert gcd(a)==0,(q,p,'wrong repeated root')
                lin=nmod_poly([-a,1],p)
                quotient,remainder=divmod(g,lin*lin)
                assert not remainder
                assert quotient(a)!=0,(q,p,'multiplicity > 2')
                assert (a*a+4)%p!=0,(q,p,'multiple root at branch')
                double_count+=1
                if len(double_examples)<25:
                    double_examples.append({'q':q,'degree':d,'prime':p,'double_root':a})
            if p>2 and h%p and (h*h+1)%p==0:
                a=(-2*pow(h,-1,p))%p
                assert g(a)==0 and g.derivative()(a)!=0,(q,p,'branch root audit')
                branch_checks+=1
            checks+=1
    result={
        'status':'passed','q_range':[-q_bound,-1,1,q_bound],
        'prime_bound':p_bound,'prime_count':len(ps),'reduction_checks':checks,
        'polynomial_count':2*q_bound,'max_degree':2*q_bound,
        'exact_laurent_and_derivative_checks':exact_count,
        'double_root_occurrences':double_count,'simple_branch_root_occurrences':branch_checks,
        'sample_double_roots':double_examples,
        'scope':'Finite verification only; see the independent all-parameter local proof.'}
    out=Path(__file__).with_name('local_reductions_results.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main(*(map(int,sys.argv[1:]) if len(sys.argv)>1 else ()))
