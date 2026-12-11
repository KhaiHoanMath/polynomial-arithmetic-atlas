#!/usr/bin/env python3
"""Recompute every consecutive 43-smooth pair, without any size cutoff.

Lehmer's Theorem 1 reduces the problem to 16383 Pell equations and the first
22 multiples of their fundamental positive solutions. This program computes
all fundamental solutions by the continued fraction algorithm. It does not
assume Lehmer's historical table, its pair count, or its size bound.

Two independently structured continued-fraction implementations are available:
--method period (default): find the period, then form its convergent;
--method residual: update convergents until the Pell residual is exactly one.
The second mode also independently generates the squarefree parameters.

Python standard library only. Do not run with python -O.
"""
from argparse import ArgumentParser
from pathlib import Path
import hashlib
import json
import math
import time

PRIMES=(2,3,5,7,11,13,17,19,23,29,31,37,41,43)


def smooth_residual(n):
    assert n>0
    for p in PRIMES:
        while n%p==0:
            n//=p
    return n


def pell_by_period(D):
    """Fundamental solution from the period of sqrt(D), using integer arithmetic."""
    a0=math.isqrt(D)
    assert a0*a0<D
    m,den,a=0,1,a0
    period=[]
    while True:
        m=den*a-m
        assert (D-m*m)%den==0
        den=(D-m*m)//den
        a=(a0+m)//den
        period.append(a)
        if a==2*a0:
            assert den==1 and m==a0
            break
    L=len(period)
    length=L if L%2==0 else 2*L
    p0,p1,q0,q1=0,1,1,0
    for i in range(length):
        coefficient=a0 if i==0 else period[(i-1)%L]
        p0,p1=p1,coefficient*p1+p0
        q0,q1=q1,coefficient*q1+q0
    assert p1>0 and q1>0 and p1*p1-D*q1*q1==1
    return p1,q1,L


def pell_by_residual(D):
    """A separate implementation stopping at the first positive Pell solution."""
    root=math.isqrt(D)
    assert root*root<D
    P,Q,b=0,1,root
    numerator_previous,numerator=1,root
    denominator_previous,denominator=0,1
    residual_previous,residual=1,root*root-D
    mixed=root
    steps=1
    first_period=None
    while residual!=1:
        P=b*Q-P
        Q=(D-P*P)//Q
        b=(root+P)//Q
        if b==2*root and first_period is None:
            first_period=steps
        numerator_previous,numerator=numerator,b*numerator+numerator_previous
        denominator_previous,denominator=denominator,b*denominator+denominator_previous
        # Exact quadratic-form update, avoiding repeated huge integer squares.
        # mixed = p_i*p_(i-1)-D*q_i*q_(i-1).
        residual_previous,residual,mixed=(
            residual,b*b*residual+2*b*mixed+residual_previous,b*residual+mixed)
        steps+=1
    assert numerator*numerator-D*denominator*denominator==1
    # At even period L, Pell +1 occurs one convergent before 2a0; obtain L
    # from the parity rule and, if necessary, one more complete quotient.
    if first_period is None:
        P=b*Q-P
        Q=(D-P*P)//Q
        b=(root+P)//Q
        assert b==2*root
        first_period=steps
    assert steps==(first_period if first_period%2==0 else 2*first_period)
    return numerator,denominator,first_period


def main():
    parser=ArgumentParser()
    parser.add_argument('--method',choices=['period','residual'],default='period')
    parser.add_argument('--output',type=Path)
    parser.add_argument('--verify',type=Path,
                        help='Compare every pair and Pell witness with this directory')
    args=parser.parse_args()
    start=time.monotonic()
    if args.method=='period':
        squarefree=[1]
        for p in PRIMES:
            squarefree += [d*p for d in squarefree]
        parameters=sorted(d for d in squarefree if d!=2)
        solve=pell_by_period
    else:
        parameters=[]
        def visit(i,product):
            if i==len(PRIMES):
                if product!=2:
                    parameters.append(product)
                return
            visit(i+1,product)
            visit(i+1,product*PRIMES[i])
        visit(0,1)
        parameters.sort()
        solve=pell_by_residual
    assert len(parameters)==16383 and len(set(parameters))==16383
    pairs={}
    largest_period=0
    smooth_fundamental_count=0
    period_digest=hashlib.sha256()
    for delta in parameters:
        D=2*delta
        x,y,L=solve(D)
        largest_period=max(largest_period,L)
        period_digest.update(f'{D}:{L}\n'.encode())
        if smooth_residual(y)!=1:
            continue
        smooth_fundamental_count+=1
        xx,yy=x,y
        for index in range(1,23):
            if smooth_residual(yy)==1:
                assert xx%2==1 and yy%2==0
                N=(xx+1)//2
                assert smooth_residual(N)==smooth_residual(N-1)==1
                assert N not in pairs
                pairs[N]=(delta,index,x,y)
            xx,yy=x*xx+D*y*yy,y*xx+x*yy
    ordered=sorted(pairs)
    summary={
        'method':args.method,
        'pell_equations':len(parameters),
        'maximum_multiple_index':22,
        'maximum_continued_fraction_period':largest_period,
        'smooth_fundamental_count':smooth_fundamental_count,
        'consecutive_pair_count':len(ordered),
        'largest_endpoint':max(ordered),
        'period_digest_sha256':period_digest.hexdigest(),
        'seconds':round(time.monotonic()-start,3)
    }
    witnesses=[[N,*pairs[N]] for N in ordered]
    if args.verify:
        assert ordered==json.loads((args.verify/'pell_pairs.json').read_text())
        assert witnesses==json.loads((args.verify/'pell_witnesses.json').read_text())
        summary['every_stored_pair_and_witness_verified']=True
    if args.output:
        args.output.mkdir(parents=True,exist_ok=True)
        (args.output/'pell_pairs.json').write_text(json.dumps(ordered))
        (args.output/'pell_witnesses.json').write_text(json.dumps(witnesses))
        (args.output/f'pell_summary_{args.method}.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
