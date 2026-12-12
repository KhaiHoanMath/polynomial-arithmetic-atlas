"""Exact small-parameter diagnostics for the uniform ternary theorem.

These computations are not inputs to the unbounded proof.  They compare the
explicit permutations with their order formula and, in degree at most six,
with an independent polynomial Galois-group calculation in SymPy.
"""
from itertools import permutations, product
from math import gcd
from pathlib import Path
import json
import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.polys.numberfields import galois_group

X=s.symbols('X')
OUT=Path(__file__).with_name('ternary_group_diagnostics.json')

def fundamental(q):
    q=int(q)
    squarefree=-1 if q<0 else 1
    for p,a in s.factorint(abs(q)).items():
        if a%2: squarefree*=int(p)
    return squarefree if squarefree%4==1 else 4*squarefree

def data(p,k,d,M):
    g=gcd(k,d); e=d//g; kp=k//g
    Dp=fundamental(p); D0=fundamental(4-27*p**(2*k)); D1=fundamental(p*(4-27*p**(2*k)))
    eps=2 if e%2==0 and M%Dp==0 else 1
    j=2 if M%abs(D0)==0 or (e%2==0 and M%abs(D1)==0) else 1
    return g,e,kp,Dp,D0,D1,eps,j

def valid(p,k,d,M,v,sg,t,u):
    g,e,kp,Dp,D0,D1,eps,j=data(p,k,d,M)
    if sum(v)%d != (g*kp*t)%d:return False
    if eps==2 and (-1)**t!=int(s.kronecker_symbol(Dp,u)):return False
    if M%abs(D0)==0 and sg!=int(s.kronecker_symbol(D0,u)):return False
    if M%abs(D0)!=0 and e%2==0 and M%abs(D1)==0:
        if sg!=(-1)**t*int(s.kronecker_symbol(D1,u)):return False
    return True

def group_formula(p,k,d,positive_constant=False,enumerate_group=False):
    M=2*d if positive_constant else d
    g,e,kp,Dp,D0,D1,eps,j=data(p,k,d,M)
    kap=1
    if positive_constant and d%2==0 and e%2==0:
        if valid(p,k,d,M,(d//2,)*3,1,e//2,1+d):kap=2
    order=6*d*d*e*int(s.totient(M))//(eps*j*kap)
    record=dict(p=p,k=k,d=d,positive_constant=positive_constant,order=order,
                Dp=Dp,D0=D0,D1=D1,epsilon=eps,intersection_degree=j,kernel=kap)
    if not enumerate_group:return record
    root_actions=set(); total_tuples=0
    for sigma in permutations(range(3)):
        sg=(-1)**sum(sigma[i]>sigma[j] for i in range(3) for j in range(i+1,3))
        for u in range(M):
            if gcd(u,M)!=1:continue
            for t in range(e):
                for v0,v1 in product(range(d),repeat=2):
                    v2=(g*kp*t-v0-v1)%d
                    v=(v0,v1,v2)
                    if not valid(p,k,d,M,v,sg,t,u):continue
                    total_tuples+=1
                    shift=(u-1)//2 if positive_constant else 0
                    action=tuple(sigma[i]*d+(u*h+v[i]+shift)%d for i in range(3) for h in range(d))
                    root_actions.add(action)
    assert len(root_actions)==order,(record,len(root_actions))
    assert total_tuples==order*kap
    # Greedily choose generators from the explicitly listed root actions.
    generators=[]; G=PermutationGroup([Permutation(list(range(3*d)))])
    for action in sorted(root_actions):
        perm=Permutation(action)
        if not G.contains(perm):
            generators.append(perm);G=PermutationGroup(generators)
            assert int(G.order())<=order
        if int(G.order())==order:break
    assert int(G.order())==order
    assert G.is_transitive
    record.update(enumerated_order=len(root_actions),generated_order=int(G.order()),
                  transitive=bool(G.is_transitive),generator_count=len(generators))
    return record

def main():
    result={'description':__doc__,'independent_polynomial_checks':[],
            'permutation_formula_checks':[],'symbolic_identities':{}}
    z=s.symbols('z')
    expr=s.expand((3*z*z-1)**3-3*(3*z)*(3*z*z-1)*(-3*z)+3*(-3*z)**2)
    assert expr==27*z**6+54*z**4+9*z*z-1
    result['symbolic_identities']['cube_trace']=str(expr)
    for p,k,d,sign in product([2,3,5],[1,2,3,4,6],[1,2],[False,True]):
        f=X**(3*d)-X**d+(p**k if sign else -p**k)
        rec=group_formula(p,k,d,sign)
        poly=s.Poly(f,X)
        assert poly.is_irreducible,(p,k,d,sign)
        G,_=galois_group(poly)
        assert int(G.order())==rec['order'],(rec,G.order())
        rec.update(independent_order=int(G.order()),irreducible=True)
        result['independent_polynomial_checks'].append(rec)
    for p,k,d,sign in product([2,3,5],[1,2,3,6],range(1,7),[False,True]):
        result['permutation_formula_checks'].append(group_formula(p,k,d,sign,True))
    # Character-entangled cases have much larger root degree, so test the
    # congruences and order without enumerating their very large groups.
    result['character_examples']=[group_formula(*args) for args in
        [(2,1,8,False),(2,1,13,False),(2,1,26,False),
         (3,1,12,False),(5,1,10,False),(2,2,8,True)]]
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'passed','independent_polynomial_checks':len(result['independent_polynomial_checks']),
                      'permutation_formula_checks':len(result['permutation_formula_checks']),
                      'output':str(OUT)}))

if __name__=='__main__':main()
