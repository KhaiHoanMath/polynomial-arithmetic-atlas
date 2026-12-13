#!/usr/bin/env python3
"""Exact matrix certificates for the formulas proved in affine_coxeter.html."""
from __future__ import annotations
import itertools
import json
import os
import warnings
from pathlib import Path
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
import sympy as sp

warnings.filterwarnings('ignore', category=sp.utilities.exceptions.SymPyDeprecationWarning)
X,Y,u=sp.symbols('X Y u')
records=[]

def cartan(N, edges):
    C=2*sp.eye(N)
    for i,j,b in edges:
        C[i,j]=-b
        C[j,i]=-1
    return C

def coxeter(C, order=None):
    N=C.rows
    if order is None: order=range(N)
    M=sp.eye(N)
    for i in order:
        S=sp.eye(N)
        for j in range(N): S[i,j]-=C[i,j]
        M=M*S
    return M

def V(j):
    return sp.chebyshevu(j,Y/2) if j>=0 else sp.Integer(0)

def check(name,C,expected,adj_expected=None,M=None):
    f=sp.expand(coxeter(C).charpoly(X).as_expr())
    assert sp.expand(f-expected)==0, (name,'Coxeter')
    U=sp.eye(C.rows);L=sp.eye(C.rows)
    for i in range(C.rows):
        for j in range(C.rows):
            if i<j:U[i,j]=C[i,j]
            elif i>j:L[i,j]=C[i,j]
    assert U*coxeter(C)==-L, (name,'triangular reflection identity')
    if adj_expected is not None:
        a=(2*sp.eye(C.rows)-C).charpoly(Y).as_expr()
        assert sp.expand(a-adj_expected)==0, (name,'adjacency')
        assert sp.expand(sp.cancel(u**C.rows*a.subs(Y,u+1/u))-f.subs(X,u**2))==0
    records.append({'type':name,'degree':C.rows,'factorization_Q':str(sp.factor(f)),
                    'conductor':M,'galois_order_Q':int(sp.totient(M)) if M else None})
    return f

for n in range(3,13):
    e=[(0,2,1),(1,2,1)]+[(i,i+1,1 if i<n-1 else 2) for i in range(2,n)]
    check(f'B{n}_affine',cartan(n+1,e),(X**(n-1)-1)*(X**2-1),
          Y*(Y**2-4)*V(n-2),int(sp.ilcm(n-1,2)))
for n in range(2,13):
    e=[(i,i+1,2 if i in [0,n-1] else 1) for i in range(n)]
    check(f'C{n}_affine',cartan(n+1,e),(X**n-1)*(X-1),
          (Y**2-4)*V(n-1),n)
for n in range(4,13):
    e=[(0,2,1),(1,2,1)]+[(i,i+1,1) for i in range(2,n-2)]
    e += [(n-2,n-1,1),(n-2,n,1)]
    check(f'D{n}_affine',cartan(n+1,e),(X**(n-2)-1)*(X-1)*(X+1)**2,
          Y**2*(Y**2-4)*V(n-3),int(sp.ilcm(n-2,2)))

def star(arms):
    edges=[];n=1
    for a in arms:
        last=0
        for _ in range(a):
            edges.append((last,n,1));last=n;n+=1
    return cartan(n,edges)
phi=lambda n:sp.cyclotomic_poly(n,X)
exceptional=[
 ('E6_affine',star([2,2,2]),phi(1)**2*phi(2)*phi(3)**2,
  Y*(Y**2-1)**2*(Y**2-4),6),
 ('E7_affine',star([1,3,3]),phi(1)**2*phi(2)**2*phi(3)*phi(4),
  Y**2*(Y**2-1)*(Y**2-2)*(Y**2-4),12),
 ('E8_affine',star([1,2,5]),phi(1)**2*phi(2)*phi(3)*phi(5),
  Y*(Y**2-1)*(Y**2-4)*(Y**4-3*Y**2+1),30),
 ('F4_affine',cartan(5,[(0,1,1),(1,2,2),(2,3,1),(3,4,1)]),
  phi(1)**2*phi(2)*phi(3),Y*(Y**2-1)*(Y**2-4),6),
 ('G2_affine',cartan(3,[(0,1,1),(1,2,3)]),phi(1)**2*phi(2),
  Y*(Y**2-4),2)]
exceptional_f={}
for args in exceptional:exceptional_f[args[0]]=check(*args)

assert sp.expand(exceptional_f['E7_affine']-(X**8+X**7-X**5-2*X**4-X**3+X+1))==0
assert sp.degree(phi(1)**2*phi(2)**2*phi(3)*phi(4)**2,X)==10

def permutation_cycles(N,order):
    p=list(range(N))
    for i in reversed(order):
        a=i;b=(i+1)%N
        p=[b if v==a else a if v==b else v for v in p]
    seen=set();lengths=[]
    for a in range(N):
        if a in seen:continue
        b=a;length=0
        while b not in seen:
            seen.add(b);length+=1;b=p[b]
        lengths.append(length)
    return sorted(lengths)

a_count=0
for N in range(3,11):
    # Map alpha_i to e_i-e_{i+1} modulo N, so the Cartan graph is the cycle.
    C=cartan(N,[(i,(i+1)%N,1) for i in range(N)])
    for a in range(1,N):
        order=list(range(a))+list(range(N-1,a-1,-1))
        lengths=permutation_cycles(N,order)
        assert lengths==sorted([a,N-a])
        f=coxeter(C,order).charpoly(X).as_expr()
        assert sp.expand(f-(X**a-1)*(X**(N-a)-1))==0
        a_count+=1
for N in range(3,7):
    for order in itertools.permutations(range(N)):
        lengths=permutation_cycles(N,order)
        assert len(lengths)==2 and sum(lengths)==N
        a_count+=1
C=sp.Matrix([[2,-2],[-2,2]])
assert sp.expand(coxeter(C).charpoly(X).as_expr()-(X-1)**2)==0

# Twisted affine Cartan matrices: Jing--Misra Section 2, Kojima Section 2.2,
# and the E6^(2) diagram of Reeder--Levy--Yu--Gross Table 1.
twisted_f={}
twisted_models={}
def check_twisted(name,C,expected,adj_expected,M):
    result=check(name,C,expected,adj_expected,M)
    assert sp.expand(coxeter(C.T).charpoly(X).as_expr()-result)==0
    assert sp.expand(coxeter(C,list(reversed(range(C.rows)))).charpoly(X).as_expr()-result)==0
    twisted_f[name]=result
    twisted_models[name]=[list(map(int,C.row(i))) for i in range(C.rows)]

for n in range(3,10):
    e=[(0,2,1),(1,2,1)]+[(i,i+1,1 if i<n-1 else 2) for i in range(2,n)]
    check_twisted(f'A{2*n-1}_twist2',cartan(n+1,e),
                  (X**(n-1)-1)*(X**2-1),Y*(Y**2-4)*V(n-2),int(sp.ilcm(n-1,2)))
for n in range(2,10):
    C=cartan(n+1,[(i,i+1,1) for i in range(n)])
    C[0,1]=-2;C[n,n-1]=-2
    check_twisted(f'D{n+1}_twist2',C,(X**n-1)*(X-1),(Y**2-4)*V(n-1),n)
for n in range(1,10):
    if n==1:C=sp.Matrix([[2,-4],[-1,2]])
    else:
        C=cartan(n+1,[(i,i+1,1) for i in range(n)])
        C[0,1]=-2;C[n-1,n]=-2
    check_twisted(f'A{2*n}_twist2',C,(X**n-1)*(X-1),(Y**2-4)*V(n-1),n)
check_twisted('E6_twist2',cartan(5,[(0,1,1),(1,2,1),(2,3,2),(3,4,1)]),
              phi(1)**2*phi(2)*phi(3),Y*(Y**2-1)*(Y**2-4),6)
check_twisted('D4_twist3',cartan(3,[(0,1,1),(1,2,3)]),
              phi(1)**2*phi(2),Y*(Y**2-4),2)

modular=[]
for name in ['E6_affine','E7_affine','E8_affine']:
    f=exceptional_f[name]
    factors=sp.factor_list(f)[1]
    for p in [2,3,5]:
        reduced=sp.Poly(f,X,modulus=p)
        ff=sp.factor_list(reduced)[1]
        assert sp.prod(g.as_expr()**e for g,e in ff).as_poly(X,modulus=p)==reduced
        modular.append({'type':name,'p':p,'factors':[
            {'factor':str(g.as_expr()),'degree':g.degree(),'multiplicity':e}
            for g,e in ff]})

dest=Path(__file__).with_name('affine_coxeter_certificates.json')
dest.write_text(json.dumps({'matrix_checks':records,'affine_A_word_checks':a_count,
 'finite_characteristic_checks':modular,'twisted_Cartan_models':twisted_models,
 'source_correction':'E7 affine has Phi_4 once; the extra printed exponent would give degree 10.'},
 indent=2)+'\n')
print(f'PASS: {len(records)} tree matrices, {a_count} affine-A words, {len(modular)} characteristic reductions')
print(dest)
