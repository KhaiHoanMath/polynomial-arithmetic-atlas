"""Independent exact checks of delicate normalizations and exceptional factors.

Optional diagnostic: this does not repeat or replace the finite proof replay.
It uses SymPy's defining polynomial formulas to check identities, not numerical
roots or sampled irreducibility. Norm ledgers are read directly from packaged
inputs, with support for gzip compression. Run from any working directory; the
program prints a compact JSON report and does not write into the repository.
"""
from collections import Counter
import gzip
from pathlib import Path
import json
import sympy as s

if not __debug__:
    raise RuntimeError("Identity diagnostics require assertions; run without Python -O.")

X = s.symbols('X')
counts = Counter()

def eq(a, b, label):
    assert s.cancel(a-b) == 0, (label, a, b)
    counts[label] += 1

def prim(a):
    p = s.Poly(a, X, domain=s.QQ).clear_denoms()[1].primitive()[1]
    return p.as_expr() if p.LC() > 0 else -p.as_expr()

def B(a, n, x=X):
    return sum(s.rf(a,j)*x**j/s.factorial(j) for j in range(n+1))

# Generic Pfaff identity and both moving-diagonal transforms. Clearing the
# denominator occurs symbolically and exactly, including the leading term.
for a in [s.Rational(-5,2),s.Rational(-1,3),s.Rational(1,2),s.Rational(7,4)]:
    for n in range(13):
        eq(B(a,n),(1-X)**n*B(-a-n,n,X/(X-1)),'Taylor Pfaff')
for m in range(1,13):
    H = sum((-1)**k*s.binomial(m+s.Rational(1,2),k)*X**(m-k) for k in range(m+1))
    eq(H,(X-1)**m*B(s.Rational(1,2),m,1/(1-X)),'diagonal folded transform')
    eq((1+X)**(2*m+1)*B(-m-s.Rational(1,2),2*m+1,2/(1+X)),X*H.subs(X,X**2),'diagonal full transform')
    R = s.cancel(B(-m-s.Rational(1,2),2*m+1)/(X-2))
    assert s.Poly(R,X).degree()==2*m and R.subs(X,2)!=0
    counts['diagonal degree and simple forced root'] += 1

# Every displayed exceptional factorization is checked after several actual
# coordinate powers. These are exact polynomial identities, not sampling of
# an irreducibility claim.
for d in [1,2,3,4,5]:
    Y=X**d
    eq(B(s.Rational(-1,5),2,Y),-s.Rational(1,25)*(2*Y-5)*(Y+5),'fifth exceptional factors')
    eq(B(s.Rational(-2,5),2,Y),-s.Rational(1,25)*(3*Y-5)*(Y+5),'fifth exceptional factors')
    eq(s.assoc_laguerre(3,s.Rational(21,2),Y),-s.Rational(1,48)*(2*Y-15)*(4*Y**2-132*Y+1035),'half-Laguerre exceptional factors')
    eq(s.assoc_laguerre(2,s.Rational(1,4),Y),s.Rational(1,32)*(4*Y-3)*(4*Y-15),'third-quarter Laguerre factors')
    eq(s.assoc_laguerre(2,s.Rational(-2,3),Y**2),s.Rational(1,18)*(3*Y**2-6*Y+2)*(3*Y**2+6*Y+2),'third-quarter Laguerre factors')
    eq(s.assoc_laguerre(1,s.Rational(-3,4),Y**2),-s.Rational(1,4)*(2*Y-1)*(2*Y+1),'third-quarter Laguerre factors')
    eq(Y**4+4,(Y**2-2*Y+2)*(Y**2+2*Y+2),'quarter Sophie-Germain factors')
    eq(27*Y**6-1,(3*Y**2-1)*(9*Y**4+3*Y**2+1),'Gegenbauer cube-power factors')

g_factors = {
    (3,2):(3*X-1)*(3*X+1),
    (5,9):(5*X**2-1)*(345*X**6-391*X**4+115*X**2-5),
    (10,4):(5*X**2-1)*(45*X**2-1),
    (11,2):(5*X-1)*(5*X+1),
    (11,3):(3*X-1)*(3*X+1),
    (12,2):27*X**2-1,
}
for (r,n),f in g_factors.items():
    eq(prim(s.cancel(s.gegenbauer(n,r+s.Rational(1,2),X)/X**(n%2))),prim(f),'Gegenbauer primitive exceptional factors')

# Independent Wronskian determinant evaluation and both monic normalizations.
for row in [1,2]:
    for n in range(row,31):
        h0,h1=s.hermite_prob(row,X),s.hermite_prob(n+1,X)
        W=s.expand((h0*s.diff(h1,X)-s.diff(h0,X)*h1)/(n+1-row))
        P=s.Poly(W,X)
        k=min(i[0] for i,c in P.terms() if c)
        R=s.cancel(W/X**k)
        m=n//2
        if row==1 and n%2:
            expected_k,expected_c=0,(-1)**m*s.factorial2(2*m-1)
        elif row==1:
            expected_k,expected_c=3,(-1)**(m-1)*s.factorial2(2*m+1)/3
        elif n%2==0:
            expected_k,expected_c=0,(-1)**(m+1)*(2*m+1)*s.factorial2(2*m-3)
        else:
            expected_k,expected_c=1,(-1)**(m+1)*s.factorial2(2*m+1)
        assert k==expected_k
        eq(R.subs(X,0),expected_c,'Wronskian multiplicity and constant')
        assert all(i[0]%2==0 for i,c in s.Poly(R,X).terms() if c)
        degree=s.degree(R,X)
        h0,h1=s.hermite(row,X),s.hermite(n+1,X)
        physics=s.expand((h0*s.diff(h1,X)-s.diff(h0,X)*h1)/((n+1-row)*2**(n+row+1)))
        eq(s.cancel(physics/X**k),2**(-s.Rational(degree,2))*R.subs(X,s.sqrt(2)*X),'Wronskian physicists normalization')

# The negative-half normalization is especially sensitive to the endpoint
# power. Check the exact scalar identity and the exact middle factor products.
for r in range(1,14):
    for n in range(2*r,2*r+7):
        c=(-1)**r*s.factorial2(2*r-1)**2*s.factorial(n-2*r)/s.factorial(n)
        eq(s.gegenbauer(n,s.Rational(1,2)-r,X),c*(X**2-1)**r*s.gegenbauer(n-2*r,r+s.Rational(1,2),X),'negative Gegenbauer endpoint identity')
    for n in [r-1,r]:
        if n<2: continue
        f=prim(s.cancel(s.gegenbauer(n,s.Rational(1,2)-r,X)/X**(n%2)))
        orders=[d for d in s.divisors(r) if d>2] if n==r-1 else [d for d in s.divisors(2*r) if d>2 and r%d]
        out=1
        for d in orders:
            phi=s.cyclotomic_poly(d,X)
            out*=prim(s.cancel((X-1)**s.totient(d)*phi.subs(X,(X+1)/(X-1))))
        eq(f,s.expand(out),'negative Gegenbauer middle cyclotomic product')

# Norm-key sanity is supplementary to the supplied exact value and gcd checks:
# each prime key has a unique canonical decimal representation.
root=Path(__file__).resolve().parents[1]/'inputs/arithmetic/research/taylor'
def check_keys(value):
    if isinstance(value,dict):
        if 'valuations' in value:
            keys=list(value['valuations'])
            assert all(str(int(k))==k for k in keys)
            assert len(set(map(int,keys)))==len(keys)
            counts['canonical finite norm prime dictionaries'] += 1
        for child in value.values(): check_keys(child)
    elif isinstance(value,list):
        for child in value: check_keys(child)
ledger_names = [
    'negative_half_certificates.json',
    'third_taylor_certificates.json',
    'quarter_taylor_certificates.json',
    'fifth_taylor_certificates.json',
]
for name in ledger_names:
    path = root / name
    if path.is_file():
        value = json.loads(path.read_text())
    else:
        compressed = path.with_suffix(path.suffix + '.gz')
        with gzip.open(compressed, 'rt', encoding='utf-8') as stream:
            value = json.load(stream)
    check_keys(value)

report={'all_checks_pass':True,'method':'exact symbolic identities; no numerical approximation','sympy_version':s.__version__,'checks':dict(counts),'total_checks':sum(counts.values()),'scope':'Optional exact identity diagnostics; the complete finite proof replay is a separate check.'}
print(json.dumps(report,separators=(',',':')))
