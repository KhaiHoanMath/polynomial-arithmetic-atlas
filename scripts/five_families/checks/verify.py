"""Run the exact computations from the manuscript. See ../README.md."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys, subprocess, time, os, ast, re, argparse, difflib

here=Path(__file__).resolve().parent
root=here.parent
logs=json.loads((root/'expected.json').read_text(encoding='utf-8'))
gp=os.environ.get('GP','gp')
cxx=os.environ.get('CXX','g++')
GP='sextic_crosscheck higher octic twelve verify11 cycle11 verify13 cycle13 fourteen low onegroup'.split()
PY='fifteen group15 perm square5 square13 brandt check_pencil check_sw check_windmill verify_half verify_one'.split()
mandatory=GP+PY+['order_irr','borisov']
extras=['sample_truncations','check_groups','algebra_check']

def compare(name,stdout):
    expected=logs[name]
    actual=stdout.strip().splitlines()
    if not expected or actual!=expected:
        print('\n'.join(difflib.unified_diff(expected,actual,fromfile="reference",tofile="computed",lineterm="")))
        raise ValueError("Different transcript for "+name+" (check software versions and output order).")

def run(command,path=here,progress=False):
    result=subprocess.run(command,cwd=path,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,text=True)
    if result.returncode or (result.stderr.strip() and not progress):
        print(result.stdout)
        print(result.stderr,file=sys.stderr)
        raise RuntimeError(f"Failure or diagnostic from {command[0]}")
    return result.stdout

def coverage():
    # The GP sieve/Thue comparison includes the modular subset. Check
    # that precisely that subset is eliminated in the Hecke calculation.
    gptext=(here/'allthue13.gp').read_text()
    digits=ast.literal_eval(re.search(r'^FREY13=(.*);$',gptext,re.M).group(1))
    tree=ast.parse((here/'brandt.py').read_text())
    pairs=next(ast.literal_eval(s.value) for s in tree.body
               if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None)=='PAIRS')
    assert sorted([a,b,13] for a,b in pairs)==sorted(digits)
    assert len(pairs)==len(set(pairs))
    from math import gcd,prod
    for a,b in pairs:
        assert gcd(a,b)==1 and a>1 and b>1
        n=a*b
        vals=[]
        for p in (2,3,5,7,11):
            v=0
            while n%p==0:v+=1;n//=p
            vals.append(v)
        assert n==1 and max(vals)<13 and min(vals)>0 and vals[0]>=7
    print("GP and quaternionic input sets agree.",flush=True)

def replay(name):
    if name in GP:
        text=run([gp,'-f','-q','-s','500000000',name+'.gp'])
    elif name in PY or name in extras:
        text=run([sys.executable,'-B',name+'.py'])
    elif name=='order_irr':
        with TemporaryDirectory() as tmp:
            exe=str(Path(tmp)/'order_one')
            run([cxx,'-std=c++17','-O3','verify_one.cpp','-lgmpxx','-lgmp','-o',exe])
            text=run([exe],progress=True)
    elif name=='borisov':
        # Reuse the existing audited Atlas dependency for the Cesàro corollary.
        run([sys.executable,'-B','-S','verify.py'],root.parent/'borisov_complete')
        return
    else:raise ValueError(name)
    compare(name,text)

def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise SystemExit("Please enable assertions. Do not set PYTHONOPTIMIZE or use -O.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only',nargs='+',choices=mandatory+extras)
    parser.add_argument('--sample',action='store_true',help="include optional good-prime, lookup and symbolic checks")
    parser.add_argument('--skip-companion',action='store_true',help="omit the dependency of the first-derivative corollary")
    opts=parser.parse_args()
    names=list(opts.only or mandatory)
    if opts.sample:names+=extras
    if opts.skip_companion and 'borisov' in names:names.remove('borisov')
    if 'verify13' in names or 'brandt' in names:coverage()
    for i,name in enumerate(names,1):
        print(f'[{i}/{len(names)}] {name}',flush=True)
        start=time.monotonic()
        replay(name)
        print(f'PASS {name}, {time.monotonic()-start:.1f} seconds',flush=True)
    print('PASS. All requested calculations succeeded.')

if __name__=='__main__':main()
