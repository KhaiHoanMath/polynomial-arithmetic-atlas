from pathlib import Path
from functools import lru_cache
import math,json
import flint
import sympy as S
x=S.symbols('x')
@lru_cache(None)
def stern(n):
    if n<2:return S.Integer(n)
    if n%2==0:return stern(n//2).subs(x,x*x)
    return S.expand(x*stern(n//2).subs(x,x*x)+stern(n//2+1).subs(x,x*x))
config={
7:dict(irred=5,kernel2=3,base={'kind':'cubic_discriminant'},odd={3:67}),
9:dict(irred=3,kernel2=19,base={'kind':'primitive_transposition','primitive':11,'transposition':19},odd={}),
11:dict(irred=3,kernel2=5,base={'kind':'two_prime_cycles','prime':29},odd={5:31}),
13:dict(irred=3,kernel2=29,base={'kind':'primitive_transposition','primitive':7,'transposition':29},odd={3:31}),
15:dict(irred=3,kernel2=5,base={'kind':'two_prime_cycles','prime':5},odd={7:71}),
17:dict(irred=7,kernel2=23,base={'kind':'primitive_transposition','primitive':3,'transposition':23},odd={}),
31:dict(irred=137,kernel2=3,base={'kind':'two_prime_cycles','prime':71},odd={3:7,5:31})}
def coeff(g):return [int(g[i]) for i in range(g.degree()+1)]
def rabin(g,q):
    n=g.degree();xx=flint.nmod_poly([0,1],q)
    final=xx.pow_mod(q**n,g)
    assert final==xx%g
    tests=[]
    for ell in S.factorint(n):
        rem=xx.pow_mod(q**(n//ell),g)-xx
        gcd,u,v=g.xgcd(rem)
        assert gcd==1 and u*g+v*rem==1
        tests.append({'ell':int(ell),'remainder':coeff(rem),'bezout_f':coeff(u),'bezout_remainder':coeff(v)})
    return {'final_remainder':coeff(final),'tests':tests}
def kernel_data(record,p):
    q=record['prime'];assert q%p==1
    zeta=pow(int(S.primitive_root(q)),(q-1)//p,q)
    logs={pow(zeta,j,q):j for j in range(p)}
    rho=math.lcm(*(f['degree'] for f in record['factors']))
    data=[];vector=[]
    for fac in record['factors']:
        n=fac['degree'];norm=(-1)**n*fac['coefficients'][0]%q
        residue=pow(norm,(q-1)//p,q);a=logs[residue];v=a*(rho//n)%p
        data.append({'degree':n,'norm':norm,'residue':residue,'log':a,'coordinate':v})
        vector.extend([v]*n)
    assert len(set(vector))>1
    return {'radical_prime':p,'test_prime':q,'zeta':zeta,'base_order':rho,'cycles':data,'nonconstant_vector':vector}
seeds=[];records=[]
for b,cfg in config.items():
    f=stern(b)
    if b==17:f=S.cancel(f/S.cyclotomic_poly(5,x)).expand()
    n=int(S.degree(f,x));fc=[int(f.coeff(x,i)) for i in range(n+1)];disc=int(S.discriminant(f,x))
    qs={cfg['irred'],cfg['kernel2'],*cfg['odd'].values()}
    for key in ['prime','primitive','transposition']:
        if key in cfg['base']:qs.add(cfg['base'][key])
    local={}
    for q in sorted(qs):
        assert disc%q and q%2
        fp=flint.nmod_poly(fc,q);unit,factors=fp.factor();assert unit==1
        out=[];prod=flint.nmod_poly([1],q)
        for g,e in factors:
            assert e==1
            out.append({'degree':g.degree(),'coefficients':coeff(g),'rabin':rabin(g,q)})
            prod*=g
        assert prod==fp
        rec={'seed':b,'prime':q,'factors':out,'cycle_type':sorted(v['degree'] for v in out)}
        local[q]=rec;records.append(rec)
    assert local[cfg['irred']]['cycle_type']==[n]
    seeds.append({'seed':b,'degree':n,'coefficients':fc,'discriminant':disc,'discriminant_factorization':{str(p):int(e) for p,e in S.factorint(disc).items()},'irreducible_prime':cfg['irred'],'base_group_certificate':cfg['base'],'kernel2':kernel_data(local[cfg['kernel2']],2),'odd_kernel_certificates':[kernel_data(local[q],p) for p,q in cfg['odd'].items()]})
out={'description':'Exact finite inputs for the all-positive-power theorem on all Dilcher-Stolarsky Stern polynomials with at most five terms. Coefficients are constant-first. Rabin certificates prove every displayed finite-field factor irreducible.','seeds':seeds,'finite_field_records':records}
path=Path(__file__).with_name('stern_seed_certificates.json');path.write_text(json.dumps(out,indent=2));print(path);print('seeds',len(seeds),'finite_field_records',len(records),'odd_kernel_witnesses',sum(len(s['odd_kernel_certificates']) for s in seeds))
