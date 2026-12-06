"""Certify norm square-class bounds for period-four mixed cyclotomic conductors."""
from math import lcm
from check_parabolic import primes_below
from check_period3_powers import cyclo,value
from check_period4_powers import D,square_roots_of_polynomial
from pathlib import Path
import json

def rem(a,b,p):
    a=a[:]
    inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        j=len(a)-len(b)
        t=a[-1]*inv%p
        for i,x in enumerate(b):a[i+j]=(a[i+j]-t*x)%p
        while a and a[-1]==0:a.pop()
    return a
def res(a,b,p):
    if not a or not b:return 0
    m,n=len(a)-1,len(b)-1
    if n==0:return pow(b[0],m,p)
    if m<n:return (-1 if m*n%2 else 1)*res(b,a,p)%p
    r=rem(a,b,p)
    if not r:return 0
    return ((-1 if m*n%2 else 1)*pow(b[-1],m-len(r)+1,p)*res(b,r,p))%p

def orbit(m,p,limit):
    f=[s%p for s in cyclo(2*m)]
    state=tuple(v*pow(16,-1,p)%p for v in D)
    states={};seq=[]
    while state not in states and len(states)<limit:
        states[state]=len(seq)
        val=res(f,list(state),p)
        seq.append(pow(val,(p-1)//2,p))
        state=square_roots_of_polynomial(state,p)
    if state not in states:return
    pre=states[state];full=len(seq)-pre;period=seq[pre:]
    minimal=next(n for n in range(1,full+1) if full%n==0 and period==period[:n]*(full//n))
    return pre,full,minimal,seq

def verify():
    primes={3:[17,227,11,83,379,31,761,73,509],5:[3],15:[379,1481,11],
            17:[7,83,13,991],51:[379,1481,11,137],85:[991,73,1481,83,11,31],
            255:[7,13,31,991]}
    data=[]
    for m,ps in primes.items():
        conductor=[p for p in primes_below(m) if m%p==0]
        assert all(p in primes_below(max(ps+conductor)) for p in ps+conductor)
        all_data={p:orbit(m,p,10000) for p in set(ps+conductor)}
        start=max(v[0] for v in all_data.values());period=lcm(*(v[2] for v in all_data.values()))
        choices=[];exceptions=[]
        for i in range(start+period):
            detect=next((p for p in ps if value(all_data[p],i)==p-1),None)
            assert detect,(m,i)
            choices.append(detect)
            if any(value(all_data[p],i)==0 for p in conductor):
                if (m,i)!=(17,3):raise AssertionError((m,i))
                assert i<start
                exceptions.append(i)
        data.append(dict(odd_part=m,start=start,period=period,primes=ps,
                    conductor_primes=conductor,conductor_exceptions=exceptions,witnesses=choices))
    return data

if __name__=='__main__':
    data=verify()
    print([(r['odd_part'],r['start'],r['period']) for r in data])
    Path(__file__).with_name('period4-tower-cover.json').write_text(json.dumps(data,indent=2)+'\n')
