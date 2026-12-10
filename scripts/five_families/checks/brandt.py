"""Eliminate the six residual degree-13 equations of radical 2310.

Run python brandt.py with numpy and python-flint. All calculations are
integral or over F_13. The auxiliary involutions are checked as graph
symmetries on the full vertex set before any restriction of matrices.
"""
from functools import lru_cache
from itertools import product
from math import isqrt
import numpy as np
from flint import nmod_mat

if not __debug__:
    raise RuntimeError("Use plain Python with assertions enabled")

PAIRS = [(2_560,168_399), (2_187,394_240), (385,22_674_816),
         (11,25_395_793_920), (11,88_179_840), (7,5_111_040)]
P = (2,3,5,7,11)
Q = (53,79,131,157,313)
# Basis of the maximal order in (-2,-13), in coordinates scaled by 4.
B = ((4,0,0,0), (0,4,0,0), (2,2,2,0), (2,1,0,1))


def coordinates(v):
    a,b,c,d = v
    assert c%2 == 0 and (a-c-2*d)%4 == 0 and (b-c-d)%4 == 0
    return ((a-c-2*d)//4, (b-c-d)//4, c//2, d)


def quatmul(v,w):
    a,b,c,d = v
    e,f,g,h = w
    z = (a*e-2*b*f-13*c*g-26*d*h, a*f+b*e+13*(c*h-d*g),
         a*g+c*e+2*(d*f-b*h), a*h+d*e+b*g-c*f)
    assert all(x%4 == 0 for x in z)
    return coordinates(tuple(x//4 for x in z))


MULT = [[quatmul(u,v) for v in B] for u in B]


def multiply(v,w,p):
    return tuple(sum(v[i]*w[j]*MULT[i][j][k] for i in range(4)
                     for j in range(4))%p for k in range(4))


def splitting(p):
    # Left multiplication on a two-dimensional left ideal. Choose a
    # nontrivial idempotent v, and a basis v,w of its left ideal.
    E = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    for v in product(range(p),repeat=4):
        if v not in (E[0],(0,0,0,0)) and multiply(v,v,p) == v:
            break
    else:
        raise ArithmeticError("idempotent")
    for y in E:
        w = multiply(y,v,p)
        R = {tuple((a*v[i]+b*w[i])%p for i in range(4)):(a,b)
             for a in range(p) for b in range(p)}
        if len(R) == p*p:
            break
    else:
        raise ArithmeticError("ideal basis")
    # Checking these coordinates exist also checks stability.
    W = [R[multiply(y,v,p)] + R[multiply(y,w,p)] for y in E]
    assert nmod_mat(W,p).rank() == 4
    return W


SPLIT = {p:splitting(p) for p in P}


def splitcoords(v,p):
    return tuple(sum(v[i]*SPLIT[p][i][j] for i in range(4))%p
                 for j in range(4))


def normelts(q):
    # One representative modulo signs of each element of norm q.
    L = []
    for d in range(isqrt(16*q//26)+1):
        r = 16*q-26*d*d
        for c in range(-isqrt(r//13),isqrt(r//13)+1):
            if c%2:
                continue
            t = r-13*c*c
            for b in range(-isqrt(t//2),isqrt(t//2)+1):
                if (b-c-d)%4:
                    continue
                u = t-2*b*b
                a = isqrt(u)
                if a*a != u:
                    continue
                for x in {a,-a}:
                    if (x-c-2*d)%4 == 0 and (d,c,b,x)>(0,0,0,0):
                        L.append(coordinates((x,b,c,d)))
    assert len(set(L)) == len(L) == (q+1 if q>1 else 1)
    return L


assert normelts(1) == [(1,0,0,0)]
VERT = np.array(list(product(*(range(p+1) for p in P))), dtype=np.int32)
SIZE = len(VERT)
assert SIZE == 6912


def moves(q):
    # Local points numbered 0 through p, with p standing for infinity.
    # For a singular action the kernel point has image code -1.
    for v in normelts(q):
        S = []
        for p in P:
            a,b,c,d = splitcoords(v,p)
            assert (a*d-b*c-q)%p == 0
            def act(t):
                u,w = (t,1) if t<p else (1,0)
                u,w = (a*u+c*w)%p, (b*u+d*w)%p
                return u*pow(w,-1,p)%p if w else p if u else -1
            row = [act(t) for t in range(p+1)]
            if q != p:
                assert sorted(row) == list(range(p+1))
            else:
                assert row.count(-1) == 1 and len(set(row)) == 2
            S.append(row)
        yield S


def involution(p):
    j = P.index(p)
    W = np.full(SIZE,-1,dtype=np.int32)
    for S in moves(p):
        t = S[j].index(-1)
        R = np.flatnonzero(VERT[:,j] == t)
        assert max(W[R]) == -1
        I = 0
        for i,r in enumerate(P):
            y = max(S[j]) if i == j else np.array(S[i])[VERT[R,i]]
            I = I*(r+1)+y
        W[R] = I
    assert min(W) >= 0 and np.array_equal(W[W],np.arange(SIZE))
    return W


SYMMETRIES = [involution(p) for p in P[1:]]
for U in SYMMETRIES:
    for V in SYMMETRIES:
        assert np.array_equal(U[V], V[U])


def neighbors(q):
    N = np.empty((SIZE,q+1),dtype=np.int32)
    for j,S in enumerate(moves(q)):
        I = 0
        for i,p in enumerate(P):
            I = I*(p+1)+np.array(S[i])[VERT[:,i]]
        N[:,j] = I
    # Compare multisets with multiplicity, not just the neighbor sets.
    D = np.sort(N,axis=1)
    for W in SYMMETRIES:
        assert np.array_equal(D[W],np.sort(W[N],axis=1))
    return N


GRAPHS = {q:neighbors(q) for q in Q}


def basis(signs):
    # Z[x] is the least representative of x's orbit, F[x] its sign
    # relative to the representative, or 0 for a conflicting stabilizer.
    Z = np.arange(SIZE,dtype=np.int32)
    F = Z*0+1
    for R,s in zip(SYMMETRIES,signs):
        F = np.where(Z == Z[R], np.where(F == s*F[R],F,0),
                     np.where(Z>Z[R],s*F[R],F))
        Z = np.minimum(Z,Z[R])
    V = np.unique(Z[F!=0])
    assert np.all(F[V] == 1)
    for R,s in zip(SYMMETRIES,signs):
        assert np.array_equal(F[R],s*F)
        assert np.array_equal(Z[R],Z)
    return V,np.searchsorted(V,Z),F


def restricted(q,V,K,F):
    r = len(V)
    T = np.zeros((r,r),dtype=np.int32)
    for I in GRAPHS[q][V].T:
        # A dead orbit adds zero regardless of its column index.
        T[np.arange(r),np.minimum(r-1,K[I])] += F[I]
    return nmod_mat(T.tolist(),13)


def symbol(x,p):
    r = pow(x,(p-1)//2,p)
    return -1 if r == p-1 else r


@lru_cache(None)
def choices(a,b,twist,q):
    W = {pow(u,13,q) for u in range(q)}
    T = set()
    for u in W:
        n = u*a%q
        if (n-13)*pow(b,-1,q)%q not in W:
            continue
        if n in (0,13):
            T.update([(-q-1)%13,(q+1)%13])
        else:
            T.add(-sum(symbol(twist*x*(x-n)*(x-13),q)
                       for x in range(q))%13)
    return T


def kernel(T):
    V,k = T.nullspace()
    assert k == T.ncols()-T.rank()
    if not k:
        return None
    K = nmod_mat([[V[i,j] for j in range(k)] for i in range(V.nrows())],13)
    assert K.rank() == k and (T*K).rank() == 0
    return K


def solve(signs):
    V,K,F = basis(signs)
    r = len(V)
    cases = [(a,b,t) for a,b in PAIRS for t in (1,-1)]
    X0 = nmod_mat(np.eye(r,dtype=np.int32).tolist(),13)
    spaces = [(cases,X0)]
    dimensions = [r]
    for q in Q:
        T = restricted(q,V,K,F)
        spaces_next = []
        for M,X in spaces:
            Y = T*X
            for t in sorted(set.union(*(choices(*u,q) for u in M))):
                Z = kernel(Y-X*t)
                if Z is not None:
                    sublist = [u for u in M if t in choices(*u,q)]
                    spaces_next.append((sublist,X*Z))
        spaces = spaces_next
        dimensions.append(sum(X.ncols() for M,X in spaces))
    print(signs,dimensions,flush=True)
    assert not spaces
    return dimensions


if __name__ == "__main__":
    print("Pairs",PAIRS)
    print("Primes",Q)
    all_dims = [solve(s) for s in product((-1,1),repeat=4)]
    totals = [sum(x) for x in zip(*all_dims)]
    print("Total dimensions",totals)
    assert totals[0] == SIZE and totals[-1] == 0
    print("All six degree-13 modular tests passed.")
