#!/usr/bin/env python3
"""Exact transcription checks for the uniform lemma (IP5)--(IP9).

The proof is the coefficientwise argument in sigma_two_integral_primes.tex.
These finite checks guard its signs, indexing and normalization independently.
"""
from pathlib import Path
from math import comb, prod
import json
from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx, nmod_poly

root=Path(__file__).resolve().parent
ctx=fmpq_mpoly_ctx.get(('Y','b'))
Y,b=ctx.gens()

def rising(x,k):
    out=ctx.constant(1)
    for i in range(k): out*=x+i
    return out

def seed(n,a):
    if n==0:return ctx.constant(1)
    ac=a*(2-a)
    prev=ctx.constant(1);cur=Y-2*b-ac
    for j in range(1,n):
        B=(2*j+2)*b+2*j*j+3*j+ac
        C=j*(j+1)*(b+a+j-1)*(b+1-a+j)
        prev,cur=cur,(Y-B)*cur-C*prev
    return cur

def finite_seed(n,a):
    total=ctx.constant(0);P=ctx.constant(1)
    for k in range(n+1):
        total+=(-1)**(n+k)*comb(n,k)*rising(a+b+k,n-k)*prod(range(k+2,n+2))*P
        P*=Y+(a+k)**2
    return total

def residue(x,mod):
    return int(x.numerator)*pow(int(x.denominator),-1,mod)%mod

def reduce(poly,p):
    c=nmod_mpoly_ctx.get(('Y','b'),p)
    return c.from_dict({e:residue(v,p) for e,v in poly.to_dict().items()})

def evaluate_y_mod(poly,y,mod):
    out=[0]*(max(e[1] for e in poly.to_dict())+1)
    yy=residue(y,mod)
    for (ey,eb),v in poly.to_dict().items():
        out[eb]=(out[eb]+residue(v,mod)*pow(yy,ey,mod))%mod
    return out

def v_int(a,p):
    n=0
    while a%p==0:a//=p;n+=1
    return n

def valuation(a,p):
    return v_int(abs(int(a.numerator)),p)-v_int(int(a.denominator),p)

reports=[]
for p,r,a_text in [(3,0,'1'),(3,1,'3/2'),(7,0,'1'),(7,1,'3/2'),
                    (7,4,'-2/5'),(11,2,'25/3'),(11,8,'1')]:
    a=fmpq(a_text);n=p+r
    fn=seed(n,a);fr=seed(r,a)
    assert fn==finite_seed(n,a)
    c=nmod_mpoly_ctx.get(('Y','b'),p);yy,bb=c.gens()
    grid=yy*(yy**((p-1)//2)-(-1)**((p-1)//2))**2
    assert reduce(fn,p)==grid*reduce(fr,p)
    ar=residue(a,p)
    seen=set()
    for j in range(p-1):
        s=(ar+j)%p
        y=(-s*s)%p
        if s==0 or y in seen:continue
        seen.add(y)
        ylift=-(a+j)**2
        vals=evaluate_y_mod(fn,ylift,p*p)
        assert all(v%p==0 for v in vals)
        lhs=nmod_poly([v//p for v in vals],p)
        rhs=(nmod_poly([0,1],p)**p-nmod_poly([0,1],p))*nmod_poly(evaluate_y_mod(fr,ylift,p),p)
        assert lhs==rhs and lhs
    assert len(seen)==(p-1)//2
    D=fn.discriminant(0)
    v=min(valuation(c,p) for c in D.to_dict().values())
    assert v==(p-1)//2
    reports.append({'p':p,'n':n,'a':a_text,'reduction_identity':True,
                    'first_order_evaluations':len(seen),'discriminant_valuation':v})
    print(reports[-1],flush=True)

# Independent direct F_101 recurrence and discriminant for the degree-five
# universal obstruction, plus elementary multiplication of the Bezout witness.
p=101
c=nmod_mpoly_ctx.get(('Y','b','q'),p);yy,bb,qq=c.gens()
prev=c.constant(1);cur=yy-2*bb
for j in range(1,5):
    prev,cur=cur,(yy-(2*j+2)*bb-2*j*j-3*j)*cur-j*(j+1)*((bb+j-1)**2+2*(bb+j-1)+(4-qq)*pow(4,-1,p))*prev
D=cur.discriminant(0);Q=nmod_poly([0,1],p)
coeff=[nmod_poly([],p) for _ in range(21)]
for (ey,eb,eq),v in D.to_dict().items():
    assert ey==0
    coeff[eb]+=int(v)*Q**eq
assert coeff[20]==45
d=[coeff[20-k]*pow(45,-1,p) for k in range(21)]
aa=[nmod_poly([1],p)]
for k in range(1,11):
    aa.append((d[k]-sum((aa[i]*aa[k-i] for i in range(1,k)),nmod_poly([],p)))*pow(2,-1,p))
RR=[]
for k in [11,12]:
    RR.append(d[k]-sum((aa[i]*aa[k-i] for i in range(k-10,11)),nmod_poly([],p)))
cert=json.loads((root/'sigma_2_n_5_square_locus.json').read_text())['modular_bezout_certificate']
assert [[int(v) for v in R.coeffs()] for R in RR]==cert['raw_remainders_mod_p_coefficients_ascending']
out=[0]*11
for u,R in [(cert['raw_bezout_u_coefficients_ascending'],RR[0]),(cert['raw_bezout_v_coefficients_ascending'],RR[1])]:
    for i,x in enumerate(u):
        for j,y in enumerate(R.coeffs()):out[i+j]=(out[i+j]+x*int(y))%p
assert out==[1]+[0]*10
report={'prime_lemma_cases':reports,'degree_five_modular_replay':True,
        'degree_five_bezout_elementary_convolution':True}
(root/'sigma_two_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('All exact checks passed.',flush=True)
