#!/usr/bin/env python3
"""Exact square-discriminant locus for exceptional Hahn slope degrees.

The parameter q is (a-c)^2 and sigma=a+c.  No numerical approximations.
"""
from pathlib import Path
import json
import sys
import time
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx, nmod_poly

root=Path(__file__).resolve().parent
ctx=fmpq_mpoly_ctx.get(('Y','b','q'))
Y,b,q=ctx.gens()
Q=fmpq_poly([0,1])

def seed(n,sigma):
    # Translation Y -> Y+ac leaves the discriminant unchanged.
    t=(sigma*sigma-q)/4
    prev=ctx.constant(1)
    cur=Y-sigma*b
    for j in range(1,n):
        B=(2*j+sigma)*b+2*j*j+(2*sigma-1)*j
        C=j*(j+sigma-1)*((b+j-1)**2+sigma*(b+j-1)+t)
        prev,cur=cur,(Y-B)*cur-C*prev
    return cur

def run(n,sigma):
    start=time.time()
    name=f'sigma_{str(sigma).replace("/","_")}_n_{n}'
    f=seed(n,sigma)
    print('seed',name,'terms',len(f.to_dict()),flush=True)
    D=f.discriminant(0)
    dct=D.to_dict()
    N=int(max(e[1] for e in dct))
    assert N==n*(n-1)
    print('discriminant',name,'terms',len(dct),'seconds',time.time()-start,flush=True)
    (root/(name+'_discriminant.txt')).write_text(str(D)+'\n')
    coeff=[fmpq_poly() for _ in range(N+1)]
    for (ey,eb,eq),v in dct.items():
        assert ey==0
        coeff[eb]+=v*Q**eq
    assert coeff[N].degree()==0
    leading=coeff[N][0]
    d=[coeff[N-k]/leading for k in range(N+1)]
    h=N//2
    a=[fmpq_poly([1])]
    for k in range(1,h+1):
        a.append((d[k]-sum((a[i]*a[k-i] for i in range(1,k)),fmpq_poly()))/2)
    rem=[]
    g=fmpq_poly()
    witness=[]
    for k in range(h+1,N+1):
        R=d[k]-sum((a[i]*a[k-i] for i in range(max(0,k-h),min(h,k)+1)),fmpq_poly())
        rem.append(R)
        if R:
            g=R if not g else g.gcd(R)
            witness.append({'power_b':N-k,'remainder':str(R),'gcd_so_far':str(g)})
            print('square obstruction',name,'bpower',N-k,'qdegree',R.degree(),'gcddegree',g.degree(),flush=True)
            if g.degree()==0:
                break
    primitive=[]
    for R in rem:
        if R:
            z=R.numer(); z=z//z.content()
            if z[z.degree()]<0:
                z=-z
            primitive.append(z)
    assert len(primitive)==2 and g.degree()==0
    p=101
    while True:
        reductions=[nmod_poly([int(c)%p for c in z.coeffs()],p) for z in primitive]
        gg,u,v=reductions[0].xgcd(reductions[1])
        if all(reductions[i].degree()==primitive[i].degree() for i in range(2)) and gg==1:
            break
        p+=2
        while any(p%d==0 for d in range(2,int(p**0.5)+1)):
            p+=2
    assert u*reductions[0]+v*reductions[1]==1
    certificate={
        'prime':p,
        'primitive_obstruction_coefficients_ascending':[[str(c) for c in z.coeffs()] for z in primitive],
        'reduced_obstruction_coefficients_ascending':[[int(c) for c in z.coeffs()] for z in reductions],
        'bezout_u_coefficients_ascending':[int(c) for c in u.coeffs()],
        'bezout_v_coefficients_ascending':[int(c) for c in v.coeffs()],
        'identity':'u*R0+v*R1 = 1 in F_p[q]; both q degrees preserved',
    }
    raw=[nmod_poly([int(c.numerator)*pow(int(c.denominator),-1,p)%p for c in R.coeffs()],p) for R in rem if R]
    gg,uu,vv=raw[0].xgcd(raw[1])
    assert gg==1 and uu*raw[0]+vv*raw[1]==1
    certificate['raw_remainders_mod_p_coefficients_ascending']=[[int(c) for c in z.coeffs()] for z in raw]
    certificate['raw_bezout_u_coefficients_ascending']=[int(c) for c in uu.coeffs()]
    certificate['raw_bezout_v_coefficients_ascending']=[int(c) for c in vv.coeffs()]
    report={'n':n,'sigma':str(sigma),'discriminant_degree_b':N,
            'discriminant_terms':len(dct),'leading_coefficient':str(leading),
            'obstruction_gcd':str(g),'witness':witness,'modular_bezout_certificate':certificate,
            'seconds':time.time()-start}
    (root/(name+'_square_locus.json')).write_text(json.dumps(report,indent=2)+'\n')
    print('completed',name,'gcd',g,'seconds',time.time()-start,flush=True)

if __name__=='__main__':
    n=int(sys.argv[1]); sigma=fmpq(sys.argv[2])
    run(n,sigma)
