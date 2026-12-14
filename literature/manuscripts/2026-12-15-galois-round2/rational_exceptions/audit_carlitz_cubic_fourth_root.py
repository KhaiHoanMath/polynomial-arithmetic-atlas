"""Independent algebraic certificates for the all-shift cubic Carlitz proof."""
from pathlib import Path
import hashlib, json
import sympy as S

a,q,Y,B=S.symbols('a q Y B')
U0=S.Integer(1)
U1=Y-a-1
U2=S.expand((Y-(a+1)*q)*U1+a*(1-q)*U0)
U3=S.expand((Y-(a+1)*q**2)*U2+a*q*(1-q**2)*U1)
sigma=q*q+q+1
newton=-q**3*a**3+q*sigma*(Y-1)*a**2-sigma*(Y-1)*(Y-q)*a+(Y-1)*(Y-q)*(Y-q*q)
assert S.expand(U3-newton)==0
general_disc=S.discriminant(U3,Y)
general_double_disc=S.discriminant(general_disc,a)
expected_double_disc=4096*q**9*(q-1)**42*(q+1)**6*sigma**9*(q**3+6*q*q+3*q-1)**6*(9*q**4+10*q**3+6*q*q+3*q-1)
assert S.expand(general_double_disc-expected_double_disc)==0
Nb=S.Poly(U3.subs(Y,B),a)
c3,c2,c1,c0=Nb.all_coeffs()
triple=q**2*(B-1)*(q-1)*sigma*(B*(q-1)+2*q+1)
assert S.expand(c2*c2-3*c3*c1-triple)==0
BT=-(2*q+1)/(q-1)
assert S.cancel((c2**3-27*c3*c3*c0).subs(B,BT)-27*q**6*(2*q+1)*sigma)==0
q2norm=S.cancel(U3.subs(Y,q*q)/a)
q2disc=S.factor(S.discriminant(q2norm,a))
assert S.expand(q2disc-q*q*(q-1)**2*(q+1)*sigma*(q**3-2*q*q+2*q+1))==0

I=S.I
f=S.expand(U3.subs(q,I))
disc=S.Poly(S.discriminant(f,Y)/16,a,domain=S.QQ_I).as_expr()
norm=S.expand(f.subs(Y,B))
seed_res=S.expand(S.resultant(a**4+1,disc,a))
assert S.simplify(seed_res-(S.Rational(9129,64)+230*I))==0
rem=S.rem(norm*disc,a**4-B**4+1,a)
P=S.expand(4*rem.coeff(a,2))
Q=S.expand(4*I*rem.coeff(a,3))
def mod5(expr):
    return S.Poly(S.expand(expr).subs(I,2),B,modulus=5).as_expr()
pb=mod5(P); qb=mod5(Q)
wantp=-B**7+2*B**6+B**5+B**3-2*B*B-1
wantq=-B**6-2*B**5-2*B**4+2*B**3+2*B*B+2
assert mod5(pb-wantp)==0
assert mod5(qb-wantq)==0
r=2*B**5-2*B**4-B**3-B*B-B-1
s=-2*B**6-2*B**4+2*B**3+B*B+2*B
assert mod5(r*pb+s*qb)==1
assert int(S.resultant(pb,qb,B))%5==2
rows=[]
for bb,divisor,pp,rr in [
 (I,a*a,a-1-I,-3),
 (-1,a,a*a-2*I*a-2-2*I,-79-16*I),
 (-I,1,a**3+(1-I)*a*a+(2-2*I)*a+4,477-80*I),
]:
    assert S.expand(norm.subs(B,bb)-I*divisor*pp)==0
    actual=S.expand(S.resultant(pp,a**4+1,a))
    assert S.simplify(actual-rr)==0
    delta=S.expand(S.discriminant(pp,a))
    assert delta!=0
    rows.append({'B':str(bb),'norm_quotient':str(pp),'seed_resultant':str(actual),'discriminant':str(delta)})
assert S.expand(U3.subs(Y,1)+q**3*a**3)==0

source=Path(__file__).parent.parent/'root_blocks/carlitz_cubic_fourth_root_all_shifts.tex'
result={'status':'PASS','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'general_newton_identity':True,'general_discriminant_of_discriminant_identity':True,'general_triple_root_obstruction':True,
 'q_squared_shift_discriminant':str(q2disc),'fourth_root_seed_separation':str(seed_res),
 'private_branch_remainders_mod5':{'P':str(pb),'Q':str(qb)},
 'private_branch_bezout_mod5':1,'private_branch_resultant_mod5':2,
 'nontrivial_fourth_root_shift_table':rows,
 'note':'Independent exact algebra complements the full proof audit in the matching Markdown file.'}
target=Path(__file__).with_name('carlitz_cubic_fourth_root_independent_audit.json')
target.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','source_sha256':result['source_sha256'],'finite_branch_rows':len(rows)}))
