"""Check a subdivision certificate for Sections 9 and 10 of the manuscript.
No calls to the search program. Only cut coordinates are read from the
certificate. Every leaf is checked anew by the routines below.

  python -S replay/replay.py          # standard library with ../dyadic
  python replay/replay.py --arb       # optionally use python-flint
"""
import sys, gzip, hashlib, json, time
from itertools import product
from fractions import Fraction as Rat
from functools import lru_cache, reduce
from math import gcd, isqrt
from pathlib import Path
from collections import Counter

here=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Re-run with assertions enabled.')
if sys.argv[1:]==['--arb']:
    from flint import arb as I, ctx
    ctx.prec=192
    implementation='arb192'
elif not sys.argv[1:]:
    sys.path.insert(0,str(here.parent/'dyadic'))
    from dyadic import Interval as I
    implementation='dyadic'
else:
    raise SystemExit(__doc__)

one=I(1)
half=one/2
ln2=I(2).log()

# Minima and maxima of possibly overlapping intervals. Never use the
# ordinary Python min/max on real intervals.
def minimum(*values):
    return reduce(lambda a,b:a.min(b),values)

def maximum(*values):
    return reduce(lambda a,b:a.max(b),values)

def floor_upper(x):
    return int(x.upper().floor().unique_fmpz())

def ceil_lower(x):
    return int(x.lower().ceil().unique_fmpz())

def round_up(x,denominator):
    n=int((x*denominator).upper().ceil().unique_fmpz())
    assert I(n)/denominator>=x
    return n

def exact(val):
    """Convert a rational dyadic to a point interval."""
    x=I(val.numerator)/val.denominator
    assert x.lower()>=x.upper()
    return x

mark=[True]*2500
for p in range(2,isqrt(len(mark))+1):
    if mark[p]:
        for n in range(p*p,len(mark),p):
            mark[n]=False
primes=[p for p in range(2,len(mark)) if mark[p]]
logs={p:I(p).log() for p in primes}
for n in range(1,36):logs[n]=I(n).log()

@lru_cache(None)
def support(n):
    s={}
    for p in primes:
        if n%p==0:
            s[p]=0
            while n%p==0:
                s[p]+=1
                n//=p
        if n==1:break
    assert n==1
    return s

def rate(p,q,w):
    # Use n terms at q and bound the remaining tail geometrically.
    # Any stopping n gives a valid upper bound.
    assert q>=0 and w>0
    n=0
    t=w/(p+1)
    while t>q and n<80:
        n+=1
        t=t/p
    return n*q+t*p/(p-1)

@lru_cache(40000)
def budget_dual(x_int,base,B_int,scale,avoid):
    # A fresh dual bound for the sum over eligible primes. For ANY pivot P,
    # every p>=P has true rate at most mu. The positive parts before P are
    # added without imposing a cost constraint on these first primes.
    x=I(x_int)/base
    B=I(B_int)/scale
    partial=I(0)
    eligible=[]
    for p in primes:
        if avoid%p==0:continue
        partial+=logs[p]
        if partial>=B or p==primes[-1]:
            mu=rate(p,x,one).upper()
            break
        eligible.append(p)
    else:
        raise ArithmeticError('Missing pivot')
    return B*mu+sum((maximum(I(0),rate(p,x,one)-mu)*logs[p] for p in eligible),I(0))

def budget(x,B,avoid=1):
    assert B>=0 and x>0
    base=2**20 if avoid==1 else 2**48
    scale=2**8 if avoid==1 else 2**40
    return budget_dual(round_up(x,base),base,round_up(B,scale),scale,avoid)

@lru_cache(None)
def radius(t,reverse):
    b=(-exact(t)).exp()
    def residual(s):
        if reverse:
            return -s.exp()*(one+(-b*s).expm1()/b)-one
        return b*(s.exp()+1)-(s*b).exp()-1
    # Choose the first certified positive of dyadic resolution 2^-23.
    h=1<<34
    l=0
    while h-l>1:
        m=(h+l)//2
        if residual(I(m)/2**23)>0:h=m
        else:l=m
    ans=I(h)/2**23
    assert residual(ans)>0
    return ans

@lru_cache(150000)
def geometry(nlo,nhi,tlo,thi):
    n,N,t,T=map(exact,(nlo,nhi,tlo,thi))
    b=(-T).exp().lower()
    B=minimum((-t).exp(),half).upper()
    g=(1-B).lower()
    G=(1-b).upper()
    a=(n-T).lower()
    A=(N-t).upper()
    c=(n+g.log()).lower()
    C=(N+G.log()).upper()
    j=(-N).exp().lower()
    J=(-n).exp().upper()
    P=radius(thi,False)
    Q=radius(tlo,True)
    err=(3*n*J).upper()
    lb=minimum((1+(B*P).exp()).log(),logs[4]).upper()
    lc=minimum((1+(G*Q).exp()).log(),logs[9]).upper()
    return N,b,B,g,G,a,A,c,C,j,J,P,Q,err,lb,lc

def arch(z,W,D,err):
    assert z>0
    # Direct form of the centered determinant bound.
    return z*(W+(D/(2*(z*D/2).sinh())).log())-err

@lru_cache(None)
def outside(u,v,lim):
    # For a denominator at v, remove every prime dividing u*v.
    best=1
    for ell in range(1,max(support(v).values())+1):
        for h in range(1,min(v,lim+1)):
            n=ell*h
            for p in support(u*v):
                while n%p==0:n//=p
            best=max(best,n)
    return I(best).log() if best!=1 else None

def fixed(box,u,v):
    N,b,B,g,G,a,A,c,C,j,J,P,Q,err,lb,lc=geometry(*box[:4])
    D=P+Q
    L,M=logs[u],logs[v]
    K=L+M
    m=M-L
    if A<L+ln2 or C<M+ln2:return 'coefficient'
    a=maximum(a,L+ln2).lower()
    c=maximum(c,M+ln2).lower()
    lower=[exact(box[4]),m/P,-m/Q]
    upper=[exact(box[5]),half-j]
    for Z,f,F,r,l in [(L,a,A,g,lb),(M,c,C,b,lc)]:
        lower.append(r*Z/F)
        if Z>l:
            assert F>l
            lower.append((Z-l)/(F-l)-2*J)
        upper.append(1-2*j-r*(1-Z/f))
        if f>l:upper.append(Z/(f-l))
    x=maximum(*lower).lower()
    X=minimum(*upper).upper()
    if X<x:return 'degree'
    assert x>0
    y=(1-X-2*J).lower()
    Y=(1-x-2*j).upper()
    if c-A-m>Y*P or C-a-m< -Y*Q:return 'product'
    T=minimum(X,B).upper()
    S=maximum(P,Q).upper()
    h1=2*(T*S).sinh()*(m+2*B*Q)/(T*S)
    h2=2*((T*P).sinh()*(m+X*Q)+(T*Q).sinh()*(X*P-m))/(T*D)
    h=minimum(h1,h2).upper()
    if h*u*v<1:return 'trace'
    costs=[]
    unit=I(0)
    for val,F,w,W,r,R in ((u,A,b,B,g,G),(v,C,g,G,b,B)):
        cost=I(0)
        for p,s in support(val).items():
            start=max(s,ceil_lower(r*s/X))
            stop=floor_upper(F/logs[p])
            if x+2*j>W:
                stop=min(stop,floor_upper(R*s/(x+2*j-W)))
            if start>stop:return 'exponent'
            cost+=start*logs[p]
            q=minimum((W-2*j)/2,X-r*s/stop,W-2*j-x+R*s/start).upper()
            if q<0:return 'count'
            unit+=rate(p,q,W)*logs[p]
        if cost>F:return 'cost'
        costs.append(cost)
    allowances=[(N+A+C-sum(costs))/2,minimum(A,N+X.log())+K+h.log()]
    if h<1:
        options=[]
        for u1,v1,F,cost in [(u,v,A,costs[0]),(v,u,C,costs[1])]:
            bound=outside(u1,v1,floor_upper(h*v1))
            if bound is not None:options.append((F-cost)/2+bound)
        if not options:return 'radical'
        allowances.append(maximum(*options))
    money=minimum(*allowances).upper()
    if money<0:return 'mass'
    unit+=budget(X,money,u*v)
    nonunit=maximum(*[(1-t)*L*(1-L/A)+t*M*(1-M/C) for t in (b,B)])
    lhs=maximum(minimum(*[arch(t,a+c-K,D,err) for t in (x,X)]),
                minimum(*[arch(t,K,D,err) for t in (y,Y)]))
    if lhs>unit+nonunit:return 'resultant'
    raise ArithmeticError(('fixed',box,u,v,lhs-unit-nonunit))

def qmin(lo,hi,F,w,r):
    # Complete the square, projecting the unconstrained vertex to the interval.
    # If an endpoint comparison is uncertain the global minimum remains valid.
    a=w/F
    slope=r-w
    if slope>=-2*a*lo:return lo*(a*lo+slope)
    if slope<=-2*a*hi:return hi*(a*hi+slope)
    assert a>0
    return -(slope**2)/(4*a)

def varying(box,side):
    if box[2]>box[1]:return 'empty'
    N,b,B,g,G,a,A,c,C,j,J,P,Q,err,lb,lc=geometry(*box[:4])
    D=P+Q
    lower=[exact(box[4])]
    X=minimum(exact(box[5]),half-j).upper()
    rows=[]
    for i,(f,F,w,W,r,R,l) in enumerate([(a,A,b,B,g,G,lb),(c,C,g,G,b,B,lc)]):
        z=logs[35] if i==side else ln2
        if F<z+ln2:return 'coefficient'
        f=maximum(f,z+ln2).lower()
        lower.append(r*z/F)
        if z>l:
            assert F>l
            lower.append((z-l)/(F-l)-2*J)
        rows.append((z,f,F,W,r,R,l))
    x=maximum(*lower).lower()
    if x>X:return 'degree'
    assert x>0
    y=(1-X-2*J).lower()
    Y=(1-x-2*j).upper()
    bounds=[]
    for z,f,F,W,r,R,l in rows:
        lo=maximum(z,x*(f-l),f*maximum(I(0),x+2*j-W)/R).lower()
        hi=minimum(F-ln2,X*F/r,(X+2*J)*F+Y*l).upper()
        bounds.append((lo,hi))
    a=rows[0][1]
    c=rows[1][1]
    (l,L),(m,M)=bounds
    d=maximum(-X*Q,c-A-Y*P).lower()
    e=minimum(X*P,C-a+Y*Q).upper()
    if d>e:return 'product'
    l,L=maximum(l,m-e).lower(),minimum(L,M-d).upper()
    m,M=maximum(m,l+d).lower(),minimum(M,L+e).upper()
    if l>L or m>M:return 'endpoint'
    upper=budget(X,(N+A+C)/2)
    first=[(s,arch(s,a+c,D,err)) for s in (x,X)]
    second=[(t,arch(t,I(0),D,err)) for t in (y,Y)]
    for (s,r1),(t,r2),beta in product(first,second,(b,B)):
        for r,z in [(-s,r1),(t,r2),((t-s)/2,(r1+r2)/2)]:
            if z+qmin(l,L,A,1-beta,r)+qmin(m,M,C,beta,r)>upper:break
        else:
            raise ArithmeticError(('varying',box,side,s,t,beta))
    return 'resultant'

# Exact partition of the full parameter space. The outer starting grids are
# hard-coded from the manuscript, not supplied by the binary certificate.
def roots(continuous):
    if continuous:
        ns=[Rat(19,2),13,14,16,18,20,24,30,40,50,64,80,100,128,160,200,
            256,320,400,512,640,800,1000]
        ts=[1,Rat(3,2),2,3,4,6,8,10,12,16,24,32,48,64,96,128,192,256,384,512,768]
    else:
        ns=[Rat(19,2),13,14,16,20,24,32,48,64,96,128,192,256,384,512,768,1000]
        ts=[1,Rat(3,2),2,3,4,6,8,12,16,24,32,48,64,96,128,192,256,384,512,768]
    assert ns[0]==Rat(19,2) and ns[-1]==1000
    assert ln2>I(11)/16 and I(14000).log()>I(19)/2
    boxes=[]
    for l,h in zip(ns,ns[1:]):
        assert l<h
        ys=[Rat(11,16)]+[t for t in ts if t<h]+[h]
        for i,k in zip(ys,ys[1:]):
            assert i<k
            boxes.append((l,h,i,k,0,Rat(1,2)))
    assert len(boxes)==(340 if continuous else 223)
    return boxes

def replay(stream,initial,check,params,counts):
    # A node either contributes one proved leaf or is replaced by both
    # subrectangles at the exact split read from the certificate.
    stack=list(initial)
    counts['roots']+=len(stack)
    while stack:
        parent=stack.pop()
        record=[int(v) for v in next(stream).split()]
        if record==[0]:
            reason=check(parent,*params)
            assert reason
            counts['leaves']+=1
            counts['leaf_'+reason]+=1
        else:
            axis,m,k=record
            assert 1<=axis<=3 and 0<=k<=100
            j=2*(axis-1)
            point=Rat(m,1<<k)
            assert parent[j]<point<parent[j+1]
            left=list(parent)
            right=list(parent)
            left[j+1]=right[j]=point
            stack.extend([tuple(left),tuple(right)])
            counts['splits']+=1

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    start=time.monotonic()
    source=here/'splits.txt.gz'
    stats=[Counter() for _ in range(3)]
    with gzip.open(source,'rt',encoding='ascii') as stream:
        initial=roots(False)
        pairs=[(u,v) for u in range(2,36) for v in range(2,36) if gcd(u,v)==1]
        assert len(pairs)==698
        for i,uv in enumerate(pairs):
            replay(stream,initial,fixed,uv,stats[0])
            if i%100==99:print('Pairs completed',i+1,round(time.monotonic()-start,1),flush=True)
        print('Fixed endpoints',stats[0],flush=True)
        for side in [0,1]:
            replay(stream,roots(True),varying,(side,),stats[side+1])
            print('Varying endpoints',side,stats[side+1],flush=True)
        assert next(stream,None) is None
    for rec in stats:assert rec['leaves']==rec['splits']+rec['roots']
    checks={'status':'PASS','arithmetic':implementation,'parts':stats,
        'checker_sha256':digest(Path(__file__)),'certificate_sha256':digest(source)}
    if implementation=='dyadic':
        checks['dyadic_sha256']=digest(here.parent/'dyadic'/'dyadic.py')
    (here/('replay_'+implementation+'.json')).write_text(json.dumps(checks,indent=2,sort_keys=True)+'\n')
    print('PASS',implementation,round(time.monotonic()-start,2),'seconds')

if __name__=='__main__':main()
