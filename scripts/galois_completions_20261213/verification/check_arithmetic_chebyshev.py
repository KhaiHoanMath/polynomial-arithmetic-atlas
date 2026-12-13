"""Exact diagnostics for the two fixed-Q Chebyshev proofs; not substitutes for proof."""
from collections import Counter
from pathlib import Path
import json
import math
import sympy as s

x, a = s.symbols('x a')
D = [s.Integer(2), x]
for n in range(2, 61):
    D.append(s.expand(x*D[-1]-D[-2]))
checks = Counter()
def check(name, condition):
    assert condition, name
    checks[name] += 1

def v2(n):
    n = abs(int(n))
    assert n
    return (n & -n).bit_length()-1

# Symbolic recurrence consequences, independent of chosen integer coefficient.
for n in range(2, 31, 2):
    f = D[n]-a*D[n-1]
    U, V = 2*n+2*(n-1)*a*a, (2*n-1)*a
    rhs = (n*x-2*(n-1)*a)*f+(V*x-U)*D[n-1]
    check('symbolic_trace_derivative', s.expand((x*x-4)*s.diff(f,x)-rhs)==0)
    check('adjacent_resultant', s.resultant(D[n],D[n-1],x)==2*(-1)**(n*(n-1)//2))
    N=2*n
    F=x**N-a*x**(N-1)-a*x+1
    rhs_recip=x*(V*(x+1/x)-U)
    check('symbolic_reciprocal_derivative', s.expand(x*(x-a)*s.diff(F,x)-(N*x-(N-1)*a)*F-rhs_recip)==0)

# Exact mod-two squarefreeness and the unique zero residue.
for n in range(2, 61, 2):
    f=s.Poly(D[n]-3*D[n-1],x, modulus=2)
    check('mod_two_squarefree', s.gcd(f,f.diff()).degree()==0)
    check('mod_two_simple_zero', f.eval(0)==0 and f.diff().eval(0)==1)
    check('mod_two_adjacent_gcd', s.gcd(s.Poly(D[n],x,modulus=2),s.Poly(D[n-1],x,modulus=2))==s.Poly(x,x,modulus=2))

# Compute discriminants independently and compare the evaluation formula.
for n in range(2, 25, 2):
    for aa in [-7,-3,3,5,7,9,11]:
        f=s.Poly(D[n]-aa*D[n-1],x)
        dd=s.discriminant(f.as_expr(),x)
        U,V=2*n+2*(n-1)*aa*aa,(2*n-1)*aa
        predicted=V**n*f.eval(s.Rational(U,V))/(2*(1-aa*aa))
        check('odd_coefficient_discriminant_formula', dd==predicted)
        check('odd_coefficient_discriminant_positive_odd', dd>0 and dd%2==1)
        check('odd_coefficient_norm', f.TC()==2*(-1)**(n//2))
# Coefficient two: raw and residual discriminants, both signs and both norms.
for n in range(2, 41, 2):
    raw=s.Poly(D[n]-2*D[n-1],x)
    dd=s.discriminant(raw.as_expr(),x)
    check('coefficient_two_raw_discriminant_v2',v2(dd)==n)
    delta=int(n%3==0)
    for eps in [-1,1]:
        raw_eps=s.Poly(D[n]-2*eps*D[n-1],x)
        factor=s.Poly((x-eps)**delta,x)
        residual,remainder=s.div(raw_eps,factor)
        check('residual_exact_division',remainder.is_zero)
        check('residual_degree',residual.degree()==n-delta)
        check('residual_norm',(-1)**residual.degree()*residual.TC()==2*(-1)**(n//2)*eps**delta)
        rd=s.discriminant(residual.as_expr(),x)
        check('residual_discriminant_v2',v2(rd)==n-2*delta)
        if n>=4 and n<=20:
            check('residual_both_real_signs',residual.count_roots(-s.oo,0)>0 and residual.count_roots(0,s.oo)>0)
            check('residual_all_real_simple',residual.count_roots(-s.oo,s.oo)==residual.degree())

# Low-degree seed groups and sample full-power irreducibility are extra diagnostics.
for aa in [-7,-3,2,3,5,7,9,11]:
    f=s.Poly(D[4]-aa*D[3],x)
    group,_=s.polys.numberfields.galois_group(f)
    check('quartic_seed_symmetric',group.order()==24)
for n,aa,exponents in [(4,3,[1,2,3,4,5,6,8]),(8,3,[2,3]),(4,2,[2,4,8]),(6,2,[2,4])]:
    f=s.Poly(D[n]-aa*D[n-1],x)
    if aa==2 and n%3==0:
        f=f.exquo(s.Poly(x-1,x))
    for m in exponents:
        check('sample_power_irreducibility',s.Poly(f.as_expr().subs(x,x**m),x).is_irreducible)

expected_r6=x**5-x**4-7*x**3+3*x**2+12*x+2
check('corrected_degree_six_residual',s.expand((x-1)*expected_r6-D[6]+2*D[5])==0)
check('coefficient_three_quartic_discriminant',s.discriminant(D[4]-3*D[3],x)==91409)
check('coefficient_two_quartic_discriminant',s.discriminant(D[4]-2*D[3],x)==16*709)
check('coefficient_two_residual_quintic_discriminant',s.discriminant(expected_r6,x)==16*67*661)
# All-degree coefficient-three extension: odd degrees and the exceptional 3-adic cluster.
for n in range(3, 31, 2):
    f=s.Poly(D[n]-3*D[n-1],x)
    U,V=2*n+18*(n-1),3*(2*n-1)
    check('odd_degree_trace_derivative',s.expand((x*x-4)*s.diff(f.as_expr(),x)-(n*x-6*(n-1))*f.as_expr()-(V*x-U)*D[n-1])==0)
    modtwo=s.Poly(f.as_expr(),x,modulus=2)
    check('odd_degree_mod_two_squarefree',s.gcd(modtwo,modtwo.diff()).degree()==0)
    check('odd_degree_mod_two_simple_zero',modtwo.eval(0)==0 and modtwo.diff().eval(0)==1)
    check('odd_degree_mod_two_derivative_identity',s.Poly(x*modtwo.diff().as_expr()-D[n],x,modulus=2).is_zero)
    for eps in [-1,1]:
        fe=s.Poly(D[n]-3*eps*D[n-1],x)
        dd=s.discriminant(fe.as_expr(),x)
        ue,ve=U,eps*V
        predicted=ve**n*fe.eval(s.Rational(ue,ve))/(-16)
        check('odd_degree_discriminant_formula',dd==predicted)
        check('odd_degree_discriminant_positive_odd',dd>0 and dd%2==1)
        check('odd_degree_norm',(-1)**n*fe.TC()==6*eps*(-1)**((n-1)//2))
    check('odd_degree_both_real_signs',f.count_roots(-s.oo,0)>0 and f.count_roots(0,s.oo)>0)

for n in range(3, 61, 3):
    h=0; reduced=n
    while reduced%3==0:
        h+=1;reduced//=3
    f=s.Poly(D[n]-3*D[n-1],x)
    U,V=2*n+18*(n-1),3*(2*n-1)
    bbar=(U//3)*pow(V//3,-1,3)%3
    check('three_adic_critical_residue', (bbar in [1,2]) if h==1 else bbar==0)
    zero_mult=next(j for j in range(n+1) if int(f.nth(j))%3)
    check('three_adic_zero_cluster_multiplicity',zero_mult==(3**h if n%2 else 0))
    check('three_adic_endpoint_units',int(f.eval(2))%3!=0 and int(f.eval(-2))%3!=0)
    if n%2:
        check('three_adic_zero_eisenstein_constant',int(f.TC())%3==0 and int(f.TC())%9!=0)
    dd=s.discriminant(f.as_expr(),x)
    v=0
    while dd%3==0:
        v+=1;dd//=3
    check('three_adic_raw_discriminant',v==n+int(n%2 and h>=2))

for n in [3,5]:
    f=s.Poly(D[n]-3*D[n-1],x)
    group,_=s.polys.numberfields.galois_group(f)
    check('odd_degree_seed_symmetric',group.order()==math.factorial(n))
for n,exponents in [(3,[2,3,4,5,8]),(5,[2,3]),(9,[2])]:
    f=D[n]-3*D[n-1]
    for r in exponents:
        check('odd_degree_sample_power_irreducibility',s.Poly(f.subs(x,x**r),x).is_irreducible)
check('mixed_character_cubic_example',s.discriminant(D[3]-3*D[2],x)==837)
def quadratic_discriminant(q):
    squarefree=math.prod(int(p) for p,e in s.factorint(q).items() if e%2)
    return squarefree if squarefree%4==1 else 4*squarefree
cubic_D=quadratic_discriminant(837)
cubic_A=quadratic_discriminant(-6)
cubic_B=quadratic_discriminant(-6*837)
check('mixed_character_at_r248',
      (cubic_D,cubic_A,cubic_B,248%cubic_D==0,
       248%abs(cubic_A)==0,248%abs(cubic_B)==0)
      ==(93,-24,-248,False,False,True))

for u in range(1,745):
    if math.gcd(u,744)==1:
        check('mixed_quadratic_character_consistency',s.kronecker_symbol(-24,u)*s.kronecker_symbol(-248,u)==s.kronecker_symbol(93,u))

# Compact all-degree corollary for odd coefficients beyond three.
for n,aa in [(3,5),(3,-7),(3,13),(5,9),(5,-21),(7,5),(7,9),(9,5),(9,-7)]:
    check('all_degree_coprimality_hypotheses',math.gcd(aa,2*n)==1 and math.gcd(aa*aa-1,2*n-1)==1)
    f=s.Poly(D[n]-aa*D[n-1],x)
    dd=s.discriminant(f.as_expr(),x)
    U,V=2*n+2*(n-1)*aa*aa,(2*n-1)*aa
    check('all_degree_odd_coefficient_discriminant',dd==V**n*f.eval(s.Rational(U,V))/(2*(1-aa*aa)) and dd>0 and dd%2==1)
    check('all_degree_odd_coefficient_norm',(-1)**n*f.TC()==2*aa*(-1)**((n-1)//2))
    if n<=5:
        group,_=s.polys.numberfields.galois_group(f)
        check('all_degree_odd_coefficient_seed_group',group.order()==math.factorial(n))
for n,aa in [(3,5),(5,9)]:
    f=D[n]-aa*D[n-1]
    for r in [2,3]:
        check('all_degree_odd_coefficient_power_irreducibility',s.Poly(f.subs(x,x**r),x).is_irreducible)

summary={'status':'passed','checks_total':sum(checks.values()),'checks_by_category':dict(checks),'sympy_version':s.__version__,'scope':'Exact finite diagnostics; universal claims are proved in the accompanying notes.'}
path=Path(__file__).with_name('arithmetic_chebyshev_checks.json')
path.write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
