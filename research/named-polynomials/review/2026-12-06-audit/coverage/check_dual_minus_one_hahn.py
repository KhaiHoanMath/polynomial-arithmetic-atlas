#!/usr/bin/env python3
"""Check the two continued dual -1 Hahn formulas against their recurrence."""
import sympy as S
x,alpha,beta,N=S.symbols('x alpha beta N')

def hyper_monic(m,a,b,c):
    return S.expand(16**m*sum((-1)**k*S.binomial(m,k)*S.rf(a+x/4,k)*S.rf(a-x/4,k)*S.rf(b+k,m-k)*S.rf(c+k,m-k) for k in range(m+1)))

for branch in (0,1):
    tau=2*N+2-alpha-beta if branch==0 else beta-alpha
    def u(j):
        if branch==0:
            return 4*j*(alpha-j) if j%2==0 else 4*(N-j+1)*(j+beta-N-1)
        return 4*j*(N+1-j) if j%2==0 else 4*(alpha+j)*(beta+N+1-j)
    pm,p=0,S.Integer(1)
    for n in range(1,8):
        j=n-1
        pn=S.expand((x-(-1)**j*tau)*p-u(j)*pm)
        m,delta=divmod(n,2)
        if branch==0:
            a=(2-alpha-beta)/4;b=-N/2+delta;c=1-alpha/2
        else:
            a=(alpha+beta+2)/4;b=(1-N)/2;c=(alpha+1)/2+delta
        hn=S.expand((x-tau)**delta*hyper_monic(m,a,b,c))
        assert S.expand(pn-hn)==0,(branch,n)
        pm,p=p,pn
print('Passed: both continued parity formulas agree with the published recurrences in degrees 1..7.')
