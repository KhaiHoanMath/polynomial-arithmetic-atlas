"""Replay the original exact Jacobi certificate scripts with FLINT arithmetic.

Only finite-field multiplication and Frobenius irreducibility are accelerated.
All original coefficient reconstruction, product checks, subset-sum exclusions,
prime witnesses, inequalities and exceptional-case assertions are unchanged.
The original standard-library verifiers are loaded from the Atlas scripts directory.
"""
from pathlib import Path
import contextlib, io, json, random, runpy, sys, time
import flint

if not __debug__:
    raise SystemExit("Rerun without Python -O. Assertions are required.")
ROOT=Path(__file__).resolve().parent
SCRIPTS=ROOT.parents[1]
sys.path.insert(0,str(SCRIPTS))
import check_lobatto_complete as common

def fast_mul(a,b,p):
    return [int(x) for x in (flint.nmod_poly(a,p)*flint.nmod_poly(b,p)).coeffs()] or [0]

def fast_irreducible(f,p):
    d=len(f)-1
    assert d>=1 and f[-1]==1
    if d==1:return True
    P=flint.nmod_poly(f,p)
    X=flint.nmod_poly([0,1],p)
    H=X
    checks={d//q for q in range(2,d+1) if d%q==0 and common.prime(q)}
    for j in range(1,d+1):
        H=pow(H,p,P)
        if j in checks and (H-X).gcd(P).degree()!=0:return False
    return H==X

# Exact cross-check of the accelerated operations against the source routines.
rng=random.Random(20261212)
for _ in range(100):
    p=rng.choice([2,3,5,7,11,17])
    degree=rng.randrange(1,22)
    f=[rng.randrange(p) for _ in range(degree)]+[1]
    assert fast_irreducible(f,p)==common.irreducible(f,p)
    a=[rng.randrange(p) for _ in range(rng.randrange(1,15))]
    b=[rng.randrange(p) for _ in range(rng.randrange(1,15))]
    assert fast_mul(a,b,p)==common.mul(a,b,p)

common.mul=fast_mul
common.irreducible=fast_irreducible

receipt=ROOT/'jacobi_baseline_verification_flint_results.json'
results=[]
names=['check_radau_complete.py']+[f'check_jacobi{j:02d}_complete.py' for j in range(2,10)]
for name in names:
    print(json.dumps({'starting':name,'backend':'python-flint '+flint.__version__}),flush=True)
    started=time.monotonic()
    out=io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            runpy.run_path(str(SCRIPTS/name),run_name='__main__')
    except BaseException:
        print(out.getvalue(),flush=True)
        raise
    result={'script':name,'returncode':0,'seconds':round(time.monotonic()-started,2),
            'backend':'python-flint '+flint.__version__,
            'unchanged_assertions':True,'stdout':out.getvalue()}
    results.append(result)
    receipt.write_text(json.dumps({'operation_crosschecks':200,'results':results},indent=2)+'\n')
    print(json.dumps(result),flush=True)
assert len(results)==9
