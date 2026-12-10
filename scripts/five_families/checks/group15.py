"""A transitive subgroup of S15 with a (2^7,1) and a 7-element."""
from collections import Counter
E=bytes(range(256))
g=bytes([(i//7)*7+(i+1)%7 for i in range(14)])+E[14:]
def powers(g,n):
    r=[g]
    for i in range(n-2):
        r.append(r[-1].translate(g))
    assert r[-1].translate(g)==E
    return r
G=powers(g,7)

def check(f):
    hit=0
    A=[]
    for j in range(15):
        if hit&(1<<j):continue
        i=j
        u=0
        while not hit&(1<<i):
            u+=1
            hit|=1<<i
            i=f[i]
        A.append(u)
    return any(a in A and sum(x%a==0 for x in A)==1 for a in (2,3,5,7,11))

def match(S,T):
    if not S:
        yield bytes(T)
        return
    a=S[0]
    for i,b in enumerate(S[1:],1):
        T[a]=b;T[b]=a
        yield from match(S[1:i]+S[i+1:],T)

def involutions():
    for fix in range(1,14):
        T=bytearray(E)
        T[0]=14;T[14]=0
        yield from match([j for j in range(1,14) if j!=fix],T)

def word(h):
    if all(h[x]<7 for x in range(1,7)):return 0
    L=[u.translate(h) for u in G]
    S=E,
    for k in range(1,4):
        Z=[]
        for a in S:
            for b in L:
                w=a.translate(b)
                if check(w):return k
                Z.append(w)
        S=Z
    raise ArithmeticError(list(h[:15]))

if __name__=='__main__':
    result=Counter(map(word,involutions()))
    print(result)
    assert result=={0:1575,1:116445,2:16863,3:252}
