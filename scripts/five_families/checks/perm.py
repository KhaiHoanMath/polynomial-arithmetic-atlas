"""Independent elementary verification of the degree twelve group lemma."""
from itertools import combinations,permutations
I=bytes(range(12))
def cycles(*parts):
    g=list(range(256))
    for part in parts:
        for x,y in zip(part,part[1:]+part[:1]):g[x]=y
    return bytes(g)
def good(g):
    seen=0
    lengths=[]
    for x in range(12):
        if seen>>x&1:continue
        k=0
        while not seen>>x&1:
            seen|=1<<x
            k+=1
            x=g[x]
        lengths.append(k)
    return 7 in lengths or any(p in lengths and sum(j%p==0 for j in lengths)==1 for p in (3,5))
def powers(x,n):
    a=x
    r=[]
    for j in range(n-1):
        r.append(a)
        a=a.translate(x)
    assert a[:12]==I
    return r
G=powers(cycles(list(range(9)),list(range(9,12))),9)
def test(h):
    H=powers(h,5)
    S=[g.translate(z) for g in G for z in H]
    if any(good(s) for s in S):return 1
    if any(good(s.translate(t)) for s in S for t in S):return 2
    raise AssertionError(h[:12])
def pairs():
    for a,b in [(0,i) for i in (1,2,3,4,9)]+[(9,10)]:
        T=sorted(set(range(12))-{a,b})
        for D in combinations(T[1:],4):
            E=sorted(set(T[1:])-set(D))
            for d in permutations(D):
                if d[0]!=D[0]:continue
                for e in permutations(E[1:]):
                    yield cycles((T[0],)+d,(E[0],)+e)
if __name__=='__main__':
    from collections import Counter
    result=Counter(map(test,pairs()))
    print(result)
    assert result=={1:108384,2:480}
