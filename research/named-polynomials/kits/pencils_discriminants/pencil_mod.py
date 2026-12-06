"""Certify the S_d claim for every normalized quadratic coefficient H over C.
Run python3 normpencil_mod.py [d ...] using python-flint >=0.9.
A modular gcd certifies a characteristic-zero statement via the proven weighted
degree bounds on the exact resultants. No candidate H is specialized.
"""
from math import comb
import argparse
from flint import fmpz_mod_mpoly_ctx, fmpz_mod_poly_ctx, fmpz, nmod_mpoly_ctx
def certify(d, ell=65537):
    assert bool(fmpz(ell).is_prime()) and d%2==0 and 4<=d<ell
    q=d-1
    L=(3*q-1)//2
    # Integral discriminant coefficient polynomials can be reduced first.
    c = nmod_mpoly_ctx.get(['x','h','y'],ell,ordering='lex')
    x,h,y=c.gens()
    F=x**d+h*(y+sum(x**j for j in range(1,d)))
    D=F.discriminant('x')//(h**q)
    c2=nmod_mpoly_ctx.get(['a','b'],ell,ordering='lex')
    a,b=c2.gens()
    powers=[[c2.constant(1)]]
    for i in range(q):
        previous=powers[-1]
        new=[c2.constant(0) for _ in range(len(previous)+2)]
        for j,co in enumerate(previous):
            new[j]+=co
            new[j+1]+=co*a
            new[j+2]+=co*b
        powers.append(new)
    U=[c2.constant(0) for _ in range(2*L+1)]
    for (_,ph,py),coefficient in D.to_dict().items():
        for i,term in enumerate(powers[ph]):
            U[i+py]+=int(coefficient)*term
    u0=int(U[0].to_dict()[(0,0)])
    assert u0%ell
    U=[z*pow(u0,-1,ell) for z in U]
    V=[c2.constant(1)]
    for j in range(1,L+1):
        V.append((U[j]-sum((V[i]*V[j-i] for i in range(1,j)),c2.constant(0)))*pow(2,-1,ell))
    E={j:U[j]-sum((V[i]*V[j-i] for i in range(j-L,L+1)),c2.constant(0)) for j in range(L+1,L+4)}
    E0=E[L+1]
    indices=L+1,L+2,L+3
    actual=[]
    res=[]
    R=fmpz_mod_poly_ctx(ell)
    for j in indices[1:]:
        k=L+1
        assert E0.degrees()[1]==k//2 and E[j].degrees()[1]==j//2
        raw=E0.resultant(E[j],'b').to_dict()
        maxdeg=max(t[0] for t in raw)
        bd=k*(j//2)+j*(k//2)-2*(j//2)*(k//2)
        assert maxdeg==bd and all(mon[1]==0 for mon in raw)
        actual.append(maxdeg)
        res.append(R([int(raw.get((i,0),0)) for i in range(maxdeg+1)]))
    assert res[0].gcd(res[1]).degree()==0
    print(d,ell,L,*actual,'GCD=1, degree preserved',flush=True)
if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('degrees',type=int,nargs='*')
    arg.add_argument('--ell',type=int,default=65537)
    opt=arg.parse_args()
    for d in opt.degrees or [6,8,12,14,18,20]:
        certify(d,opt.ell)
