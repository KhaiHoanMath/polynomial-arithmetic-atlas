"""Shared real-ball bounds. Every exclusion is a proved interval comparison.
Floating-point guesses select a split or an auxiliary bound only.
"""
import functools, math
from flint import arb,ctx
from finite import fac

# The entry point selects the precision before importing this module.
ctx.prec=max(160,ctx.prec)
ZERO=arb(0);ONE=arb(1);TWO=arb(2);HALF=ONE/2
LN2=TWO.log();LN3=arb(3).log()
PRIMES=tuple(p for p in range(2,5000) if p in fac(p))
LP={p:arb(p).log() for p in PRIMES}
ALLLOG={n:arb(n).log() for n in range(1,36)}


def amin(*values):
    a=values[0]
    for b in values[1:]:
        if b<a:a=b
        elif not a<=b:a=a.min(b)
    return a


def amax(*values):
    a=values[0]
    for b in values[1:]:
        if b>a:a=b
        elif not a>=b:a=a.max(b)
    return a


@functools.lru_cache(maxsize=None)
def radius_upper(t,positive):
    # t=-log(beta). At positive radius, H(S)=beta exp(S)-exp(beta S)-gamma.
    # At negative radius divide the reciprocal H by beta before evaluation.
    beta=(-arb(t)).exp();gamma=ONE-beta
    def H(S):
        if positive:
            return beta*S.exp()-(beta*S).exp()-gamma
        return S.exp()*(-ONE-(-beta*S).expm1()/beta)-ONE
    # The upper endpoint always has a rigorously positive residual.
    # Only this endpoint is used. Search resolution: 2^-20.
    lo=0;hi=int((2*t+6)*2**20) if positive else 2*2**20
    assert H(arb(hi)/2**20)>0
    while hi-lo>1:
        mid=(lo+hi)//2
        if H(arb(mid)/2**20)>0:hi=mid
        else:lo=mid
    assert H(arb(hi)/2**20)>0
    return arb(hi)/2**20


def ceil_lower(x):
    return int(x.lower().ceil().unique_fmpz())


def floor_upper(x):
    return int(x.upper().floor().unique_fmpz())


def infinite_envelope(p,q,w=ONE):
    # For any nonnegative n, n*q + w*p^(1-n)/(p^2-1) majorizes the
    # envelope. Use a floating-point trial n only to select such an n.
    if not q>0:return ZERO if q<=0 else w*arb(p)/(p*p-1)
    ratio=float(w/((p+1)*q))
    n=max(0,int(math.ceil(math.log(ratio)/math.log(p)))) if ratio>1 else 0
    return n*q+w*arb(p)**(1-n)/(p*p-1)


def knapsack(x,B,known):
    # Fill the lowest primes first. If an upper budget straddles one of
    # the exact logarithmic costs, use the upper remaining endpoint.
    total=ZERO;remaining=B.upper()
    if remaining<=0:return ZERO
    for p in PRIMES:
        if p in known:continue
        if remaining<=0:break
        charge=amin(remaining,LP[p]).upper()
        total+=charge*infinite_envelope(p,x)
        remaining=(remaining-LP[p]).upper()
    else:
        if remaining>0:total+=remaining*infinite_envelope(PRIMES[-1],x)
    return total


def lower_at(z,D,W,f1):
    # z*(W+log D-log(2 sinh(zD/2))) is concave in z>0.
    assert z>0
    t=z*D
    return z*(W+D.log()-t/2-(-(-t).expm1()).log())-f1


@functools.lru_cache(maxsize=150000)
def geometry(N0,N1,t0,t1):
    # Domain: t=-ln(beta)>=ln2. Lower endpoint may be an outer dyadic.
    blo=(-arb(t1)).exp().lower();bhi=amin(HALF,(-arb(t0)).exp()).upper()
    glo=(ONE-bhi).lower();ghi=(ONE-blo).upper()
    Alo=(arb(N0)-t1).lower();Ahi=(arb(N1)-t0).upper()
    Clo=(arb(N0)+glo.log()).lower();Chi=(arb(N1)+ghi.log()).upper()
    plus=radius_upper(t1,True)
    minus=radius_upper(t0,False)
    D=plus+minus
    jlo=(-arb(N1)).exp().lower();jhi=(-arb(N0)).exp().upper()
    # log L_b: monotone in beta, may use independently bounded factors.
    lb=amin((ONE+(bhi*plus).exp()).log(),arb(4).log()).upper()
    lc=amin((ONE+(ghi*minus).exp()).log(),arb(9).log()).upper()
    f1=(3*arb(N0)*jhi).upper()
    return blo,bhi,glo,ghi,Alo,Ahi,Clo,Chi,plus,minus,D,jlo,jhi,lb,lc,f1
