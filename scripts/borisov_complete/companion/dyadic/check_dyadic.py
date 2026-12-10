"""Cross-check the Borisov cover with dyadic intervals and integer series.

Usage: python check_dyadic.py [solver-directory] [all|small|large0|large1|tail]
The default solver directory is ../verification relative to this file.
This reads the published solver sources, changes the interval import in a
temporary copy of bounds.py, and runs the same exclusion rules and cover.
No package other than the Python standard library is imported.
"""
import collections, hashlib, json, math, platform, sys, tempfile, time
from pathlib import Path
import dyadic


def main():
    if not __debug__:
        raise SystemExit("Run without -O: the verification requires assertions.")
    here=Path(__file__).resolve().parent
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'verification'
    run=sys.argv[2] if len(sys.argv)>2 else 'all'
    assert run in ('all','small','large0','large1','tail')
    t=time.monotonic()
    report={'python':platform.python_version(), 'mantissa':dyadic.P, 'series_precision':dyadic.Q,
            'sources':{}, 'run':run}
    for fn in ('dyadic.py','check_dyadic.py'):
        report['sources'][fn]=hashlib.sha256((here/fn).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as work:
        for fn in ('bounds.py','finite.py','small.py','large.py','tail_constants.py','boundary_constants.py'):
            s=(base/fn).read_bytes()
            report['sources'][fn]=hashlib.sha256(s).hexdigest()
            if fn=='bounds.py':
                assert s.count(b'from flint import arb,ctx')==1
                s=s.replace(b'from flint import arb,ctx',b'from dyadic import Interval as arb, ctx')
            (Path(work)/fn).write_bytes(s)
        sys.path.insert(0,work)
        import bounds, finite, small, large, tail_constants, boundary_constants
        assert all(Path(module.__file__).resolve().parent==Path(work).resolve()
                   for module in (bounds, finite, small, large, tail_constants, boundary_constants))
        assert bounds.arb is dyadic.Interval
        if run in ('all','tail'):
            boundary_constants.test()
            report['tail_margins']=tail_constants.test()
            print('Tail comparisons:',len(report['tail_margins']),flush=True)
        if run=='all':
            res=finite.check(14000)
            if res['failures'] or res['total_pairs']!=29777769:
                raise ArithmeticError(res)
            report['finite']=res
            print('Finite:',res,flush=True)
        if run in ('all','small'):
            classes=collections.Counter()
            pairs=seen=0
            for u in range(2,36):
                for v in range(2,36):
                    if math.gcd(u,v)!=1:continue
                    res=small.cover(u,v)
                    if not res['certified'] or res['remaining'] or res['unresolved']:
                        raise ArithmeticError(res)
                    assert (res['u'],res['v'],res['Nlo'],res['Nhi'])==(u,v,9.5,1000)
                    assert res['seen']==2*sum(res['counts'].values())-223
                    pairs+=1;seen+=res['seen']
                    classes.update(res['counts'])
                if u%5==0:
                    print('Endpoint progress:',u,pairs,seen,round(time.monotonic()-t,2),flush=True)
            assert pairs==698
            report['small']=dict(pairs=pairs,seen=seen,leaves=sum(classes.values()),counts=dict(classes))
        for side in (0,1):
            if run not in ('all',f'large{side}'):
                continue
            res=large.cover(side)
            if not res['certified'] or res['remaining'] or res['unresolved']:
                raise ArithmeticError(res)
            assert (res['which'],res['Nlo'],res['Nhi'],res['cap'])==(side,9.5,1000,35)
            assert res['seen']==2*sum(res['counts'].values())-340
            report[f'large{side}']=res
            print('Continuous:',res,flush=True)
        assert 'flint' not in sys.modules
    report['status']='PASS'
    report['seconds']=time.monotonic()-t
    (here/f'dyadic_{run}.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print('PASS:',run,round(report['seconds'],2),'s',flush=True)


if __name__=='__main__':
    main()
