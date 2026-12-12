"""Exact standard-library certificates for all three exceptional signed groups."""
from collections import Counter,defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import permutations
from math import factorial,lcm
from verify_gegenbauer_band_groups import remainder,resultant,discriminant

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b):
    z=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a):z[i]+=x
    for i,x in enumerate(b):z[i]+=x
    return trim(z)
def scale(a,c):return trim([x*c for x in a])
def mul(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return trim(z)
def ev(a,x):
    z=Q(0)
    for c in reversed(a):z=z*x+c
    return z
def comp(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inverse(a):return tuple(a.index(i) for i in range(len(a)))
def closure(gens,n):
    identity=tuple(range(n));seen={identity};stack=[identity]
    while stack:
        a=stack.pop()
        for g in gens:
            b=comp(g,a)
            if b not in seen:seen.add(b);stack.append(b)
    return frozenset(seen)
def order(a):
    seen=set();out=1
    for i in range(len(a)):
        if i in seen:continue
        j=i;k=0
        while j not in seen:seen.add(j);k+=1;j=a[j]
        out=lcm(out,k)
    return out
def lift(s,u):return tuple(2*s[i//2]+((i%2)^((u>>(i//2))&1)) for i in range(8))

def quartic_and_cubic():
    w=[Q(0),Q(1)]
    assert add(mul(w,mul([5,-1],[5,-1])),scale(mul([1,-1],[1,-1]),5))==[5,15,-5,1]
    B,C,D,E=Q(28,5),Q(6),Q(4,3),Q(1,33)
    t=[-B,-1];T=[-B,-2]
    Czt=add([C],scale(mul(w,t),-1))
    V=add([-D],scale(mul(w,Czt),-1));Z=add(mul(Czt,T),scale(V,-1))
    h=list(map(Q,[Q(104128,2475),Q(66752,275),Q(115408,275),Q(38752,125),Q(2652,25),Q(84,5),1]))
    assert h==add(mul(V,Z),scale(mul(T,T),-E))
    P=[Q(68935,6688),Q(3285047,66880),Q(345379,6080),Q(2937,128),Q(37245,9728),Q(4425,19456)]
    expr=add(add(mul(mul(P,P),T),scale(mul(V,mul(t,t)),-1)),scale(T,4*E))
    assert remainder(expr,h)==[0] and ev(h,-B/2)!=0
    f=[E,D,C,B,1]
    assert discriminant(f)==Q(2**28,3*5**4*11**3)

def signed_group_classification():
    s=(1,2,3,0);t=(1,0,2,3)
    S=[lift(s,u) for u in range(16)];T=[lift(t,u) for u in range(16)]
    groups={closure([a,b],8) for a in S for b in T}
    candidate=[H for H in groups if len(H)==48]
    identity=tuple(range(8));minus=lift(tuple(range(4)),15)
    split=[];nonsplit=[]
    for H in candidate:
        ker={g for g in H if all(g[2*i]//2==i for i in range(4))}
        assert ker=={identity,minus}
        is_split=any(len(closure([a,b],8))==24 for a in S if a in H for b in T if b in H)
        (split if is_split else nonsplit).append(H)
    assert len(split)==len(nonsplit)==8
    # Construct GL_2(F_3) on its nonzero vectors, paired by negation.
    reps=[(1,0),(0,1),(1,1),(1,2)]
    vectors=[v for a in reps for v in (a,tuple(-x%3 for x in a))]
    GL=set()
    for a in range(3):
      for b in range(3):
       for c in range(3):
        for d in range(3):
         if (a*d-b*c)%3:
          GL.add(tuple(vectors.index(((a*x+b*y)%3,(c*x+d*y)%3)) for x,y in vectors))
    GL=frozenset(GL);assert len(GL)==48
    W=[lift(s,u) for s in permutations(range(4)) for u in range(16)]
    orbit={frozenset(comp(comp(w,g),inverse(w)) for g in GL) for w in W}
    assert orbit==set(nonsplit)
    print('PASS: quartic square identities and all 256 signed-generator lifts; exceptional octic group GL_2(F_3).')

@lru_cache(None)
def set_partitions(n):
    if n==0:return ((),)
    out=[]
    for p in set_partitions(n-1):
        out.append(p+((n-1,),))
        for i in range(len(p)):out.append(p[:i]+(p[i]+(n-1,),)+p[i+1:])
    return tuple(out)
def act_exp(e,g):
    out=[0]*6
    for i,c in enumerate(e):out[g[i]]=c
    return tuple(out)

def sextic_resolvent():
    H=closure([(1,2,3,4,0,5),(5,2,1,4,3,0)],6)
    assert len(H)==120
    monomials={act_exp(e,g) for e in [(2,1,0,0,1,2),(2,0,1,1,0,2)] for g in H}
    assert len(monomials)==30
    stab={g for g in permutations(range(6)) if {act_exp(e,g) for e in monomials}==monomials}
    assert stab==set(H)
    reps=[tuple(range(6))]+[tuple(j if i==0 else 0 if i==j else i for i in range(6)) for j in range(1,6)]
    assert len({frozenset(act_exp(e,g) for e in monomials) for g in reps})==6
    # The rational sextic and its Newton sums through degree 36.
    f=[-143,-2574,-9009,-8580,-2145,-78,1]
    ps=[6]
    for k in range(1,37):
        z=sum(f[6-j]*ps[k-j] for j in range(1,min(k-1,6)+1))
        z+=k*f[6-k] if k<=6 else f[0]*ps[k-6]
        # For k>6 the last term has already appeared in the sum.
        if k>6:z-=f[0]*ps[k-6]
        ps.append(-z)
    @lru_cache(None)
    def msym(lam):
        ee=tuple(x for x in lam if x);z=0
        for part in set_partitions(len(ee)):
            c=1
            for block in part:c*=(-1)**(len(block)-1)*factorial(len(block)-1)*ps[sum(ee[i] for i in block)]
            z+=c
        den=1
        for m in Counter(ee).values():den*=factorial(m)
        assert z%den==0
        return z//den
    powers={(0,)*6:1};traces=[]
    for k in range(1,7):
        nxt=defaultdict(int)
        for a,c in powers.items():
            for b in monomials:nxt[tuple(x+y for x,y in zip(a,b))]+=c
        powers=nxt;parts=defaultdict(int)
        for a,c in powers.items():parts[tuple(sorted(a,reverse=True))]+=c
        total=0
        for lam,c in parts.items():
            stabsize=1
            for v in Counter(lam).values():stabsize*=factorial(v)
            assert (c*stabsize)%120==0
            total+=(c*stabsize//120)*msym(lam)
        traces.append(total)
    coeff=[1]
    for k in range(1,7):
        z=-sum(coeff[k-j]*traces[j-1] for j in range(1,k+1));assert z%k==0;coeff.append(z//k)
    expected=[1,-37039860,539225541438012,-3942671653689312237408,
      15338164968073655312880193776,-30265322161726791556160569383235392,
      23774753760068158618285790320146880274496]
    assert coeff==expected
    R=list(reversed(coeff));assert ev(R,3537534)==0
    assert resultant(R,[i*R[i] for i in range(1,len(R))])!=0
    # H has derived subgroup of order 60 with no element of order six.
    comm={comp(comp(comp(a,b),inverse(a)),inverse(b)) for a in H for b in H}
    derived=closure(comm,6);assert len(derived)==60 and all(order(a)!=6 for a in derived)
    assert len({(g[0],g[1],g[2]) for g in H})==6*5*4
    # Every three-subset sign vector is an H-conjugate, and their span is full.
    masks={sum(1<<g[i] for i in range(3)) for g in H};assert len(masks)==20
    span={0}
    for a in masks:span|={x^a for x in list(span)}
    assert len(span)==64
    print('PASS: sextic invariant stabilizer PGL_2(F_5), exact six-value resolvent, rational simple root, and full six-sign kernel.')

if __name__=='__main__':
    quartic_and_cubic();signed_group_classification();sextic_resolvent()
