#!/usr/bin/env python3
"""Exact finite diagnostics for the arbitrary graph--Kummer theorem."""
from pathlib import Path
from collections import deque
from itertools import product
from math import gcd,prod
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.combinatorics import Permutation,PermutationGroup
from sympy.polys.numberfields import primitive_element

HERE=Path(__file__).resolve().parent
edges=[(0,1),(1,2),(2,3),(4,5),(2,0),(0,1),(4,5)]
forest=[0,1,2,3]
chords=[4,5,6]
vertices=list(range(6))
lambdas=[1,2,3,5,7,11]
adj={v:[] for v in vertices}
for ei in forest:
    a,b=edges[ei]
    adj[a].append((b,ei,1))
    adj[b].append((a,ei,-1))
cycles=[]
for f in chords:
    tail,head=edges[f]
    # Traverse from chord head back to chord tail.
    queue=deque([(head,[])])
    seen={head}
    path=None
    while queue:
        v,pp=queue.popleft()
        if v==tail:path=pp;break
        for w,ei,sgn in adj[v]:
            if w not in seen:
                seen.add(w);queue.append((w,pp+[(ei,sgn)]))
    assert path is not None
    row=[0]*len(edges);row[f]=1
    for ei,sgn in path:row[ei]=sgn
    inc=[0]*len(vertices)
    for e,(a,b) in enumerate(edges):
        inc[a]+=row[e];inc[b]-=row[e]
    assert inc==[0]*len(vertices)
    cycles.append(row)

t=S.Symbol('t')
constants=list(map(S.Rational,[1,1,1,1,2,3,6]))
radicands=[constants[e]*(t**3-lambdas[a])/(t**3-lambdas[b])
           for e,(a,b) in enumerate(edges)]
telescopes=[]
for row in cycles:
    lhs=S.cancel(S.prod(rr**nn for rr,nn in zip(radicands,row)))
    rhs=S.prod(cc**nn for cc,nn in zip(constants,row))
    assert lhs==rhs
    telescopes.append(str(lhs))

def vals(q):
    q=S.Rational(q);assert q>0
    n,d=q.as_numer_denom()
    out={p:int(e) for p,e in S.factorint(n).items()}
    for p,e in S.factorint(d).items():out[p]=out.get(p,0)-int(e)
    return {int(p):e for p,e in out.items() if e}

def disc(n):return n if n%4==1 else 4*n

def span_mod(columns,d,p):
    found={(0,)*p}
    for col in columns:
        found={tuple((x[i]+k*col[i])%d for i in range(p))
               for x in found for k in range(d)}
    return found

def f2basis(bits):
    piv={};basis=[]
    for v in bits:
        z=sum(x<<i for i,x in enumerate(v))
        while z:
            p=z.bit_length()-1
            if p in piv:z^=piv[p]
            else:piv[p]=z;basis.append(v);break
    return basis

def constant_data(d,kappas):
    vv=[vals(x) for x in kappas]
    primes=sorted(set().union(*(v.keys() for v in vv)))
    p=len(primes)
    cols=[tuple(v.get(pr,0) for pr in primes) for v in vv]
    B=span_mod(cols,d,p)
    rbits=[]
    if d%2==0:
        for bits in product((0,1),repeat=p):
            sf=prod(pr for pr,bit in zip(primes,bits) if bit)
            if d%disc(sf)==0:rbits.append(bits)
    else:rbits=[(0,)*p]
    R={tuple((d//2)*bit for bit in bits) for bits in rbits}
    if d%2:R={(0,)*p}
    rb=f2basis(rbits) if d%2==0 else []
    rcols=[tuple((d//2)*bit for bit in b) for b in rb]
    Cp=cols+rcols
    if p:
        matrix=S.Matrix(p,len(Cp),lambda i,j:Cp[j][i])
        sn=smith_normal_form(matrix,domain=S.ZZ)
        diag=[abs(int(sn[i,i])) for i in range(min(sn.shape)) if sn[i,i]]
    else:diag=[]
    smith_size=prod(d//gcd(d,x) for x in diag)
    direct_size=len(span_mod(Cp,d,p))
    assert smith_size==direct_size
    relation_intersection=len(B&R)
    rel_degree=len(B)//relation_intersection
    assert rel_degree==smith_size//len(R)
    degree=int(S.totient(d))*rel_degree
    return dict(primes=primes,columns=cols,Bsize=len(B),Rsize=len(R),
                intersection=relation_intersection,smith=diag,
                degree=degree,rbits=rbits)

def action(d,u,rot):
    return Permutation([e*d+(u*j+rot[e])%d
                        for e in range(len(edges)) for j in range(d)])

def lift(d,u,tree_rot,nu):
    rot=list(tree_rot)+[0]*len(chords)
    for i,f in enumerate(chords):
        rot[f]=(nu[i]-sum(cycles[i][e]*rot[e] for e in forest))%d
    for row,n in zip(cycles,nu):
        assert sum(x*y for x,y in zip(row,rot))%d==n%d
    return action(d,u,rot)

group_rows=[]
for d in [2,3,4,6,8,12,24]:
    geom=[]
    for i in forest:
        w=[0]*len(forest);w[i]=1
        geom.append(lift(d,1,w,[0]*len(chords)))
    G0=PermutationGroup(geom)
    assert G0.order()==d**len(forest)
    assert sorted(map(len,G0.orbits()))==[d]*len(edges)
    q=constant_data(d,[2,3,6]);gens=geom[:];const_count=0
    for u in range(1,d+1):
        if gcd(u,d)!=1:continue
        for z in product(range(d),repeat=len(q['primes'])):
            ok=True
            if d%2==0:
                for bits in q['rbits']:
                    sf=prod(pr for pr,bit in zip(q['primes'],bits) if bit)
                    if (-1)**sum(x*bit for x,bit in zip(z,bits)) != int(S.kronecker_symbol(disc(sf),u)):
                        ok=False;break
            if not ok:continue
            nu=[sum(a*zp for a,zp in zip(col,z))%d for col in q['columns']]
            gens.append(lift(d,u,[0]*len(forest),nu));const_count+=1
    assert const_count==q['degree']
    G=PermutationGroup(gens)
    assert G.order()==d**len(forest)*q['degree']
    assert sorted(map(len,G.orbits()))==[d]*len(edges)
    brute=None
    if d in [2,3,4,6]:
        brute=sum(all(sum(a*x for a,x in zip(row,v))%d==0 for row in cycles)
                  for v in product(range(d),repeat=len(edges)))
        assert brute==d**len(forest)
    group_rows.append({'d':d,'geometric_order':int(G0.order()),
                       'constant_degree':q['degree'],'arithmetic_order':int(G.order()),
                       'root_orbits':sorted(map(len,G.orbits())),
                       'independent_brute_force_geometric_count':brute})
    print('Graph group',group_rows[-1],flush=True)

cases=[[2,3,6],[4,9,36],[8,27,216],
       [S.Rational(2,3),S.Rational(3,5),S.Rational(2,5)],
       [4,6,9],[1,1,1],[2,4,8],[3,9,27]]
smith_rows=[]
for d in list(range(2,13))+[16,24]:
    for kappas in cases:
        q=constant_data(d,kappas)
        smith_rows.append({'d':d,'cycle_constants':list(map(str,kappas)),
                           **{k:v for k,v in q.items() if k!='rbits'}})
print(len(smith_rows),'Smith/direct class computations passed.',flush=True)

field_rows=[];x=S.Symbol('x')
for d,kappas in [(2,[2,3,6]),(3,[2,3,6]),(4,[2,3,6]),
                 (8,[2,4,8]),(12,[3,9,27])]:
    q=constant_data(d,kappas)
    generators=[S.exp(2*S.pi*S.I/d)]+[S.Rational(c)**S.Rational(1,d) for c in kappas]
    poly,coeffs=primitive_element(generators,x)
    degree=int(S.degree(poly,x))
    assert degree==q['degree']
    field_rows.append({'d':d,'cycle_constants':list(map(str,kappas)),
                       'degree':degree,'coefficients':list(map(str,coeffs)),
                       'minimal_polynomial':str(poly)})
    print('Independent constant degree',d,kappas,degree,flush=True)

report={'passed':True,'graph':{'vertices':vertices,'edges':edges,'forest':forest,
        'chords':chords,'cycles':cycles,'vertex_values':lambdas,'parameter_power':3,
        'telescoping_constants':telescopes},'permutation_checks':group_rows,
        'smith_checks':smith_rows,'independent_field_degrees':field_rows,
        'counts':{'groups':len(group_rows),'smith':len(smith_rows),
                  'constant_degrees':len(field_rows)},
        'limitations':'Finite exact diagnostics; the manuscript proves every graph and exponent.'}
(HERE/'graph_kummer_certificates.json').write_text(json.dumps(report,indent=2)+'\n')
