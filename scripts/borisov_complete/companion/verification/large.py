"""Certificate for the continuous region max(u,v)>=35, 9.5<=log a<=1000.
All decisions excluding boxes use rigorous Arb comparisons. Floating-point
numbers only help select a partition and checked dyadic upper bounds.
"""
import collections, functools, math
from bounds import (arb, ctx, amin, amax, ZERO, ONE, TWO, HALF, LN2,
                            geometry, lower_at, knapsack)

ctx.prec=max(160,ctx.prec)
CAP=arb(35).log()
@functools.lru_cache(maxsize=200000)
def cached_knapsack(x, B):
    return knapsack(arb(x),arb(B),set())

def quadratic(w,F,linear,lo,hi):
    """Lower bound for w*z^2/F + linear*z over [lo,hi], w>=0, F>0.
    Monotone cases attain the minimum at an endpoint; otherwise use
    the unrestricted vertex.  For tiny weights one may simply drop
    the nonnegative quadratic term, avoiding ill-conditioned division.
    """
    a=w/F
    if 2*a*lo+linear>=0:return lo*(a*lo+linear)
    if 2*a*hi+linear<=0:return hi*(a*hi+linear)
    if w>ONE/2**40:return -(linear*linear)/(4*a)
    return amin(linear*lo,linear*hi)


def lower_three(A,C,b,x,y,g,h,ll,lh,ml,mh):
    """Only three fixed combinations: G, H, or their arithmetic mean.
    No optimizer or unverified floating-point parameter is used.
    """
    w=ONE-b
    G=g+quadratic(w,A,-x-w,ll,lh)+quadratic(b,C,-x-b,ml,mh)
    H=h+quadratic(w,A,y-w,ll,lh)+quadratic(b,C,y-b,ml,mh)
    rho=(y-x)*HALF
    J=((g+h)*HALF+quadratic(w,A,rho-w,ll,lh)
       +quadratic(b,C,rho-b,ml,mh))
    return amax(G,H,J)


def evaluate(box,which,cap=CAP):
    n0,n1,t0,t1,x0,x1=box
    if t0>n1:return 'empty',None
    blo,bhi,glo,ghi,Alo,Ahi,Clo,Chi,plus,minus,D,jlo,jhi,lb,lc,f1=geometry(n0,n1,t0,t1)
    lbase=cap if which==0 else LN2
    mbase=cap if which==1 else LN2
    if Ahi<lbase+LN2 or Chi<mbase+LN2:return 'coefficient',None
    Alo=amax(Alo,lbase+LN2);Clo=amax(Clo,mbase+LN2)
    # lower bounds for x from nonunit counts and constant-term norms
    xl=amax(arb(x0),glo*lbase/Ahi,blo*mbase/Chi)
    xh=amin(arb(x1),HALF-jlo)
    if lbase>lb:xl=amax(xl,(lbase-lb)/(Ahi-lb)-2*jhi)
    if mbase>lc:xl=amax(xl,(mbase-lc)/(Chi-lc)-2*jhi)
    if xl>xh:return 'degree',None
    xl=xl.lower();xh=xh.upper()
    yl=(ONE-xh-2*jhi).lower();yh=(ONE-xl-2*jlo).upper()
    ll=amax(lbase,xl*(Alo-lb),Alo*amax(ZERO,xl-bhi+2*jlo)/ghi)
    ml=amax(mbase,xl*(Clo-lc),Clo*amax(ZERO,xl-ghi+2*jlo)/bhi)
    lh=amin(Ahi-LN2,xh*Ahi/glo,(xh+2*jhi)*Ahi+yh*lb)
    mh=amin(Chi-LN2,xh*Chi/blo,(xh+2*jhi)*Chi+yh*lc)
    m0=amax(-xh*minus,Clo-Ahi-yh*plus)
    m1=amin(xh*plus,Chi-Alo+yh*minus)
    ll=amax(ll,ml-m1).lower();lh=amin(lh,mh-m0).upper()
    ml=amax(ml,ll+m0).lower();mh=amin(mh,lh+m1).upper()
    if ll>lh or ml>mh or m0>m1:return 'endpoint',None
    # Use a dyadic outward rounding of degree and cost to share knapsack calls.
    B=(arb(n1)+Ahi+Chi)/2
    xr=math.ceil(float(xh)*2**20)/2**20
    br=math.ceil(float(B)*256)/256
    if not arb(xr)>=xh:xr+=2**-20
    if not arb(br)>=B:br+=2**-8
    assert arb(xr)>=xh and arb(br)>=B
    U=cached_knapsack(xr,br)
    # Concavity in each degree permits the four (independent) end selections.
    # Max(min_x G, min_y H) equals min_{x,y} max(G,H).
    # Taking beta endpoint values bounds the affine nonunit contribution.
    worst=math.inf
    gx=[(x,lower_at(x,D,Alo+Clo,f1)) for x in (xl,xh)]
    hy=[(y,lower_at(y,D,ZERO,f1)) for y in (yl,yh)]
    for b in (blo,bhi):
        for x,g in gx:
            for y,h in hy:
                low=lower_three(Ahi,Chi,b,x,y,g,h,ll,lh,ml,mh)
                gap=low-U
                if not gap>0:
                    return None,dict(gap=float(gap),U=float(U),xl=float(xl),xh=float(xh),ll=float(ll),lh=float(lh),ml=float(ml),mh=float(mh))
                worst=min(worst,float(gap))
    return 'energy',worst

def cover(which,Nlo=9.5,Nhi=1000,maxboxes=250000,depthlimit=80,cap=35):
    assert Nlo==9.5 and Nhi==1000 and cap==35 and which in (0,1)
    caplog=arb(cap).log()
    counts=collections.Counter();worst=math.inf;seen=0;unresolved=[]
    ns=sorted(set([Nlo,Nhi]+[k for k in (13,14,16,18,20,24,30,40,50,64,80,100,128,160,200,256,320,400,512,640,800) if Nlo<k<Nhi]))
    stack=[]
    for n0,n1 in zip(ns,ns[1:]):
        ts=sorted(set([.6875,n1]+[k for k in (1,1.5,2,3,4,6,8,10,12,16,24,32,48,64,96,128,192,256,384,512,768) if k<n1]))
        for t0,t1 in zip(ts,ts[1:]):
            stack.append(((n0,n1,t0,t1,0.,.5),0))
    while stack:
        box,depth=stack.pop();seen+=1
        result,info=evaluate(box,which,caplog)
        if result:
            counts[result]+=1
            if result=='energy':worst=min(worst,info)
            continue
        if depth>=depthlimit or seen>maxboxes:
            unresolved.append(dict(box=box,depth=depth,info=info))
            if len(unresolved)>=3:break
            continue
        n0,n1,t0,t1,x0,x1=box
        scales=[(n1-n0)/n0,(t1-t0)/max(4,n0*.45),(info['xh']-info['xl'])/max(.0001,info['xh'])]
        idx=max(range(3),key=lambda i:scales[i])
        a,b=box[2*idx:2*idx+2]
        mid=(a+b)/2
        if idx==2:
            test=round((info['xl']+info['xh'])*2**35)/2**36
            if a<test<b:mid=test
        if not a<mid<b:
            unresolved.append(dict(box=box,depth=depth,info=info));break
        low=list(box);high=list(box);low[2*idx+1]=mid;high[2*idx]=mid
        stack.extend([(tuple(low),depth+1),(tuple(high),depth+1)])
    return dict(which=which,cap=cap,Nlo=Nlo,Nhi=Nhi,seen=seen,remaining=len(stack),
                counts=dict(counts),unresolved=unresolved,
                smallest_observed_margin=worst,certified=not stack and not unresolved)
