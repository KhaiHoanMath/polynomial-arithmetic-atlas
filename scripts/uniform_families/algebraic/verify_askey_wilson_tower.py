"""Exact recurrence/normalization diagnostics for the all-base AW tower."""
import json
from pathlib import Path
import sympy as s
from sympy.polys.domains import QQ_I
K=QQ_I
zero=K.zero
one=K.one
counts={}

def rec(cat, x, y):
    assert x==y,(cat,x,y)
    counts[cat]=counts.get(cat,0)+1

def add(p,r):
    out=[zero]*max(len(p),len(r))
    for j,x in enumerate(p):out[j]+=x
    for j,x in enumerate(r):out[j]+=x
    while len(out)>1 and not out[-1]:out.pop()
    return out

def neg(p):return [-x for x in p]
def scale(p,c):return [x*c for x in p]
def mul(p,r):
    out=[zero]*(len(p)+len(r)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(r):out[i+j]+=x*y
    return out

def power(p,n):
    out=[one]
    for _ in range(n):out=mul(out,p)
    return out

def D(n):
    prev,cur=[K(2)],[zero,one]
    if n==0:return prev
    for _ in range(1,n):prev,cur=cur,add([zero]+cur,neg(prev))
    return cur

def ac(j,Q,params):
    a,b,c,d=params;g=a*b*c*d
    if j==0:return ((one-a*b)*(one-a*c)*(one-a*d)/(a*(one-g)),zero)
    A=((one-a*b*Q**j)*(one-a*c*Q**j)*(one-a*d*Q**j)*(one-g*Q**(j-1))
       /(a*(one-g*Q**(2*j-1))*(one-g*Q**(2*j))))
    C=(a*(one-Q**j)*(one-b*c*Q**(j-1))*(one-b*d*Q**(j-1))*(one-c*d*Q**(j-1))
       /((one-g*Q**(2*j-2))*(one-g*Q**(2*j-1))))
    return A,C

def seq(N,Q,params):
    a=params[0];A0,C0=ac(0,Q,params)
    out=[[one],[-(a+one/a-A0-C0),one]]
    for j in range(1,N):
        A,C=ac(j,Q,params);Ap,_=ac(j-1,Q,params)
        beta=a+one/a-A-C
        out.append(add(mul([-beta,one],out[-1]),scale(out[-2],-Ap*C)))
    return out[:N+1]

def E(ell,params):
    a,b,c,d=[x**ell for x in params]
    return (a+b+c+d-a*b*c-a*b*d-a*c*d-b*c*d)/(one-a*b*c*d)

params0=[K.convert(s.Rational(1,2)),K.convert(s.Rational(1,3)),
         K.convert(s.Rational(1,5)),K.convert(s.Rational(1,7))]
for params in [params0,params0[:3]+[zero]]:
    for Q,ell in [(one,1),(-one,2),(K.convert(s.I),4)]:
        polys=seq(2*ell+1,Q,params)
        block=add(D(ell),[-E(ell,params)])
        rec('root_unity_block',polys[ell],block)
        rec('periodic_initial_coefficients',ac(ell,Q,params),ac(0,Q,params))
        for n in range(1,2*ell+2):
            m,r=divmod(n,ell)
            rec('root_unity_complete_block_factorization',polys[n],mul(power(block,m),polys[r]))

# Every formula is regular at q=0; specialization to one free shape agrees
# exactly with the big-q-Hermite recurrence at zero and at a nonzero base.
a=params0[0]
for Q in [zero,K(2)]:
    polys=seq(8,Q,[a,zero,zero,zero])
    big=[[one],[-a,one]]
    for j in range(1,8):
        big.append(add(mul([-a*Q**j,one],big[-1]),scale(big[-2],-(one-Q**j))))
    for n in range(1,9):rec('big_qHermite_monic_specialization',polys[n],big[n])

# Boundary identity for the separate positive-base Wall theorem.
A,X=s.symbols('A X')
Y=1-X*X
W=-(9*A*A+6*A*Y-6*A+Y*Y+2*Y-3)/3
assert s.expand(W+(3*A-X*X-2*X)*(3*A-X*X+2*X)/3)==0
counts['Wall_negative_base_counterexample']=1
result={'status':'PASS','total_exact_checks':sum(counts.values()),'checks':counts}
Path(__file__).with_name('askey_wilson_tower_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
