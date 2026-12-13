"""Exact group recipe for A_(n,p,2), p=3,5,7,11,13,17,19.

No seed splitting field and no factorization of its discriminant is used.
Only the user-specified cyclotomic modulus M is factored, by a deterministic
trial-division routine. The cubic resultant is evaluated exactly by FLINT.

Examples:
  python3 prime_leading_b2_group.py 3 3 --power 2
  python3 prime_leading_b2_group.py 7 3 --power 2 --modulus 1234
  python3 prime_leading_b2_group.py 5 2 --power 2 --whole
"""
import argparse
import json
import math
import sys
from flint import fmpz_poly

PRIMES={3,5,7,11,13,17,19}


def factor_modulus(M):
    """A complete, deterministic factorization; intended for modest M."""
    answer={}
    d=2
    while d*d<=M:
        if M%d==0:
            e=0
            while M%d==0:
                M//=d
                e+=1
            answer[d]=e
        d=3 if d==2 else d+2
    if M>1:
        answer[M]=1
    return answer


def fundamental_from_squarefree(a):
    return a if a%4==1 else 4*a


def conductor_in_modulus(a,M,prime_factors):
    """Return the fundamental discriminant iff its conductor divides M.

    Primes outside 2M need not be factored: after all primes of 2M are
    removed, the remaining absolute value must simply be a square.
    """
    assert a!=0 and M>=1
    b=abs(a)
    core=-1 if a<0 else 1
    for ell in sorted(set(prime_factors)|{2}):
        e=0
        while b%ell==0:
            b//=ell
            e+=1
        if e%2:
            core*=ell
    if math.isqrt(b)**2!=b:
        return None
    d=fundamental_from_squarefree(core)
    return d if M%abs(d)==0 else None


def discriminant(p,n):
    C=fmpz_poly([p*(n-1),(p*p+2)*n-4,p*(3*n-1),2*n])
    a=[0]*(n+2)
    for j,v in [(0,-p),(1,-2),(n-1,1),(n,p),(n+1,1)]:
        a[j]+=v
    J=fmpz_poly(a)
    even=int(n%2==0)
    numerator=(-1)**(n*(n+1)//2)*4**even*int(C.resultant(J))
    denominator=p*(p*p-4)*((p+2)*n-2)**2*((p-2)*n+2)**(2*even)
    answer,remainder=divmod(numerator,denominator)
    assert remainder==0 and answer!=0
    return answer


def recipe(p,n,u=1,M=None,whole=False):
    if p not in PRIMES or n<2 or u<1:
        raise ValueError('Require p in {3,5,7,11,13,17,19}, n>=2, u>=1.')
    companion=(2*u if n%2==0 else u) if whole else u
    if M is None:
        M=companion
    if M<1 or M%companion:
        raise ValueError('M must be divisible by the required cyclotomic modulus.')
    D=n-int(n%2==0)
    delta=discriminant(p,n)
    square=delta>0 and math.isqrt(delta)**2==delta
    if D==1:
        seed='1';seed_order=1
    elif square:
        seed=f'A_{D}';seed_order=math.factorial(D)//2
    else:
        seed=f'S_{D}';seed_order=math.factorial(D)
    factors=factor_modulus(M)
    phi=math.prod((ell-1)*ell**(e-1) for ell,e in factors.items())
    d=(conductor_in_modulus(delta,M,factors) if not square else None)
    c=2 if d is not None else 1
    q=fundamental_from_squarefree(-p)
    norm_character=None
    if M%abs(q)==0:
        norm_character={'seed_sign':False,'quadratic_discriminant':q}
    elif not square:
        mixed=conductor_in_modulus(-p*delta,M,factors)
        if mixed is not None:
            norm_character={'seed_sign':True,'quadratic_discriminant':mixed}
    kappa=2 if u%2==0 and norm_character is not None else 1
    constraints=[]
    if c==2:
        constraints.append({'left':'sgn(sigma)',
                            'right':f'Kronecker({d},h)'})
    if kappa==2:
        expression=f"Kronecker({norm_character['quadratic_discriminant']},h)"
        if norm_character['seed_sign']:
            expression='sgn(sigma)*'+expression
        constraints.append({'left':'(-1)^sum(e_i)','right':expression})
    order=seed_order*phi*u**D//(c*kappa)
    return {
        'p':p,'n':n,'residual_degree':D,'power':u,'cyclotomic_modulus':M,
        'whole_polynomial':whole,'seed_discriminant':str(delta),
        'seed_group':seed,'seed_group_order':seed_order,
        'ambient_group':f'(Z/{u}Z)^{D} semidirect ({seed} x (Z/{M}Z)^*)',
        'constraints':constraints,'c':c,'kappa':kappa,
        'base_group_order':seed_order*phi//c,'radical_kernel_order':u**D//kappa,
        'group_order':order,
        'root_action':'(i,j) -> (sigma(i), h*j+e[sigma(i)]) modulo u',
        'cyclotomic_action':'zeta_M -> zeta_M^h',
        'forced_roots':('odd exponents of zeta_(2u)' if whole and n%2==0 else None)
    }


def diagnostics():
    assert recipe(3,2,6)['group_order']==6
    assert recipe(3,3,2)['group_order']==48
    assert recipe(3,4,2)['group_order']==48
    assert recipe(5,2,2,whole=True)['group_order']==4
    mixed=recipe(7,3,2,1234)
    assert mixed['group_order']==14784 and mixed['c']==1 and mixed['kappa']==2
    assert mixed['constraints']==[
        {'left':'(-1)^sum(e_i)','right':'sgn(sigma)*Kronecker(617,h)'}]
    # Compare the conductor algorithm against full small squarefree extraction
    # on every nonzero a in [-200,200] and all M through 60.
    for a in range(-200,201):
        if a==0:
            continue
        af=factor_modulus(abs(a))
        core=(-1 if a<0 else 1)*math.prod(ell for ell,e in af.items() if e%2)
        d=fundamental_from_squarefree(core)
        for M in range(1,61):
            expected=d if M%abs(d)==0 else None
            assert conductor_in_modulus(a,M,factor_modulus(M))==expected
    print('Group recipes and 24,000 exact conductor-containment diagnostics passed.')


if __name__=='__main__':
    if hasattr(sys,'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('p',type=int,nargs='?')
    parser.add_argument('n',type=int,nargs='?')
    parser.add_argument('--power',type=int,default=1)
    parser.add_argument('--modulus',type=int)
    parser.add_argument('--whole',action='store_true')
    parser.add_argument('--diagnostics',action='store_true')
    args=parser.parse_args()
    if args.diagnostics:
        diagnostics()
    else:
        if args.p is None or args.n is None:
            parser.error('Provide p and n, or use --diagnostics.')
        print(json.dumps(recipe(args.p,args.n,args.power,args.modulus,args.whole),indent=2))
