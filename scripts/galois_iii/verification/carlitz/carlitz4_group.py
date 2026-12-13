#!/usr/bin/env python3
"""Exact residual Carlitz R4 groups for every full-rank integer monomial map.

R4(T,q)=1+q(3+4q+3q^2)T+q^4T^2; T=X^a Q^b, q=X^c Q^d.
carlitz4 returns the residual R4 classification; carlitz4_raw includes the
forced raw-C4 binomial and its exact joint splitting-field intersection.
The proof is Carlitz_IV_mixed_monomial_groups.md. No specialization is used.
"""
import argparse
import json
import math
from sympy import totient

def _phi(n): return int(totient(n))
def _sgn(n): return (n>0)-(n<0)
def _cyclo(n): return 'Q' if n in (1,2) else f'Q(zeta_{n})'

def carlitz4(a,b,c,d):
    if any(not isinstance(x,int) or isinstance(x,bool) for x in (a,b,c,d)):
        raise TypeError('a,b,c,d must be integers')
    det=a*d-b*c
    if not det: raise ValueError('The exponent matrix must have nonzero determinant')
    g=math.gcd(abs(a),abs(c)); A=a//g; C=c//g
    p=A+C;s=A+3*C;n=b+d;delta=A*d-C*b
    ends=(0,a+c,a+3*c,2*a+4*c)
    degree=max(ends)-min(ends)
    components=2 if (a+c)%2==0 and n%2==0 else 1
    out={'family':'residual Carlitz R4 mixed monomial pullback','exponents':{'a':a,'b':b,'c':c,'d':d},
      'determinant':det,'degree':degree,'multiply_by_X_power':-min(ends),
      'arithmetic_irreducible':True,'geometric_factor_count':components,
      'geometric_factor_degrees':[degree//components]*components,
      'parameters':{'g':g,'A':A,'C':C,'p':p,'s':s,'n':n,'delta':delta}}
    if (A-C)%2:
        h=abs(p)+abs(s);kap=-_sgn(p)*(b+d)-_sgn(s)*(b+3*d)
        out['parameters'].update(h=h,kappa=kap)
        out['root_labels']='(i,j), 1<=i<=h, j mod g'
        out['action']='(i,j) -> (sigma(i), w*j+t_i); sigma arbitrary in S_h; S=sum_i t_i'
        if g%2:
            dd=math.gcd(g,kap);ll=g
            geom=g**h*math.factorial(h)//dd
            out['case']='I(a): different primitive parity, odd g'
            out['parameters']['d0']=dd
            out['arithmetic_conditions']=[f'w in (Z/{ll}Z)^x',f'S = 0 mod {dd}']
        else:
            m=g//2;dd=math.gcd(m,kap//2);r=m//dd;ds=2*dd;e=int(p*s>0)
            ll=math.lcm(g,3) if n%2==0 or r%2==0 else g
            geom=math.factorial(h)*m**h//dd*(2 if n%2 and r%2 else 1)
            out['case']='I(b): different primitive parity, even g'
            out['parameters'].update(m=m,d1=dd,r=r,d_star=ds,e=e)
            cond=[f'w in (Z/{ll}Z)^x','all t_i have the same parity z',f'S - {e}*(w-1) = 0 mod {ds}']
            if n%2==0:cond += ['(-1)^z = chi_3(w)']
            elif r%2==0:cond += [f'(-1)^(z+(S-{e}*(w-1))/{ds}) = chi_3(w)']
            out['arithmetic_conditions']=cond
        out.update(geometric_order=geom,arithmetic_order=geom*_phi(ll),constant_field=_cyclo(ll),
          constant_degree=_phi(ll),cyclotomic_modulus=ll,
          geometric_conditions='Set w=1 in arithmetic_conditions; sigma remains arbitrary.')
    else:
        P=p//2;S0=s//2;h=abs(P)+abs(S0);eps=n%2
        out['parameters'].update(P=P,S0=S0,h=h,epsilon=eps)
        out['root_labels']='(nu,i,j), nu in {+,-}, 1<=i<=h, j mod g'
        out['action']='(nu,i,j) -> (tau(nu), sigma_nu(i), w*j+t_(nu,i)); sigma_+,sigma_- arbitrary in S_h'
        if not P or not S0:
            ll=g if eps else math.lcm(g,3)
            geom=g*g*(2 if eps else 1)
            out['case']='II(b): Mobius boundary'
            out['arithmetic_conditions']=[f'w in (Z/{ll}Z)^x','t_+,t_- arbitrary mod g',
              'tau arbitrary in C_2' if eps else 'tau=e_3(w)']
            out['geometric_group']='C_g wr C_2' if eps else 'C_g x C_g'
            cd=_phi(ll);field=_cyclo(ll)
        else:
            k0=-_sgn(P)*(b+2*d) if P*S0>0 else _sgn(P)*d
            eta=1 if P*S0>0 else -1;ee=(1-eta)//2
            dd=math.gcd(g,k0);r=g//dd;k=k0//dd
            geom=g**(2*h-1)*math.factorial(h)**2//dd*(2 if eps and r%2 else 1)
            out['parameters'].update(k0=k0,eta=eta,e_eta=ee,d1=dd,r=r,k=k)
            out['case']='II(a): two nontrivial symmetric blocks'
            cond=['T_+=sum_i t_(+,i), T_-=sum_i t_(-,i); T_+=T_-=T mod g']
            shift='(w-1)/2' if ee else '0'
            if not eps:
                ll=math.lcm(g,3,2*dd if ee else 1);cd=_phi(ll);field=_cyclo(ll)
                cond += [f'T - {shift} = 0 mod {dd}','tau=e_3(w)']
            elif r%2:
                ll=math.lcm(g,2*dd if ee else 1);cd=_phi(ll);field=_cyclo(ll)
                cond += [f'T - {shift} = 0 mod {dd}','tau arbitrary in C_2']
            else:
                ll=math.lcm(g,3,4*dd if ee else 1)
                cd=_phi(g)*(1 if g%3==0 and (eta==1 or r%4==0) else 2)
                field=f'Q(zeta_{g}, sqrt(-3))' if eta==1 else f'Q(zeta_{g}, sqrt(-3)*zeta_{4*dd})'
                if g==2 and dd==1 and eta==-1:field='Q(sqrt(3))'
                cond += [f'T - {shift} = {dd}*(tau+e_3(w)) mod {2*dd}','tau arbitrary in C_2',
                   'Ambient w values with the same restriction to the constant field give the same permutations.']
            out['arithmetic_conditions']=[f'w in (Z/{ll}Z)^x']+cond
        out.update(geometric_order=geom,arithmetic_order=geom*cd,constant_field=field,
          constant_degree=cd,cyclotomic_modulus=ll,
          geometric_conditions='Set w=1 in arithmetic_conditions; both symmetric block permutations remain arbitrary.')
    out['character_convention']='chi_3(w)=+1 if w=1 mod 3, -1 if w=-1 mod 3; e_3(w)=(1-chi_3(w))/2.'
    return out


def _linear_congruences_solvable(equations):
    residues=[]
    for aa,bb,mm in equations:
        dd=math.gcd(aa,mm)
        if bb%dd: return False
        mod=mm//dd
        if mod==1: continue
        residues.append((pow(aa//dd,-1,mod)*(bb//dd)%mod,mod))
    return all((x-y)%math.gcd(mm,nn)==0 for x,mm in residues for y,nn in residues)

def carlitz4_raw(a,b,c,d):
    """Exact full C4 group, including the forced binomial and its intersection.

    The constant field is specified by an explicit subgroup of a cyclotomic
    Galois group. Its subgroup needs at most 12 CRT tests, independently of
    the sizes of the exponents.
    """
    res=carlitz4(a,b,c,d)
    J=a+2*c;K=b+2*d
    if J==0:
        out=dict(res)
        out['family']='full Carlitz C4 mixed monomial pullback'
        out['companion']='coefficient-field unit 1+Q^K; no additional roots'
        out['companion_parameter_exponent']=K
        return out
    j=abs(J);k=_sgn(J)*K;pp=res['parameters'];g=pp['g'];h=pp['h']
    MM=math.lcm(g,j);NN=2*MM;LL=math.lcm(2*NN,3)
    isI=res['case'].startswith('I(')
    if isI:
        kap=pp['kappa'];n=pp['n'];ee=int(pp['p']*pp['s']>0)
        if g%2:
            HH=g**(h-1)*math.factorial(h);er=g//math.gcd(g,kap)
            residual_constraints=[f'sum(t_i) = {kap}*v mod {g}']
        else:
            HH=(g//2)**(h-1)*math.factorial(h)
            er=math.lcm(g//math.gcd(g,kap),2//math.gcd(2,n))
            residual_constraints=[f'all t_i = e_3(c0)+{n}*v mod 2',f'sum(t_i) = {ee}*(c0-1)+{kap}*v mod {g}']
    elif h==1:
        eps=pp['epsilon'];HH=g*g;er=2//math.gcd(2,eps)
        residual_constraints=[f'tau=e_3(c0)+{eps}*v mod 2','both residual rotations arbitrary']
    else:
        eps=pp['epsilon'];k0=pp['k0'];ee=pp['e_eta']
        HH=g**(2*h-2)*math.factorial(h)**2
        er=math.lcm(g//math.gcd(g,k0),2//math.gcd(2,eps))
        residual_constraints=[f'tau=e_3(c0)+{eps}*v mod 2',f'both block sums = {ee}*(c0-1)/2+{k0}*v mod {g}']
    eb=j//math.gcd(j,k);estar=math.lcm(er,eb)
    subgroup=[]
    for cc in range(1,LL+1,MM):
        if math.gcd(cc,LL)>1: continue
        ch=0 if cc%3==1 else 1
        equations=[(k,(cc-1)//2,j)]
        if isI:
            if g%2:equations.append((kap,0,g))
            else:equations.extend([(n,ch,2),(kap,-ee*(cc-1),g)])
        elif h==1:equations.append((eps,ch,2))
        else:equations.extend([(eps,ch,2),(k0,-ee*((cc-1)//2),g)])
        if _linear_congruences_solvable(equations):subgroup.append(cc)
    cd=_phi(LL)//len(subgroup);geom=HH*estar
    from sympy import divisors
    field=f'Q(zeta_{LL}) fixed by exponent subgroup {subgroup}'
    for dd in divisors(LL):
        dd=int(dd)
        if _phi(dd)==cd and all((cc-1)%dd==0 for cc in subgroup):
            field=_cyclo(dd);break
    db=math.gcd(j,k)
    factors=[{'cyclotomic_index':int(rr),'degree':j//db*_phi(int(rr))}
             for rr in divisors(2*db) if db%int(rr)]
    return {'family':'full Carlitz C4 mixed monomial pullback','exponents':res['exponents'],
      'determinant':res['determinant'],'degree':res['degree']+j,
      'multiply_by_X_power':res['multiply_by_X_power']+max(0,-J),
      'residual_case':res['case'],'residual_degree':res['degree'],
      'companion':{'degree':j,'j':j,'k':k,'equation':f'X^{j}=-Q^({-k})',
       'arithmetic_factor_data':factors,'geometric_factor_count':db,'geometric_factor_degree':j//db},
      'geometric_order':geom,'arithmetic_order':geom*cd,
      'constant_field':field,'constant_degree':cd,
      'constant_field_cyclotomic_ambient':LL,'constant_field_fixed_subgroup':subgroup,
      'toric_parameters':{'M':MM,'N':NN,'L':LL,'H':HH,'e_R':er,'e_B':eb,'e_star':estar,
        'geometric_field_intersection_degree':math.gcd(er,eb)},
      'ambient_choices':[f'c0 in (Z/{LL}Z)^x',f'v mod {NN}'],
      'residual_action':res['action'].replace('w*','c0*'),
      'residual_constraints':residual_constraints,
      'companion_action':f'z -> c0*z+(c0-1)/2-({k})*v mod {j}',
      'geometric_conditions':'Set c0=1; take the image of all allowed permutations.',
      'arithmetic_conditions':'Take the image of all allowed permutations; repeated ambient tuples are identified.',
      'character_convention':res['character_convention'].replace('(w)','(c0)').replace('w=','c0=')}

if __name__=='__main__':
    pa=argparse.ArgumentParser(description=__doc__)
    for name in ('a','b','c','d'):pa.add_argument(name,type=int)
    pa.add_argument('--raw',action='store_true',help='Include the forced C4 binomial and its joint splitting field')
    args=pa.parse_args()
    fun=carlitz4_raw if args.raw else carlitz4
    print(json.dumps(fun(args.a,args.b,args.c,args.d),indent=2))
