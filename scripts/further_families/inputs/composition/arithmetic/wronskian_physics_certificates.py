"""Extra finite certificates for the physicists' normalization at d=1, n even."""
from wronskian_certificates import *

def gn_mod(n,p,direct=False):
    f=wn_mod_direct(n,p) if direct else wn_mod(n,p);inv=pow(pow(2,n,p),-1,p)
    return nmod_poly([int(c)*pow(2,j//2,p)*inv%p if j%2==0 else 0 for j,c in enumerate(f)],p)

def generate_physics():
    ns=[s*s-1 for s in range(3,32,2)]
    out={'finite_bound':1000,'normalization':'monic reduction of W_n(sqrt(2)X)','finite':[]}
    started=time.time()
    for n in ns:
        poss=set(range(2,n+1,2));w=[];p=2*n+1;tries=0
        while poss:
            while not isprime(p):p+=2
            f=gn_mod(n,p)
            if f.gcd(f.derivative()).degree()==0:
                unit,fac=f.factor()
                new=poss & possible_degrees(fac,n)
                if new!=poss:
                    w.append({'p':p,'factors':[[list(map(int,h)),e] for h,e in fac]})
                    poss=new
            p+=2;tries+=1
            if tries>80:raise RuntimeError(('too many',n,poss))
        out['finite'].append({'n':n,'witnesses':w})
        (BASE/'wronskian_physics_certificates.json').write_text(json.dumps(out,separators=(',',':')))
        print('physics',n,len(w),tries,round(time.time()-started,1),flush=True)
    verify_physics(out)

def verify_physics(data=None):
    if data is None:data=json.loads((BASE/'wronskian_physics_certificates.json').read_text())
    assert [r['n'] for r in data['finite']]==[s*s-1 for s in range(3,32,2)]
    witnesses=factors=0
    for row in data['finite']:
        n=row['n'];poss=set(range(2,n+1,2))
        for w in row['witnesses']:
            p=w['p'];assert isprime(p)
            fac=[];product=nmod_poly([1],p)
            for cs,e in w['factors']:
                h=nmod_poly(cs,p);assert e>=1
                verify_irred(h,p);product*=h**e;fac.append((h,e));factors+=1
            assert product==gn_mod(n,p,direct=True)
            assert product.gcd(product.derivative()).degree()==0
            poss &= possible_degrees(fac,n);witnesses+=1
        assert not poss,(n,poss)
    result={'status':'verified','finite_indices':len(data['finite']),'modular_witnesses':witnesses,'irreducible_factors_checked':factors}
    (BASE/'wronskian_physics_verification.json').write_text(json.dumps(result,indent=2))
    print(result,flush=True)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='verify':verify_physics()
    else:generate_physics()
