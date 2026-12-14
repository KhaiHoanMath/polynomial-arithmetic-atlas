#!/usr/bin/env python3
"""Exact identities, graph ranks, and all root actions of the V4 family."""
import hashlib,json,pathlib,sys
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'krawtchouk'))
from verify_krawtchouk_conic import disc

def action(n,bs,last,c):
    aa=[(bs[j]+bs[j+1]+c)%2 for j in range(n-1)]+[last]
    return Permutation([4*j+(k^(aa[j]+2*bs[j])) for j in range(n) for k in range(4)])

def rank2(rows):
    piv={}
    for r in rows:
        while r:
            b=r.bit_length()-1
            if b in piv:r^=piv[b]
            else:piv[b]=r;break
    return len(piv)

def main():
    x,z,q,D,T=S.symbols('x z q D T')
    U=q*q*(x**4+1)+2*q*(q+2)*x*x
    V=x**4+2*(2*q+1)*x*x+1
    raw=x*x+x**-2
    assert S.cancel(U/V-(q*q*raw+2*q*(q+2))/(raw+2*(2*q+1)))==0
    assert S.factor(S.discriminant(U-z*V,x))==(64*q*(q+1)*(z-1)*(z-q)*(z-q*q))**2
    r=-4*q*(z-1)/(z-q*q);h=-4*(q+1)*(z-q)/(z-q*q)
    assert S.cancel(r-h-4)==0
    assert S.cancel((U-z*V)/(q*q-z)-(x**4-(r+h)*x*x/2+1))==0
    cycle=S.cancel(h.subs(z,D*T)*h.subs(z,D*q*T)/r.subs(z,D*T))
    assert cycle==-4*(q+1)**2/q or S.cancel(cycle+4*(q+1)**2/q)==0
    ranks=[]
    for n in range(1,13):
        vertices=list(range(1-n,3));ix={k:i for i,k in enumerate(vertices)}
        cols=[]
        for j in range(n):
            cols.extend([(1<<ix[-j])^(1<<ix[2-j]),
                         (1<<ix[1-j])^(1<<ix[2-j])])
        assert rank2(cols)==n+1
        for j in range(n-1): assert cols[2*j]^cols[2*j+1]^cols[2*(j+1)+1]==0
        ranks.append(dict(n=n,vertices=n+2,edges=2*n,rank=n+1,cycles=n-1))
    cases=[]
    for qv in (S.Rational(2),S.Rational(-4),S.Rational(-2),S.Rational(9,4),S.Rational(-9,4)):
        for n in range(1,7):
            gens=[]
            for j in range(n):
                bs=[0]*n;bs[j]=1;gens.append(action(n,bs,0,0))
            gens.append(action(n,[0]*n,1,0))
            geo=PermutationGroup(gens);constant=1 if n==1 or disc(-qv)==1 else 2
            arith=PermutationGroup(gens+([action(n,[0]*n,0,1)] if constant==2 else []))
            assert geo.order()==2**(n+1) and arith.order()==2**(n+1)*constant
            assert sorted(map(len,geo.orbits()))==[4]*n
            assert sorted(map(len,arith.orbits()))==[4]*n
            for j in range(n):
                local=PermutationGroup([Permutation([p(4*j+k)-4*j for k in range(4)]) for p in arith.generators])
                assert local.order()==4
            assert geo.is_abelian and arith.is_abelian
            cases.append(dict(q=str(qv),n=n,geometric_order=int(geo.order()),
                              arithmetic_order=int(arith.order()),constant_degree=constant))
    result=dict(status='pass',symbolic_identities=5,graph_ranks=ranks,permutation_cases=cases,
                source_sha256=hashlib.sha256((HERE/'klein_four_overlap_family.tex').read_bytes()).hexdigest(),
                script_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest())
    (HERE/'verify_klein_four_overlap.json').write_text(json.dumps(result,indent=2))
    print('PASS',len(ranks),'graph ranks;',len(cases),'joint actions and all factor groups')
if __name__=='__main__':main()
