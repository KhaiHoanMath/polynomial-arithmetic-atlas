"""Arithmetic groups for Borisov's abc-polynomials up to the stated height."""
import csv
from math import gcd
import sys
from certify import Case, X

def case(a,b):
    c=a-b
    v=Case("CesaroOne",a-2)
    h=b*X**a-a*X**b+c
    quotient,rem=divmod(h,(X-1)**2)
    assert not rem
    v.f=quotient
    return v

def make(max_a):
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['a','b','c','group','factor','primes'])
    for a in range(3,max_a+1):
        for b in range(1,a//2+1):
            if gcd(a,b)!=1:continue
            v=case(a,b)
            _,_,_,status,fac,ps=v.generate()
            writer.writerow([a,b,a-b,status,fac,ps])
        sys.stdout.flush()

def replay(path):
    with open(path) as f:rows=list(csv.DictReader(f))
    for row in rows:
        a,b=int(row['a']),int(row['b'])
        assert a-b==int(row['c']) and gcd(a,b)==1
        v=case(a,b)
        v.verify(['CesaroOne',str(a-2),str(a-2),row['group'],row['factor'],row['primes']])
    print(path,len(rows),'replayed')

if __name__=='__main__':
    if sys.argv[1]=='make':make(int(sys.argv[2]))
    else:replay(sys.argv[2])
