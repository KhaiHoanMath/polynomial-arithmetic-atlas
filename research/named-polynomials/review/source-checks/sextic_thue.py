"""Solve the fifth-power Thue equations and certify the thirteen remaining five-cycles.

Run: python sextic_thue.py --gp /path/to/gp
The --gp executable must be PARI/GP. Flag 1 in thueinit requests unconditional
class/unit-group certification. python-flint supplies the mod-p factorizations.
"""
import argparse, ast, json, subprocess
from itertools import product
from math import gcd, comb, isqrt
from pathlib import Path
from flint import nmod_poly

MODULI=(25,11,31,41,61,71,101,151,181,191,211,241,251,271,281,311,331,401,1201,125,243,64)
def candidates():
    units=sorted(2**i*3**j*5**k for i,j,k in product(range(5),repeat=3))
    pairs=[(a,b) for a,b in product(units,repeat=2) if 4%gcd(a,b)==0]
    for m in MODULI:
        powers={pow(t,5,m) for t in range(m)}
        def viable(a,b):
            possible={b*y%m for y in powers}
            return any((a*x-4)%m in possible for x in powers)
        pairs=[p for p in pairs if viable(*p)]
    return pairs

def models(pairs):
    out={}
    for a,b in pairs:
        g=gcd(a,b)
        if a==b:continue # with u>v>=1, u^5-v^5>=31>4/g
        A,B=sorted((a//g,b//g));out.setdefault((A,B),set()).add(4//g)
    return out

def solve(mods,gp):
    instructions=['default(parisizemax,800000000);','{','my(F,sol);']
    for (A,B),rs in sorted(mods.items()):
        instructions.append(f'F=thueinit({A}*x^5-{B},1);')
        for r in sorted(rs):
            instructions.append(f'sol=thue(F,{r});print([{A},{B},{r},sol]);')
    instructions+=['}','quit']
    proc=subprocess.run([gp,'-q','-f'],input='\n'.join(instructions)+'\n',capture_output=True,text=True,check=True)
    if '***' in proc.stderr and any('Warning:' not in z for z in proc.stderr.splitlines() if '***' in z):
        raise ValueError(proc.stderr)
    return [ast.literal_eval(z) for z in proc.stdout.splitlines() if z.startswith('[')]

def exceptional(pairs,sols):
    table={(a,b,r):s for a,b,r,s in sols}; nset=set()
    for a,b in pairs:
        if a==b:continue
        g=gcd(a,b);A,B=a//g,b//g
        for u,v in table[*sorted((A,B)),4//g]:
            if A>B:u,v=-v,-u
            assert a*u**5-b*v**5==4
            if u>0 and v>0 and a*u**5+1>=8:nset.add(a*u**5+1)
    return sorted(nset)

def witness(n):
    for p in range(7,500):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
        f=nmod_poly([comb(n,j) for j in range(7)],p)
        fac=f.factor()[1]
        if sorted((h.degree(),e) for h,e in fac)==[(1,1),(5,1)]:return p
    raise ValueError(n)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--gp',default='gp');p.add_argument('--write',action='store_true');a=p.parse_args()
    pairs=candidates();M=models(pairs);solutions=solve(M,a.gp)
    requested={(A,B,r) for (A,B),rs in M.items() for r in rs}
    assert sorted(requested)==sorted((A,B,r) for A,B,r,_ in solutions)
    ns=exceptional(pairs,solutions)
    out=dict(local_models=len(pairs),primitive_forms=len(M),equations=solutions,five_cycles=[[n,witness(n)] for n in ns])
    f=Path(__file__).with_name('sextic-thue.json')
    if a.write:f.write_text(json.dumps(out,indent=1)+'\n')
    assert out==json.loads(f.read_text())
    print(len(pairs),'local pairs;',len(M),'primitive forms;',len(solutions),'certified Thue equations;',out['five_cycles'])
