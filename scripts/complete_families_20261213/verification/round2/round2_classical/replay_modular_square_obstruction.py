#!/usr/bin/env python3
"""Independent finite-field reconstruction of the three Hahn obstructions.

Reconstructs the discriminants directly in F_101[Y,b,q] rather than reducing
the large rational discriminants.  Checks the printed Bezout witnesses using
only elementary Python coefficient multiplication as a second final check.
"""
from pathlib import Path
import json
from flint import nmod_mpoly_ctx, nmod_poly

root=Path(__file__).resolve().parent
p=101
ctx=nmod_mpoly_ctx.get(('Y','b','q'),p)
Y,b,q=ctx.gens()
Q=nmod_poly([0,1],p)

def addmul(u,r,v,s):
    out=[0]*max(len(u)+len(r)-1,len(v)+len(s)-1)
    for left,right in [(u,r),(v,s)]:
        for i,x in enumerate(left):
            for j,y in enumerate(right):
                out[i+j]=(out[i+j]+x*y)%p
    return out

reports=[]
for n,num in [(3,1),(7,5),(11,1)]:
    sigma=num*pow(3,-1,p)%p
    prev=ctx.constant(1);cur=Y-sigma*b
    for j in range(1,n):
        B=(2*j+sigma)*b+2*j*j+(2*sigma-1)*j
        C=j*(j+sigma-1)*((b+j-1)**2+sigma*(b+j-1)+(sigma*sigma-q)*pow(4,-1,p))
        prev,cur=cur,(Y-B)*cur-C*prev
    D=cur.discriminant(0)
    N=n*(n-1);h=N//2
    coeff=[nmod_poly([],p) for _ in range(N+1)]
    for (ey,eb,eq),v in D.to_dict().items():
        assert ey==0
        coeff[int(eb)]+=int(v)*Q**int(eq)
    assert coeff[N].degree()==0 and coeff[N][0]
    inv=pow(int(coeff[N][0]),-1,p)
    d=[coeff[N-k]*inv for k in range(N+1)]
    a=[nmod_poly([1],p)]
    for k in range(1,h+1):
        a.append((d[k]-sum((a[i]*a[k-i] for i in range(1,k)),nmod_poly([],p)))*pow(2,-1,p))
    rem=[]
    for k in [h+1,h+2]:
        rem.append(d[k]-sum((a[i]*a[k-i] for i in range(max(0,k-h),min(h,k)+1)),nmod_poly([],p)))
    assert [int(R.degree()) for R in rem]==[(h+1)//2,(h+2)//2]
    path=root/f'sigma_{num}_3_n_{n}_square_locus.json'
    certificate=json.loads(path.read_text())['modular_bezout_certificate']
    stored=certificate['raw_remainders_mod_p_coefficients_ascending']
    assert [[int(c) for c in R.coeffs()] for R in rem]==stored
    u=certificate['raw_bezout_u_coefficients_ascending']
    v=certificate['raw_bezout_v_coefficients_ascending']
    identity=addmul(u,stored[0],v,stored[1])
    assert identity[0]==1 and all(x==0 for x in identity[1:])
    reports.append({'n':n,'sigma':f'{num}/3','prime':p,'leading_discriminant_mod_p':int(coeff[N][0]),
                    'q_degrees':[int(R.degree()) for R in rem],'bezout_identity_verified':True})
    print(reports[-1],flush=True)
(root/'independent_modular_replay.json').write_text(json.dumps(reports,indent=2)+'\n')
