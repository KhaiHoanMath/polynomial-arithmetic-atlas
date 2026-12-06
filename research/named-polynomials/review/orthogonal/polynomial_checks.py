"""Independent normalizations, cyclotomic exclusions, signed discriminants, and corpus integrity."""
import csv
from math import gcd
from pathlib import Path
import sympy as sp
from flint import fmpz_poly
from auxiliary import prime_intervals, checks, jacobi_small, sextic
from abc_cases import case
from certify import polynomial,sq
D=Path(__file__).resolve().parent

def small_discriminants():
    q,x=sp.symbols('q x')
    def poch(a,j):return sp.prod(1-a*q**i for i in range(j))
    def qf(j):return poch(q,j)
    for n in (2,3):
        z=sp.cancel(sum(q**(j*(j-1))*qf(n+j)*x**j/(qf(n-j)*qf(j)**3) for j in range(n+1)))
        k=n+1
        v=sp.cancel(sum(q**(-k*j)*poch(q**k,j)*poch(q**(1-k),j)*poch(x,j)/qf(j)**3 for j in range(k)))
        expected={('Z',2):[1,1,2,3],('Z',3):[1]*6+[2,3,3,4,4,5],
                  ('V',2):[1,1,3],('V',3):[1]*6+[4,4,5]}
        for name,h in [('Z',z),('V',v)]:
            num=sp.fraction(h)[0]
            d=sp.Poly(sp.discriminant(num,x),q)
            rv=sp.Poly.from_list(d.all_coeffs()[::-1],q)
            actual=sp.gcd(d,rv).monic()
            predicted=sp.Poly(sp.prod(sp.cyclotomic_poly(m,q) for m in expected[name,n]),q)
            assert actual.as_expr()==predicted.as_expr(),(name,n,actual)
    print('All four low-degree root-of-unity discriminant exclusions verified')

def corpus():
    for path in D.glob('*.csv'):
        with path.open() as f:
            table=list(csv.DictReader(f))
        if path.stem=='ABC':
            wanted={(a,b) for a in range(3,151) for b in range(1,a//2+1) if gcd(a,b)==1}
            assert {(int(r['a']),int(r['b'])) for r in table}==wanted and len(table)==len(wanted)==3428
            for row in table:
                a,b=int(row['a']),int(row['b']); d=a-2;c=a-b
                f=case(a,b).f
                if a==3:disc=1
                else:disc=(-1)**(d//2)*2*a**(a-3)*(b*c)**(a-4)
                assert disc==int(f.discriminant())
                name=row['group']
                expected='S' if d==1 else ('PGL2(5)' if a==8 else ('A' if sq(disc) else 'S'))
                assert name==expected,(row,expected)
        else:
            assert [int(r['index']) for r in table]==list(range(1,351)),path
            if path.stem=='CesaroOne':
                for row in table:
                    n=int(row['index'])
                    disc=(-1)**(n*(n-1)//2)*2*(n+2)**(n-1)*(n+1)**(n-2) if n>1 else 1
                    assert disc==int(polynomial('CesaroOne',n).discriminant())
                    name='S' if n==1 else ('PGL2(5)' if n==6 else ('A' if sq(disc) else 'S'))
                    assert row['group']==name
            elif path.stem!='TypeRI':
                signed=path.stem in ('Bateman','LommelHalf','LommelOne','LommelThreeHalves','TypeB','Secant')
                for row in table:
                    n=int(row['index'])
                    name='unit' if n==1 and (signed or path.stem=='Sylvester') else ('W' if signed else 'S')
                    assert row['group']==name,(path,row)
    print('Complete stated ranges, all signed abc and Cesàro discriminants, and case summaries verified')

if __name__=='__main__':
    small_discriminants();prime_intervals();jacobi_small();checks();sextic();corpus()
