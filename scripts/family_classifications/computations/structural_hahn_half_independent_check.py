"""Independent folded-matrix and discriminant checks for r=3/2.

The tail generator used the degree-h recurrence in X.  This checker instead
forms the degree-h/2 characteristic polynomial of the parity product BC,
then verifies the supplied integer polynomial's exact discriminant.
"""
from pathlib import Path
from math import comb
import json
import sympy as s

ROOT = Path(__file__).resolve().parent
rows = json.loads((ROOT / 'arithmetic_hahn_half_certificates.json').read_text())
n, Z = s.symbols('n Z')
out = []

def poly(a):
    return sum(s.Integer(v)*n**i for i,v in enumerate(a))

for r in rows:
    h = r['tail']
    k = h//2
    start = n-h
    gam = {j: -j*(start+j)*(start+j+3)*(2*start+j+3) /
            (16*(start+j+1)*(start+j+2)) for j in range(1,h)}
    p0, p1 = s.Integer(1), Z-gam[1]
    for j in range(1,k):
        p2 = (Z-gam[2*j]-gam[2*j+1])*p1-gam[2*j-1]*gam[2*j]*p0
        p0,p1=p1,sum(s.cancel(c)*Z**i[0] for i,c in s.Poly(p2,Z).terms())
    scale = poly(r['folded_common_denominator'])
    supplied = sum(poly(c)*Z**j for j,c in enumerate(r['folded_scaled_coefficients']))
    assert s.cancel(scale*p1-supplied)==0
    D=poly(r['D_coefficients'])
    disc=s.discriminant(supplied,Z)
    assert s.expand(disc-r['scaled_discriminant_multiplier']*D)==0
    Q=poly(r['square_multiplier_numerator'])/poly(r['square_multiplier_denominator'])
    assert s.cancel(scale**(2*k-2)*Q**2-r['scaled_discriminant_multiplier'])==0
    co=r['D_coefficients']; base=r['residue']; step=r['step']; mod=r['modulus']
    shifted=[sum(co[j]*comb(j,i)*base**(j-i)*step**i for j in range(i,len(co)))
             for i in range(len(co))]
    assert [a%mod for a in shifted]==[r['constant_modulus']]+[0]*(len(co)-1)
    assert r['constant_modulus'] not in {a*a%mod for a in range(mod)}
    result={'tail':h,'folded_degree':k,'direct_BC_continuant':True,
            'exact_discriminant_identity':True,'square_multiplier':str(s.factor(Q)),
            'coefficientwise_congruence':True,'nonsquare_residue':True}
    out.append(result)
    print(json.dumps(result),flush=True)
(ROOT / 'structural_hahn_half_independent_check.json').write_text(json.dumps(out,indent=2)+'\n')
