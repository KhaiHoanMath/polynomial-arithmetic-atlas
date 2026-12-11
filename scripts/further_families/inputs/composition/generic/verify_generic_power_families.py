#!/usr/bin/env python3
"""Exact diagnostics for the uniform proofs; no finite test is a proof input."""
from pathlib import Path
from itertools import combinations
import json
import sympy as S

X,q,A,z,rho=S.symbols('X q A z rho')
OUT=Path(__file__).with_name('generic_power_diagnostics.json')
checks={}

def charlier(n,y,a):
    return S.expand(sum(S.binomial(n,k)*(-a)**(n-k)*S.prod(y-j for j in range(k))
                        for k in range(n+1)))

rows=[]
for n in range(1,9):
    p=charlier(n,X,A)
    for u in range(1,7):
        fac=S.factor_list(p.subs(X,X**u))[1]
        expected=2 if n==2 and u%2==0 else 1
        assert len(fac)==expected,(n,u,fac)
        rows.append({'n':n,'u':u,'factor_degrees_X':[int(S.degree(f,X)) for f,e in fac],
                     'multiplicities':[int(e) for f,e in fac]})
checks['charlier_exact_factorizations']=rows
for n in range(3,13):
    p=charlier(n,z*z,z*z+rho*z)
    assert S.Poly(p,z).nth(2)==(-1)**(n-1)*S.factorial(n-1)
checks['charlier_smallest_coefficient_n_range']=[3,12]

def rec(n,r,b,s):
    p0,p1=S.Integer(1),X
    if n==0:return p0
    for j in range(1,n):
        p0,p1=p1,S.expand(X*p1-q**(r*j+b)*(1-q**(s*j))*p0)
    return p1

def laurent_terms(f):
    f=S.expand(f)
    terms={}
    for t in S.Add.make_args(f):
        c,e=t.as_coeff_exponent(q)
        assert e.is_Integer and c.is_Integer,(t,c,e)
        terms[int(e)]=terms.get(int(e),0)+int(c)
    return {e:c for e,c in terms.items() if c}

parameters=[(0,0,1),(1,-1,1),(-2,1,1),(2,-3,1),
            (0,2,2),(-1,-2,3),(3,1,2),(2,-4,2),(-4,3,2)]
data=[]
for r,b,s in parameters:
    for n in range(2,12):
        p=rec(n,r,b,s)
        pp=S.Poly(p,X)
        assert pp.LC()==1
        delta=n%2;m=n//2
        assert all(j[0]%2==delta for j in pp.monoms())
        const=pp.nth(delta)
        if n%2==0:
            target=(-1)**m*q**(r*m*m+b*m)*S.prod(1-q**(s*(2*j-1)) for j in range(1,m+1))
            assert S.expand(const-target)==0
        if r+s>0:
            for k in range(m+1):
                c=laurent_terms(pp.nth(n-2*k))
                D=(r+s)*k*(n-k)+b*k
                assert max(c)==D and c[D]==1,(r,b,s,n,k,c)
            if delta:
                c=laurent_terms(const);exps=sorted(c,reverse=True)
                if r!=s:
                    gap=min(r+s,2*s)
                    assert exps[0]-exps[1]==gap
                    assert c[exps[1]]==(1 if r+s<2*s else -1)
                else:
                    target=(-1)**m*q**(s*m*m+b*m)*sum(q**(s*j) for j in range(2*m+1))*S.prod(1-q**(s*(2*j-1)) for j in range(1,m+1))
                    assert S.expand(const-target)==0
        else:
            inv=rec(n,-r-s,-b,s)
            assert S.simplify(p.subs({X:S.I*X,q:1/q})-S.I**n*inv)==0
        data.append({'r':r,'b':b,'s':s,'n':n})
checks['q_recurrence_parameter_cases']=data

def gauss(n,k):
    if k<0 or k>n:return S.Integer(0)
    row=[S.Integer(1)]
    for j in range(1,n+1):
        row=[S.expand((row[l] if l<len(row) else 0)+
                      (q**(j-l)*row[l-1] if l else 0)) for l in range(j+1)]
    return row[k]

def discrete(n,kind):
    return S.expand(sum((-1)**k*q**(k*(k-1) if kind==1 else k*(2*k+1-2*n))*gauss(n,2*k)*S.prod(1-q**(2*j-1) for j in range(1,k+1))*X**(n-2*k)
                       for k in range(n//2+1)))

for n in range(2,11):
    assert S.expand(discrete(n,1)-rec(n,1,-1,1))==0
    assert S.expand(discrete(n,2)-rec(n,-2,1,1))==0
checks['discrete_I_II_formula_recurrence_n_range']=[2,10]

for n in range(2,11):
    R=sum(gauss(n,k)*X**k for k in range(n+1))
    W=sum((-1)**k*q**(k*k)*gauss(n,k)*X**k for k in range(n+1))
    assert S.simplify(W-R.subs({X:-q**n*X,q:1/q},simultaneous=True))==0
    if n%2:
        assert S.expand(R.subs(X,-1))==0
        assert S.simplify(W.subs(X,q**(-n)))==0
        aa=S.Poly(S.expand(R.subs(X,1)/2),q)
        assert aa.LC()==1 and aa.nth(aa.degree()-1)==1
checks['rogers_stieltjes_identities_n_range']=[2,10]

OUT.write_text(json.dumps({'status':'all exact checks passed','checks':checks},indent=2)+'\n')
print(json.dumps({'status':'all exact checks passed','output':str(OUT),
                  'charlier_factorizations':len(rows),'q_recurrence_cases':len(data)}))
