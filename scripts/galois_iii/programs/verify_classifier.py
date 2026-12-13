#!/usr/bin/env python3
"""Independent arithmetic diagnostics for the executable group formulas."""
from math import gcd
from sympy import factorint,Poly,Symbol
from sympy.polys.numberfields import galois_group
from flint import fmpz_poly
from classify_groups import (conductor_in_modulus,prime_leading_discriminant,
    prime_leading_coefficients,perron,jones5,carlitz3,carlitz4_primitive,prime_leading)

def fundamental(a):
    s=-1 if a<0 else 1
    for p,e in factorint(abs(a)).items():
        if e%2:s*=int(p)
    return s if s%4==1 else 4*s

checks=0
for a in range(-250,251):
    if not a:continue
    d=fundamental(a)
    for m in range(1,101):
        assert conductor_in_modulus(a,m)==(d if m%abs(d)==0 else None)
        checks+=1

for p in (3,5,7,11,13,17,19):
    for n in range(2,102):
        f=fmpz_poly(prime_leading_coefficients(n,p)[::-1])
        assert prime_leading_discriminant(n,p)==int(f.discriminant())

for b in range(2,201):
    if gcd(b,5)!=1:continue
    answer=jones5(b)
    if b%2==0:
        n=b+3;a=[0]*(n+1)
        for j,v in ((n,1),(n-2,1),(4,-1),(2,-1),(0,-1)):a[j]+=v
    else:
        n=(b+3)//2;a=[0]*(n+1)
        for j,v in ((n,1),(n-1,1),(2,-1),(1,-1),(0,-1)):a[j]+=v
    assert int(answer['tested_discriminant'])==int(fmpz_poly(a).discriminant())

x=Symbol('x')
for n in range(2,7):
    for a in (-5,-4,-3,3,4,5):
        for b in (-1,1):
            group,_=galois_group(Poly(x**n+a*x+b,x))
            assert group.order()==int(perron(n,a,b)['order'])

assert carlitz3(3,1,3,2)['geometric_order']=='6'
assert carlitz3(3,1,3,2)['arithmetic_order']=='12'
assert carlitz3(6,1,2,1)['geometric_order']=='96'
assert carlitz3(6,1,2,1)['arithmetic_order']=='192'
assert carlitz3(2,1,4,-1)['geometric_order']=='24'
assert carlitz3(2,1,4,-1)['arithmetic_order']=='48'
assert carlitz4_primitive(1,0,0,1)['geometric_order']=='2'
assert carlitz4_primitive(1,1,1,3)['constants']=='Q(sqrt(-3))'
assert prime_leading(2,3,6)['order']=='6'
assert prime_leading(3,3,2)['order']=='48'
assert prime_leading(4,3,2)['order']=='48'
print(f'PASS: {checks} quadratic-conductor checks; 700 prime-leading discriminants; '
      'Jones winding-five discriminants through b=200; '
      '60 independent small-degree Perron group computations; '
      'Carlitz and radical-action boundary examples.')
