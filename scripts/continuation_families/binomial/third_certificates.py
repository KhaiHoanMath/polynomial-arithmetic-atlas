"""Exact finite Frobenius certificates for third geometric derivatives.
Discovery uses FLINT factorization. Verification only multiplies factors and uses
Rabin's irreducibility criterion; no Galois-group software is used.
Run: python third_certificates.py [--generate]
"""
from math import comb, isqrt
from pathlib import Path
import json, sys
from flint import nmod_poly

if not __debug__:
    raise RuntimeError('Run this certificate verifier without Python optimization (-O).')

ROOT = Path(__file__).resolve().parent

def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))

def coeffs(n):
    d=n-4
    return [comb(n-1-i,3) for i in range(d+1)]

def possible_degrees(lengths):
    bits=1
    for a in lengths:
        bits |= bits << a
    return bits

def flags(d,lengths):
    primitive = prime(d) or d-1 in lengths or any(prime(q) and d/2 < q < d for q in lengths)
    alternating = any(prime(q) and q<=d-3 and sum(a % q == 0 for a in lengths)==1 for q in lengths)
    if d<=3:
        alternating=True
    if d==4 and 3 in lengths:
        alternating=True
    return primitive, alternating

def check_factor(h,p):
    e=h.degree()
    assert e>=1 and int(h[e])==1
    if e==1:
        return
    checks={e//q for q in range(2,e+1) if e%q==0 and prime(q)}
    x=nmod_poly([0,1],p)%h
    y=x
    for k in range(1,e+1):
        y=y.pow_mod(p,h)
        if k in checks:
            assert (y-x).gcd(h).degree()==0
    assert y==x

def generate_case(n):
    d=n-4
    possibilities=(1<<(d+1))-1
    primitive=prime(d)
    alternating=d<=3
    selected=[]
    for p in range(2,2000):
        if not prime(p):
            continue
        f=nmod_poly(coeffs(n),p)
        if f.gcd(f.derivative()).degree()>0:
            continue
        c,fac=f.factor()
        assert int(c)==1 and all(e==1 for h,e in fac)
        lengths=sorted(h.degree() for h,e in fac)
        newposs=possibilities & possible_degrees(lengths)
        pp,aa=flags(d,lengths)
        if newposs!=possibilities or (pp and not primitive) or (aa and not alternating):
            selected.append({'prime':p,'factors':[[int(a) for a in h] for h,e in fac]})
            possibilities=newposs
            primitive |= pp
            alternating |= aa
        if possibilities==1+(1<<d) and primitive and alternating:
            return {'n':n,'reductions':selected}
    raise RuntimeError(f'No certificate for n={n}')

def verify_case(case):
    n=case['n'];d=n-4
    possibilities=(1<<(d+1))-1
    primitive=prime(d);alternating=d<=3
    table=[]
    for row in case['reductions']:
        p=row['prime'];assert prime(p)
        f=nmod_poly(coeffs(n),p)
        assert f.degree()==d and f.gcd(f.derivative()).degree()==0
        product=nmod_poly([1],p)
        lengths=[]
        for a in row['factors']:
            h=nmod_poly(a,p)
            check_factor(h,p)
            product*=h
            lengths.append(h.degree())
        assert product==f
        possibilities &= possible_degrees(lengths)
        pp,aa=flags(d,lengths)
        primitive |= pp
        alternating |= aa
        table.append((p,sorted(lengths)))
    assert possibilities==1+(1<<d), (n,'irreducibility')
    assert primitive and alternating,(n,'group')
    A=comb(n-1,3)
    squareclass=((-1)**(d*(d-1)//2))*(n if d%2==0 else A)
    square=squareclass>0 and isqrt(squareclass)**2==squareclass
    return ('A' if square else 'S',d,table)

if __name__ == '__main__':
    if '--generate' in sys.argv:
        data=[generate_case(n) for n in range(6,151) if n!=10]
        (ROOT/'third_certificates.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
    else:
        data=json.loads((ROOT/'third_certificates.json').read_text())
    assert [case['n'] for case in data] == [n for n in range(6,151) if n!=10], 'Incomplete or repeated degree coverage'
    
    out=[]
    for case in data:
        group,d,rows=verify_case(case)
        out.append((case['n'],group,d,rows))
    print('Verified cases:',len(out),'n range:',out[0][0],out[-1][0])
    print('Largest prime:',max(p for n,g,d,rows in out for p,l in rows))
    print('Alternating cases:',[(n,d) for n,g,d,rows in out if g=='A'])
    for n,g,d,rows in out:
        if n in (6,7,8,10,16,18,20,42,72,100):
            print(n,g+str(d),rows)
