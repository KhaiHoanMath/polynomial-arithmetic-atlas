#!/usr/bin/env python3
"""Exact classifiers for the families proved in Galois groups III.
Requires Python 3.10+, python-flint, sympy. See the report for hypotheses.
No general-purpose Galois-group algorithm is used.
"""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import sys
from math import factorial, gcd, isqrt, lcm
from flint import fmpz_poly
from sympy import divisors, factorint, totient

PRIMES=(3,5,7,11,13,17,19)

def square(a):
    return a>=0 and isqrt(a)**2==a

def show(a):
    if abs(a).bit_length()<12000:return str(a)
    return f'integer of sign {1 if a>0 else -1} with {abs(a).bit_length()} binary digits'

def group_order(d,alt=False):
    return factorial(d)//(2 if alt and d>=2 else 1)

@lru_cache(maxsize=None)
def modulus_primes(m):
    if m<1:raise ValueError('The cyclotomic modulus must be positive.')
    return tuple(int(p) for p in factorint(m))

def conductor_in_modulus(a,m):
    """Return disc Q(sqrt(a)) if its conductor divides m, or None.
    Only m is factored; the potentially enormous a is not factored.
    """
    if not a:raise ValueError('A nonzero square class is required.')
    rem=abs(a);s=-1 if a<0 else 1
    for p in modulus_primes(m):
        parity=0
        while rem%p==0:rem//=p;parity^=1
        if parity:s*=p
    if not square(rem):return None
    d=s if s%4==1 else 4*s
    return d if m%abs(d)==0 else None

def perron(n,a,b):
    if n<2 or abs(a) not in (3,4,5,8) or b not in (-1,1):
        raise ValueError('Require n>=2, |a| in {3,4,5,8}, b in {-1,1}.')
    if n==3 and a==-3:group,order='C_3',3
    elif n==4 and abs(a)==4 and b==-1:group,order='D_4 (order 8)',8
    else:group,order=f'S_{n}',factorial(n)
    return dict(family='X^n+aX+b',n=n,a=a,b=b,irreducible=True,group=group,order=show(order))

def uniform_tutte(r,N,u=1,v=1):
    """T_(U_(r,N))(X^u,Q^v), over Q(Q) and an algebraic closure of constants."""
    if not (1<=r<N and u>=1 and v>=1):
        raise ValueError('Require 1<=r<N and u,v>=1.')
    s=N-r;d=gcd(u,v) if s==1 else 1
    ell=lcm(u,2*d) if s==1 and r%2 else u
    go=u**r*factorial(r)//d
    condition=('no rotation constraint' if s>=2 else
               (f'sum(t)=0 mod {d}' if r%2==0 else f'sum(t)=(w-1)/2 mod {d}'))
    out=dict(family='Uniform-matroid Tutte coordinate powers',r=r,N=N,u=u,v=v,
      degree=r*u,seed_geometric_group=f'S_{r}',seed_arithmetic_group=f'S_{r}',
      geometric_group=f'{{t in (Z/{u}Z)^{r}: sum(t)=0 mod {d}}} semidirect S_{r}',
      geometric_order=show(go),arithmetic_order=show(go*int(totient(ell))),
      constants='Q' if ell<=2 else f'Q(zeta_{ell})',constant_modulus=ell,
      arithmetic_action='(i,j) -> (sigma(i), w*j+t[i])',
      arithmetic_conditions=[f'sigma arbitrary in S_{r}',f'w in (Z/{ell}Z)^*',condition],
      geometric_factor_count=d if r==s==1 else 1,
      geometrically_irreducible=not(r==s==1 and d>1))
    if r==s==1:
        factors=[{'cyclotomic_index':int(k),'degree':u//d*int(totient(k))}
                 for k in divisors(2*d) if d%k]
        out['arithmetic_factor_data']=factors
        out['arithmetic_irreducible']=len(factors)==1
        out['factor_formula']='Q^((v/d)*phi(k))*Phi_k(X^(u/d)*Q^(-v/d)), k|2d and k does not divide d'
    else:out['arithmetic_irreducible']=True
    return out

def prime_leading_coefficients(n,p):
    a=[1,p+1]+[p+2]*(n-2)+[p]
    if n%2==0:
        q=[1]
        for v in a[1:-1]:q.append(v-q[-1])
        assert q[-1]==p
        a=q
    return a

def prime_leading_discriminant(n,p):
    c=fmpz_poly([p*(n-1),(p*p+2)*n-4,p*(3*n-1),2*n])
    a=[0]*(n+2)
    for j,v in ((0,-p),(1,-2),(n-1,1),(n,p),(n+1,1)):a[j]+=v
    even=int(n%2==0)
    numerator=(-1)**(n*(n+1)//2)*4**even*int(c.resultant(fmpz_poly(a)))
    denominator=p*(p*p-4)*((p+2)*n-2)**2*((p-2)*n+2)**(2*even)
    delta,rem=divmod(numerator,denominator)
    assert rem==0 and delta!=0
    return delta

def prime_leading(n,p,u=1,modulus=None):
    if p not in PRIMES or n<2 or u<1:raise ValueError(f'Require n>=2,u>=1,p in {PRIMES}.')
    m=u if modulus is None else modulus
    if m<1 or m%u:raise ValueError('Require M positive and divisible by u.')
    delta=prime_leading_discriminant(n,p);d=n-int(n%2==0);alt=square(delta)
    seed='1' if d==1 else f'{"A" if alt else "S"}_{d}'
    dc=None if alt else conductor_in_modulus(delta,m)
    q=conductor_in_modulus(-p,m)
    qp=None if alt else conductor_in_modulus(-p*delta,m)
    c=2 if dc is not None else 1
    kappa=2 if u%2==0 and (q is not None or qp is not None) else 1
    conditions=[]
    if c==2:conditions.append(dict(equation='sgn(sigma)=chi_d(h)',d=dc))
    if kappa==2:
        conditions.append(dict(equation='(-1)^sum(e)=chi_q(h)',q=q) if q is not None
                          else dict(equation='(-1)^sum(e)=sgn(sigma)*chi_qprime(h)',qprime=qp))
    order=group_order(d,alt)*int(totient(m))*u**d//(c*kappa)
    return dict(family='A_(n,p,2) residual',n=n,p=p,u=u,M=m,residual_degree=d,
      irreducible_after_every_power=True,discriminant=show(delta),discriminant_is_square=alt,
      seed_group=seed,ambient_group=f'(Z/{u}Z)^{d} semidirect ({seed} x (Z/{m}Z)^*)',
      conditions=conditions,action='(i,j) -> (sigma(i), h*j+e[sigma(i)])',order=show(order),
      order_formula=f'|{seed}|*phi({m})*{u}^{d}/({c}*{kappa})',
      whole_polynomial='Use M=u for odd n; M=2u for even n, also acting on the odd powers of zeta_(2u).')

def jones5(b):
    if b<2 or gcd(b,5)!=1:raise ValueError('Require b>=2 and gcd(b,5)=1.')
    if b%2==0:
        n=b+3;c=fmpz_poly([n-2,2*(n-2),2*(n-4),n-4]);y=fmpz_poly([0,1])
        p=y**(n-2)*(y+1)**2-(y*y+y+1)**2
        delta=(-1)**((n+1)//2)*int(c.resultant(p));alt=square(delta)
        group=f'{"A" if alt else "S"}_{n}';order=group_order(n,alt);degree=n
        kernel='none'
    else:
        n=(b+3)//2;q=[0]*(n+1)
        for j,v in ((n,1),(n-1,1),(2,-1),(1,-1),(0,-1)):q[j]+=v
        c=fmpz_poly([n-1,2*n-2,2*(n-2),n-2])
        delta=(-1)**(n*(n+1)//2)*int(c.resultant(fmpz_poly(q)));alt=square(delta)
        k=n-int(n%2==1);base=f'{"A" if alt else "S"}_{n}'
        group=f'(C_2)^{k} semidirect {base}';order=2**k*group_order(n,alt);degree=2*n
        kernel='full sign module' if n%2==0 else 'even-sum sign module'
    return dict(family='Jones T(5,b)',b=b,degree=degree,irreducible=True,group=group,
                tested_discriminant=show(delta),discriminant_is_square=alt,order=show(order),kernel=kernel)

def carlitz3(A,B,C,D):
    """Classify F=1+2X^A Q^B+2X^C Q^D+X^(A+C)Q^(B+D).
    For original T=X^alpha Q^beta,q=X^gamma Q^delta, use
    (A,B,C,D)=(alpha+gamma,beta+delta,alpha+2gamma,beta+2delta).
    """
    if A*D-B*C==0:raise ValueError('Require A*D-B*C != 0.')
    g=gcd(abs(A),abs(C));a=A//g;c=C//g;h=abs(a)+abs(c)
    if a*c==0:
        return dict(family='Carlitz index 3',input_model='F=1+2X^A Q^B+2X^C Q^D+X^(A+C)Q^(B+D)',degree=g,geometrically_irreducible=True,
          geometric_group=f'C_{g}',arithmetic_group=f'C_{g} semidirect (Z/{g}Z)^*',
          constants=f'Q(zeta_{g})',arithmetic_order=show(g*int(totient(g))),action='j -> w*j+t')
    kappa=-(1 if a>0 else -1)*B-(1 if c>0 else -1)*D;d0=gcd(g,abs(kappa))
    exc=(a,c) in ((3,1),(1,3),(-3,-1),(-1,-3));base='A_4' if exc else f'S_{h}'
    ell=lcm(g,3) if exc else (g if h%2==0 else lcm(g,2*d0))
    order=g**h*(12 if exc else factorial(h))//d0
    return dict(family='Carlitz index 3',input_model='F=1+2X^A Q^B+2X^C Q^D+X^(A+C)Q^(B+D)',A=A,B=B,C=C,D=D,degree=g*h,
      geometrically_irreducible=True,g=g,h=h,kappa=kappa,d0=d0,primitive_group=base,
      geometric_group=f'{{t in (Z/{g}Z)^{h}: sum(t)=0 mod {d0}}} semidirect {base}',
      geometric_order=show(order),constant_modulus=ell,constants=f'Q(zeta_{ell})',
      arithmetic_order=show(order*int(totient(ell))),
      arithmetic_action='(i,j) -> (sigma(i), w*j+t[i]), w a unit modulo ell',
      rotation_condition=f'sum(t)=0 mod {d0}' if h%2==0 else f'sum(t)=(w-1)/2 mod {d0}',
      permutation_condition='sgn(sigma)=1 for w=1 mod3; -1 for w=-1 mod3' if exc else 'sigma arbitrary in S_h')

def carlitz4_primitive(a,b,c,d):
    delta=a*d-b*c
    if not delta or gcd(abs(a),abs(c))!=1:
        raise ValueError('Require a*d-b*c != 0 and gcd(|a|,|c|)=1.')
    p,s=a+c,a+3*c;epsilon=gcd(abs(p),abs(s));h=(abs(p)+abs(s))//epsilon
    if epsilon==1:
        geom=arith=f'S_{h}';go=ao=factorial(h);constants='Q'
    else:
        arith=f'S_{h} wreath C_2, on two blocks of size {h}';ao=2*factorial(h)**2
        if delta%2:geom,go,constants=arith,ao,'Q'
        else:geom,go,constants=f'S_{h} x S_{h}',ao//2,'Q(sqrt(-3))'
    return dict(family='Carlitz index 4 residual, primitive spectral direction',
      a=a,b=b,c=c,d=d,degree=epsilon*h,irreducible_over_Q_function_field=True,
      geometric_group=geom,arithmetic_group=arith,constants=constants,
      geometric_order=show(go),arithmetic_order=show(ao))

def carlitz4(a,b,c,d,raw=False):
    # The companion Carlitz classifier is in the same directory.
    from carlitz4_group import carlitz4 as full_carlitz4, carlitz4_raw
    result=(carlitz4_raw if raw else full_carlitz4)(a,b,c,d)
    result['geometric_order']=show(result['geometric_order'])
    result['arithmetic_order']=show(result['arithmetic_order'])
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='family',required=True)
    specifications={'perron':('n','a','b'),'prime-leading':('n','p'),'tutte':('r','N'),
                    'jones5':('b',),'carlitz3':('A','B','C','D'),
                    'carlitz4-primitive':('a','b','c','d'),'carlitz4':('a','b','c','d')}
    for name,keys in specifications.items():
        command=sub.add_parser(name,description=carlitz3.__doc__ if name=='carlitz3' else None)
        for key in keys:command.add_argument('--'+key,type=int,required=True)
        if name=='prime-leading':
            command.add_argument('--u',type=int,default=1)
            command.add_argument('--modulus',type=int)
        if name=='carlitz4':command.add_argument('--raw',action='store_true')
        if name=='tutte':
            command.add_argument('--u',type=int,default=1)
            command.add_argument('--v',type=int,default=1)
    args=vars(parser.parse_args());name=args.pop('family')
    functions={'perron':perron,'prime-leading':prime_leading,'jones5':jones5,'tutte':uniform_tutte,
               'carlitz3':carlitz3,'carlitz4-primitive':carlitz4_primitive,'carlitz4':carlitz4}
    try:answer=functions[name](**args)
    except ValueError as exc:parser.error(str(exc))
    print(json.dumps(answer,indent=2))

if __name__=='__main__':main()
