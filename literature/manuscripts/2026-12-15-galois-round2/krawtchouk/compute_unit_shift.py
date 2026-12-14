#!/usr/bin/env python3
"""Exact arithmetic: python compute_unit_shift.py N d [output.json]."""
import hashlib,json,pathlib,sys
import sympy as S
from sympy import QQ
from sympy.polys.numberfields import primitive_element
from sympy.combinatorics import PermutationGroup
from verify_krawtchouk_conic import disc,units,char,p4
HERE=pathlib.Path(__file__).resolve().parent

def compute(N,d):
    if N<2 or d<1: raise ValueError('Require N>=2, d>=1.')
    x,T=S.symbols('x T'); z=S.exp(2*S.pi*S.I/d); b=S.sqrt(1-N)
    minimal,coef=primitive_element([z,b],x)
    theta=sum(c*v for c,v in zip(coef,[z,b])); F=QQ.algebraic_field(theta)
    zF=F.from_sympy(z); bF=F.from_sympy(b); kap=(bF-F.one)/(bF+F.one)
    poly=S.Poly.from_dict({(d,):F.one,(0,):-kap},T,domain=F)
    _,factors=poly.factor_list()
    factor=min((q for q,mult in factors),key=lambda q:(S.count_ops(q.as_expr()),str(q.as_expr())))
    e=factor.degree(); g=d//e
    assert d%e==0 and all(q.degree()==e and mult==1 for q,mult in factors)
    cs=factor.rep.to_list(); lam=-cs[-1]
    assert cs[0]==F.one and all(c==F.zero for c in cs[1:-1]) and lam**g==kap
    degree=F.ext.minpoly.degree(); contained=d%abs(disc(1-N))==0
    assert degree==int(S.totient(d))*(1 if contained else 2)
    def act(value,u,delta):
        image=F.convert(coef[0])*zF**u+F.convert(coef[1]*delta)*bF
        ans=F.zero
        for c in value.to_list(): ans=ans*image+F.convert(c)
        return ans
    autos=[]
    for u in units(d):
        for delta in (1,-1):
            if contained and delta!=char(1-N,u): continue
            val=act(lam,u,delta)/(lam**delta)
            nu=next(j for j in range(g) if (zF**e)**j==val)
            autos.append(dict(u=u,delta=delta,nu=nu,eta_phases=list(range(nu,d,g))))
    assert len(autos)==degree
    gens=[p4(d,w=(1,0,0,1)),p4(d,w=(0,1,0,1)),p4(d,w=(0,0,1,-1)),p4(d,swap=True)]
    geo=PermutationGroup(gens)
    extra=[p4(d,w=(g,0,0,0))]+[p4(d,u=a['u'],de=a['delta'],w=(a['nu'],0,0,0)) for a in autos]
    arith=PermutationGroup(gens+extra)
    assert geo.order()==2*d**3 and arith.order()==2*d**3*e*degree
    assert sorted(map(len,geo.orbits()))==[2*d,2*d] and arith.is_transitive()
    return dict(N=N,d=d,base_field_degree=degree,primitive_element=str(theta),
        base_minimal_polynomial=str(minimal),binomial_factor=str(factor.as_expr()),
        e=e,g=g,lambda_value=str(F.to_sympy(lam)),constant_degree=e*degree,
        geometric_order=2*d**3,arithmetic_order=2*d**3*e*degree,
        constant_automorphisms=autos,permutation_check='pass',
        root_action='(epsilon,i,j) -> (delta*epsilon,pi(i),u*j+w[epsilon,i])',
        congruence='w[+,1]+w[+,2]-w[-,1]-w[-,2] = nu (mod g)')

if __name__=='__main__':
    result=compute(int(sys.argv[1]),int(sys.argv[2]))
    result['script_sha256']=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    result['source_sha256']=hashlib.sha256((HERE/'krawtchouk_unit_shift_effective.tex').read_bytes()).hexdigest()
    out=json.dumps(result,indent=2)
    if len(sys.argv)>3:pathlib.Path(sys.argv[3]).write_text(out+'\n')
    print(out)
