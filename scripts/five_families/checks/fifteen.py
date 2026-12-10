"""Degree 15. Run python fifteen.py using NumPy and python-flint.
Set GP to the path of the PARI/GP executable if gp is not on PATH.
"""
from itertools import product
from math import comb, gcd, isqrt, prod
import os
import subprocess
import numpy as np
from flint import nmod_poly

if not __debug__:
    raise RuntimeError("Use plain Python with assertions enabled")

P = (2,3,5,7,11,13)
J = {3:[0,3,6,9,12,15], 5:[0,5,10,15], 7:[1,7,8,14]}
LIMIT = {3:193, 5:281, 7:197}
INITIAL = {3:8889062, 5:30244428, 7:641520}
FINAL = {3:22, 5:22, 7:18}
EDGES = {
    1:[(8,1),(4,1),(2,1),(2,1),(5,0),(14,0)],
    8:[(7,0),(3,2),(2,1),(2,1),(2,1),(2,1)]
};


def val(n,p):
    if n == 0:
        return 1000
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e


def check_edges():
    for j in (1,8):
        for p,(E,A) in zip(P,EDGES[j]):
            c = val(comb(15,j),p)
            assert p**E > 15 and E > A and A == c+val(15-j,p)
            for i in range(16):
                if i == j:
                    continue
                h = E-c+val(comb(15,i),p)-val(i-j,p)
                assert h*(15-j) >= (i-j)*(E-A)


def coefficients(k,p):
    S = J[k]
    options = set()
    for j in S:
        for e in range(21):
            H = [min(e,val(j-i,p)) for i in S]
            if k == 7:
                def allowed(i,z):
                    E,A = EDGES[i if i in (1,8) else 15-i][P.index(p)]
                    return z < E or (z-A)%7 == 0
                if not all(allowed(i,z) for i,z in zip(S,H)):
                    continue
            options.add(tuple(p**(z%k) for z in H))
    return sorted(options)


def mask(q,n,k):
    f = nmod_poly([comb(n,i) for i in range(15,-1,-1)],q)
    factors = f.factor()[1]
    if k == 7:
        # A nonsquarefree reduction gives no extra restriction here.
        return int(any(e != 1 for g,e in factors)
                   or all(g.degree()%7 for g,e in factors))
    v = 1
    for g,e in factors:
        for _ in range(e):
            v |= v << g.degree()
    # Bits at h-1 encode the possible degrees h.
    return (v>>1) & (16 if k == 3 else 111)


def sieve(k,q):
    S = J[k]
    H = [pow(i,(q-1)//k,q) for i in range(q)]
    A = sorted(set(H)-{0})
    assert len(A) == k and k**len(S) < 2**16
    Z = np.array([A.index(i) if i else 0 for i in H],dtype=np.uint16)
    R = np.zeros(k**len(S),dtype=np.uint8)
    for n in range(q):
        B = mask(q,n,k)
        if not B:
            continue
        def choices(j):
            if j != n:
                return [Z[(n-j)%q]]
            return [Z[(r*comb(15,j))%q] for r in (j,15-j)
                    if r and r%k == 0]
        for T in product(*(choices(j) for j in S)):
            R[sum(int(t)*k**i for i,t in enumerate(T))] |= B

    def apply(W):
        X = np.zeros(len(W),dtype=np.uint16)
        for i in range(len(S)):
            X += Z[W[:,i]%q]*k**i
        return R[X]
    return apply


def run(k):
    S = J[k]
    options = [coefficients(k,p) for p in P]
    assert prod(map(len,options)) == INITIAL[k]
    for i in range(len(S)):
        assert prod(max(t[i] for t in B) for B in options) < 2**63
    D = [np.array(B,dtype=np.int64) for B in options]
    # Chunk the first test by the exponent pattern at 13.
    W = D[0]
    for V in D[1:-1]:
        W = (W[:,None,:]*V[None,:,:]).reshape((-1,len(S)))
    Q = [q for q in range(17,LIMIT[k]+1) if q%k == 1
         and all(q%d for d in range(2,isqrt(q)+1))]
    T = sieve(k,Q[0])
    L = []
    for v in D[-1]:
        B = W*v
        M = T(B)
        if np.any(M):
            L.append(np.column_stack([B[M>0],M[M>0]]))
    W = np.vstack(L)
    print(k,Q[0],len(W),flush=True)
    for q in Q[1:]:
        W[:,-1] &= sieve(k,q)(W)
        W = W[W[:,-1]>0]
        print(k,q,len(W),flush=True)
    assert len(W) == FINAL[k]
    V = sorted(W[:,:-1].tolist())
    print("Surviving vectors",V,flush=True)
    return V


def equations(k,V):
    S = J[k]
    R = []
    for t in V:
        # Choose distinct coefficients with least product after cancellation.
        candidate = []
        for i in range(len(t)):
            for j in range(i+1,len(t)):
                g = gcd(t[i],t[j])
                gap = S[j]-S[i]
                assert gap%g == 0
                if t[i] != t[j]:
                    a,b = t[i]//g,t[j]//g
                    candidate.append((a*b,i,j,a,b,gap//g))
        _,i,j,a,b,d = min(candidate)
        R.append([k,a,b,d,S[i],t[i]])
    return R


GP_CODE = r"""
test15(c,msg)={if(!c,error(msg))};
thues15()={
  my(C=List(),forms=Map());
  for(i=1,#R,
    my(k=R[i][1],a=R[i][2],b=R[i][3],d=R[i][4],j=R[i][5],z=R[i][6],key=[k,a,b,d],Z);
    if(!mapisdefined(forms,key,&Z),
       my(f=a*x^k-b);
       test15(polisirreducible(f),"binomial irreducibility");
       Z=thue(thueinit(f,1),d);
       mapput(forms,key,Z));
    for(u=1,#Z,
      my(U=Z[u][1],V=Z[u][2],n=j+z*U^k);
      test15(a*U^k-b*V^k==d,"Thue solution");
      if(U>0 && V>0 && n>=17,listput(C,[k,n]))));
  C=Set(Vec(C));
  print("Distinct equations ",#forms);
  print("Indices ",C);
  test15(#forms==27 && C==[[3,128],[3,256],[3,259],[3,265],[3,640],[5,35]],"indices");
  my(P=[227,47,53,47,103,179]);
  for(i=1,#C,
     my(f=sum(j=0,15,binomial(C[i][2],j)*x^(15-j)));
     test15(polisirreducible(f*Mod(1,P[i])),"irreducible reduction"));
  print("All degree-15 checks passed.")
};
iferr(thues15(),err,print(err);quit(1));
"""


if __name__ == "__main__":
    check_edges()
    R = []
    for k in (3,5,7):
        vectors = run(k)
        eqs = equations(k,vectors)
        print("Selected equations, total and distinct",
              k,len(eqs),len({tuple(t[:4]) for t in eqs}),flush=True)
        R.extend(eqs)
    result = subprocess.run([os.environ.get("GP","gp"),"-f","-q","-s","100000000"],
                            input="R="+str(R)+";\n"+GP_CODE,
                            text=True,stdout=subprocess.PIPE)
    print(result.stdout,end="")
    result.check_returncode()
    assert result.stdout.rstrip().endswith("All degree-15 checks passed.")
