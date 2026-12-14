#!/usr/bin/env python3
"""Independent native finite-series checks for the six conic transfers."""
import hashlib, json, pathlib
import sympy as S

q,z,W,a,b=S.symbols('q z W a b')
def poch(x,base,k):
    x,base=S.sympify(x),S.sympify(base)
    return S.prod(1-x*base**j for j in range(k))
def phi(top,bottom,base,arg):
    base,arg=S.sympify(base),S.sympify(arg)
    return S.cancel(sum(
        S.sympify(S.prod(poch(x,base,k) for x in top))
        /S.prod(poch(x,base,k) for x in bottom)/poch(base,base,k)
        *((S.Integer(-1))**k*base**(k*(k-1)//2))**(1+len(bottom)-len(top))
        *arg**k for k in range(3)))
def model(base,shape,T):
    bb=base*(base+1)/(1-shape*base)
    cc=base**4/((1-shape*base)*(1-shape*base**2))
    return T**2-bb*(W-1)*T+cc*(W-1)*(W-1/base)

checks=[]
def check(name,native,target):
    ratio=S.factor(S.cancel(native/target))
    assert not ratio.has(S.Float), (name,'unexpected floating point',ratio)
    assert not ratio.has(W), (name,ratio)
    assert S.cancel(native-ratio*target)==0
    checks.append({'family':name,'parameter_only_unit':str(ratio),'pass':True})

check('q-Meixner',phi([q**-2,W],[a*q],q,-q**3/z),model(q,a,z))
check('q-Charlier',phi([q**-2,W],[0],q,-q**3/z),model(q,0,z))
lag=poch(q/z,q,2)/poch(q,q,2)*phi([q**-2],[q/z],q,W*q**3/z)
check('q-Laguerre',lag,model(q,0,-z))
big=phi([q**-2,0,b*q*W],[z*q,b*q],q,q)
check('big q-Laguerre',big,model(1/q,1/b,-z))
for N in [2,3,5]:
    quantum=phi([q**-2,W],[q**(-N)],q,z*q**3)
    check(f'quantum q-Krawtchouk N={N}',quantum,model(q,q**(-N-1),-1/z))
    affine=phi([q**-2,0,q**(-N)*W],[z*q,q**(-N)],q,q)
    check(f'affine q-Krawtchouk N={N}',affine,model(1/q,q**(N+1),-z))

HERE=pathlib.Path(__file__).resolve().parent
result={'status':'PASS','method':'independent finite basic hypergeometric sums',
        'checks':checks,'script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()}
(HERE/'native_quadratic_transfers_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
