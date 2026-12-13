"""Finite exact normalization checks; none replaces the general proofs."""
from collections import defaultdict
from itertools import combinations, product
import json
import sympy as sp


def components(vertices, constraints):
    parent={v:v for v in vertices}
    def find(v):
        while parent[v]!=v:
            parent[v]=parent[parent[v]]
            v=parent[v]
        return v
    for edge in constraints:
        edge=list(edge)
        for v in edge[1:]:
            parent[find(v)]=find(edge[0])
    result={}
    for v in vertices:
        result.setdefault(find(v),set()).add(v)
    return list(result.values())


def subsets(items):
    items=tuple(items)
    for mask in range(1<<len(items)):
        yield {items[i] for i in range(len(items)) if mask>>i&1}


def monomial(items, variables):
    return sp.prod(variables[i] for i in items)


counts=defaultdict(int)
for n in range(1,5):
    possible=list(combinations(range(n),2))
    for edgeset in subsets(range(len(possible))):
        edges=[possible[i] for i in sorted(edgeset)]
        m=len(edges)
        incidence=[{j for j,e in enumerate(edges) if v in e} for v in range(n)]
        ys=sp.symbols('y:'+str(m))
        covers=[A for A in subsets(range(m)) if all(A&incidence[v] for v in range(n))]
        direct=sum(monomial(A,ys) for A in covers)
        if any(not I for I in incidence):
            assert direct==0
            counts['isolated_vertex_zero_checks']+=1
        else:
            forced=set().union(*(I for I in incidence if len(I)==1))
            remaining=set(range(m))-forced
            V0=[v for v,I in enumerate(incidence) if not I&forced]
            constraints=[incidence[v] for v in V0]
            blocks=components(remaining,constraints)
            qs=[]
            for C in blocks:
                hc=[h for h in constraints if h<=C]
                Q=sum(monomial(A,ys) for A in subsets(C) if all(A&h for h in hc))
                assert sum(e for _,e in sp.factor_list(Q)[1])==1
                qs.append(Q)
            predicted=monomial(forced,ys)*sp.prod(qs)
            assert sp.expand(direct-predicted)==0
            assert sum(e for _,e in sp.factor_list(direct)[1])==len(forced)+len(blocks)
            counts['edge_cover_complete_factorizations']+=1
        counts['simple_graphs']+=1
        for q in (1,2,3):
            spin=defaultdict(int)
            for colors in product(range(q),repeat=n):
                S=sum(1<<i for i,col in enumerate(colors) if col==0)
                eligible={j for j,(u,v) in enumerate(edges) if colors[u]==colors[v]}
                for A in subsets(eligible):
                    spin[S,sum(1<<j for j in A)]+=1
            fk=defaultdict(int)
            for A in subsets(range(m)):
                blocks=components(range(n),[edges[j] for j in A])
                for chosen in subsets(range(len(blocks))):
                    S=set().union(*(blocks[i] for i in chosen))
                    coeff=(q-1)**(len(blocks)-len(chosen))
                    if coeff:
                        fk[sum(1<<i for i in S),sum(1<<j for j in A)]+=coeff
            assert dict(spin)==dict(fk)
            counts['potts_spin_FK_identities']+=1

# All simplicial complexes on four actual vertices, via minimal nonfaces.
vertices=set(range(4))
candidates=[frozenset(S) for S in subsets(vertices) if len(S)>=2]
clutters=set()
for chosen in subsets(range(len(candidates))):
    H={candidates[i] for i in chosen}
    clutters.add(frozenset(h for h in H if not any(g<h for g in H)))
zs=sp.symbols('z:4')
for H in clutters:
    faces=[S for S in subsets(vertices) if not any(h<=S for h in H)]
    F=sum(monomial(S,zs) for S in faces)
    blocks=components(vertices,H)
    fs=[sum(monomial(S,zs) for S in faces if S<=C) for C in blocks]
    assert sp.expand(F-sp.prod(fs))==0
    assert sum(e for _,e in sp.factor_list(F)[1])==len(blocks)
    counts['four_vertex_face_factorizations']+=1

# Every K4 cut-coupling assignment from {0,1,2}; zero-coupling contraction.
edges=list(combinations(range(4),2))
for bs in product((0,1,2),repeat=len(edges)):
    blocks=components(range(4),[e for e,b in zip(edges,bs) if b==0])
    direct={}
    for S in subsets(range(4)):
        coeff=sp.prod(b for (u,v),b in zip(edges,bs) if (u in S)!=(v in S))
        if coeff:
            direct[frozenset(S)]=int(coeff)
    contracted={}
    for chosen in subsets(range(len(blocks))):
        S=set().union(*(blocks[i] for i in chosen))
        coeff=sp.prod(b for (u,v),b in zip(edges,bs) if (u in S)!=(v in S))
        contracted[frozenset(S)]=int(coeff)
    assert direct==contracted
    counts['zero_Ising_contraction_identities']+=1

# Exact quadratic branch calculations, including the q=0 boundary.
x,y,z,c,v=sp.symbols('x y z c v')
f=(y+z)*x*x+(y*y+6*y*z+z*z)*x+y*z*(y+z)
path_D=sp.discriminant(f,x)
assert sp.expand(path_D-(y**4+8*y**3*z+30*y*y*z*z+8*y*z**3+z**4))==0
potts=(1+v)*y*z*x*x+c*(y+z)*x+c*(c+v)
D=sp.discriminant(potts,x)
DD=sp.discriminant(D,v)
assert sp.factor(DD-16*c*c*y*z*(c*y+z)*(y+c*z))==0
assert sp.factor(DD.subs(c,-1)+16*y*z*(y-z)**2)==0
assert sp.factor(D.subs(v,-1)-c*c*(y+z)**2)==0
qT,qx,qy=sp.symbols('T x_activity y_activity')
quartic=1+qx*qT+qy*qT**3+qx*qy*qT**4/4
assert sp.factor(sp.discriminant(quartic,qT)+sp.Rational(27,16)*qy**2*(qx**3+4*qy)**2)==0
cover=-4*(qT+1)/(qT**3*(qT+4))
assert sp.factor(sp.diff(cover,qT)-12*(qT+2)**2/(qT**4*(qT+4)**2))==0
assert cover.subs(qT,-2)==-sp.Rational(1,4)
counts['exact_discriminant_identities']=5
counts['zero_Ising_tetrahedral_branch_identities']=2
print(json.dumps({'status':'passed','counts':dict(counts),'scope':'Finite exact normalization and factorization checks; general theorems use the supplied proofs.'},indent=2))
