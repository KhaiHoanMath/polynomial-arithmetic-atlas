"""Exact Frobenius certificates for five Eulerian, Narayana and derangement families.

Python 3.10+, python-flint 0.9.  Run with no arguments to replay the CSV files.
Use 'make FAMILY LIMIT P_MAX' to rediscover the witnesses independently.
"""
from __future__ import annotations
import csv
from functools import cache
from math import comb, isqrt, lcm
from pathlib import Path
import sys
from flint import fmpz_poly, nmod_poly

HERE = Path(__file__).resolve().parent
X = fmpz_poly([0, 1])

@cache
def eulerian(n):
    if n == 0:
        return fmpz_poly([1])
    g = eulerian(n-1)
    return (1 + (n-1)*X)*g + X*(1-X)*g.derivative()

@cache
def signed_eulerian(n):
    if n == 0:
        return fmpz_poly([1])
    g = signed_eulerian(n-1)
    return (1 + (2*n-1)*X)*g + 2*X*(1-X)*g.derivative()

@cache
def derangement(n):
    if n <= 1:
        return fmpz_poly([1-n])
    g = derangement(n-1)
    return (n-1)*X*(g+derangement(n-2)) + X*(1-X)*g.derivative()

@cache
def ordinary_eulerian_explicit(n):
    return fmpz_poly([sum((-1)**i*comb(n+1,i)*(k+1-i)**n for i in range(k+1))
                      for k in range(n or 1)])

def numerator(name, n, independent):
    if name == 'Eulerian':
        return ordinary_eulerian_explicit(n) if independent else eulerian(n)
    if name in ('NarayanaA','NarayanaB'):
        den=n if name=='NarayanaA' else 1
        shift=1 if name=='NarayanaA' else 0
        if independent:
            # Recover the coefficients successively from their rational ratio.
            coefficients=[1]
            for k in range(n-shift):
                coefficients.append(coefficients[-1]*(n-k)*(n-k-shift)//((k+1)*(k+1+shift)))
        else:
            coefficients=[comb(n,k)*comb(n,k+shift)//den for k in range(n-shift+1)]
        return fmpz_poly(coefficients)
    if name == 'TypeD':
        if independent:
            b = fmpz_poly([sum((-1)**i*comb(n+1,i)*(2*(k-i)+1)**n for i in range(k+1))
                          for k in range(n+1)])
            a = ordinary_eulerian_explicit(n-1)
        else:
            b, a = signed_eulerian(n), eulerian(n-1)
        return b - n*2**(n-1)*X*a
    if name == 'Derangement':
        if independent:
            return sum(((-1)**(n-k)*comb(n,k)*ordinary_eulerian_explicit(k)
                        for k in range(n+1)), fmpz_poly([]))
        return derangement(n)
    raise ValueError(name)

def trace_poly(name, n, independent=False):
    a = numerator(name, n, independent)
    if name == 'Derangement':
        a, rem = divmod(a,X)
        assert rem.is_zero()
    if a.degree()%2:
        a, rem = divmod(a,X+1)
        assert rem.is_zero()
    m = a.degree()//2
    assert a.degree()==2*m and list(a)==list(a)[::-1]
    q = fmpz_poly([a[m]])
    p0,p1 = fmpz_poly([2]),X
    for j in range(1,m+1):
        q += a[m+j]*p1
        p0,p1 = p1, X*p1-p0
    assert q.degree()==m
    return q

def evidence(f, p):
    a=nmod_poly([int(b)%p for b in f],p)
    if a.degree()!=f.degree() or a(2)==0 or a(-2)==0:
        return None
    fac=a.factor()[1]
    if any(e!=1 for _,e in fac):
        return None
    degrees=[h.degree() for h,_ in fac]
    exponent=lcm(*degrees)
    weight=sum(d for (h,_),d in zip(fac,degrees)
               if exponent//d%2 and pow(int(h(2)*h(-2))%p,(p-1)//2,p)==p-1)
    return degrees,weight

def primes(limit):
    return [p for p in range(3,limit+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]

def checks(degrees,w,m,even=False):
    return (degrees==[m], m-1 in degrees,
            degrees.count(2)==1 and all(d==2 or d%2 for d in degrees),
            ((w%2==0 if even else w%2==1) and w>0 and (w<m or m==1)))

def classify(f, plist):
    m=f.degree()
    if not m:return 'unit',[0]*4,0
    norm=int(f(2)*f(-2));even=norm>=0 and isqrt(norm)**2==norm
    kind='even' if even else 'full'
    witnesses=[0]*4
    weight=0
    for p in plist:
        ev=evidence(f,p)
        if ev is None:continue
        deg,w=ev
        for i,ok in enumerate(checks(deg,w,m,even)):
            if i in (1,2) and m<3:continue
            if ok and witnesses[i]==0:
                witnesses[i]=p
                if i==3:weight=w
        if witnesses[0] and (m<3 or all(witnesses[1:3])) and witnesses[3]:break
    complete=witnesses[0] and (m<3 or all(witnesses[1:3])) and witnesses[3]
    if not complete:kind='inspect'
    return kind,witnesses,weight

def first_index(name):
    return {'TypeD':4,'Derangement':2,'Eulerian':3,'NarayanaA':3,'NarayanaB':2}[name]

def generate(name,nmax,pmax):
    pl=primes(pmax)
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow(['family','n','m','class','p_transitive','p_stabilizer','p_swap','p_flips','weight'])
    for n in range(first_index(name),nmax+1):
        f=trace_poly(name,n)
        kind,e,weight=classify(f,pl)
        w.writerow([name,n,f.degree(),kind,*e,weight]);sys.stdout.flush()

def verify(path):
    with path.open() as source:
        rows = list(csv.DictReader(source))
    name = path.stem
    assert all(row['family'] == name for row in rows)
    assert [int(row['n']) for row in rows] == list(range(first_index(name),421))
    for row in rows:
        n,m=int(row['n']),int(row['m'])
        f=trace_poly(name,n,independent=True)
        assert f==trace_poly(name,n) and f.degree()==m
        kind=row['class']
        if m==0:assert kind=='unit';continue
        assert kind == 'full', (name,n,kind)
        norm=int(f(2)*f(-2));assert (kind=='even')==(norm>=0 and isqrt(norm)**2==norm)
        for i,key in enumerate(['p_transitive','p_stabilizer','p_swap','p_flips']):
            p=int(row[key])
            if not p:assert m<3 and i in (1,2);continue
            assert p%2 and p>2 and all(p%d for d in range(2,isqrt(p)+1))
            ds,w=evidence(f,p)
            assert checks(ds,w,m,kind=='even')[i]
            if i==3:assert w==int(row['weight'])
    print(path.name,len(rows),'records verified')

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='make':
        generate(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
    else:
        for name in ('TypeD','Derangement','Eulerian','NarayanaA','NarayanaB'):verify(HERE/(name+'.csv'))
