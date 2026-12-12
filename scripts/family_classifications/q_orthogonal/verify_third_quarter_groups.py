"""Exact finite proof inputs for the all-power third/quarter Laguerre theorem.

This script does not extrapolate finite calculations.  The accompanying proof
uses Nagura for all n >= 26 and the published unbounded base-group theorem.
"""
from fractions import Fraction
from math import gcd, isqrt
from functools import reduce
from pathlib import Path
import json
import os
import warnings
os.environ['SYMPY_GROUND_TYPES']='python'
import sympy as sp
warnings.filterwarnings('ignore', category=DeprecationWarning)

OUT = Path(__file__).resolve().parent
ALPHAS = [Fraction(a,b) for b,aa in ((3,(-2,-1,1,2)),(4,(-3,-1,1,3))) for a in aa]
X = sp.Symbol('X')
PRIMES = list(sp.primerange(2,10000))

def primitive_coefficients(alpha,n):
    a,b = alpha.numerator,alpha.denominator
    result = [0]*(n+1)
    product = 1
    for j in range(n,-1,-1):
        result[j] = (-1)**(n+j)*int(sp.binomial(n,j))*product
        product *= a+b*j
    return result

def valuation_vector(r):
    out={}
    for p,e in sp.factorint(abs(r.numerator)).items(): out[int(p)]=int(e)
    for p,e in sp.factorint(r.denominator).items(): out[int(p)]=out.get(int(p),0)-int(e)
    return {p:e for p,e in out.items() if e}

def norm(alpha,n):
    v=Fraction(1)
    for j in range(1,n+1):v*=alpha+j
    return v

def tame_witness(alpha,n):
    a,b=alpha.numerator,alpha.denominator
    for q in PRIMES:
        if q<=n or b%q==0:continue
        if q>b*n+a:break
        for j in range(1,n):
            if (b*j+a)%q==0 and (b*j+a)%(q*q)!=0:
                return {'prime':q,'index':j}
    return None

def hajir_witness(alpha,n):
    a,b=alpha.numerator,alpha.denominator
    for p in PRIMES:
        if p<=max(b,n//2):continue
        if p>n-3:break
        r=(a*pow(p,-1,b))%b
        if r and gcd(r,b)==1 and p*(r+b)>=a+b+n*b:
            return {'prime':p,'r':r}
    return None

def squareclass_step(parity,r,exponent):
    if exponent%2==0:return
    for p,e in valuation_vector(r).items():
        if e%2:
            if p in parity:parity.remove(p)
            else:parity.add(p)

def trim(v):
    while len(v)>1 and v[-1]==0:v.pop()
    return v

def rem(a,b,q):
    a=trim([x%q for x in a]); b=trim([x%q for x in b])
    inv=pow(b[-1],-1,q)
    while len(a)>=len(b) and a!=[0]:
        c=a[-1]*inv%q; off=len(a)-len(b)
        for j,x in enumerate(b):a[off+j]=(a[off+j]-c*x)%q
        trim(a)
    return a

def multiply(a,b,q):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%q
    return trim(r)

def power_mod(a,k,f,q):
    r=[1]
    while k:
        if k&1:r=rem(multiply(r,a,q),f,q)
        a=rem(multiply(a,a,q),f,q);k//=2
    return r

def pgcd(a,b,q):
    while b!=[0]:a,b=b,rem(a,b,q)
    inv=pow(a[-1],-1,q)
    return [(x*inv)%q for x in a]

def difference(a,b,q):
    v=[0]*max(len(a),len(b))
    for i in range(len(v)):v[i]=((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%q
    return trim(v)

def irreducible_mod(f,q):
    m=len(f)-1
    if m==1:return True
    x=[0,1]
    if difference(power_mod(x,q**m,f,q),x,q)!=[0]:return False
    return all(pgcd(f,difference(power_mod(x,q**(m//ell),f,q),x,q),q)==[1]
               for ell in sp.factorint(m))

def certify_factorization(alpha,n,q):
    coeffs=primitive_coefficients(alpha,n)
    p=sp.Poly.from_list(list(reversed(coeffs)),X,modulus=q)
    if p.gcd(p.diff()).degree()>0:return None
    _,fs=sp.factor_list(p,modulus=q)
    factors=[]
    for f,e in fs:
        assert e==1
        cc=[int(c)%q for c in reversed(f.monic().all_coeffs())]
        assert irreducible_mod(cc,q)
        factors.append(cc)
    prod=[1]
    for f in factors:prod=multiply(prod,f,q)
    assert prod==trim([c%q for c in coeffs])
    return {'prime':q,'degrees':sorted(len(f)-1 for f in factors),'factors_ascending':factors}

def has_transposition(ds):
    return ds.count(2)==1 and all(k==2 or k%2 for k in ds)

def has_prime_cycle(ds,p):
    return ds.count(p)==1 and all(k==p or k%p for k in ds)

def finite_group_certificate(alpha,n):
    if n==3:return {'method':'irreducible cubic and exact discriminant'}
    targets={}
    if n==4:targets['three_cycle']=lambda ds:has_prime_cycle(ds,3)
    elif n==5:targets['transposition']=has_transposition
    elif n==6:
        targets['five_cycle']=lambda ds:has_prime_cycle(ds,5)
        targets['transposition']=has_transposition
    elif n==7:targets['three_cycle']=lambda ds:has_prime_cycle(ds,3)
    else:
        pp=[p for p in PRIMES if n/2<p<=n-3]
        targets['jordan_prime_cycle']=lambda ds:any(has_prime_cycle(ds,p) for p in pp)
    got={}
    for q in PRIMES:
        f=certify_factorization(alpha,n,q)
        if f is None:continue
        for label,test in targets.items():
            if label not in got and test(f['degrees']):got[label]=f
        if len(got)==len(targets):return got
    raise RuntimeError((alpha,n,targets,got))

def golden_image(d):
    M=sp.ilcm(2*d,5)
    units=[h for h in range(int(M)) if gcd(h,int(M))==1]
    theta={1:0,19:0,7:1,13:1,9:2,11:2,3:3,17:3}
    perms=set()
    for h in units:
        s=0 if h%5 in (1,4) else 1
        for a in range(d):
            for b in range(d):
                if d%2==0 and (a+b)%2!=(theta[h%20]//2)%2:continue
                p=tuple([s*d+(h*j+b+3*a+2*s)%d for j in range(d)]
                        +[(1-s)*d+(h*j+b-3*a-s)%d for j in range(d)])
                assert len(set(p))==2*d
                perms.add(p)
    # Closure is checked on a set of generators extracted greedily below.
    identity=tuple(range(2*d)); assert identity in perms
    generated={identity}; generators=[]
    def compose(a,b):return tuple(a[b[j]] for j in range(2*d))
    while generated!=perms:
        g=next(p for p in perms if p not in generated);generators.append(g)
        frontier=list(generated)
        while frontier:
            p=frontier.pop()
            for z in generators:
                w=compose(z,p)
                assert w in perms
                if w not in generated:generated.add(w);frontier.append(w)
    assert len({p[0] for p in perms})==2*d
    return {'d':d,'M':int(M),'order':len(perms),'generator_count':len(generators),'transitive':True}

def main():
    data={'tame_witnesses':[],'primitive_norms':[],'hajir_witnesses':[],
          'finite_group_certificates':[],'square_discriminants':[]}
    missing=[]
    for al in ALPHAS:
        for n in range(3,26):
            w=tame_witness(al,n)
            if w is None:missing.append((str(al),n))
            else:data['tame_witnesses'].append({'alpha':str(al),'n':n,**w})
        for n in range(1,26):
            N=norm(al,n);vv=valuation_vector(N);g=reduce(gcd,(abs(e) for e in vv.values()))
            data['primitive_norms'].append({'alpha':str(al),'n':n,'norm':str(N),'valuation_gcd':g})
            assert g==1 or (al,n) in [(Fraction(-2,3),2),(Fraction(-3,4),1)]
        parity=set()
        for n in range(2,1326):
            squareclass_step(parity,Fraction(n),n)
            squareclass_step(parity,al+n,n-1)
            if not parity:data['square_discriminants'].append({'alpha':str(al),'n':n})
            if n>=14:
                w=hajir_witness(al,n)
                if w:data['hajir_witnesses'].append({'alpha':str(al),'n':n,**w})
                else:
                    c=finite_group_certificate(al,n)
                    data['finite_group_certificates'].append({'alpha':str(al),'n':n,'certificate':c})
        for n in range(3,14):
            c=finite_group_certificate(al,n)
            data['finite_group_certificates'].append({'alpha':str(al),'n':n,'certificate':c})
    assert missing==[('-2/3',3)],missing
    assert data['square_discriminants']==[{'alpha':'-2/3','n':3},{'alpha':'-2/3','n':11},{'alpha':'2/3','n':7},{'alpha':'1/4','n':2}]
    f=sp.Poly.from_list(list(reversed(primitive_coefficients(Fraction(-2,3),3))),X)
    assert f.as_expr()==X**3-21*X**2+84*X-28
    assert f.discriminant()==756**2
    assert sp.expand(f.as_expr().subs(X,X+1))==X**3-18*X**2+45*X+36
    data['golden_images']=[golden_image(d) for d in [1,2,3,4,5,6,8,10,12,15,20]]
    data['counts']={k:len(v) for k,v in data.items() if isinstance(v,list)}
    data['status']='all exact checks passed'
    (OUT/'third_quarter_group_certificates.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'status':data['status'],'counts':data['counts'],'golden_images':data['golden_images']},indent=2))

if __name__=='__main__':main()
