"""Replay all exact finite certificates for the seven A_(n,p,2) families.

The generating search used FLINT factorization. This replay does not factor
any polynomial: large-prime cycles and all small-degree transpositions are
checked independently by Frobenius gcd identities. Cutoffs use Fraction only.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json
import time
from flint import nmod_poly, fmpz_poly

ROOT=Path(__file__).parent
CUTOFFS={3:170,5:170,7:170,11:192,13:375,17:648,19:1536}
ROOT_CUTOFFS={3:3,5:3,7:3,11:4,13:5,17:6,19:8}


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def coefficients(n,p):
    a=[1,p+1]+[p+2]*(n-2)+[p]
    if n%2==0:
        b=[1]
        for v in a[1:-1]:
            b.append(v-b[-1])
        assert b[-1]==p
        a=b
    return a


def exp_bounds(x,N=80):
    assert x>=0 and x<N+2
    term=Q(1);s=term
    for k in range(1,N+1):
        term*=x/k
        s+=term
    nxt=term*x/(N+1)
    return s,s+nxt/(1-x/(N+2))


def atan_bounds(x,N):
    assert 0<x<1
    s=sum(((-1)**k*x**(2*k+1)/(2*k+1) for k in range(N)),Q())
    t=(-1)**N*x**(2*N+1)/(2*N+1)
    return min(s,s+t),max(s,s+t)


def verify_constants():
    a,b=atan_bounds(Q(1,5),12)
    c,d=atan_bounds(Q(1,239),4)
    pi_lower,pi_upper=16*a-4*d,16*b-4*c
    assert pi_lower>Q(314159,100000) and pi_upper<Q(22,7)
    # Convexity/trapezoidal integration gives gamma>H_n-log n-1/(2n).
    H=sum((Q(1,k) for k in range(1,101)),Q())
    assert exp_bounds(H-Q(1,200)-Q(5772,10000))[0]>100
    assert exp_bounds(Q(2531,1000))[1]<4*pi_lower
    zeta_upper=sum((Q(1,k**3) for k in range(1,11)),Q())+Q(1,200)
    assert zeta_upper<Q(1203,1000)
    assert 27*11*Q(1203,1000)<Q(71,10)**3
    constant=Q(31082,10000)
    logp={3:Q(1099,1000),5:Q(1610,1000),7:Q(1946,1000),
          11:Q(2398,1000),13:Q(2565,1000),17:Q(2834,1000),
          19:Q(2945,1000)}
    logB={3:Q(1705,1000),5:Q(1932,1000),7:Q(2157,1000),
          11:Q(2519,1000),13:Q(2664,1000)}
    for p in CUTOFFS:
        assert exp_bounds(logp[p])[0]>p
        k=ROOT_CUTOFFS[p];r=k**3
        lower=constant-Q(71,10*k*k)
        if p<17:
            B=p+1+Q(9,2*p)
            assert exp_bounds(logB[p])[0]>B
            upper=logB[p]+logp[p]/r
        else:
            A=p*p+p+10+(2*p*logp[p]+4)/r
            logA=Q(5758 if p==17 else 5967,1000)
            assert exp_bounds(logA)[0]>A
            upper=logA/2+logp[p]/r
        assert lower>upper,(p,lower,upper)
        assert CUTOFFS[p]>=3*r and CUTOFFS[p]>=170


def assemble():
    rows=[]
    for p,N in CUTOFFS.items():
        source=(ROOT/'offset11_frobenius.json' if p==3
                else ROOT/f'prime{p}_b2_frobenius.json')
        data=json.loads(source.read_text())
        selected=[dict(r,p=p) for r in data if r['n']<=N]
        assert [r['n'] for r in selected]==list(range(2,N+1))
        rows.extend(selected)
    result={'cutoffs':CUTOFFS,'records':rows}
    (ROOT/'prime_leading_b2_certificates.json').write_text(
        json.dumps(result,indent=2)+'\n')
    return result


def verify_record(row):
    p,n,D=row['p'],row['n'],row['degree']
    a=coefficients(n,p)
    assert len(a)-1==D and D%2==1
    local=nmod_poly(list(reversed(a)),p)
    if D>=7:
        assert int(local[0])==0 and int(local[1])!=0
        assert local.gcd(local.derivative()).degree()<=2
    if D==1:
        assert row['kind']=='linear'
        return
    q=row['q'];assert prime(q) and q!=p
    f=nmod_poly(a,q);x=nmod_poly([0,1],q)
    assert f.degree()==D and f.gcd(f.derivative()).degree()==0
    if row['kind']=='large_prime_cycle':
        ell=row['cycle']
        assert prime(ell) and 2*ell>D and ell<=D-3
        linear=f.gcd(x.pow_mod(q,f)-x).degree()
        part=f.gcd(x.pow_mod(q**ell,f)-x).degree()
        # Since ell is prime, the difference counts exactly ell-degree
        # factors. Since 2ell>D, there can be only one of them.
        assert part-linear==ell
    elif row['kind']=='transposition_prime_degree':
        assert D in (3,5,7) and prime(D)
        s={j:f.gcd(x.pow_mod(q**j,f)-x).degree() for j in (1,2,3,4,6)}
        assert s[2]-s[1]==2
        assert s[4]-s[2]==0
        assert s[6]-s[3]-s[2]+s[1]==0
    else:
        raise AssertionError(row['kind'])


def verify_formula_diagnostics():
    exceptions=[]
    for p in CUTOFFS:
        for n in range(2,101):
            f=fmpz_poly(list(reversed(coefficients(n,p))))
            delta=int(f.discriminant())
            C=fmpz_poly([p*(n-1),(p*p+2)*n-4,p*(3*n-1),2*n])
            a=[0]*(n+2)
            for j,v in [(0,-p),(1,-2),(n-1,1),(n,p),(n+1,1)]:
                a[j]+=v
            J=fmpz_poly(a)
            P=fmpz_poly([1,p,1]);Y=fmpz_poly([0,1])
            assert Y*P*J.derivative()-((n-1)*P+Y*P.derivative())*J==C
            even=int(n%2==0)
            numerator=(-1)**(n*(n+1)//2)*4**even*int(C.resultant(J))
            denominator=p*(p*p-4)*((p+2)*n-2)**2*((p-2)*n+2)**(2*even)
            assert numerator==denominator*delta
            if n<=6 and delta%p==0:
                exceptions.append((p,n,delta))
            if n>=7:
                c=list(reversed(coefficients(n,p)))
                S1=-Q(c[1],c[0])
                S2=Q(c[1],c[0])**2-2*Q(c[2],c[0])
                assert -2*S2+2*p*S1<=4
    assert exceptions==[(7,3,-4319)]
    assert 4319==7*617 and 4319%49!=0 and prime(617)
    assert (1+8+9+7)%5==0 and (3+16+9)%5!=0
    assert (-7)%5==3 and pow(3,2,5)==4
    # Independent finite algebra checks for the torus identity.
    from sympy import symbols,I,expand
    x,y,z=symbols('x y z')
    s=x+y+z;v=x*y*z
    sin=[(a-1/a)/(2*I) for a in (x,y,z)]
    difference=10-sum(a*a+1/(a*a) for a in (x,y,z))-(s-v)*(1/x+1/y+1/z-1/v)
    assert expand(difference-2*sum((sin[i]-sin[j])**2
                                  for i in range(3) for j in range(i)))==0


def main():
    started=time.monotonic()
    data=assemble()
    verify_constants()
    verify_formula_diagnostics()
    totals={}
    for i,row in enumerate(data['records'],1):
        verify_record(row)
        totals[row['p']]=totals.get(row['p'],0)+1
        if i%200==0:
            print('Replayed',i,'records;',round(time.monotonic()-started,2),'seconds',flush=True)
    assert totals=={p:N-1 for p,N in CUTOFFS.items()}
    print('VERIFIED:',len(data['records']),'finite prime-leading seeds;',totals,
          '; exact cutoff comparisons; 693 cubic identities and resultant formulas;',
          'all low-degree good-prime conditions and the unique cubic exception;',
          'reciprocal Newton inequalities and the exact torus identity.',
          flush=True)
    print('Elapsed seconds:',round(time.monotonic()-started,3),flush=True)


if __name__=='__main__':
    main()
