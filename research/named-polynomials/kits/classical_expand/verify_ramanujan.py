"""Exact certificates for the noncyclotomic factors of Murty--Smyth--Wang Ramanujan polynomials.

Python 3.10+, python-flint 0.9+. Run without Python's -O option.
Use 'search K' to output JSON, and 'verify FILE --bound K' to replay.
"""
import argparse
import json
import sys
from functools import cache
from math import comb, isqrt
from flint import fmpq, fmpq_poly, fmpz_poly, nmod_poly


@cache
def bernoulli(n):
    return fmpq.bernoulli(n)


def primes(n):
    sieve = bytearray([1]) * (n+1)
    sieve[:2] = bytes(2)
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [i for i in range(2,n+1) if sieve[i]]


def trace_polynomial(k):
    n = 2*k+2
    coeffs = [comb(n,2*j)*bernoulli(2*j)*bernoulli(n-2*j) for j in range(k+2)]
    f = fmpq_poly(coeffs)
    assert f.degree() == k+1
    multiplicities = []
    for cyclo in (fmpq_poly([1,1]),fmpq_poly([1,1,1])):
        e = 0
        while True:
            quotient,remainder = divmod(f,cyclo)
            if remainder:
                break
            f=quotient
            e+=1
        multiplicities.append(e)
    assert bool(multiplicities[0]) == (k%2==0)
    assert bool(multiplicities[1]) == (k%3==0)
    assert f.degree()%2==0
    f = f.numer()
    f = f // f.content()
    if f.leading_coefficient()<0:
        f=-f
    m=f.degree()//2
    assert m>=1 and all(f[i]==f[2*m-i] for i in range(m))
    h=fmpz_poly([f[m]])
    prev=fmpz_poly([2])
    trace=fmpz_poly([0,1])
    x=fmpz_poly([0,1])
    for j in range(1,m+1):
        h+= f[m+j]*trace
        prev,trace=trace,x*trace-prev
    assert h(2) and h(-2)
    return [int(z) for z in h],multiplicities


def signs(g,prime):
    degree = g.degree()
    character = []
    for root in (-2,2):
        norm = ((-1)**degree * int(g(root)))%prime
        assert norm
        character.append(int(pow(norm,(prime-1)//2,prime)==prime-1))
    return ''.join(str(bit) for bit in character)


def roles(h,prime):
    if prime<3 or h[-1]%prime==0:
        return set()
    f=nmod_poly(h,prime)
    if f.gcd(f.derivative()).degree():
        return set()
    fs=f.factor()[1]
    lengths=sorted(g.degree() for g,e in fs)
    m=len(h)-1
    result=set()
    if lengths==[m]:
        result.add('transitive')
    if m>2 and lengths==[1,m-1]:
        result.add('point_stabilizer')
    if m>2 and [i for i in lengths if i%2==0]==[2]:
        result.add('swap')
    if f(2)==0 or f(-2)==0:
        return result
    block_signs = []
    for g,_ in fs:
        char = signs(g,prime)
        if g.degree()==1 and char!='00':
            result.add('stabilizer_'+char)
        block_signs.append((g.degree(),int(char,2)))
    if all(i%2 for i in lengths):
        values={value for _,value in block_signs}
        parity=0
        for _,value in block_signs:
            parity ^= value
        if parity:
            result.add('total_'+format(parity,'02b'))
        for v in values:
            for w in values:
                if v!=w:
                    result.add('difference_'+format(v^w,'02b'))
    return result


def quotient_cert(m,record):
    return 'transitive' in record and (m<=2 or ('point_stabilizer' in record and 'swap' in record))


def rank(vectors):
    return min(2,len(set(vectors)-{'00'}))


def square(number):
    return number>=0 and isqrt(number)**2==number


@cache
def arithmetic_data(coeffs):
    h=list(coeffs)
    f=fmpz_poly(h)
    m=len(h)-1
    lead=h[-1]
    a=(-1)**m*lead*int(f(-2))
    b=(-1)**m*lead*int(f(2))
    disc=int(f.discriminant())
    return a,b,disc


def global_constraints(h):
    a,b,disc=arithmetic_data(tuple(h))
    constraints={}
    for tag,number in [('10',a),('01',b),('11',a*b)]:
        if square(number):
            constraints[tag]='trivial'
        elif len(h)>=3 and square(disc*number):
            constraints[tag]='quotient_sign'
    return constraints


def extra_quadratics(h,k):
    a,b,disc=arithmetic_data(tuple(h))
    classes=[1,a,b,a*b]
    if len(h)>=3:
        classes += [z*disc for z in classes]
    new=[]
    for radicand,condition in [(-1,k%2==0),(-3,k%3==0)]:
        if condition and not any(square(radicand*z) for z in classes):
            classes+=[radicand*z for z in classes]
            new.append(radicand)
    return new


def data_rank(r,prefix):
    return rank([role[len(prefix):] for role in r if role.startswith(prefix)])


def covers_kernel(r,m):
    target=2-rank(r['constraints'])
    return (m==1 or data_rank(r,'difference_')==2) and data_rank(r,'total_')==target


def search(k,bound):
    h,multiplicities=trace_polynomial(k)
    m=len(h)-1
    r={'k':k,'m':m,'cyclotomic_multiplicities':multiplicities,'constraints':global_constraints(h),'extra_quadratics':extra_quadratics(h,k)}
    for p in primes(bound):
        for role in roles(h,p):
            r.setdefault(role,p)
        if quotient_cert(m,r) and covers_kernel(r,m) and data_rank(r,'stabilizer_')==2:
            break
    return r


def verify(r):
    h,multiplicities=trace_polynomial(r['k'])
    m=len(h)-1
    assert r['m']==m and multiplicities==r['cyclotomic_multiplicities']
    assert global_constraints(h)==r['constraints'] and quotient_cert(m,r)
    assert r['extra_quadratics']==extra_quadratics(h,r['k'])
    for role,prime in r.items():
        if role in ('k','m','cyclotomic_multiplicities','constraints','extra_quadratics'):
            continue
        assert prime in primes(prime) and role in roles(h,prime)
    assert data_rank(r,'stabilizer_')==2
    return covers_kernel(r,m)


def main():
    if not __debug__:
        raise RuntimeError("Exactly checking certificates requires Python without -O or -OO.")
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='cmd',required=True)
    search_parser=sub.add_parser('search')
    search_parser.add_argument('bound',type=int)
    search_parser.add_argument('--start',type=int,default=1)
    search_parser.add_argument('--witness-bound',type=int,default=1000)
    check=sub.add_parser('verify')
    check.add_argument('file')
    check.add_argument('--bound',type=int,default=0)
    check.add_argument('--full-wreath',action='store_true',help='require full residual groups and all independent forced quadratics')
    args=parser.parse_args()
    if args.cmd=='verify':
        with open(args.file) as src:
            records=json.load(src)
        full=sum(verify(r) for r in records)
        ks={r['k'] for r in records}
        assert len(ks)==len(records) and set(range(1,args.bound+1))<=ks
        if args.full_wreath:
            assert full==len(records)
            for record in records:
                k=record['k']
                expected=[d for d,yes in [(-1,k%2==0),(-3,k%3==0)] if yes]
                assert not record['constraints'] and record['extra_quadratics']==expected
        print(f'Verified {len(ks)} irreducible residuals, {full} exact groups.')
        return
    records=[]
    for k in range(args.start,args.bound+1):
        r=search(k,args.witness_bound)
        try:
            full=verify(r)
        except (KeyError,AssertionError) as exc:
            print('INCOMPLETE',k,exc,r,file=sys.stderr,flush=True)
        else:
            print('verified',k,'full' if full and not r['constraints'] else ('exact' if full else 'partial'),file=sys.stderr,flush=True)
            records.append(r)
    print(json.dumps(records,indent=1))


if __name__=='__main__':
    main()
