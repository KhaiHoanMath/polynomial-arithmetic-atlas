#!/usr/bin/env python3
"""Exact norm, Witt-law, and finite irreducibility certificates.
Uniform statements are proved in artin_schreier_witt_eliminants.html.
"""
import json
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent
T,t,a,b=s.symbols('T t a b')
out={"scope":"Exact symbolic certificates, not a substitute for the uniform proof.","witt_laws":[],"eliminants":[],"finite_irreducibility":[]}
count=0

def check(x,label):
    global count
    assert x,label
    count+=1

def mod(expr,p,variables):
    return s.Poly(s.expand(expr),*variables,modulus=p).as_expr()

def ghost(v,p,i): return sum(p**j*v[j]**(p**(i-j)) for j in range(i+1))

def integral_coordinates(ghosts,p,variables):
    result=[]
    for i,w in enumerate(ghosts):
        r=s.Poly(s.expand((w-sum(p**j*result[j]**(p**(i-j)) for j in range(i)))/p**i),*variables)
        check(all(c.q==1 for c in r.coeffs()),f'integrality p={p}, coordinate={i}')
        result.append(r.as_expr())
    return result

def wp_polynomials(v,p):
    raw=integral_coordinates([ghost(tuple(x**p for x in v),p,i)-ghost(v,p,i) for i in range(len(v))],p,v)
    return [mod(x,p,v) for x in raw]

def add_one(v,p):
    raw=integral_coordinates([ghost(v,p,i)+1 for i in range(len(v))],p,v)
    return [mod(x,p,v) for x in raw]

def substitute_simultaneous(expr,v,images):
    return expr.subs(dict(zip(v,images)),simultaneous=True)

def eliminate(wp,datum,v,p):
    R=wp[-1].subs(v[-1],T)-datum[-1]
    allvars=tuple(v)+(T,)+tuple(sorted(set().union(*(z.free_symbols for z in datum))-set(v),key=str))
    for i in reversed(range(len(v)-1)):
        R=s.resultant(wp[i]-datum[i],R,v[i])
        R=mod(R,p,allvars)
    return mod(R,p,tuple(z for z in allvars if z not in v))

for p,n in [(2,2),(2,3),(3,2)]:
    v=s.symbols('x0:'+str(n))
    wp=wp_polynomials(v,p)
    gamma=add_one(v,p)
    for i in range(n):
        check(mod(substitute_simultaneous(wp[i],v,gamma)-wp[i],p,v)==0,f'wp invariant under translation, p={p}, n={n}, i={i}')
    current=list(v)
    for j in range(1,p**n+1):
        current=[mod(substitute_simultaneous(g,v,current),p,v) for g in gamma]
        if j==p**(n-1):
            check(all(mod(current[i]-v[i],p,v)==0 for i in range(n-1)),f'order-p subgroup fixes earlier coordinates, p={p},n={n}')
            check(mod(current[-1]-v[-1]-1,p,v)==0,f'order-p subgroup translates last coordinate, p={p},n={n}')
    check(all(mod(current[i]-v[i],p,v)==0 for i in range(n)),f'translation has order dividing p^n, p={p},n={n}')
    out['witt_laws'].append({'p':p,'length':n,'wp':[str(z) for z in wp],'translation_by_one':[str(z) for z in gamma],'translation_order':p**n})
    datum=[t]+[s.Integer(0)]*(n-1)
    P=eliminate(wp,datum,v,p)
    check(s.degree(P,T)==p**n,f'eliminant degree p={p},n={n}')
    out['eliminants'].append({'p':p,'length':n,'datum':['t']+['0']*(n-1),'polynomial':str(P)})
    finite=mod(P.subs(t,1),p,(T,))
    N=p**n
    f=s.Poly(finite,T,modulus=p)
    h=s.Poly(T,T,modulus=p)
    witness=None
    for j in range(1,N+1):
        h=(h**p).rem(f)
        if j==N//p:
            witness=h-s.Poly(T,T,modulus=p)
            check(s.gcd(witness,f).degree()==0,f'Rabin gcd witness p={p},degree={N}')
    check((h-s.Poly(T,T,modulus=p)).is_zero,f'Rabin Frobenius identity p={p},degree={N}')
    out['finite_irreducibility'].append({'p':p,'degree':N,'polynomial':str(f.as_expr()),'X_to_p_power_degree_over_p_minus_X_remainder':str(witness.as_expr()),'gcd':1,'X_to_p_power_degree_remainder':'T','splitting_group':f'C_{N}'})
    if p==2 and n==2:
        general=eliminate(wp,[a,b],v,p)
        expected=T**4+(1+a)*T**2+a*T+b*b+a*b+a**3
        check(mod(general-expected,2,(T,a,b))==0,'generic Witt quartic norm formula')
        out['eliminants'].append({'p':2,'length':2,'datum':['a','b'],'polynomial':str(general)})
        for aa in (0,1):
            for bb in (0,1):
                F=mod(general.subs({a:aa,b:bb}),2,(T,))
                expected=((T*T+T+bb)**2 if aa==0 else T**4+T+1)
                check(mod(F-expected,2,(T,))==0,f'complete F2 quartic specialization a={aa},b={bb}')

out['assertions_passed']=count; out['status']='passed'
path=HERE/'witt_eliminant_examples.json'
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'passed','assertions':count,'output':str(path)}))
