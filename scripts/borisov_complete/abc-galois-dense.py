"""Independent finite-field check for Borisov's abc-polynomials, 3 <= a <= 150.

Run with Python, python-flint and the path to small_witnesses.txt.
The optional second path records a transitivity certificate using good primes alone.
"""
from math import gcd, isqrt
from pathlib import Path
from sys import argv
import flint
from flint import nmod_poly

def require(condition, *detail):
    if not condition:
        raise ValueError(detail)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def factors(a,b,p):
    require(prime(p) and 2*a*b*(a-b)%p!=0,a,b,p)
    X=nmod_poly([0,1],p)
    f,r=divmod(b*X**a-a*X**b+(a-b),(X-1)**2)
    require(not r and f.degree()==a-2,a,b,p)
    unit,pairs=f.factor()
    test=nmod_poly([int(unit)],p)
    lengths=[]
    for g,m in pairs:
        require(m==1,a,b,p)
        lengths.append(g.degree())
        test*=g
    require(test==f,a,b,p)
    return sorted(lengths)

def main():
    primes=[p for p in range(3,1001) if prime(p)]
    lines=iter(Path(argv[1]).read_text(encoding='ascii').splitlines())
    certificates=[]
    witness_count=aux_count=all_count=0
    maxp=maxsteps=0
    for a in range(3,151):
        n=a-2
        for b in range(1,a):
            if b>=a-b or gcd(b,a-b)>1:
                continue
            A,B,ell,q,*extra=map(int,next(lines).split())
            require((a,b)==(A,B),a,b)
            checked={}
            if n in (1,2,3,6):
                require(ell==q==0,a,b)
            else:
                typ=checked[ell]=factors(a,b,ell)
                require(prime(q) and [d for d in typ if d%q==0]==[q],a,b,ell,q,typ)
                require((n,q) in ((4,3),(5,2),(7,3)) or (n>=8 and n<2*q and q<=n-3),a,b,ell,q)
                witness_count+=1
            if n==6:
                for p,expect in [(13,[1,5]),(19,[1,1,4])]:
                    checked[p]=factors(a,b,p)
                    require(checked[p]==expect,a,b,p)
            for p in extra:
                checked[p]=factors(a,b,p)
                aux_count+=1
            candidates=(1<<(n//2+1))-2
            used=[]
            for p in dict.fromkeys(list(checked)+primes):
                if not candidates:
                    break
                if 2*a*b*(a-b)%p==0:
                    continue
                if p not in checked:
                    checked[p]=factors(a,b,p)
                sums=1
                for d in checked[p]:
                    sums|=sums<<d
                if candidates & sums != candidates:
                    used.append(p)
                    candidates&=sums
                    maxp=max(p,maxp)
            require(not candidates,a,b)
            maxsteps=max(maxsteps,len(used))
            all_count+=len(checked)
            certificates.append(' '.join(map(str,[a,b]+used)))
    require(next(lines,None)==None)
    print('python-flint',flint.__version__)
    print('representatives',len(certificates),'isolated prime cycles',witness_count,'auxiliary checks',aux_count)
    print('distinct (a,b,p) factorizations',all_count,'largest retained prime',maxp,'largest number of retained primes in a row',maxsteps)
    if len(argv)>2:
        Path(argv[2]).write_text('\n'.join(certificates)+'\n',encoding='ascii')

if __name__=="__main__":
    main()
