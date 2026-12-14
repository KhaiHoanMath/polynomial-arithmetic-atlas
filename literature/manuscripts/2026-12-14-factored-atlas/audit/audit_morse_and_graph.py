#!/usr/bin/env python3
"""Independent targeted checks of the Morse and positive graph-constant proofs."""
from collections import Counter
from itertools import product
from math import gcd,prod
from pathlib import Path
import hashlib,json,time
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.numberfields import primitive_element

BASE=Path(__file__).resolve().parent
counts=Counter();start=time.monotonic();x,z,T=S.symbols('x z T')
def check(ok,name,context=None):
    assert ok,(name,context)
    counts[name]+=1

# Check the strengthening by the exact branch polynomial, without approximating roots.
for d in range(2,27):
    N=d-1
    for c in (S.Integer(-3),S.Rational(-1,4),S.Integer(0),S.Rational(1,4),S.Rational(1,7),S.Integer(3)):
        B=d**d*(z-c)**N-(-1)**N*N**N
        check((S.expand(B).subs(z,0)==0)==(d==2 and c==S.Rational(1,4)),
              'exact_zero_critical_value',(d,c))
        check(S.degree(S.gcd(B,S.diff(B,z)),z)==0,'simple_distinct_critical_values',(d,c))
        for ratio in (S.Integer(-3),S.Integer(-1),S.Rational(-1,2),S.Rational(1,2),S.Rational(11,10)):
            g=S.gcd(S.Poly(B,z),S.Poly(B.subs(z,ratio*z),z))
            expected=N if (d==2 and c==S.Rational(1,4)) or (c==0 and d%2==1 and ratio==-1) else 0
            check(g.degree()==expected,'rational_ratio_branch_gcd',(d,c,ratio))
    if d<=12:
        c=S.Rational(1,7);B=d**d*(z-c)**N-(-1)**N*N**N
        D=S.discriminant(x**d-x+c-z,x)
        check(S.expand(D-(-1)**(d*(d-1)//2+d-1)*B)==0,'independent_discriminant_formula',d)
for N in range(3,81):
    _,fac=S.factor_list(x**N-(N+1),x)
    check(min(S.degree(f,x) for f,m in fac)>=3,'pure_radical_minimal_degree',N)

def Dsquarefree(z):return z if z%4==1 else 4*z
def image(cols,d,p):
    ans={(0,)*p}
    for col in cols:
        ans={tuple((v[i]+a*col[i])%d for i in range(p)) for v in ans for a in range(d)}
    return ans
def valdata(constants):
    vv=[]
    for c in constants:
        c=S.Rational(c);v=dict(S.factorint(c.p))
        for p,e in S.factorint(c.q).items():v[p]=v.get(p,0)-e
        vv.append(v)
    primes=sorted(set().union(*(v.keys() for v in vv)))
    return primes,[tuple(v.get(p,0) for p in primes) for v in vv]

cases=[(4,[4,12]),(8,[4,9]),(10,[25,125]),(3,[S.Rational(4,9),S.Rational(8,27)]),(6,[1])]
field_examples=[]
for d,constants in cases:
    primes,cols=valdata(constants);p=len(primes)
    B=image(cols,d,p)
    relbits=[bits for bits in product((0,1),repeat=p)
             if d%2==0 and d%Dsquarefree(prod(pr for pr,bit in zip(primes,bits) if bit))==0]
    R={tuple((d//2)*b for b in bits) for bits in relbits} if d%2==0 else {(0,)*p}
    if not R:R={(0,)*p}
    augmented=cols+list(R)
    if p:
        C=S.Matrix(p,len(augmented),lambda i,j:augmented[j][i])
        SN=smith_normal_form(C,domain=S.ZZ)
        diag=[abs(int(SN[i,i])) for i in range(min(SN.shape)) if SN[i,i]]
    else:diag=[]
    smithsize=prod(d//gcd(d,a) for a in diag)
    check(smithsize==len(image(augmented,d,p)),'smith_image_vs_direct_enumeration',(d,constants))
    degree=int(S.totient(d))*len(B)//len(B&R)
    check(degree==int(S.totient(d))*smithsize//len(R),'positive_cycle_degree_formula',(d,constants))
    # Compute an independent actual number-field degree.
    generators=[S.exp(2*S.pi*S.I/d)]+[S.Rational(c)**S.Rational(1,d) for c in constants]
    mp,coeff=primitive_element(generators,x)
    actual=S.degree(mp,x)
    check(actual==degree,'independent_primitive_element_degree',(d,constants,degree,actual))
    field_examples.append({'d':d,'constants':list(map(str,constants)),'degree':degree})
    actions=set()
    for u in range(d):
        if gcd(u,d)!=1:continue
        for phases in product(range(d),repeat=p):
            if d%2==0 and any((-1)**sum(a*b for a,b in zip(phases,bits))!=S.kronecker_symbol(Dsquarefree(prod(pr for pr,b in zip(primes,bits) if b)),u) for bits in relbits):
                continue
            nu=tuple(sum(a*b for a,b in zip(col,phases))%d for col in cols)
            actions.add((u,nu))
    check(len(actions)==degree,'quotiented_arithmetic_constant_actions',(d,constants))
    for u,nu in actions:
        for v,mu in actions:
            comp=(u*v%d,tuple((a+u*b)%d for a,b in zip(nu,mu)))
            check(comp in actions,'constant_action_exact_closure',(d,constants))

sources=[BASE.parent/'morse'/'morse_scaled_fibers.tex',BASE.parent/'report'/'graph_kummer_method.tex']
out={'status':'PASS','counts':dict(counts),'total_checks':sum(counts.values()),
     'field_examples':field_examples,'elapsed_seconds':round(time.monotonic()-start,3),
     'reviewed_sources':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
     'qualification':'Independent targeted finite checks; complete infinite proofs reviewed in the companion audit note.'}
(BASE/'audit_morse_and_graph.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
