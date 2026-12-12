#!/usr/bin/env python3
"""Independent exact verification of the nine half-Taylor boundary seeds."""
from fractions import Fraction as F
from pathlib import Path
import json
from verify_taylor_small_seed_certificates import seed,disc,sf,irreducible,prime

def main():
    data=json.loads(Path(__file__).with_name('half_taylor_small_seed_certificates.json').read_text())
    got=set()
    for r in data['seeds']:
        a,n=r['a'],r['n'];assert a in [-1,3,5]and n in [1,2,3]and r['b']==2
        f=seed(a,2,n);assert f==list(map(F,r['coefficients']))
        D=disc(f);assert D==F(r['discriminant'])and sf(D)==r['squareclass']
        assert r['group']=={1:'1',2:'C2',3:'S3'}[n]and r['roots_of_unity_order']==2
        if n>1:assert sf(D)not in [1,-1,-3]
        if n==3:
            assert D<0
            q=r['irreducible_prime'];assert prime(q)
            cs=[v.numerator*pow(v.denominator,-1,q)%q for v in f]
            assert irreducible(cs,q)
        got.add((a,n))
    assert got=={(a,n)for a in [-1,3,5]for n in [1,2,3]}
    print('PASS: nine exact half-Taylor seeds; three cubic irreducibility witnesses; all discriminants, groups, and roots of unity.')

if __name__=='__main__':main()
