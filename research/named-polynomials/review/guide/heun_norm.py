"""Exact rational specializations of the Heun spectral polynomial and discriminant norm.

Given a monic top coefficient for the Stieltjes polynomial, the coefficient equations
give descending polynomial coefficients in lambda. Interpolation at rational lambda
computes the discriminant. Its norm over the accessory field is a resultant.
Requires python-flint. Run 'python heun_norm.py' to replay the stored table.
"""
from pathlib import Path
from argparse import ArgumentParser
from math import factorial, isqrt
import csv
from flint import fmpq, fmpq_poly, fmpq_mat

X=fmpq_poly([0,1])
ONE=fmpq_poly([1])
DIR=Path(__file__).resolve().parent

def square(q):
    return q>=0 and isqrt(int(q.numer()))**2==q.numer() and isqrt(int(q.denom()))**2==q.denom()

def polynomial_from_values(values):
    """Newton forward interpolation on 0,1,...,m."""
    basis=ONE
    result=fmpq_poly([])
    for j in range(len(values)):
        result+=values[0]*basis
        values=[b-a for a,b in zip(values,values[1:])]
        basis=basis*(X-j)/(j+1)
    return result

def check(n,t,b0,b1,b2):
    up=[(j-n)*(j+n-1+b2) for j in range(n+1)]
    diag=[j*b1-(1+t)*j*(j-1) for j in range(n+1)]
    down=[j*(b0+(j-1)*t) for j in range(n+1)]+[0]
    matrix=fmpq_mat(n+1,n+1)
    for j in range(n+1):
        matrix[j,j]=diag[j]
        if j<n:matrix[j+1,j]=up[j]
        if j:matrix[j-1,j]=down[j]
    spectral=matrix.charpoly()
    assert spectral.degree()==n+1 and spectral.discriminant()
    coeff=[fmpq_poly([]) for _ in range(n+2)];coeff[n]=ONE
    for j in range(n,0,-1):
        coeff[j-1]=((X-diag[j])*coeff[j]-down[j+1]*coeff[j+1])/up[j-1]
    relation=(X-diag[0])*coeff[0]-down[1]*coeff[1]
    assert spectral==relation/relation.leading_coefficient()
    def discr_at(a):
        return fmpq_poly([g(a) for g in coeff[:n+1]]).discriminant()
    bound=n*(n-1)
    disc=polynomial_from_values([discr_at(a) for a in range(bound+1)])
    assert disc(bound+2)==discr_at(bound+2)
    norm=spectral.resultant(disc)
    assert norm and (n%2==0 or square(norm))
    return t,b0,b1,b2,n,str(spectral.discriminant()),str(norm),str(square(norm))

def run():
    cases=[(-1,-1,0,3), (2,5,-11,4), (3,2,1,6), (-2,3,5,4)]
    return [check(n,*params) for params in cases for n in range(1,11)]

if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--generate',action='store_true');args=parser.parse_args()
    values=run()
    path=DIR/'heun-norms.csv'
    if args.generate:
        with path.open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n');w.writerow(('t','b0','b1','b2','n','spectral_discriminant','discriminant_norm','norm_is_square'));w.writerows(values)
    else:
        with path.open() as f:assert list(csv.reader(f))[1:]==[list(map(str,r)) for r in values]
    print(len(values),'exact spectral determinants and discriminant norms verified')
