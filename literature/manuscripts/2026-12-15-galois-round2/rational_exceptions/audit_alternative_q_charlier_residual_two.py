"""Independent exact checks for the residual-two alternative q-Charlier proof."""
from pathlib import Path
import hashlib, json
import sympy as S

q, B, u = S.symbols('q B u')
N = q-(q+1)*(1-u)*B+(1-u)*(1-q*u)*B**2
expected = {
 (4,1):16*q-47,
 (4,2):-48*q-63,
 (5,1):-70*q**3-60*q**2-30*q-39,
 (5,2):-215*q**3-170*q**2+65*q+171,
 (6,1):15*q-47,
 (6,2):96*q-1532,
 (7,1):497*q**5-448*q**4-504*q**3+462*q**2+77*q-671,
 (7,2):-427*q**5-1043*q**4-1204*q**3-644*q**2-42*q+127,
 (8,1):-928*q**3+176*q**2+672*q-1135,
 (8,2):928*q**3+112*q**2-736*q-1215,
}
out=[]
for (ell,j),want in expected.items():
    phi=S.cyclotomic_poly(ell,q)
    actual=S.rem(S.resultant(B**ell-1,N.subs(u,q**j),B),phi,q)
    assert S.expand(actual-want)==0,(ell,j,actual,want)
    assert S.gcd(actual,phi)==1
    out.append({'ell':ell,'j':j,'resultant_remainder':str(actual),'gcd_with_cyclotomic':1})
Bc=q**2/(q**2-1)
cancel=S.cancel(N.subs(B,Bc)/((1-u)*(1-q*u)))
want=q*(q**3*u+q**2-q-1)/((q-1)**2*(q+1)**2*(u-1))
assert S.cancel(cancel-want)==0
beta=(-q**2+q+1)/q**3
delta=-(q-1)/(3*q+1)
differences=[
    (beta-1/q,-(q-1)*(2*q+1)/q**3),
    (beta-delta,(q**2-2*q-1)**2/(q**3*(3*q+1))),
    (beta-1,-(q-1)*(q+1)**2/q**3),
]
for actual,want in differences:
    assert S.cancel(actual-want)==0
phi3=q**2+q+1
cubic=[]
for bb,want in [(1,1),(q,-3*q-2),(q**2,6*q+1)]:
    actual=S.rem(S.expand(N.subs({B:bb,u:q})),phi3,q)
    assert S.expand(actual-want)==0
    cubic.append({'B':str(bb),'N_B(q)':str(actual)})
assert S.expand(N.subs(B,1)-q*u**2)==0
source=Path(__file__).parent.parent/'root_blocks/alternative_q_charlier_quadratic_residual.tex'
result={
 'status':'PASS',
 'reviewed_source':str(source),
 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'independent_resultants':out,
 'private_zero_cancellation':str(cancel),
 'private_zero_branch_differences':[str(S.factor(a)) for a,_ in differences],
 'cubic_exception_values':cubic,
 'B_one_norm':'q*u**2',
 'note':'Exact symbolic checks support, but do not replace, the separately recorded complete proof audit.'
}
target=Path(__file__).with_name('alternative_q_charlier_residual_two_independent_audit.json')
target.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','ten_resultants':len(out),'source_sha256':result['source_sha256']}))
