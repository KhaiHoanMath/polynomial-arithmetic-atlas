#!/usr/bin/env python3
"""Universal sigma=2 square-obstruction certificates computed directly mod p.

The characteristic-zero degree and denominator bounds are proved in
fractional_sum_lines.tex.  No rational discriminant expansion is necessary.
"""
from pathlib import Path
from math import prod
import json,sys,time
from flint import nmod_mpoly_ctx,nmod_poly

root=Path(__file__).resolve().parent
n=int(sys.argv[1]);p=int(sys.argv[2]) if len(sys.argv)>2 else 101
assert p>n+1
start=time.time()
ctx=nmod_mpoly_ctx.get(('Y','b','q'),p);Y,b,q=ctx.gens()
prev=ctx.constant(1);cur=Y-2*b
for j in range(1,n):
    prev,cur=cur,(Y-(2*j+2)*b-2*j*j-3*j)*cur-j*(j+1)*((b+j-1)**2+2*(b+j-1)+(4-q)*pow(4,-1,p))*prev
print('seed',n,'terms',len(cur.to_dict()),flush=True)
D=cur.discriminant(0)
print('discriminant',n,'terms',len(D.to_dict()),'seconds',time.time()-start,flush=True)
N=n*(n-1);h=N//2;Q=nmod_poly([0,1],p)
coeff=[nmod_poly([],p) for _ in range(N+1)]
for (ey,eb,eq),v in D.to_dict().items():
    assert ey==0
    coeff[eb]+=int(v)*Q**eq
C=prod(j**j*(j+1)**(j-1) for j in range(1,n+1))
assert coeff[N]==C%p and C%p
d=[coeff[N-k]*pow(C,-1,p) for k in range(N+1)]
a=[nmod_poly([1],p)]
for k in range(1,h+1):
    a.append((d[k]-sum((a[i]*a[k-i] for i in range(1,k)),nmod_poly([],p)))*pow(2,-1,p))
R=[]
for k in [h+1,h+2]:
    R.append(d[k]-sum((a[i]*a[k-i] for i in range(k-h,h+1)),nmod_poly([],p)))
degrees=[int(z.degree()) for z in R]
assert degrees==[(h+1)//2,(h+2)//2],degrees
g,u,v=R[0].xgcd(R[1]);assert g==1
raw=[[int(c) for c in z.coeffs()] for z in R]
uu=[int(c) for c in u.coeffs()];vv=[int(c) for c in v.coeffs()]
out=[0]*max(len(uu)+len(raw[0])-1,len(vv)+len(raw[1])-1)
for left,right in [(uu,raw[0]),(vv,raw[1])]:
    for i,x in enumerate(left):
        for j,y in enumerate(right):out[i+j]=(out[i+j]+x*y)%p
assert out[0]==1 and all(x==0 for x in out[1:])
certificate={'prime':p,'raw_remainders_mod_p_coefficients_ascending':raw,
 'raw_bezout_u_coefficients_ascending':uu,'raw_bezout_v_coefficients_ascending':vv,
 'identity':'u*R0+v*R1=1 in F_p[q]; degrees attain characteristic-zero upper bounds'}
report={'n':n,'sigma':'2','discriminant_degree_b':N,'discriminant_terms_mod_p':len(D.to_dict()),
 'leading_coefficient':str(C),'leading_coefficient_mod_p':C%p,'q_degree_bounds':degrees,
 'obstruction_gcd':'1 (certified by degree-preserving modular Bezout identity)',
 'modular_bezout_certificate':certificate,'seconds':time.time()-start}
path=root/f'sigma_2_n_{n}_modular_square_locus.json'
path.write_text(json.dumps(report,indent=2)+'\n')
print('completed',n,'degrees',degrees,'seconds',time.time()-start,flush=True)
