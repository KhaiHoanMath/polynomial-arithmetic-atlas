"""Exact classical and inverted hyper-Kloosterman sums over finite fields.

Dependencies: Python >=3.10 and python-flint >=0.6. Run in any directory.
  python verify_kloosterman.py quick
  python verify_kloosterman.py generate
  python verify_kloosterman.py check

The certificates count finite tuples by their product and sum using integer cyclic
convolution. A value in Z[zeta_p] is represented by its unique integer coefficient
vector in the power basis 1,...,zeta_p^(p-2). No floating-point comparison is used.
Counts, degree histograms and witnesses are finite results only. Generates canonical
JSON and a SHA-256 digest for the complete ordered list of cyclotomic coefficient
vectors in each field, at each tested d and both types.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path
import json
import sys

from flint import fmpz_poly

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "kloosterman-checks.json"
# (odd prime, extension degree, largest number of variables).
RANGES = [(2,1,24),(2,2,256),(3,1,256),(5,1,160),(7,1,128),(11,1,96),(13,1,96),
          (17,1,96),(19,1,96),(23,1,80),(29,1,64),(31,1,64),
          (37,1,48),(41,1,48),(43,1,48),(47,1,48),
          (3,2,256),(5,2,192),(7,2,128),(11,2,96),(13,2,80),
          (17,2,120),(19,2,96),(23,2,88),(29,2,64),(31,2,60),
          (37,2,48),(41,2,40),(43,2,32),(47,2,32),(53,2,24),(59,2,16),
          (3,3,128),(5,3,96),(7,3,80),(11,3,48),(13,3,24),
          (3,4,128),(5,4,96),(7,4,48),(11,4,12)]


def prime_factors(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


class Field:
    """Encode a+b*theta by a+p*b, where theta^2 is the least nonsquare for odd p. In F4 use theta²=theta+1."""
    def __init__(self, p, r):
        self.p, self.r, self.q = p, r, p**r
        self.n = self.q-1
        self.linear = int(p==2 and r==2)
        self.eta = 1 if self.linear else (next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
                    if r==2 else 0)
        self.tower=None
        self.cubic=None
        if r==4:
            self.tower=Field(p,2)
            self.eta=self.tower.generator
        if r==3:
            # X³+u X+v, chosen lexicographically among cubics without F_p-roots.
            self.cubic=next((u,v) for u in range(p) for v in range(1,p)
                            if all((x*x*x+u*x+v)%p for x in range(p)))
        divisors = prime_factors(self.n)
        self.generator = 1 if self.n==1 else next(z for z in range(2,self.q)
                              if all(self.power(z,self.n//l)!=1 for l in divisors))
        self.exps = [1]
        for i in range(1,self.n):
            self.exps.append(self.multiply(self.exps[-1], self.generator))
        assert len(set(self.exps))==self.n
        self.log = {z:i for i,z in enumerate(self.exps)}
        self.frob = [self.power(z,p) for z in range(self.q)]
        self.t0 = [i for i,x in enumerate(self.exps) if self.trace(x)==0]
        self.t1 = [i for i,x in enumerate(self.exps) if self.trace(x)==1]
        self.orbit_ids=[]
        self.scalar_stabilizers=[]
        scalars={self.log[t] for t in range(1,p)}
        for i in range(self.n):
            orbit={(i*p**a)%self.n for a in range(r)}
            self.orbit_ids.append(min(self.exps[j] for j in orbit))
            self.scalar_stabilizers.append(sum((j-i)%self.n in scalars for j in orbit))
        self.neg = self.log[p-1]
        self.i_one_minus = [(i, self.log[self.add(1,self.multiply(p-1,x))])
                            for i,x in enumerate(self.exps) if x!=1]

    def add(self, x, y):
        p=self.p
        if self.tower:
            t=self.tower;q=t.q
            return t.add(x%q,y%q)+q*t.add(x//q,y//q)
        if self.cubic:
            return ((x%p+y%p)%p+p*((x//p+y//p)%p)
                    +p*p*((x//(p*p)+y//(p*p))%p))
        return (x%p+y%p)%p + p*((x//p+y//p)%p)

    def multiply(self, x, y):
        p=self.p
        if self.tower:
            t=self.tower;q=t.q
            a,b=x%q,x//q;c,d=y%q,y//q
            bd=t.multiply(b,d)
            return (t.add(t.multiply(a,c),t.multiply(self.eta,bd))
                    +q*t.add(t.multiply(a,d),t.multiply(b,c)))
        if self.cubic:
            u,v=self.cubic
            a,b,c=x%p,(x//p)%p,x//(p*p)
            h,i,j=y%p,(y//p)%p,y//(p*p)
            k3=b*j+c*i;k4=c*j
            return ((a*h-v*k3)%p+p*((a*i+b*h-u*k3-v*k4)%p)
                    +p*p*((a*j+b*i+c*h-u*k4)%p))
        a,b=x%p,x//p
        c,d=y%p,y//p
        return (a*c+self.eta*b*d)%p+p*((a*d+b*c+self.linear*b*d)%p)

    def power(self, x, n):
        t=1
        while n:
            if n%2: t=self.multiply(t,x)
            x=self.multiply(x,x)
            n//=2
        return t

    def trace(self, x):
        if self.tower:
            return 2*self.tower.trace(x%self.tower.q)%self.p
        if self.cubic:
            return (3*(x%self.p)-2*self.cubic[0]*(x//(self.p*self.p)))%self.p
        return (self.r*(x%self.p)+self.linear*(x//self.p))%self.p


def cyclic(f, w, n):
    """Multiply arbitrary-precision integer polynomials modulo X^n-1."""
    c=(fmpz_poly(f)*fmpz_poly(w)).coeffs()
    if len(c)<n:
        c+= [0]*(n-len(c))
    v=list(map(int,c[:n]))
    for k,a in enumerate(c[n:]):
        v[k]+=int(a)
    return v


def distribution(F,A,d):
    """Z_{d+1} and the convolution part of A_{d+1}; see next()."""
    n=F.n
    g=gcd(d+1,n)
    coset=[0]*g
    for i,a in enumerate(A):
        coset[i%g]+=a
    Z=[g*coset[(k-d*F.neg)%g] for k in range(n)]
    shifts=[0]*n
    for i,j in F.i_one_minus:
        shifts[(i+d*j)%n]+=1
    return Z,cyclic(A,shifts,n)


def next_counts(F,A,Z,d):
    # A_d(k), Z_d(k) count tuples with product gen^k and sum 1, 0.
    # Counts for sum y != 0 are A_d(k-d log(y)) by common scaling.
    # Add the final coordinate x. At target sum 1, x=1 accounts for Z_d.
    newZ, part=distribution(F,A,d)
    return [a+b for a,b in zip(part,Z)], newZ


def values(F,A,Z,d,inverted):
    n,p=F.n,F.p
    # For y=t*z, trace(z)=1, trace(y)=t. Interchanging y and 1/y
    # changes the sign of the logarithmic exponent shifts.
    sign=1 if inverted else -1
    def trace_slice(logs):
        shifts=[0]*n
        for j in logs:
            shifts[(-sign*d*j)%n]+=1
        return cyclic(A,shifts,n)
    c0=trace_slice(F.t0)
    if not inverted:
        c0=[a+b for a,b in zip(c0,Z)]
    c1=trace_slice(F.t1)
    offsets=[sign*d*F.log[t] for t in range(1,p)]
    ans=[]
    for k,ak in enumerate(c0):
        row=[ak]+[c1[(k+h)%n] for h in offsets]
        ans.append(tuple(a-row[-1] for a in row[:-1]))
    return ans


def direct(F,d,inverted):
    # Independent enumeration replays small fields at low d.
    rows=[[0]*F.p for _ in range(F.n)]
    for xs in product(range(1,F.q),repeat=d):
        b,y=1,0
        for x in xs:
            b,y=F.multiply(b,x),F.add(y,x)
        if inverted and y==0: continue
        if inverted: y=F.power(y,F.n-1)
        rows[F.log[b]][F.trace(y)]+=1
    return [tuple(a-r[-1] for a in r[:-1]) for r in rows]


def valuation(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def pi_coefficients(row):
    # zeta=1+pi, and 1,...,pi^(p-2) form an integral basis.
    return tuple(sum(a*comb(j,i) for j,a in enumerate(row) if j>=i) for i in range(len(row)))


def all_prime_valuations(F,d,V,inverted):
    coords=[pi_coefficients(v) for v in V]
    n=F.n
    if inverted:
        # d*j = k*(p-1)+s, with 1<=s<=p-1.
        val=[0]
        for j in range(1,n):
            k,s0=divmod(d*j-1,n)
            val.append((k+1)*n-(s0+1))
        assert len(set(val[1:]))==n-1
        predicted=[0]+[min(val[j] for j in range(1,n) if j*diff%n) for diff in range(1,n)]
    count=0
    for i,h in combinations(range(n),2):
        actual=min(k+n*valuation(a-b,F.p) for k,(a,b) in enumerate(zip(coords[i],coords[h])) if a!=b)
        assert actual==(predicted[h-i] if inverted else d),(F.p,d,i,h,inverted,actual)
        count+=1
    return count


def orbit_analysis(F,d,V):
    n=F.n
    classes=defaultdict(list)
    for k,v in enumerate(V):
        classes[v].append(F.exps[k])
        assert V[(F.p*k)%n]==v
    extras=[]
    for xs in classes.values():
        reps=sorted({F.orbit_ids[F.log[x]] for x in xs})
        if len(reps)>1:
            extras.append(reps)
    # Degree is orbit size under Gal(Q(zeta_p)/Q); all specialized actions
    # t^d and t^{-d} range through the same cyclic scalar group.
    scalar_exponents={d*F.log[t]%n for t in range(1,F.p)}
    hists=[Counter(),Counter()]
    degree_drop=0
    for k,x in enumerate(F.exps):
        degree=len({V[(k+s)%n] for s in scalar_exponents})
        zero=F.trace(x)==0
        hists[int(zero)][degree]+=1
        g=F.scalar_stabilizers[k]
        bound=(F.p-1)//gcd(d*g,F.p-1)
        assert bound%degree==0
        if degree!=bound:degree_drop+=1
    # Number of coincident pairs of distinct Frobenius orbits.
    collisions=sum(len(a)*(len(a)-1)//2 for a in extras)
    return collisions,sorted(extras)[:2],[[list(t) for t in sorted(h.items())] for h in hists],degree_drop


def run(p,r,bound):
    F=Field(p,r)
    A=[1]+[0]*(F.n-1);Z=[0]*F.n
    summary=[]
    digests=[sha256(),sha256()]
    total=[0,0]
    spectra={}
    # Degree histograms match expected formulas except at degree drops.
    # Distinct common spectra are stored once, with d assigned to a spectrum ID.
    for d in range(1,bound+1):
        row=[]
        for inv in (False,True):
            V=values(F,A,Z,d,inv)
            if F.q**d<=70000:
                assert direct(F,d,inv)==V
            if F.q==4:
                v=2**(d-2) if inv and d%3==0 else 2**d
                assert V[F.log[1]][0]-V[F.log[2]][0]==v
            if F.r==1:
                total[inv]+=all_prime_valuations(F,d,V,inv)
            collisions,examples,hist,drop=orbit_analysis(F,d,V)
            spec=json.dumps(hist,separators=(',',':'))
            if spec not in spectra:spectra[spec]=len(spectra)
            entry=[spectra[spec],collisions,drop]
            if examples:entry.append(examples)
            row.append(entry)
            digests[inv].update(repr(V).encode("ascii"));digests[inv].update(b'\n')
        summary.append(row)
        if d<bound:A,Z=next_counts(F,A,Z,d)
    return {"p":p,"r":r,"max_d":bound,"theta_squared_constant":F.eta,"theta_squared_linear":F.linear,"cubic_coefficients":F.cubic,"generator":F.generator,
            "directly_verified_to_d":max(d for d in range(1,bound+1) if F.q**d<=70000),
            "prime_pair_valuations_checked":total,"sha256": [h.hexdigest() for h in digests],
            "degree_spectra":[json.loads(s) for s in spectra],"degrees":summary}


def norm_valuation_bound(norm_bound, p, residual_degree):
    """Upper bound ord_P(alpha) when its nonzero integer norm is at most norm_bound."""
    step=p**residual_degree
    value, exponent=1,0
    while value*step<=norm_bound:
        value*=step
        exponent+=1
    return exponent


def quadratic_tail_certificate(p):
    """Finite inputs to the all-d proof for p=3 and p=5 in the companion."""
    F=Field(p,2)
    cyclo=fmpz_poly.cyclotomic(p*F.n)
    x=fmpz_poly([0,1])
    roots=[x**i%cyclo for i in range(p*F.n)]
    # [g]=zeta_N, psi(y)=zeta_p^Tr(y), all inside Z[zeta_(pN)].
    def gauss(j):
        return sum((roots[(-p*j*i+F.n*F.trace(y))%(p*F.n)] for i,y in enumerate(F.exps)),fmpz_poly())
    g2, gp=gauss(2), gauss(p+1)
    rho = next(t for t in range(F.n) if roots[p*t]*gp%cyclo==g2)
    assert rho=={3:4,5:18}[p]
    phi_n=fmpz_poly.cyclotomic(F.n).degree()
    trace_order=norm_valuation_bound(4**phi_n,p,2)
    first_cutoff=(p-1)*(4+trace_order)
    # For trace-zero nonconjugate pairs one has q*(2*C_2*rho^d-C_(p+1))
    # integral of archimedean size at most 3q at every embedding.  The
    # (pN)-cyclotomic field has residue degree 2 at p.  The degree-two digit
    # weight block then has pi-order <= 2*d + norm_bound - 2*(p-1).
    second_cutoff=(norm_valuation_bound((3*F.q)**cyclo.degree(),p,2) if p==5 else 0)
    cutoff=max(first_cutoff,second_cutoff)
    assert cutoff=={3:12,5:42}[p]
    return {"p":p,"cyclotomic_order":p*F.n,"zeta_N_power_for_G2_over_Gp1":rho,
            "p_order_of_nonzero_trace_difference_at_most":trace_order,
            "weight_one_cutoff":first_cutoff,"weight_two_cutoff":second_cutoff,
            "all_d_above_this_bound_separate":cutoff}


def main():
    mode=sys.argv[1] if len(sys.argv)>1 else "check"
    if mode not in {"quick","generate","check"}:raise SystemExit(__doc__)
    ranges=[(3,1,6),(5,1,5),(3,2,6),(5,2,4)] if mode=="quick" else RANGES
    data={"encoding":"In F_p^2, a+b*theta is a+p*b and theta² is the least nonsquare for odd p and theta²=theta+1 in F4. Cubics use polynomial basis for X³+uX+v as given; quartics are quadratic towers over F_(p²) adjoining a square root of its recorded primitive generator. Coordinates are base-p digits in these bases. Each degrees[d-1] gives classical and inverted [spectrum ID, number of extra colliding Frobenius-orbit pairs, number of parameters with lower than expected degree, optional first two collision classes reduced to minimal Frobenius representatives]. A degree spectrum consists of [nonzero-trace histogram, zero-trace histogram], counting parameters by [degree,multiplicity]. SHA-256 hashes the ordered canonical coefficient vectors in product-log order, with one Python list and newline per d.",
          "quadratic_tail_certificates":[quadratic_tail_certificate(p) for p in (3,5)],"fields":[]}
    for p,r,b in ranges:
        row=run(p,r,b);data["fields"].append(row)
        bad=[sum(bool(d[i][1]) for d in row['degrees']) for i in (0,1)]
        print(f"p={p} r={r} d<={b}: extra collisions at {bad} indices (classical, inverted)",flush=True)
    if mode!='quick':
        for p in (3,5):
            field=next(f for f in data['fields'] if f['p']==p and f['r']==2)
            cutoff={3:12,5:42}[p]
            assert field['max_d']>=cutoff
            for d,results in enumerate(field['degrees'][:cutoff],1):
                if d==1:continue
                expected=(1,0) if p==3 and d==2 else ((0,2) if p==3 and d==3 else (0,0))
                assert tuple(row[1] for row in results)==expected
    rendered=json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n'
    if mode=='generate':OUTPUT.write_text(rendered)
    elif mode=='check':assert OUTPUT.read_text()==rendered
if __name__=="__main__": main()
