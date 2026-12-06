"""Verify the factorization and permutation certificates for the named code examples.
Requires SymPy and python-flint; run with Python assertions enabled.
"""
from itertools import product
from math import gcd
import sympy as sp
from flint import nmod_poly

x=sp.symbols("x")
binary=1+759*x**8+2576*x**12+759*x**16+x**24
ternary=1+264*x**6+440*x**9+24*x**12
hexa=1+45*x**4+18*x**6
hb=x**4+506*x**2+1288*x+253
ht=x**3+132*x+110

def shape(f,p):
    a=list(reversed(sp.Poly(f,x).all_coeffs()))
    fac=nmod_poly([int(v) for v in a],p).factor()[1]
    assert all(e==1 for _,e in fac)
    return sorted(g.degree() for g,_ in fac)

for f,p,ds in [(binary,5,[3]*8),(binary,29,[4]*6),(ternary,7,[3]*4),
               (ternary,61,[2]*6),(hexa,11,[3,3]),(hexa,5,[2]*3),
               (hb,5,[4]),(hb,13,[1,3]),(ht,7,[3])]:
    assert shape(f,p)==ds
for f,q in [(binary,2),(ternary,3),(hexa,4)]:
    n=sp.degree(f,x)
    assert sp.cancel((1+(q-1)*x)**n*f.subs(x,(1-x)/(1+(q-1)*x))-q**(n//2)*f)==0
short_binary=1+506*x**8+1288*x**12+253*x**16
short_ternary=1+132*x**6+110*x**9
B23=1+253*x**7+506*x**8+1288*x**11+1288*x**12+506*x**15+253*x**16+x**23
T11=1+132*x**5+132*x**6+330*x**8+110*x**9+24*x**11
for f,g,n,q,h,base in [(short_binary,B23,23,2,4,hb),(short_ternary,T11,11,3,3,ht)]:
    A=1+(q-1)*x
    assert sp.cancel(A**n*f.subs(x,(1-x)/A)-f.subs(x,1)*g)==0
    assert sp.expand(f-x**sp.degree(f,x)*base.subs(x,x**(-h)))==0
assert sp.discriminant(hb,x)==-2**30*7**2*23**3
assert sp.discriminant(ht,x)==-2**2*3**9*11**2
assert gcd(int(sp.discriminant(hb,x)),11)==gcd(int(sp.discriminant(ht,x)),5)==1
for p in (2,3,5,7):
 for a in (1,2,3):
  for m in (2,3):
    q=p**a; A=q**m-1
    assert any(e%p for e in sp.factorint(A).values()) == ((q,m)!=(3,2))
print("All modular, MacWilliams, discriminant and simplex exception certificates passed.")

