"""Exact block tests for the necklace-derivative article, Python 3.9+.
Prime support of size at most four is covered by Proposition 3.
Run with python3 verify_necklace.py. No external libraries required.
"""
from itertools import combinations
from math import gcd,prod,isqrt
if not __debug__:
    raise SystemExit("Use Python without -O or -OO")


def digits(A,p):
    """Minimum of Lemma 2 over all choices of the branch."""
    if len(A)==1:
        return 0
    classes={}
    for a in A:
        classes.setdefault(a%p,[]).append(a//p)
    if min(map(len,classes.values()))==1:
        return len(classes)-1
    return len(classes)-1+p*min(digits(C,p) for C in classes.values())


def ds(ps):
    """All divisors of a squarefree integer given by its prime support."""
    values=[1]
    for p in ps:
        values.extend([p*x for x in values])
    return values


def test(ps):
    """True means all nontrivial block sizes have been excluded."""
    m=prod(ps)
    lam=gcd(*(p-1 for p in ps))
    r=ps[-1]
    D=(m-1)//lam
    # At the largest prime B>r forces t_r>=r, so a smaller
    # multiplicity bound first gives k | (r-1)/lambda.
    if digits(ds(ps[:-1]),r)<r:
        c=(r-1)//lam
        for i in range(len(ps)-2,0,-1):
            if c<=ps[1]:
                return True
            p=ps[i]
            if digits(ds(ps[:i]+ps[i+1:]),p)>=prod(ps[i+1:]):
                break
            c=gcd(c,(p-1)//lam)
        if c<=ps[1]:
            return True
        ks=[k for k in range(ps[1]+1,c+1) if c%k==0 and D%k==0]
    else:
        ks=[k for i in range(2,isqrt(D)+1) if D%i==0 for k in {i,D//i}
            if k>ps[1] and D//k>r]
    for k in ks:
        B=D//k
        if B<=r:
            continue
        for i in range(len(ps)-1,-1,-1):
            p=ps[i]
            h=m//p*((p-1)//lam)
            if h%k==0:
                continue
            exponents=ds(ps[:i]+ps[i+1:])
            bound=digits(exponents,p)
            def feasible(t):
                if h%t:
                    return False
                power=p
                while power<=t:
                    classes={}
                    for d in exponents:
                        classes.setdefault(d%power,[]).append(d)
                    minimal=min((max(A)-min(A))//power for A in classes.values())
                    if lam*(k*t-h)>minimal*bound:
                        return False
                    power*=p
                return True
            if not any(feasible(t) for t in range((h+k-1)//k,min(B-(p==r),bound)+1)):
                break
        else:
            return False
    return True


def primes_upto(N):
    s=bytearray([1])*(N+1)
    for p in range(2,N+1):
        if s[p]:
            yield p
            for j in range(p*p,N+1,p):
                s[j]=0


def run(N):
    primes=list(primes_upto(N//210))
    counts={}
    bad=[]
    def extend(i,ps,left):
        if len(ps)>=5:
            counts[len(ps)]=counts.get(len(ps),0)+1
            if not test(ps):
                bad.append((prod(ps),ps))
        for j in range(i,len(primes)):
            p=primes[j]
            if p**max(1,5-len(ps))>left:
                break
            extend(j+1,ps+[p],left//p)
    extend(0,[],N)
    print(N,counts,len(bad),bad[:8],flush=True)
    assert not bad
    if N==10**8:
        assert counts=={5:3884936,6:605939,7:38186,8:516}


def small_degrees():
    """Check the degree list in Section 5 and the numerical example in Section 9."""
    by_degree={}
    for p,q,r in combinations(primes_upto(130),3):
        D=(p*q*r-1)//gcd(p-1,q-1,r-1)
        if D<=130:
            by_degree.setdefault(D,[]).append((p,q,r))
    assert sorted(by_degree)==[29,41,52,65,69,77,82,97,101,109,113,115,127,129]
    assert by_degree[52]==[(3,5,7)]
    assert all(37087%d for d in range(2,isqrt(37087)+1))


if __name__=="__main__":
    small_degrees()
    run(10**8)
