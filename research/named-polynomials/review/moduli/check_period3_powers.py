"""Square-class certificates for additional two-power towers, in pure Python."""
from functools import cache
from math import gcd,isqrt,lcm
from check_parabolic import primes_below
import json
from pathlib import Path

@cache
def cyclo(n):
    # Coefficients in increasing order, exact monic polynomial division.
    f=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d:continue
        g=cyclo(d);q=[0]*(len(f)-len(g)+1)
        for i in range(len(q)-1,-1,-1):
            q[i]=f[i+len(g)-1]
            for j,c in enumerate(g):f[i+j]-=q[i]*c
        assert not any(f);f=q
    return f

def resultant(state,coeff,p):
    c,b,a=state
    if a==0: # product of b*z+c over the roots of a monic cyclotomic
        if b==0:return pow(c,len(coeff)-1,p)
        t=-c*pow(b,-1,p)%p
        val=0
        for s in reversed(coeff):val=(val*t+s)%p
        return pow(-b,len(coeff)-1,p)*val%p
    B=b*pow(a,-1,p)%p;C=c*pow(a,-1,p)%p
    u,v=0,0
    for s in reversed(coeff):u,v=(s-v*C)%p,(u-v*B)%p
    return pow(a,len(coeff)-1,p)*(u*u-B*u*v+C*v*v)%p

def orbit(m,p,limit):
    c,b,a=(-1472)%p,176%p,-27%p;seen={};chars=[]
    coeff=cyclo(2*m)
    while (c,b,a) not in seen and len(seen)<limit:
        seen[c,b,a]=len(chars)
        val=resultant((c,b,a),coeff,p);chars.append(pow(val,(p-1)//2,p) if p>2 else val)
        c,b,a=c*c%p,(2*c*a-b*b)%p,a*a%p
    if (c,b,a) not in seen:return
    pre=seen[c,b,a];full=len(chars)-pre; seq=chars[pre:]
    mper=next(d for d in range(1,full+1) if full%d==0 and seq==seq[:d]*(full//d))
    return pre,full,mper,chars

def value(data,i):
    t,L,period,seq=data
    return seq[i] if i<t else seq[t+(i-t)%period]

def verify():
    witnesses={3:[7,11],5:[13,79,19],15:[13,29],17:[13,19,7],
               51:[13,19],85:[13,73,19],255:[13,29]}
    result=[]
    for m,ps in witnesses.items():
        conductor=[p for p in primes_below(m) if m%p==0]
        assert all(p in primes_below(max(ps+conductor)) for p in ps+conductor)
        all_data={p:orbit(m,p,5000) for p in set(ps+conductor)}
        start=max(v[0] for v in all_data.values());period=lcm(*(v[2] for v in all_data.values()))
        choices=[];exceptions=[]
        for i in range(start+period):
            detect=next((p for p in ps if value(all_data[p],i)==p-1),None)
            assert detect
            choices.append(detect)
            if any(value(all_data[p],i)==0 for p in conductor):
                if (m,i)!=(5,0):raise AssertionError((m,i))
                assert i<start
                exceptions.append(i)
        result.append(dict(odd_part=m,start=start,period=period,primes=ps,
            conductor_primes=conductor,conductor_exceptions=exceptions,witnesses=choices))
    return result

if __name__=='__main__':
    data=verify()
    print([(r['odd_part'],r['start'],r['period']) for r in data])
    Path(__file__).with_name('period3-power-cover.json').write_text(json.dumps(data,indent=2)+'\n')
