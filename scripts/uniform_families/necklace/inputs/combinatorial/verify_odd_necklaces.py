#!/usr/bin/env python3
"""Optional exact diagnostics for the uniform theorems in Section 8.

Requires python-flint. Finite tests are not assumptions of the proofs.
"""
from flint import fmpz_poly
from itertools import product
from math import gcd
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('Run without -O')


def factor_integer(n):
    result={}
    p=2
    while p*p<=n:
        while n%p==0:
            result[p]=result.get(p,0)+1
            n//=p
        p+=1
    if n>1:result[n]=1
    return result


def necklace(n,u,c):
    primes=list(factor_integer(n))
    coefficients=[0]*(n*u+1)
    for mask in range(1<<len(primes)):
        divisor=1
        for j,p in enumerate(primes):
            if mask>>j&1:divisor*=p
        coefficients[n//divisor*u]=(-1)**mask.bit_count()
    coefficients[0]=-c
    return fmpz_poly(coefficients)


def irreducible(f):
    content,factors=f.factor()
    reconstructed=fmpz_poly([int(content)])
    for g,multiplicity in factors:reconstructed*=g**multiplicity
    assert reconstructed==f
    return len(factors)==1 and factors[0][1]==1


def main():
    counts={'prime_power_levels':0,'composite_levels':0,
            'unit_levels':0,'coefficient_gap_examples':0,'even_index_extensions':0,'even_prime_power_levels':0,'even_gap_examples':0}
    for n in range(3,46,2):
        omega=len(factor_integer(n))
        for q in (2,3,5,7):
            for e in range(3):
                c=q**(2**e)
                if n%q==0 and c<2**omega:continue
                for u in range(1,4):
                    for sign in (-1,1):
                        assert irreducible(necklace(n,u,sign*c)),(n,u,sign*c)
                        counts['prime_power_levels']+=1
        for c in (6,12,18,36,64,216,1000,46656):
            if gcd(n,c)>1:continue
            h=gcd(*factor_integer(c).values())
            if any((2*n)%p for p in factor_integer(h)):continue
            for u in range(1,4):
                for sign in (-1,1):
                    assert irreducible(necklace(n,u,sign*c)),(n,u,sign*c)
                    counts['composite_levels']+=1
    for n in range(2,46,2):
        for c in (3,5,7,9,25,49,81,225,125,3375):
            if gcd(n,c)>1:continue
            h=gcd(*factor_integer(c).values())
            if any((2*n)%p for p in factor_integer(h)):continue
            for u in range(1,4):
                for sign in (-1,1):
                    assert irreducible(necklace(n,u,sign*c)),(n,u,sign*c)
                    counts['even_index_extensions']+=1
    for n in range(2,46,2):
        primes=factor_integer(n)
        omega=len(primes)
        for q in (2,3,5,7):
            for e in range(3):
                c=q**(2**e)
                if n%q==0 and c<2**omega:continue
                for u in range(1,4):
                    for sign in (-1,1):
                        exceptional=(set(primes)=={2} and q==2 and
                                     ((e==0 and sign==1) or
                                      (e==2 and sign==-1 and (n//2*u)%2==0)))
                        assert irreducible(necklace(n,u,sign*c)) != exceptional,(n,u,sign*c)
                        counts['even_prime_power_levels']+=1
    # Indices with three distinct odd prime divisors, and levels whose
    # prime base divides the index but meets the explicit size bound.
    for n in (105,165,195):
        for c in (2,4,16,81):
            for u in (1,2):
                for sign in (-1,1):
                    assert irreducible(necklace(n,u,sign*c)),(n,u,sign*c)
                    counts['prime_power_levels']+=1
    for n in range(2,41):
        for u in (1,2,3,4,5,6,8):
            if any((2*n)%p for p in factor_integer(u)):continue
            for sign in (-1,1):
                assert irreducible(necklace(n,u,sign)),(n,u,sign)
                counts['unit_levels']+=1
    # Every flat monic odd polynomial through degree nine with nonzero
    # linear coefficient; the level16 is strictly above its coefficient
    # sum. In particular the previously missing +1 linear case is tested.
    for degree in (3,5,7,9):
        for linear in (-1,1):
            for middle in product((-1,0,1),repeat=(degree-3)//2):
                for u in (2,4):
                    coefficients=[0]*(degree*u+1)
                    coefficients[0]=16
                    coefficients[u]=linear
                    coefficients[degree*u]=1
                    for exponent,coefficient in zip(range(3,degree,2),middle):
                        coefficients[exponent*u]=coefficient
                    assert irreducible(fmpz_poly(coefficients))
                    counts['coefficient_gap_examples']+=1
    for degree in (3,5,7,9):
        for linear in (-1,1):
            for middle in product((-1,0,1),repeat=(degree-3)//2):
                h={1:linear,degree:1}
                h.update(zip(range(3,degree,2),middle))
                for c in (-81,-16,16,81):
                    for sign in (-1,1):
                        coefficients=[0]*(4*degree+1)
                        coefficients[0]=c
                        for exponent,coefficient in h.items():
                            coefficients[4*exponent]+=coefficient
                            coefficients[2*exponent]+=sign*coefficient
                        assert irreducible(fmpz_poly(coefficients)),(degree,linear,middle,c,sign)
                        counts['even_gap_examples']+=1
    result={'status':'all exact diagnostics passed','counts':counts,
            'total':sum(counts.values()),
            'proof_dependence':'none; all infinite statements have uniform written proofs'}
    Path(__file__).with_name('odd_necklace_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
