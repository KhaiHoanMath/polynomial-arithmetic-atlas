#!/usr/bin/env python3
"""Exact finite diagnostics; the all-level proof is in the companion note."""
from pathlib import Path
from math import gcd
import json
import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup

ROOT = Path(__file__).resolve().parent
X=s.Symbol('X')
P,Q=X,s.Integer(1)
As,Cs=[1],[1]
for j in range(10):
    As.append(As[-1]**2+Cs[-1]**2)
    Cs.append(As[-2]*Cs[-1])
for j in range(1,11):
    assert gcd(As[j],Cs[j])==1
    assert Cs[j]==s.prod(As[1:j])
    for i in range(1,j): assert gcd(As[i],As[j])==1
    if j>=2: assert As[j]%8==5

records={'critical_sequence_checks':10,'polynomials':[],
         'explicit_groups':[],'small_actual_galois_groups':[]}
polys=[]
for r in range(8):
    f=s.Poly(P-Q,X)
    polys.append(f)
    assert f.degree()==2**r
    if r:
        via_inverse=s.Poly(s.cancel(X**(2**(r-1))*polys[r-1].as_expr().subs(X,X-1/X)),X)
        assert via_inverse==f
        assert s.expand((P-Q).subs(X,-X)-(P+Q))==0
    assert s.expand((P-Q)*(P+Q)-(P**2-Q**2))==0
    assert s.simplify(f.eval(2*s.I)*f.eval(-2*s.I))==As[r+2]
    mod2=s.Poly(f,X,modulus=2)
    assert s.gcd(mod2,mod2.diff()).degree()==0
    assert mod2.is_irreducible
    row={'r':r,'degree':2**r,'irreducible_mod_2':True,'critical_norm':str(As[r+2])}
    if 1<=r<=4:
        disc=f.discriminant()
        expected=s.prod(As[j+1]**(2**(r-j)) for j in range(1,r+1))
        assert disc==expected and int(disc)%2==1
        row['discriminant']=str(disc)
    records['polynomials'].append(row)
    P,Q=s.expand(P**2-Q**2),s.expand(P*Q)


def tree_generators(r):
    n=2**r
    ans=[]
    for height in range(1,r+1):
        size=2**height
        half=size//2
        for block in range(0,n,size):
            g=list(range(n))
            for j in range(block,block+half):
                g[j]=j+half
                g[j+half]=j
            ans.append(g)
    return ans


def full_group(r,d):
    n=2**r
    ans=[]
    def perm(sig,u,v):
        return Permutation([sig[i]*d+(u*j+v[i])%d for i in range(n) for j in range(d)])
    ident=list(range(n))
    for sig in tree_generators(r): ans.append(perm(sig,1,[0]*n))
    for i in range(0,n,2):
        v=[0]*n
        v[i],v[i+1]=1,-1
        ans.append(perm(ident,1,v))
    units=[]
    if d>=2: units.append(2*d-1)
    if d>=4: units.append(5)
    for u in units:
        v=[0]*n
        for i in range(0,n,2): v[i]=(u-1)//2
        ans.append(perm(ident,u,v))
    return PermutationGroup(ans)

for r in range(1,5):
    for d in (1,2,4,8,16):
        G=full_group(r,d)
        expected=2**(2**r-1)*d**(2**(r-1))*int(s.totient(2*d))
        assert G.order()==expected
        assert G.is_transitive()
        records['explicit_groups'].append({'r':r,'d':d,'degree':2**r*d,
                                           'order':str(expected),'transitive':True})

for r,d in ((1,1),(1,2),(1,3),(2,1)):
    f=s.Poly(polys[r].as_expr().subs(X,X**d),X)
    G,_=s.polys.numberfields.galois_group(f)
    expected=2**(2**r-1)*d**(2**(r-1))*int(s.totient(2*d))
    assert G.order()==expected
    records['small_actual_galois_groups'].append({'r':r,'d':d,'order':int(G.order())})

# All-power fiber products and odd-power diagnostics.
def squarefree_part(a):
    return int(s.prod(p for p,e in s.factorint(a).items() if e%2))

def level_character(g,r,j):
    block=2**(r-j)
    return Permutation([g(i*block)//block for i in range(2**j)]).signature()

def unit_generators(modulus):
    subgroup={1%modulus}; result=[]
    for u in range(1,modulus):
        if gcd(u,modulus)!=1 or u in subgroup: continue
        result.append(u)
        subgroup.update({a*pow(u,j,modulus)%modulus for a in list(subgroup)
                         for j in range(int(s.totient(modulus)))})
    assert len(subgroup)==s.totient(modulus)
    return result

def arbitrary_power_group(r,d):
    n=2**r
    W=PermutationGroup([Permutation(g) for g in tree_generators(r)])
    allsig=list(W.generate_schreier_sims())
    Ds=[squarefree_part(As[j+1]) for j in range(1,r+1)]
    selected=[j for j,D in enumerate(Ds,1) if d%D==0]
    kernel=[g for g in allsig if all(level_character(g,r,j)==1 for j in selected)]
    assert len(kernel)==W.order()//(2**len(selected))
    small=PermutationGroup([Permutation(list(range(n)))])
    kernelgens=[]
    for g in kernel:
        if not small.contains(g):
            kernelgens.append(g); small=PermutationGroup(kernelgens)
    assert small.order()==len(kernel)
    def perm(sig,u,v):
        return Permutation([int(sig(i))*d+(u*j+v[i])%d for i in range(n) for j in range(d)])
    ident=Permutation(list(range(n)))
    generators=[perm(g,1,[0]*n) for g in kernelgens]
    for i in range(0,n,2):
        v=[0]*n;v[i]=1;v[i+1]=-1
        generators.append(perm(ident,1,v))
    for u in unit_generators(2*d):
        desired={j:int(s.kronecker_symbol(Ds[j-1],u)) for j in selected}
        sig=next(g for g in allsig if all(level_character(g,r,j)==desired[j] for j in selected))
        v=[0]*n
        for i in range(0,n,2):v[i]=(u-1)//2
        generators.append(perm(sig,u,v))
    G=PermutationGroup(generators)
    expected=int(W.order()*s.totient(2*d)*d**(n//2)//(2**len(selected)))
    assert G.order()==expected and G.is_transitive()
    return {'r':r,'d':d,'degree':n*d,'order':str(expected),
            'intersection_discriminants':[Ds[j-1] for j in selected], 'transitive':True}

records['all_power_groups']=[arbitrary_power_group(r,d) for r,d in
    ((1,3),(1,5),(1,6),(1,10),(1,15),(2,3),(2,5),(2,10),(2,29),
     (2,58),(2,145),(3,3),(3,5),(3,15))]

Z,w=s.symbols('Z w')
Dickson=[s.Integer(2),Z]
for n in range(2,30):Dickson.append(s.expand(Z*Dickson[-1]+Dickson[-2]))
records['dickson_identities']=[]
for p in (3,5,7,11,13,17,19,23,29):
    poly=s.Poly(Dickson[p],Z)
    explicit=sum(s.Rational(p,p-j)*s.binomial(p-j,j)*Z**(p-2*j) for j in range((p-1)//2+1))
    assert s.expand(poly.as_expr()-explicit)==0
    assert poly.coeff_monomial(Z)==p
    assert all(e[0]%2==1 and c>0 for e,c in poly.terms())
    assert s.cancel(poly.as_expr().subs(Z,w-1/w)-(w**p-w**(-p)))==0
    records['dickson_identities'].append(p)

records['cyclotomic_gauss_sums']=[]
for discriminant,d in ((5,5),(5,10),(29,29),(5,145),(29,145),(145,145)):
    m=2*d
    modulus=s.Poly(s.cyclotomic_poly(m,X),X)
    gauss=s.Poly(sum(int(s.kronecker_symbol(discriminant,a))*X**((m//discriminant)*a)
                     for a in range(discriminant)),X).rem(modulus)
    assert (gauss*gauss-s.Poly(discriminant,X)).rem(modulus).is_zero
    records['cyclotomic_gauss_sums'].append({'D':discriminant,'d':d,'square_verified':True})


cocycles=0
for d in (1,2,4,8,16,32):
    units=[u for u in range(1,2*d) if gcd(u,2*d)==1]
    for u in units:
        for v in units:
            assert (((u*v-1)//2)-((u-1)//2)-u*((v-1)//2))%d==0
            cocycles+=1
records['cyclotomic_cocycle_identities']=cocycles
records['scope']='Exact finite diagnostics only; arbitrary heights and every positive input exponent follow from the complete proof.'
records['status']='all checks passed'
(ROOT/'binomial_unit_checks.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in records.items()},indent=2))
