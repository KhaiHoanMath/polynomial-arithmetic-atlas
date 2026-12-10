"""Evaluate the exact group rules in selected_polynomial_families.pdf.

Python 3.11+. No external dependencies.
This module implements the stated formulas. It is not a proof verifier.
Very large factorial group orders are returned as symbolic strings.
Use --help for the supported families. All groups are over Q.
"""
from math import isqrt, factorial
from argparse import ArgumentParser
import json


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def prime(p):
    if p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    return all(p % q for q in range(3, isqrt(p)+1, 2))


def classical(n, alternating=False):
    name = ('A' if alternating else 'S') + '_' + str(n)
    divisor = 2 if alternating and n >= 2 else 1
    order = factorial(n)//divisor if n<=1000 else str(n)+'!'+(' / 2' if divisor==2 else '')
    return {'group': name, 'degree': n, 'order': order}


def signed(n, family):
    if n < 4:
        raise ValueError('Use n >= 4 for a nonconstant residual.')
    e = n % 2
    A, B = (n-1)//(1+e), (n+1)//(1+e)
    m, l = n//2-1, n//2
    if e:
        delta = 3*B if m % 2 else 3*n*A
        norm = ((-1)**m * 3*n) if family == 'gutkin' else 2*B
    else:
        delta = 6*A*l if m % 2 else 3*B
        norm = ((-1)**m * 3*A*B) if family == 'gutkin' else l*A
    base = classical(m, square(delta))
    result = {'family': family, 'index': n, 'degree': 2*m,
              'trace_group': base['group'],
              'discriminant_square_class_representative': delta,
              'norm_square_class_representative': norm}
    if family == 'gutkin' and n == 10:
        result.update(group='GL_2(F_3)', order=48,
                      action='Eight nonzero vectors, with opposite vectors paired')
    else:
        if square(norm):
            condition = 'sum(v_i) = 0 in F_2'
            sign_exponent = m-1
        elif square(norm*delta):
            condition = 'sum(v_i) = parity(sigma) in F_2'
            sign_exponent = m-1
        else:
            condition = 'No restriction on the sign vector'
            sign_exponent = m
        if family == 'gegenbauer':
            assert not (not square(norm) and square(norm*delta))
        result.update(group='Signed permutations over '+base['group'],
                      sign_condition=condition, order=(base['order']*2**sign_exponent if isinstance(base['order'],int)
                          else '2^'+str(sign_exponent)+' * ('+base['order']+')'))
    return result


def windmill(n, p):
    if n < 2 or p == 2 or not prime(p):
        raise ValueError('Use n >= 2 and an odd prime p.')
    alt = n % 8 == 2 and (n-1) % p != 0 and square(p*n**n+(n-1)**(n-1))
    return classical(n, alt)


def perron(p, A, eps=1):
    if p < 2 or not prime(p) or abs(A) < 3 or eps not in [-1,1]:
        raise ValueError('Use prime p >= 2, |A| >= 3, epsilon = +1 or -1.')
    c = eps*A
    if p==2:return classical(2)
    if p==3:return classical(3,square(-4*c**3-27))
    alt = False
    if p % 8 == 1 and c > 0 and c % p == 0:
        a = c//p
        if (a+1) % p == 0:
            C = 1+(p-1)**(p-1)*a**p
            assert C % p == 0
            alt = square(C//p)
    return classical(p, alt)


def mignotte(p, a):
    if p < 3 or not prime(p):
        raise ValueError('Use an odd prime p.')
    if p == 3:
        return classical(p)
    if a == 0:
        return {'group': 'AGL_1(F_'+str(p)+')', 'degree': p, 'order': p*(p-1)}
    alt = False
    if p % 8 == 1 and a < 0 and a % p == 0:
        b = -a//p
        if (4*b-1) % p == 0:
            C = 1+8*(p-2)**(p-2)*b**p
            assert C % p == 0
            alt = square(C//p)
    return classical(p, alt)


def second(n):
    if n < 4:
        raise ValueError('Use n >= 4 for (1+X+...+X^(n-1)) second derivative.')
    if n == 7:
        return {'group': 'Dihedral group of order 8', 'degree': 4, 'order': 8}
    if n % 2:
        alt = n % 3 == 0 and square(n//3)
    else:
        alt = ((n-1) % 3 == 0 and square((n-1)//3)
               and square((n-2)//2))
    return classical(n-3, alt)


def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument('family', choices=['gutkin','gegenbauer','boros-moll',
                                      'windmill','perron','mignotte','second'])
    ap.add_argument('n',type=int,help='Index n, or prime degree for perron and mignotte')
    ap.add_argument('--parameter',type=int,help='p for windmill, A for perron, a for mignotte')
    ap.add_argument('--epsilon',type=int,choices=[-1,1],default=1)
    a=ap.parse_args()
    if a.family in ['windmill','perron','mignotte'] and a.parameter is None:
        ap.error('--parameter is required for this family')
    try:
        if a.family in ['gutkin','gegenbauer']:
            ans=signed(a.n,a.family)
        elif a.family=='boros-moll':
            if a.n<1:raise ValueError('Use n >= 1.')
            ans=classical(a.n)
        elif a.family=='windmill':ans=windmill(a.n,a.parameter)
        elif a.family=='perron':ans=perron(a.n,a.parameter,a.epsilon)
        elif a.family=='mignotte':ans=mignotte(a.n,a.parameter)
        else:ans=second(a.n)
    except ValueError as ex:
        ap.error(str(ex))
    print(json.dumps(ans,indent=2))

if __name__=='__main__':main()
