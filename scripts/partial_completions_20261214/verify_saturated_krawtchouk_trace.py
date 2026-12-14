#!/usr/bin/env python3
"""Exact normalization checks for the all-shift saturated Krawtchouk proof.
These finite checks verify identities and signs; the all-degree theorem is
proved symbolically in the adjacent Markdown, not inferred from these checks.
"""
import json
from math import gcd
from pathlib import Path
import sympy as s

Y,p,t,A,D,z=s.symbols("Y p t A D z", nonzero=True)

def Q(n):
    return s.Poly(sum(s.factorial(n)/s.factorial(k)*(-p)**(n-k)
                      * s.prod(Y-i for i in range(k))
                      for k in range(n+1)),Y,p).as_expr()

def zero(expr):
    assert s.Poly(s.expand(expr),Y,p).is_zero

count={"grid_norm":0,"endpoint_fibers":0,"parameter_ode":0,
       "difference_equation":0,"reflection":0,"top_form":0,
       "truncated_exponential_squarefree":0,"intersection_gcd":0,
       "norm_pullbacks":0}
for n in range(1,15):
    q=Q(n)
    for j in range(n+1):
        zero(q.subs(Y,j)-(-1)**n*s.factorial(n)*p**(n-j)*(p-1)**j)
        count["grid_norm"]+=1
    zero(q.subs(p,0)-s.prod(Y-i for i in range(n)))
    zero(q.subs(p,1)-s.prod(Y-n+i for i in range(n)))
    count["endpoint_fibers"]+=2
    zero(p*(1-p)*s.diff(q,p,2)
         +(1+Y-n+(n-2)*p)*s.diff(q,p)+n*q)
    count["parameter_ode"]+=1
    zero(p*(n-Y)*q.subs(Y,Y+1)+(1-p)*Y*q.subs(Y,Y-1)
         +(n*(1-p)-(1-2*p)*Y)*q)
    count["difference_equation"]+=1
    zero(q.subs({Y:n-Y,p:1-p}, simultaneous=True)-(-1)**n*q)
    count["reflection"]+=1
    top=sum(c*Y**i*p**j for (i,j),c in s.Poly(q,Y,p).terms() if i+j==n)
    predicted=sum(s.factorial(n)/s.factorial(k)*(-p)**(n-k)*Y**k
                  for k in range(n+1))
    zero(top-predicted)
    count["top_form"]+=1

for n in range(1,41):
    e=s.Poly(sum(z**k/s.factorial(k) for k in range(n+1)),z)
    assert s.gcd(e,e.diff()).degree()==0 and e.eval(0)==1
    count["truncated_exponential_squarefree"]+=1

for n in range(2,31):
    for j in range(1,n):
        for d in range(1,41):
            h=gcd(gcd(d,n),j)
            d0,a0,c0=d//h,(n-j)//h,j//h
            assert gcd(gcd(d0,a0),c0)==1
            for b in range(1,31):
                direct=gcd(gcd(d,j),b*(n-j))
                native=gcd(gcd(d,n),b*(n-j))
                assert direct==h*gcd(gcd(d0,c0),b)
                assert native==h*gcd(gcd(d0,a0+c0),b)
                count["intersection_gcd"]+=2

examples=[]
for n,j,d,b in [(12,4,12,3),(12,6,12,2),(18,9,18,3),(24,12,36,4)]:
    for native in [False,True]:
        pp=D*t**b/(D*t**b-1) if native else D*t**b
        J=gcd(gcd(d,n if native else j),b*(n-j))
        kap=s.factorial(n)*D**(n-j)/A**n * (1 if native else (-1)**j)
        R=t**(b*(n-j)//J)
        R=R/(D*t**b-1)**(n//J) if native else R*(1-D*t**b)**(j//J)
        U=s.factorial(n)/A**n * pp**(n-j)*(pp-1)**j
        assert s.cancel(U-kap*R**J)==0
        count["norm_pullbacks"]+=1
        examples.append({"n":n,"j":j,"d":d,"b":b,
                         "convention":"native" if native else "direct",
                         "J":J,"geometric_order":str(d**n*s.factorial(n)//J)})

# The cubic trace forces 2a+c=2 after the congruence and infinity bound.
assert [(a,c) for a in range(20) for c in range(20)
        if (a+2*c)%3==1 and 2*a+c<=2]==[(0,2),(1,0)]

result={"status":"all exact checks passed",
        "purpose":"normalization and finite arithmetic verification; not a substitute for the all-degree proof",
        "counts":count,"newly_covered_examples":examples}
out=Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
