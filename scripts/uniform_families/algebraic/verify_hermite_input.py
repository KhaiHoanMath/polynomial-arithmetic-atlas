"""Exact standard-library replay of the finite signed-Hermite inputs.
No symbolic algebra package or polynomial factorization routine is used.
"""
from math import factorial,isqrt
from fractions import Fraction
import json
from pathlib import Path

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def qcoeff(m,delta=0):
    n=2*m+delta
    return [(-1)**(m-j)*factorial(n)//(factorial(m-j)*factorial(2*j+delta)) for j in range(m+1)]

def evaluate(cs,x,p):
    v=0
    for c in reversed(cs):v=(v*x+c)%p
    return v

def determinant_bareiss(matrix):
    a=[row[:] for row in matrix];n=len(a);prev=1;sgn=1
    for k in range(n-1):
        if not a[k][k]:
            row=next((i for i in range(k+1,n) if a[i][k]),None)
            if row is None:return 0
            a[k],a[row]=a[row],a[k];sgn=-sgn
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=a[i][j]*pivot-a[i][k]*a[k][j]
                assert num%prev==0
                a[i][j]=num//prev
        for i in range(k+1,n):a[i][k]=0
        prev=pivot
    return sgn*a[-1][-1]

def discriminant(cs):
    n=len(cs)-1
    p=list(reversed(cs));dp=[j*cs[j] for j in range(1,n+1)][::-1]
    width=2*n-1;rows=[]
    for shift in range(n-1):rows.append([0]*shift+p+[0]*(width-shift-len(p)))
    for shift in range(n):rows.append([0]*shift+dp+[0]*(width-shift-len(dp)))
    return (-1)**(n*(n-1)//2)*determinant_bareiss(rows)//cs[-1]

def verify():
    # Every interval row in the proof, and each exceptional two-prime case.
    choices=[(1,m,[3]) for m in [2]]+[(1,3,[5,7])]
    choices += [(1,m,[7]) for m in range(4,7)]
    choices += [(0,4,[5]),(0,7,[11,13])]
    choices += [(0,m,[13]) for m in range(8,13)]
    choices += [(0,m,[17]) for m in range(13,17)]
    choices += [(0,m,[29]) for m in range(17,25)]
    for delta,m,ps in choices:
        weights=[]
        for p in ps:
            assert prime(p) and m<p<=2*m+delta
            weights.append((p+1-2*delta)//2)
        assert any(0<k<m for k in weights)
        assert any(k%2 for k in weights)
    # The only two finite-field one-flip certificates needed.
    modular=[(2,5,[3,4]),(3,23,[4,12,14])]
    for m,p,roots in modular:
        cs=qcoeff(m)
        assert prime(p) and len(roots)==m and len(set(roots))==m
        assert all(r%p and evaluate(cs,r,p)==0 for r in roots)
        assert sum(pow(r,(p-1)//2,p)==p-1 for r in roots)==1
    # The only two exceptional norm/discriminant decisions needed.
    vals=[(5,30240,2**40*3**12*5**7*7**3,210,35),
          (6,665280,2**61*3**18*5**7*7**3*11**5,1155,770)]
    for m,d,disc,ds,Ds in vals:
        cs=qcoeff(m)
        assert (-1)**m*cs[0]==d
        assert discriminant(cs)==disc
        assert d%ds==0 and isqrt(d//ds)**2==d//ds
        assert disc%Ds==0 and isqrt(disc//Ds)**2==disc//Ds
        assert ds not in (1,Ds)
        for a in (ds,Ds):
            assert all(a%(p*p) for p in range(2,isqrt(a)+1))
        assert prime(7) and m<7<=2*m and (7+1)//2==4<m
    result={'status':'verified','local_choice_rows':len(choices),
            'finite_field_certificates':len(modular),'exact_discriminants':len(vals),
            'external_inputs':'Laishram ±1/2 S_m; Nagura; Cullinan–Hajir modulo-four interval'}
    Path(__file__).with_name('hermite_input_verification.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))

if __name__=='__main__':verify()
