"""Exact short certificates for full Galois groups in the anharmonic Mirimanoff families.

Import sibling verify_mirimanoff.py (or atlas4_miri_all.py while developing).
Run 'search LOWER UPPER [--prime-only]' or 'verify FILE'. Keep Python assertions enabled.
"""
import argparse
import json
import sys
try:
    from verify_mirimanoff import primes, quotient, simple_reduction, degrees, three_cycle_at
except ImportError:
    from atlas4_miri_all import primes, quotient, simple_reduction, degrees, three_cycle_at


def prime_degree(degree):
    return degree in primes(degree)


def subset_degrees(lengths, maximum):
    mask=1
    cut=(1<<(maximum+1))-1
    for length in lengths:
        mask |= mask<<length
        mask &= cut
    return mask & ~1


def evaluate(h,critical,q):
    m=len(h)-1
    f=simple_reduction(h,q)
    if f is None:
        return None
    fs=f.factor()[1]
    lengths=degrees(fs)
    roles=set()
    if any(2*p>m and p<=m-3 for p in lengths if prime_degree(p)):
        roles.add('jordan_cycle')
    if (m-len(fs))%2:
        roles.add('odd_quotient')
    if any(2*p>m for p in lengths if prime_degree(p)):
        roles.add('primitivity')
    if [k for k in lengths if k%2==0]==[2]:
        roles.add('transposition')
    if h[0]%q and critical%q:
        quotient_sign=(m-len(fs))%2
        # All square roots of the product of the monic cubic discriminants give this character.
        rational_class=((-1)**m*critical*h[-1])%q
        global_sign=int(pow(rational_class,(q-1)//2,q)==q-1)
        if global_sign and not quotient_sign:
            roles.add('odd_kernel')
        max_twopart=max(k & -k for k in lengths)
        largest=[]
        z=27*pow(4,-1,q)%q
        for g,_ in fs:
            k=g.degree()
            if k==1 and three_cycle_at(-int(g[0])%q,q):
                roles.add('fiber_three_cycle')
            norm=pow(-4,k,q)*int(g(z))%q
            sign=int(pow(norm,(q-1)//2,q)==q-1)
            largest.append(sign if (k&-k)==max_twopart else 0)
        if set(largest)=={0,1}:
            roles.add('different_kernel')
    return roles,subset_degrees(lengths,m//2)


def required(m, optimized=True):
    need={'odd_kernel','fiber_three_cycle'}
    if m>=2:
        need.add('different_kernel')
    if m>=10 and optimized:
        need.update({'jordan_cycle','odd_quotient'})
    elif m>2:
        need.add('transposition')
        if not prime_degree(m):
            need.add('primitivity')
    return need


def search(n,bound):
    h,critical=quotient(n)
    m=len(h)-1
    possible=((1<<(m//2+1))-1)&~1
    r={'n':n,'transitivity':[]}
    needed=required(m)
    for q in primes(bound):
        if q<5:
            continue
        info=evaluate(h,critical,q)
        if info is None:
            continue
        roles,permitted=info
        reduced=possible & permitted
        if reduced!=possible:
            r['transitivity'].append(q)
            possible=reduced
        for role in needed & roles:
            r[role]=q
        needed-=roles
        if not needed and not possible:
            break
    return r,needed,possible


def verify(record):
    h,critical=quotient(record['n']);m=len(h)-1
    possible=((1<<(m//2+1))-1)&~1
    evaluations={}
    for q in set(record['transitivity'])|{record[role] for role in required(m,'transposition' not in record)}:
        if q not in primes(q):
            raise ValueError(f'Nonprime witness {q}')
        evaluations[q]=evaluate(h,critical,q)
    for q in record['transitivity']:
        assert q in primes(q)
        _,degrees_allowed=evaluations[q]
        possible &= degrees_allowed
    assert not possible
    for role in required(m, 'transposition' not in record):
        q=record[role]
        assert q in primes(q)
        assert role in evaluations[q][0]


def main():
    if not __debug__:
        raise RuntimeError("Exactly checking certificates requires Python without -O or -OO.")
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='action',required=True)
    s=sub.add_parser('search')
    s.add_argument('lower',type=int);s.add_argument('upper',type=int)
    s.add_argument('--prime-only',action='store_true')
    s.add_argument('--progress',help='write each completed certificate as one JSON line')
    s.add_argument('--witness-bound',type=int,default=60000)
    v=sub.add_parser('verify')
    v.add_argument('file')
    v.add_argument('--lower',type=int)
    v.add_argument('--upper',type=int)
    v.add_argument('--prime-only',action='store_true')
    v.add_argument('--prime-range',type=int,nargs=2,action='append',default=[])
    args=parser.parse_args()
    if args.action=='verify':
        with open(args.file) as f:
            data=json.load(f)
        assert len(data)==len({r['n'] for r in data})
        for r in data:
            verify(r)
        if args.lower is not None and args.upper is not None:
            target=set(primes(args.upper)) if args.prime_only else set(range(args.upper+1))
            assert {n for n in target if n>=args.lower and n!=7}<={r['n'] for r in data}
        got={r['n'] for r in data}
        for lo,hi in args.prime_range:
            assert {p for p in primes(hi) if p>=lo}<=got
        print(f'Verified {len(data)} optimized certificates.')
        return
    data=[]
    indexes=primes(args.upper) if args.prime_only else range(args.lower,args.upper+1)
    for n in indexes:
        if n<max(6,args.lower) or n==7:
            continue
        r,needed,possible=search(n,args.witness_bound)
        if needed or possible:
            print('INCOMPLETE',n,needed,possible,file=sys.stderr,flush=True)
        else:
            verify(r);data.append(r)
            if args.progress:
                with open(args.progress,'a',encoding='utf-8') as checkpoint:
                    print(json.dumps(r,sort_keys=True),file=checkpoint)
            print('verified',n,file=sys.stderr,flush=True)
    print(json.dumps(data,indent=1))

if __name__=='__main__':
    main()
