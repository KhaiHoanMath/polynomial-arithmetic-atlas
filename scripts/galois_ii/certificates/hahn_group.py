#!/usr/bin/env python3
"""Theorem 1 in Hahn.tex for rational a,b (alpha=-a-1, beta=-b-1).

Usage:
 python3 hahn_group.py 4 9 7
 python3 hahn_group.py 9 -1/2 -1/2
 python3 hahn_group.py 3 -1 -2 --exact
 python3 hahn_group.py --check

First try a rank and parity certificate modulo 65537. If that fails or
--exact is given, perform the whole k=d-1 calculation over Q. The exact
algorithm can require factorial space. Intended for small examples.
Python 3.9+, standard library only. The shift test is not implemented.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial
import sys


class Field:
    def __init__(self, prime=0):
        assert prime in (0, 65537)
        self.p = prime

    def inv(self, v):
        if not v or (self.p and v % self.p == 0):
            raise ZeroDivisionError
        return pow(v, -1, self.p) if self.p else 1/Q(v)

    def val(self, v):
        if not self.p:
            return Q(v)
        return v.numerator * self.inv(v.denominator) % self.p

    def red(self, v):
        return v % self.p if self.p else v

    def mul(self, a, b, order):
        c = [0]*(order+1)
        for i, u in enumerate(a[:order+1]):
            if u:
                for j, v in enumerate(b[:order+1-i]):
                    if v:
                        c[i+j] += u*v
        return [self.red(x) for x in c]


def hahn(n, a, b, order, f):
    """Lift roots of H through T^order and then fold if necessary."""
    c = a+b-n+1
    # H = sum C_j(T) falling(x,j).
    C = [None]*(n+1)
    C[n] = [1] + [0]*order
    for j in range(n-1,-1,-1):
        r = Q(1,2) if a == b == j == n-1 else (a-j)/(c-j)
        r = f.val(-r * Q(j+1,n-j))
        C[j] = f.mul(C[j+1], [r*(n-1-j), r], order)

    roots = []
    for i in range((n+1)//2 if a == b else 0, n):
        # q_j = C_j + (x-j) q_{j+1}. Compute once per series order.
        q = [[0]*(order+1) for _ in range(n+1)]
        q[n][0] = 1
        der = [0]*(n+1)
        for j in range(n-1,-1,-1):
            q[j][0] = f.red(C[j][0] + (i-j)*q[j+1][0])
            der[j] = f.red(q[j+1][0] + (i-j)*der[j+1])
        assert q[0][0] == 0
        inv = f.inv(der[0])
        x = [i] + [0]*order
        for l in range(1,order+1):
            for j in range(n-1,-1,-1):
                q[j][l] = f.red(C[j][l] + (i-j)*q[j+1][l]
                             + sum(x[t]*q[j+1][l-t] for t in range(1,l)))
            x[l] = f.red(-q[0][l]*inv)
            for j in range(n):
                q[j][l] = f.red(q[j][l] + der[j]*x[l])
            assert q[0][l] == 0
        if a == b:
            x[0] = f.red(x[0] - f.val(Q(n-1,2)))
            x[1] = f.red(x[1] - f.val(Q(1,2)))
            x = f.mul(x,x,order)
        roots.append(x)
    return roots


def odd(roots, rho, f):
    d = len(roots)
    h = rho*d*(d-1)//2
    v = [1]
    for i, x in enumerate(roots):
        for y in roots[:i]:
            v = f.mul(v,[u-w for u,w in zip(x,y)],2*h)
    return any(v[h+1:2*h+1])


def matrix(roots, rho, k, f):
    """Construct a row echelon basis with one column per ordered tuple."""
    d = len(roots)
    order = 3*rho*k*(d-1)
    labels = list(permutations(range(d), k))
    powers = [[[1]] for _ in range(d)]
    for i, x in enumerate(roots):
        for j in range(1,d):
            powers[i].append(f.mul(powers[i][-1],x,order))
    basis = {}
    for nu in sorted(product(range(d), repeat=k),key=lambda v: (-len(set(v) - {0}),sum(v))):
        if not any(nu):
            continue
        cols = []
        cache = {}
        for indices in labels:
            key = tuple(sorted((i,j) for i,j in zip(indices,nu) if j))
            if key not in cache:
                val = None
                for i,j in key:
                    val = powers[i][j] if val is None else f.mul(val,powers[i][j],order)
                cache[key] = val
            cols.append(cache[key])
        for l in range(1+rho*sum(nu),order+1):
            row = [col[l] for col in cols]
            assert f.red(sum(row)) == 0
            for j in range(len(row)):
                if not row[j]:
                    continue
                if j not in basis:
                    inv = f.inv(row[j])
                    basis[j] = [f.red(v*inv) for v in row]
                    break
                a = row[j]
                row = [f.red(u-a*v) for u,v in zip(row,basis[j])]
            if len(basis) == len(labels)-1:
                return labels,basis
    return labels,basis


def members(labels, basis, d):
    """e_i-e_id is orthogonal to the kernel exactly if it is in the row span."""
    for idx, q in enumerate(labels):
        row = [0]*len(labels)
        row[0] += 1
        row[idx] -= 1
        for j in sorted(basis):
            if row[j]:
                row = [u-row[j]*v for u,v in zip(row,basis[j])]
        if not any(row):
            # Restore the missing last entry and change from 0- to 1-based labels.
            yield tuple(i+1 for i in q)+(1+d*(d-1)//2-sum(q),)


def group(n,a,b,exact=False):
    a,b = Q(a),Q(b)
    if n < 1 or not (min(a,b) > n-1 or max(a,b) < 0 or
                      (n >= 2 and a == b > n-Q(3,2))):
        raise ValueError('Shape or degree outside the specified ranges')
    d,rho = (n,1) if a != b else (n//2,2)
    if d < 2:
        return 'trivial',1
    if not exact:
        f = Field(65537)
        k = min(4,d-1)
        try:
            order = max(3*rho*k*(d-1),rho*d*(d-1))
            roots = hahn(n,a,b,order,f)
            if odd(roots,rho,f):
                labels,basis = matrix(roots,rho,k,f)
                if len(basis) == len(labels)-1:
                    return f'S_{d}, rank {len(basis)} and W nonzero mod 65537',factorial(d)
        except ZeroDivisionError:
            pass
    f = Field()
    roots = hahn(n,a,b,3*rho*(d-1)**2,f)
    labels,basis = matrix(roots,rho,d-1,f)
    nullity = len(labels)-len(basis)
    if nullity == 1:
        return f'S_{d}, rational rank {len(basis)}',factorial(d)
    result = list(members(labels,basis,d))
    assert len(result)*nullity == factorial(d)
    return str(result),len(result)


def checks():
    assert group(3,-1,-2,True)[1] == 6
    assert group(4,3,3,True)[1] == 2   # removable cancellation
    for n,a,b in [(4,9,7),(5,8,11),(9,Q(-1,2),Q(-1,2)),(8,10,10)]:
        info,size = group(n,a,b)
        print((n,a,b),info)
        assert size == factorial(n//2 if a == b else n)

    # Nonmaximal control: (Z^2-1)(Z^2-4)-T with labels -2,-1,1,2.
    f = Field()
    roots = []
    for s in (-2,-1,1,2):
        x = [Q(s)] + [Q(0)]*27
        for j in range(1,28):
            square = f.mul(x,x,j)
            err = f.mul(square,square,j)[j]-5*square[j]-(j == 1)
            x[j] = -Q(err)/(4*s**3-10*s)
        roots.append(x)
    labels,basis = matrix(roots,1,3,f)
    elements = list(members(labels,basis,4))
    assert len(elements) == 8 and len(basis) == 21
    assert all(pi[0]+pi[3] == pi[1]+pi[2] == 5 for pi in elements)
    print('Rational test for (Z^2-1)(Z^2-4)-T:',elements)
    print('All checks passed.')


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['--check']:
        checks()
    elif len(args) in (3,4) and args[3:] in ([],['--exact']):
        n,a,b = int(args[0]),Q(args[1]),Q(args[2])
        info,size = group(n,a,b,'--exact' in args)
        print('G on the base labels:',info)
        if a == b:
            print(f'Group on noncentral roots: C_2^{n//2} semidirect G.'
                  + (' Center is fixed.' if n%2 else ''))
            size *= 2**(n//2)
        print('Order on Hahn roots:',size)
    else:
        print(__doc__)
