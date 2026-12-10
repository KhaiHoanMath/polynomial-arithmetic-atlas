"""Fixed integer endpoints. Run verify.py for the complete certificate."""
import collections, math
from bounds import (arb, ZERO, ONE, HALF, LN2, ALLLOG, LP, fac, amin, amax,
                    ceil_lower, floor_upper, infinite_envelope, knapsack,
                    lower_at, geometry)

def radical_alternative(u,v,h,case):
    # For |J|<uv, case=0 means J=u*K, |K|<v; case=1 is reciprocal.
    z=v if case==0 else u
    h=amin(h,ONE)
    maxK=min(z-1,floor_upper(h*z))
    maxell=max(fac(z).values())
    # A prime divisor of a must be coprime to u*v. It must divide ell*K.
    allowed=[]
    for ell in range(1,maxell+1):
        for K in range(1,maxK+1):
            k=ell*K
            while True:
                common=math.gcd(k,u*v)
                if common==1:break
                k//=common
            if k>1:allowed.append(k)
    return max(allowed,default=0)


def evaluate(u,v,box):
    N0,N1,t0,t1,x0,x1=box
    if t0>N1:return 'empty',None
    L=ALLLOG[u];M=ALLLOG[v];m=M-L;K=L+M
    blo,bhi,glo,ghi,Alo,Ahi,Clo,Chi,plus,minus,D,jlo,jhi,lb,lc,f1=geometry(N0,N1,t0,t1)
    if Ahi<L+LN2 or Chi<M+LN2:return 'coefficient',None
    Alo=amax(Alo,(L+LN2).lower());Clo=amax(Clo,(M+LN2).lower())
    xl=amax(arb(x0),(m/plus).lower(),(-m/minus).lower(),(glo*L/Ahi).lower(),(blo*M/Chi).lower())
    xh=amin(arb(x1),HALF-jlo)
    for end,clo,chi,bound,weightlo,otherlo in [(L,Alo,Ahi,lb,blo,glo),(M,Clo,Chi,lc,glo,blo)]:
        if clo>bound:
            xh=amin(xh,(end/(clo-bound)).upper())
        # Reciprocal factor norm: end <= (x+2/a)*log T + y*log L_T.
        if end>bound and chi>bound:
            xl=amax(xl,((end-bound)/(chi-bound)-2*jhi).lower())
        # Other factor's nonunit root counts: y*Tlog >= other*(Tlog-end).
        xh=amin(xh,(ONE-2*jlo-otherlo*(ONE-end/clo)).upper())
    if xl>xh:return 'degree',None
    # Root-product bound of the complementary factor.
    yl=(ONE-xh-2*jhi).lower();yh=(ONE-xl-2*jlo).upper()
    if Chi-Alo-m< -yh*minus or Clo-Ahi-m>yh*plus:return 'root_h',None
    # Upper bound for |J|/(uv) via the radial sum and the chord inequality.
    T=amin(bhi,xh).upper();S=amax(plus,minus).upper()
    h1=2*(T*S).sinh()/(T*S)*(m+2*bhi*minus)
    # Chord remains valid with any larger independent plus/minus bounds.
    h2=2*((m+xh*minus)*(T*plus).sinh()+(xh*plus-m)*(T*minus).sinh())/(T*D)
    h=amin(h1,h2).upper()
    if h*u*v<ONE:return 'trace_size',None
    if h<ONE:
        alt0=radical_alternative(u,v,h,0);alt1=radical_alternative(u,v,h,1)
        if not alt0 and not alt1:return 'trace_radical',None
    else:alt0=alt1=0
    known=set(fac(u))|set(fac(v));cost=ZERO;unitknown=ZERO
    minimumcost=[ZERO,ZERO]
    # Weighted Cauchy; maxima of L-L^2/A and M-M^2/C use A_hi,C_hi.
    Eb=L-L*L/Ahi;Ec=M-M*M/Chi
    E=amax((ONE-blo)*Eb+blo*Ec,(ONE-bhi)*Eb+bhi*Ec).upper()
    for idx,(wlo,whi,otherlo,otherhi,end,Tlog) in enumerate([
            (blo,bhi,glo,ghi,u,Ahi),(glo,ghi,blo,bhi,v,Chi)]):
        for p,j in fac(end).items():
            rmin=max(j,ceil_lower(otherlo*j/xh))
            rmax=floor_upper(Tlog/LP[p])
            if xl>whi-2*jlo:
                rmax=min(rmax,floor_upper(otherhi*j/(xl-whi+2*jlo)))
            if rmin>rmax:return 'nonunit_count',None
            minimumcost[idx]+=rmin*LP[p]
            q=amin(xh-otherlo*j/rmax,whi-2*jlo-xl+otherhi*j/rmin,(whi-2*jlo)/2).upper()
            if q<0:return 'nonunit_count',None
            unitknown+=infinite_envelope(p,q,whi)*LP[p]
        if minimumcost[idx]>Tlog:return 'exponent_cost',None
    cost=sum(minimumcost,ZERO)
    B1=(N1+Ahi+Chi-cost)/2
    B2=amin(Ahi,arb(N1)+xh.log())+K+h.log()
    if h<ONE:
        budgets=[]
        if alt0:budgets.append((Ahi-minimumcost[0])/2+arb(alt0).log())
        if alt1:budgets.append((Chi-minimumcost[1])/2+arb(alt1).log())
        B2=amin(B2,amax(*budgets))
    B=amin(B1,B2).upper()
    if B<0:return 'prime_budget',None
    U=unitknown+knapsack(xh,B,known)
    W=Alo+Clo-K
    lowg=amin(lower_at(xl,D,W,f1),lower_at(xh,D,W,f1))
    lowh=amin(lower_at(yl,D,K,f1),lower_at(yh,D,K,f1))
    gap=amax(lowg,lowh)-E-U
    if gap>0:return 'energy',None
    return None,dict(gap=float(gap),xl=float(xl),xh=float(xh),h=float(h),
                     U=float(U),E=float(E),lowg=float(lowg),lowh=float(lowh),B=float(B))


def cover(u,v,Nlo=9.5,Nhi=1000,maxboxes=100000,depthlimit=70):
    assert Nlo==9.5 and Nhi==1000 and 2<=u<=35 and 2<=v<=35
    counters=collections.Counter();unresolved=[]
    queue=[]
    # Broad geometric partition, then adaptive bisection at exact dyadics.
    breaks=sorted(set([Nlo,Nhi]+[k for k in [13,14,16,20,24,32,48,64,96,128,192,256,384,512,768] if Nlo<k<Nhi]))
    for n0,n1 in zip(breaks,breaks[1:]):
        ts=sorted(set([.6875,n1]+[k for k in [1,1.5,2,3,4,6,8,12,16,24,32,48,64,96,128,192,256,384,512,768] if k<n1]))
        for t0,t1 in zip(ts,ts[1:]):queue.append(((n0,n1,t0,t1,0.,.5),0))
    seen=0
    while queue:
        box,depth=queue.pop();seen+=1
        outcome,info=evaluate(u,v,box)
        if outcome:
            counters[outcome]+=1;continue
        if depth>=depthlimit or seen>maxboxes:
            unresolved.append(dict(box=box,depth=depth,info=info))
            if len(unresolved)>=3:break
            continue
        n0,n1,t0,t1,x0,x1=box
        # The necessary x interval guides the choice of dimension only.
        # The two children always cover the entire parent.
        scales=[(n1-n0)/max(1,n0),(t1-t0)/max(3,t0),
                min(x1-x0,info['xh']-info['xl'])/max(.01,info['xh'])]
        # Split an exactly represented input interval, never at a rounded
        # necessary-interval endpoint. A trial midpoint is acceptable if it
        # lies inside the current dyadic box.
        idx=max(range(3),key=lambda i:scales[i])
        a,b=box[2*idx:2*idx+2]
        mid=(a+b)/2
        if idx==2:
            test=round((info['xl']+info['xh'])*2**35)/2**36
            if a<test<b:mid=test
        if not a<mid<b:
            unresolved.append(dict(box=box,depth=depth,info=info));break
        box1=list(box);box2=list(box);box1[2*idx+1]=mid;box2[2*idx]=mid
        queue.extend([(tuple(box1),depth+1),(tuple(box2),depth+1)])
    return dict(u=u,v=v,Nlo=Nlo,Nhi=Nhi,seen=seen,remaining=len(queue),
                counts=dict(counters),unresolved=unresolved,
                certified=not unresolved and not queue)
