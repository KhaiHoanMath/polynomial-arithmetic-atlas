"""Finite covering proof for all period-four two-power discriminant norms."""
from pathlib import Path
import json
from math import lcm,isqrt

D=(60081152,-12598144,2799652,-366579,23722,-619,16)
primes=(7,13,31,73,379,991)

def square_roots_of_polynomial(state,p):
    # If P(X)=E(X²)+XO(X²), replace it by E(X)²-XO(X)².
    a,b,c,d,e,f,g=state
    entries=(a*a,2*a*c-b*b,c*c+2*a*e-2*b*d,2*a*g+2*c*e-d*d-2*b*f,
             e*e+2*c*g-2*d*f,2*e*g-f*f,g*g)
    return tuple(x%p for x in entries)

def orbit(p):
    assert all(p%d for d in range(2,isqrt(p)+1))
    state=tuple(v*pow(16,-1,p)%p for v in D)
    states={};chars=[]
    while state not in states:
        states[state]=len(chars)
        value=sum(c*(-1)**i for i,c in enumerate(state))%p
        chars.append(pow(value,(p-1)//2,p))
        state=square_roots_of_polynomial(state,p)
    pre=states[state]
    full=len(chars)-pre
    signs=chars[pre:]
    minimal=next(n for n in range(1,full+1) if full%n==0 and signs==signs[:n]*(full//n))
    def at(t):
        return chars[t] if t<pre else signs[(t-pre)%minimal]
    return pre,full,minimal,at

if __name__=='__main__':
    rows=[(p,*orbit(p)) for p in primes]
    period=lcm(*(r[3] for r in rows));begin=max(r[1] for r in rows)
    residues=[];uncovered=[]
    for t in range(begin+period):
        witness=next((p for p,_,_,_,fun in rows if fun(t)==p-1),None)
        if witness is None:uncovered.append(t)
        residues.append(witness)
    assert not uncovered,uncovered
    out={'polynomial':'D4/16','rows':[dict(prime=p,preperiod=pre,tuple_period=full,
         character_period=m) for p,pre,full,m,fun in rows],'start':begin,'period':period,
         'witness_primes':residues}
    Path(__file__).with_name('period4-power-cover.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['rows'],begin,period)
