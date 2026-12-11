"""Exact replay of every finite Taylor case. No polynomial factorization is used.

Coefficients are reconstructed by a closed product, separately from the
coefficient recurrence used by the generator. Modular factors are checked by
Rabin's criterion; Newton polygons are reconstructed from integer valuations.
Only Python's standard library and FLINT finite-field arithmetic are required.
"""
from fractions import Fraction
from math import gcd,lcm,isqrt,prod,factorial
from pathlib import Path
import json
from flint import nmod_poly

if not __debug__:raise RuntimeError('Run without Python -O: assertions are proof checks.')
HERE=Path(__file__).resolve().parent

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def divisors_prime(n):
    a=[];p=2
    while p*p<=n:
        if n%p==0:
            a.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:a.append(n)
    return a

def coeffs(a,n):
    c=[Fraction(prod(2*k-a for k in range(j)),2**j*factorial(j)) for j in range(n+1)]
    den=lcm(*(x.denominator for x in c));z=[int(x*den) for x in c]
    g=0
    for x in z:g=gcd(g,x)
    if z[-1]<0:g=-g
    return [x//g for x in z]

def multiply(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def val(a,p):
    e=0;a=abs(a)
    while a%p==0:a//=p;e+=1
    return e

def newton(c,p):
    pts=[(i,val(x,p)) for i,x in enumerate(c) if x]
    vertices=[pts[0]];idx=0
    while idx<len(pts)-1:
        x,y=pts[idx]
        # The next lower supporting side has the smallest slope; choose its
        # furthest endpoint in the case of collinearity.
        slope=min(Fraction(v-y,u-x) for u,v in pts[idx+1:])
        candidates=[j for j in range(idx+1,len(pts)) if Fraction(pts[j][1]-y,pts[j][0]-x)==slope]
        idx=max(candidates);vertices.append(pts[idx])
    possibilities={0}
    for (x,y),(u,v) in zip(vertices,vertices[1:]):
        length=u-x;den=Fraction(v-y,length).denominator
        possibilities={s+t for s in possibilities for t in range(0,length+1,den)}
    return [list(p) for p in vertices],possibilities

def rabin(h,p):
    d=h.degree();assert d>0 and h[d]==1
    x=nmod_poly([0,1],p)%h;z=x
    targets={d//ell for ell in divisors_prime(d)}
    for j in range(1,d+1):
        z=z.pow_mod(p,h)
        if j in targets:assert h.gcd(z-x).degree()==0
    assert z==x

def check_norm(c,data):
    value=Fraction(1);g=0
    for q,e in data['valuations'].items():
        p=int(q);assert prime(p) and e!=0
        value*=Fraction(p)**e;g=gcd(g,e)
    assert value==abs(Fraction(c[0],c[-1])) and g==data['gcd']

def check_factor(record):
    c=record['coefficients'];d=len(c)-1
    assert d>=1 and c[0] and c[-1]>0
    g=0
    for x in c:g=gcd(g,x)
    assert g==1
    allowed=set(range(1,d//2+1))
    for s in record['steps']:
        p=s['prime'];assert prime(p)
        if s['type']=='newton':
            vertices,possibilities=newton(c,p)
            assert vertices==s['vertices']
        else:
            assert s['type']=='modular' and c[-1]%p
            f=nmod_poly(c,p);assert f.gcd(f.derivative()).degree()==0
            product=nmod_poly([s['leading']],p);possibilities={0}
            for v in s['factors']:
                h=nmod_poly(v,p);rabin(h,p);product*=h
                possibilities|={j+h.degree() for j in list(possibilities)}
            assert product==f
        allowed&=possibilities
        assert sorted(allowed)==s['remaining']
    assert not allowed
    check_norm(c,record['norm'])

def main():
    report=json.loads((HERE/'negative_half_certificates.json').read_text())
    assert report['a_values']==list(range(1,40,2))
    expected={(a,n) for a in range(1,40,2) for n in range(1,max(26,2*a+4))}
    seen=set();norm_exceptions=[];steps=0
    for row in report['rows']:
        a,n=row['a'],row['n'];assert (a,n) in expected and (a,n) not in seen;seen.add((a,n))
        c=coeffs(a,n);assert c==row['coefficients']
        factors=row['factors'];assert len(factors)==(2 if n==a and a>1 else 1)
        if n==a:assert factors[0]['coefficients']==[-2,1]
        product=[1]
        for i,f in enumerate(factors):
            check_factor(f);product=multiply(product,f['coefficients']);steps+=len(f['steps'])
            if f['norm']['gcd']!=1:norm_exceptions.append((a,n,i,f['norm']['gcd']))
        assert product==c
    assert seen==expected and len(seen)==920
    assert norm_exceptions==[(1,2,0,3),(1,3,0,4),(3,3,1,3)]
    extra=report['exceptional_square_certificate']
    assert extra['coefficients']==[-16,0,8,0,2,0,1];check_factor(extra)
    print(json.dumps({'all_checks_pass':True,'finite_cases':len(seen),'local_certificates':steps,'norm_exceptions':norm_exceptions,'tiny_square_certificate':True},indent=2))

if __name__=='__main__':main()
