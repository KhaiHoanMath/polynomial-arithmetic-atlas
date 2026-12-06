"""Independent exact checks of the Dirichlet Gauss and finite-field Jacobi fields.

Run beside verify_kloosterman.py with Python 3, python-flint and SymPy.
The Dirichlet computation uses reduction in Z[X]/Phi_L. For the Jacobi
sums, compare coefficient counts directly with the separate carry test.
"""
from collections import Counter
from itertools import product
from math import gcd, lcm
from flint import fmpz_poly
from sympy import divisors, primerange, primitive_root, totient
from verify_kloosterman import Field

def dirichlet(conductor, character, exponent, predicted):
    L = lcm(conductor, exponent)
    phi = fmpz_poly.cyclotomic(L)
    terms = [(u*(L//conductor)+v*(L//exponent)) % L for u,v in character.items()]
    def evaluate(t):
        coeff = [0]*L
        for k in terms:
            coeff[(t*k)%L] += 1
        return fmpz_poly(coeff) % phi
    value = evaluate(1)
    stabilizer = {t for t in range(1,L) if gcd(t,L)==1 and evaluate(t)==value}
    assert stabilizer == predicted, (conductor, exponent, predicted, stabilizer)
    return len(terms)

def odd_prime_powers():
    counts = Counter()
    for p in primerange(3,60):
        N=p
        while N<=150:
            period=int(totient(N)); g=int(primitive_root(N))
            log={pow(g,j,N):j for j in range(period)}
            for k in range(1,period):
                if N>p and k%p==0:continue
                m=period//gcd(k,period)
                chi={u:(k*j//gcd(k,period))%m for u,j in log.items()}
                L=lcm(m,N)
                units=[u for u in range(1,L) if gcd(u,L)==1]
                if N==p:
                    pred={u for u in units if u%m==1%m and chi[u%N]==0}
                    counts["coprime prime conductors"]+=1
                else:
                    # chi(1+N/p)=zeta_p^c; the p'-order of chi evaluated
                    # at this stationary residue does not depend on the lift.
                    c=chi[1+N//p]*p//m
                    assert c and chi[1+N//p]*p%m==0
                    o=m//gcd(m,chi[(-c)%p])
                    while o%p==0:o//=p
                    pred={u for u in units if (u-1)%(N*o)==0}
                    counts["odd prime-power conductors"]+=1
                dirichlet(N,chi,m,pred)
            N*=p
    return counts

def powers_two():
    count=0
    for a in range(2,8):
        N=2**a;h=N//4;m=max(2,h)
        for sign,k in product(range(2),range(h)):
            if (a==2 and sign!=1) or (a>2 and k%2==0):continue
            chi={((-1)**i*pow(5,j,N))%N:(i*sign*(m//2)+j*k*(m//h))%m
                 for i,j in product(range(2),range(h))}
            if a==3:
                pred={1,7} if sign==0 else {1,3}
            else:pred={1}
            dirichlet(N,chi,m,pred)
            count+=1
    return count

def prime_jacobi():
    fields=0;profiles=0
    for p in primerange(2,170):
        for r in range(1,5):
            if p**r>400 or (p==2 and r not in (1,2,3)):continue
            N=p**r-1
            ells=[int(v) for v in primerange(3,N+1) if N%v==0]
            if not ells:continue
            field=Field(p,r);fields+=1
            for ell in ells:
                for k in range(1,ell-1):
                    counts=Counter((i+k*j)%ell for i,j in field.i_one_minus)
                    # Equality of a vector and its permutation at zeta_ell
                    # means their difference is constant. It has zero sum.
                    actual={v for v in range(1,ell) if all(
                        counts[(u*v)%ell]==counts[u] for u in range(ell))}
                    profile=[sum((u*pow(p,i,ell))%ell+(k*u*pow(p,i,ell))%ell>ell
                                 for i in range(r)) for u in range(ell)]
                    carry={v for v in range(1,ell) if all(profile[v*u%ell]==profile[u] for u in range(1,ell))}
                    assert actual==carry, (p,r,ell,k,actual,carry)
                    profiles+=1
    return fields,profiles

if __name__=='__main__':
    print('Dirichlet:',dict(odd_prime_powers()),'dyadic primitive characters:',powers_two())
    print('Jacobi: (finite fields, individual stabilizer profiles)',prime_jacobi())

