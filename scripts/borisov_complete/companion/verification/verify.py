"""Recompute the complete certificate. No stored result is used as input.

Run: python verify.py
Requirements: CPython 3.12, python-flint 0.9.0 (tested versions).
Use --precision 224 to repeat with wider mantissas.
"""
import argparse, collections, hashlib, json, math, platform, sys, time
from pathlib import Path
if not __debug__:
    raise SystemExit("Run without -O: the verification requires assertions.")
import flint
from flint import ctx

HERE=Path(__file__).resolve().parent

def verify_small():
    # Independent count of the forest roots; see small.cover.
    nbreaks=[9.5,13,14,16,20,24,32,48,64,96,128,192,256,384,512,768,1000]
    tbreaks=[1,1.5,2,3,4,6,8,12,16,24,32,48,64,96,128,192,256,384,512,768]
    roots=sum(1+sum(t<n for t in tbreaks) for n in nbreaks[1:])
    assert roots==223
    results=[];leaves=0;seen=0;counts=collections.Counter()
    pairs=[(u,v) for u in range(2,36) for v in range(2,36) if math.gcd(u,v)==1]
    assert len(pairs)==698
    for u,v in pairs:
        res=small.cover(u,v)
        if not res['certified'] or res['remaining'] or res['unresolved']:
            raise ArithmeticError(res)
        assert (res['u'],res['v'],res['Nlo'],res['Nhi'])==(u,v,9.5,1000)
        n=sum(res['counts'].values())
        assert res['seen']==2*n-roots
        results.append(res)
        counts.update(res['counts']);leaves+=n;seen+=res['seen']
    return dict(pairs=len(pairs),roots_per_pair=roots,seen=seen,leaves=leaves,
                splits=seen-leaves,counts=dict(counts),records=results)

def verify_large():
    ns=[9.5,13,14,16,18,20,24,30,40,50,64,80,100,128,160,200,
        256,320,400,512,640,800,1000]
    ts=[1,1.5,2,3,4,6,8,10,12,16,24,32,48,64,96,128,192,256,384,512,768]
    roots=sum(1+sum(t<n for t in ts) for n in ns[1:])
    records=[]
    for which in (0,1):
        res=large.cover(which)
        if not res['certified'] or res['remaining'] or res['unresolved']:
            raise ArithmeticError(res)
        assert (res['which'],res['cap'],res['Nlo'],res['Nhi'])==(which,35,9.5,1000)
        leaves=sum(res['counts'].values())
        assert res['seen']==2*leaves-roots
        res.update(roots=roots,leaves=leaves,splits=leaves-roots)
        records.append(res)
    return records

def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--precision',type=int,default=160)
    parser.add_argument('--out',type=Path,default=None)
    args=parser.parse_args()
    if args.precision<160:raise ValueError('Use at least 160 bits.')
    global small,large
    # Set the precision before constructing any logarithm enclosures.
    ctx.prec=args.precision
    import boundary_constants, finite, large, small, tail_constants
    assert ctx.prec==args.precision
    started=time.monotonic()
    report=dict(python=platform.python_version(),python_flint=flint.__version__,
                flint=flint.__FLINT_VERSION__,working_precision=ctx.prec,
                sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in sorted(HERE.glob('*.py'))})
    boundary_constants.test()
    report['tail_margins']=tail_constants.test()
    print('Tail comparisons:',len(report['tail_margins']),flush=True)
    f=report['finite']=finite.check(14000)
    if f['failures']:raise ArithmeticError(f)
    assert f['total_pairs']==29777769
    print('Finite:',f,flush=True)
    a=report['fixed_endpoints']=verify_small()
    print('Fixed endpoints:',{k:v for k,v in a.items() if k!='records'},flush=True)
    b=report['continuous_endpoints']=verify_large()
    print('Continuous endpoints:',b,flush=True)
    report['status']='PASS'
    out=args.out if args.out is not None else HERE/f'record_{ctx.prec}.json'
    out.write_text(json.dumps(report,indent=2,sort_keys=True,allow_nan=False)+'\n')
    print('PASS. No unresolved cases. Elapsed seconds:',round(time.monotonic()-started,2),flush=True)

if __name__=='__main__':run()
