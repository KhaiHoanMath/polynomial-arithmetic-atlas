#!/usr/bin/env python3
"""Independent exact audit of the q=-1 joint alternative q-Charlier theorem."""
from collections import Counter, deque
from itertools import product
from math import gcd
from pathlib import Path
import hashlib, json, time
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

BASE=Path(__file__).resolve().parent
SOURCE=BASE.parent/'tutte'/'alternative_q_charlier_minus_one_joint.tex'
start=time.monotonic(); counts=Counter(); examples=[]
def check(ok,name,detail=None):
    assert ok,(name,detail)
    counts[name]+=1

v,A=S.symbols('v A', nonzero=True)
a=(v*v-1)/(v*v+1); z=(v*v+1)/(2*v)
alpha0=(v-1)**2/(2*A*v)
alpha1=-(v+1)**2/(2*A*v)
r=(v*v-1)/(2*A)
check(S.cancel(z*z*(1-a*a)-1)==0,'conic_identity')
check(S.cancel(alpha0-(z-1)/A)==0,'first_radical_identity')
check(S.cancel(alpha1-(-z-1)/A)==0,'second_radical_identity')
check(S.cancel(r-a/(A*(1-a)))==0,'residual_radical_identity')
check(S.cancel(alpha0*alpha1+a*a*z*z/(A*A))==0,'ordinary_norm_identity')
check(S.cancel(alpha0/alpha1+((v-1)/(v+1))**2)==0,'quartic_ratio_identity')
check(S.cancel(S.I*(v*v-1)/r)==2*S.I*A,'extra_constant_identity')
check(S.cancel(((1+a)/(2*A*(1-a)))/(z*z)-(1+a)**2/(2*A))==0,
      'half_shift_constant_identity')
M=S.Matrix([[2,0,1],[0,2,1],[-1,-1,0]])
SN=smith_normal_form(M,domain=S.ZZ)
check([abs(int(SN[j,j])) for j in range(3)]==[1,1,4],'smith_form')
for d in range(1,65):
    solutions=[]
    for x in range(d):
        for y in range(d):
            if (x+y)%d:
                continue
            k=2*x%d
            if (2*y-k)%d==0:
                solutions.append((x,y,k))
    possible={k for x,y,k in solutions}
    check(possible==({0,d//2} if d%4==0 else {0}),
          'exact_intersection_residue_classes',d)
    kernel=[(x,y,k) for x,y,k in product(range(d),repeat=3)
            if (2*x+k)%d==0 and (2*y+k)%d==0 and (x+y)%d==0]
    check(len(kernel)==gcd(d,4),'exact_smith_modular_kernel',d)
    intersection=gcd(d,4)//gcd(d,2)
    check((2*d*d//gcd(d,2))*d//(2*d**3//gcd(d,4))==intersection,
          'factor_degree_intersection',d)

def perm(d,u,v0,v1,b,w):
    return tuple(((j+b)%2)*d+(u*r+(v0,v1)[j])%d
                 for j in range(2) for r in range(d))+tuple(2*d+(u*r+w)%d for r in range(d))
def compose(p,q):
    return tuple(p[q[i]] for i in range(len(p)))
def validate_group(target,generators,label):
    degree=len(next(iter(target)))
    identity=tuple(range(degree))
    seen={identity}; todo=deque([identity])
    check(identity in target,'permutation_identity',label)
    while todo:
        p=todo.popleft()
        for q in generators:
            pq=compose(p,q)
            check(pq in target,'exact_generator_closure',label)
            if pq not in seen:
                seen.add(pq); todo.append(pq)
    check(seen==target,'full_generated_permutation_group',label)

def units(d):
    return [u for u in range(d) if gcd(u,d)==1]
def sqrt_signs(d,u,Avalue):
    if Avalue==1:
        return [0]
    if Avalue==2 and d%8==0:
        return [0 if u%8 in (1,7) else 1]
    if Avalue==3 and d%12==0:
        return [0 if u%12 in (1,11) else 1]
    return [0,1]

for d in (4,8,12):
    for Avalue in (1,2,3):
        constant_actions=[(u,(0 if u%4==1 else 3)+2*sign)
                          for u in units(d) for sign in sqrt_signs(d,u,Avalue)]
        group=set(); generators=[]
        for u,m in constant_actions:
            generators.append(perm(d,u,m%d,0,0,0))
            for b,w,v1,k in product(range(2),range(d),range(d),range(d//4)):
                v0=(m+v1-b+2*w+4*k)%d
                group.add(perm(d,u,v0,v1,b,w))
        generators.extend([perm(d,1,4%d,0,0,0),perm(d,1,1,1,0,0),
                           perm(d,1,2,0,0,1),perm(d,1,(-1)%d,0,1,0)])
        geometric_order=d**3//2
        expected=geometric_order*len(constant_actions)
        check(len(group)==expected,'quartic_character_arithmetic_order',(d,Avalue))
        validate_group(group,generators,('B=1',d,Avalue))
        geo={perm(d,1,(v1-b+2*w+4*k)%d,v1,b,w)
             for b,w,v1,k in product(range(2),range(d),range(d),range(d//4))}
        check(len(geo)==geometric_order and geo<=group,'quartic_character_geometric_kernel',(d,Avalue))
        # This tests the subtle character square for each allowed phase tuple.
        for u,m in constant_actions:
            for b,w,v1,k in product(range(2),range(d),range(d),range(d//4)):
                v0=(m+v1-b+2*w+4*k)%d
                check((v0+v1-b)%2==((u-1)//2)%2,
                      'quartic_character_implies_ordinary_parity',(d,Avalue,u,m))
        examples.append({'B':1,'d':d,'A':Avalue,'geometric_order':geometric_order,
                         'constant_degree':len(constant_actions),'arithmetic_order':len(group)})

for d in (2,4,6,8):
    for Avalue in (1,2):
        # sqrt(2A) is sqrt(2) for A=1 and rational for A=2.
        constants=[(u,sign) for u in units(d)
                   for sign in (sqrt_signs(d,u,2) if Avalue==1 else [0])]
        group={perm(d,u,v0,v1,b,w)
               for u,sign in constants
               for v0,v1,b,w in product(range(d),range(d),range(2),range(d))
               if (w-b)%2==sign}
        generators=[perm(d,u,0,0,0,sign) for u,sign in constants]
        generators.extend([perm(d,1,1,0,0,0),perm(d,1,0,1,0,0),
                           perm(d,1,0,0,0,2%d),perm(d,1,0,0,1,1)])
        check(len(group)==d**3*len(constants),'half_character_arithmetic_order',(d,Avalue))
        validate_group(group,generators,('B=1/2',d,Avalue))
        examples.append({'B':'1/2','d':d,'A':Avalue,'geometric_order':d**3,
                         'constant_degree':len(constants),'arithmetic_order':len(group)})

for d in (2,4,6,8,10):
    N=S.ilcm(d,4)
    constant_actions=[(u%d,((u-1)//2)%2) for u in units(int(N))]
    group={perm(d,u,v0,v1,b,w)
           for u,sign in constant_actions
           for v0,v1,b,w in product(range(d),range(d),range(2),range(d))
           if (v0+v1-b)%2==sign}
    generators=[perm(d,u,sign,0,0,0) for u,sign in constant_actions]
    generators.extend([perm(d,1,2%d,0,0,0),perm(d,1,1,1,0,0),
                       perm(d,1,1,0,1,0),perm(d,1,0,0,0,1)])
    check(len(group)==d**3*len(constant_actions),'ordinary_character_arithmetic_order',d)
    validate_group(group,generators,('B=-1',d))

# Direct representative factor irreducibility after every checked parameter power.
x,t=S.symbols('x t')
for d in range(1,7):
    for s in range(1,7):
        for B in (S.Integer(-1),S.Integer(0),S.Rational(1,2),S.Integer(1),S.Integer(2)):
            a=2*t**s; Y=3*x**d+B
            for P,degree in (((1-a*a)*Y*Y-1,2*d),(1-(1-a)*Y,d)):
                _,fac=S.factor_list(S.Poly(P,x,domain=S.QQ.frac_field(t)))
                check(len(fac)==1 and fac[0][1]==1 and fac[0][0].degree()==degree,
                      'direct_power_basechange_irreducibility',(d,s,B,degree))

result={'status':'PASS','counts':dict(counts),'total_checks':sum(counts.values()),
        'examples':examples,'runtime_seconds':round(time.monotonic()-start,3),
        'reviewed_source':str(SOURCE),'reviewed_source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'scope':'Independent exact finite checks of constants, intersections and arithmetic permutations; manuscript proves the infinite ranges.'}
(BASE/'audit_alternative_q_charlier.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='examples'},indent=2))
