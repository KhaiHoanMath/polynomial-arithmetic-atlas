"""Reconstruct the Hahn certificates without symbolic resultant software.
Use the Sylvester determinant over F_101[z]/(z^K), z=1/b, and a degree
bound to verify the obstruction polynomials at at most 87 shape values.
NumPy performs bounded integer convolution, not polynomial algebra.
"""
from pathlib import Path
import json,time
import numpy as np
P=101
ROOT=Path(__file__).resolve().parents[1]
def mul(a,b,K):return np.convolve(a,b)[:K]%P
def inv(a,K):
    assert int(a[0])%P
    v=np.zeros(K,dtype=np.int64);v[0]=pow(int(a[0]),-1,P)
    for k in range(1,K):v[k]=(-int(v[0])*int(np.dot(a[1:k+1],v[k-1::-1])))%P
    assert np.array_equal(mul(a,v,K),np.eye(1,K,dtype=np.int64)[0])
    return v
def det(M,K):
    m=len(M);v=np.zeros(K,dtype=np.int64);v[0]=1
    for c in range(m):
        p=next((r for r in range(c,m) if M[r,c,0]),None);assert p is not None
        if p!=c:M[[p,c]]=M[[c,p]];v=(-v)%P
        diag=M[c,c].copy();v=mul(v,diag,K);di=inv(diag,K)
        for r in range(c+1,m):
            if not np.any(M[r,c]):continue
            f=mul(M[r,c],di,K)
            for j in range(c+1,m):M[r,j]=(M[r,j]-mul(f,M[c,j],K))%P
            M[r,c]=0
    return v
def disc(n,sigma,q0,K):
    one=np.zeros(K,dtype=np.int64);one[0]=1
    old=np.array([one]);cur=np.array([(-sigma*one)%P,one])
    for j in range(1,n):
        B=np.zeros(K,dtype=np.int64);C=B.copy()
        B[:2]=[(2*j+sigma)%P,(2*j*j+(2*sigma-1)*j)%P]
        C[:3]=[1,(2*j-2+sigma)%P,((j-1)**2+sigma*(j-1)+(sigma*sigma-q0)*pow(4,-1,P))%P]
        C=(j*(j+sigma-1)*C)%P
        nxt=np.zeros((j+2,K),dtype=np.int64);nxt[1:]=cur
        for k in range(j+1):nxt[k]=(nxt[k]-mul(B,cur[k],K))%P
        for k in range(j):nxt[k]=(nxt[k]-mul(C,old[k],K))%P
        old,cur=cur,nxt
    f=cur[::-1];df=np.array([(n-i)*f[i]%P for i in range(n)])
    M=np.zeros((2*n-1,2*n-1,K),dtype=np.int64)
    for i in range(n-1):M[i,i:i+n+1]=f
    for i in range(n):M[n-1+i,i:i+n]=df
    return ((-1)**(n*(n-1)//2)*det(M,K))%P
def ev(v,x):
    ans=0
    for c in reversed(v):ans=(ans*x+int(c))%P
    return ans
results=[]
for n,num,den,C in [(3,1,3,77),(7,5,3,19),(11,1,3,87),(3,2,1,33),(5,2,1,45),
                    (7,2,1,54),(8,2,1,76),(9,2,1,36),(11,2,1,87),
                    (13,2,1,88),(15,2,1,88),(17,2,1,79),(19,2,1,65)]:
    start=time.monotonic();h=n*(n-1)//2;K=h+3
    stem=f'sigma_{num}_{den}' if den>1 else f'sigma_{num}'
    suffix='modular_square_locus' if den==1 and n>=13 else 'square_locus'
    cert=json.loads((ROOT/'round2_classical'/f'{stem}_n_{n}_{suffix}.json').read_text())['modular_bezout_certificate']
    R0,R1=cert['raw_remainders_mod_p_coefficients_ascending']
    bound=(h+2)//2
    assert len(R0)-1==(h+1)//2 and len(R1)-1==bound
    for q0 in range(bound+1):
        d=disc(n,num*pow(den,-1,P)%P,q0,K);assert int(d[0])==C
        d=d*pow(C,-1,P)%P;a=[1]
        for k in range(1,h+1):a.append((int(d[k])-sum(a[i]*a[k-i] for i in range(1,k)))*pow(2,-1,P)%P)
        rem=[(int(d[k])-sum(a[i]*a[k-i] for i in range(max(0,k-h),min(h,k)+1)))%P for k in (h+1,h+2)]
        assert rem==[ev(R0,q0),ev(R1,q0)],(n,q0,rem)
    u=cert['raw_bezout_u_coefficients_ascending'];v=cert['raw_bezout_v_coefficients_ascending']
    out=[0]*max(len(u)+len(R0)-1,len(v)+len(R1)-1)
    for aa,bb in [(u,R0),(v,R1)]:
        for i,x in enumerate(aa):
            for j,y in enumerate(bb):out[i+j]=(out[i+j]+x*y)%P
    assert out[0]==1 and all(x==0 for x in out[1:])
    r={'n':n,'sigma':f'{num}/{den}','prime':P,'shape_values':bound+1,
       'obstruction_degree_bound':bound,'leading_discriminant':C,
       'Sylvester_reconstruction':True,'Bezout_identity':True,
       'seconds':round(time.monotonic()-start,3)}
    results.append(r);print(json.dumps(r),flush=True)
Path(__file__).with_name('hahn_elementary_replay.json').write_text(json.dumps(results,indent=2)+'\n')
