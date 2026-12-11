#!/usr/bin/env python3
"""Exact finite-sum normalization checks; the accompanying proofs are uniform."""
import json
from functools import lru_cache
from pathlib import Path
import sympy as s

Y,beta,b,q=s.symbols('Y beta b q')

@lru_cache(None)
def gb(n,k):
    if k<0 or k>n:return s.Integer(0)
    if k==0 or k==n:return s.Integer(1)
    return s.expand(gb(n-1,k-1)+q**k*gb(n-1,k))

def poch(a,Q,k):return s.prod(1-a*Q**j for j in range(k))
def lam(n,k,Q):return (-1)**k*Q**(k*(k-1)//2-(n-1)*k)*gb(n,k).subs(q,Q)

def hahn(n,alpha,B,N,y):
    T=n+alpha+B+1
    return sum(s.rf(-n,k)*s.rf(T,k)*s.rf(-y,k)*s.rf(alpha+1+k,n-k)*s.rf(-N+k,n-k)/s.factorial(k) for k in range(n+1))/s.rf(T,n)

def qhahn(n,alpha,B,N,Q,y):
    A=alpha*Q;T=alpha*B*Q**(n+1);cut=Q**(-N)
    return sum(lam(n,k,Q)*poch(T,Q,k)*poch(y,Q,k)*poch(A*Q**k,Q,n-k)*poch(cut*Q**k,Q,n-k) for k in range(n+1))/poch(T,Q,n)

def little(n,a,B,Q,y):
    A=a*Q;T=a*B*Q**(n+1)
    return sum(lam(n,k,Q)*poch(T,Q,k)*poch(A*Q**k,Q,n-k)*y**k for k in range(n+1))/(lam(n,n,Q)*poch(T,Q,n))

checks={}
count=0
for N in [5,7]:
    for n in range(1,6):
        for shift in range(1,n+1):
            m=n-shift
            lhs=hahn(n,-shift,beta,N,Y)
            rhs=s.prod(Y-j for j in range(shift))*hahn(m,shift,beta,N-shift,Y-shift)
            assert s.cancel(lhs-rhs)==0
            count+=1
checks['Hahn_all_singular_shift_identities']=count

count=0
for Q in [s.Rational(1,2),s.Integer(2),s.Integer(-2)]:
    N=6
    for n in range(1,6):
        for shift in range(1,n+1):
            m=n-shift
            lhs=qhahn(n,Q**(-shift),beta,N,Q,Y)
            rhs=s.prod(Y-Q**(-j) for j in range(shift))*Q**(-shift*m)*qhahn(m,Q**shift,beta,N-shift,Q,Q**shift*Y)
            assert s.cancel(lhs-rhs)==0
            count+=1
        assert s.cancel(qhahn(n,0,beta,N,Q,Y)-s.prod(Y-Q**(j-N) for j in range(n)))==0
        count+=1
checks['qHahn_singular_and_zero_shape_identities']=count

count=0
for Q in [s.Rational(1,2),s.Integer(2),s.Integer(-2)]:
    for n in range(1,6):
        for shift in range(1,n+1):
            lhs=little(n,Q**(-shift),b,Q,Y)
            rhs=Y**shift*little(n-shift,Q**shift,b,Q,Y)
            assert s.cancel(lhs-rhs)==0
            count+=1
        assert s.cancel(little(n,0,b,Q,Y)-s.prod(Y-Q**j for j in range(n)))==0
        count+=1
checks['little_qJacobi_singular_and_zero_shape_identities']=count

def continuous(n,aa,bb,cc,dd,y):
    T=n+aa+bb+cc+dd-1
    A=aa+cc;D=aa+dd
    return s.I**n*sum(s.rf(-n,k)*s.rf(T,k)*s.rf(aa+s.I*y,k)*s.rf(A+k,n-k)*s.rf(D+k,n-k)/s.factorial(k) for k in range(n+1))/s.rf(T,n)

count=0
aa=s.Rational(1,3)
for n in range(1,6):
    for shift in range(1,n+1):
        cc=1-shift-aa
        for D in [s.Rational(2,3),1-min(n,shift+1),-n-1]:
            dd=D-aa
            active=[j for j in range(1,n+1) if aa+cc==1-j or aa+dd==1-j]
            R=max(active);m=n-R
            if aa+cc==1-R:cc1,dd1=cc+R,dd
            else:cc1,dd1=cc,dd+R
            lhs=continuous(n,aa,b,cc,dd,Y)
            rhs=s.prod(Y-s.I*(aa+j) for j in range(R))*continuous(m,aa+R,b,cc1,dd1,Y)
            assert s.cancel(lhs-rhs)==0
            count+=1
checks['continuous_Hahn_all_singular_triples']=count

result={'status':'PASS','checks':checks,'total_exact_identities':sum(checks.values()),'proof_role':'Finite-sum transcription checks; all-index proofs are in the companion markdown.'}
Path(__file__).with_name('fixed_shape_hahn_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
