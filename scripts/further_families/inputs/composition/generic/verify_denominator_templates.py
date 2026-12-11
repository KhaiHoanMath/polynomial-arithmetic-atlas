import json
from pathlib import Path
import sympy as s
X,Y,A,B,D,T,a,p,z=s.symbols('X Y A B D T a p z')
q=s.symbols('q',nonzero=True)
def rf(t,n): return s.rf(t,n)
def qp(t,n,q): return s.prod(1-t*q**j for j in range(n))
def Q(n,Y,p,a):
    return s.expand(sum(s.binomial(n,k)*s.ff(Y,k)*rf(a+k,n-k)*p**(n-k) for k in range(n+1)))
checks={}
lag=[]
deg=[]
for n in range(1,10):
    lim=s.expand(sum(s.binomial(n,k)*rf(a+k,n-k)*T**(n-k) for k in range(n+1)))
    test=s.expand(s.factorial(n)*T**n*s.assoc_laguerre(n,a-1,-1/T))
    assert s.expand(lim-test)==0
    lag.append(n)
    for j in range(n):
        lhs=Q(n,Y,p,-j)
        rhs=s.ff(Y,j+1)*Q(n-j-1,Y-j-1,p,j+2)
        assert s.expand(lhs-rhs)==0
        deg.append([n,j])
checks['reciprocal_laguerre_limits']=lag
checks['exact_degenerate_shape_factorizations']=deg
facs=[]
for n in range(1,6):
    for a0 in [s.Rational(1,2),s.Integer(1),s.Integer(2),s.Integer(-n),s.Integer(-n-1)]:
        for G in [X**2+X+1,X**3-2]:
            poly=Q(n,G,p,a0)
            ff=s.factor_list(poly)[1]
            assert len(ff)==1 and ff[0][1]==1
            facs.append({'n':n,'a':str(a0),'G':str(G),'degree':s.degree(poly,X)})
checks['fixed_shape_polynomial_factorizations']=facs
# Critical reciprocal-denominator q identity and endcap fiber.
paired=[]
for n in range(1,7):
    q0=s.Rational(2)
    a0=s.Rational(3)
    D0=s.Rational(7)
    # Work symbolically in Z for the B + D/B identity.
    Z=s.symbols('Z')
    for k in range(n+1):
        lhs=qp(B*q0**k,n-k,q0)*qp(D0*q0**k/B,n-k,q0)
        rhs=s.sympify(s.prod(1-Z*q0**j+D0*q0**(2*j) for j in range(k,n)))
        assert s.cancel(lhs-rhs.subs(Z,B+D0/B))==0
    P=[]
    for k in range(n+1):
        P.append(qp(A*D0*q0**(n-1)/a0**2,k,q0)*s.prod(1-2*a0*Y*q0**j+a0**2*q0**(2*j) for j in range(k)))
    E=s.expand(sum(qp(q0**(-n),k,q0)*q0**k/qp(q0,k,q0)*P[k]*qp(A*q0**k,n-k,q0)*s.prod(1-Z*q0**j+D0*q0**(2*j) for j in range(k,n)) for k in range(n+1)))
    end=q0**(1-n)
    Eend=s.expand(E.subs(A,end))
    assert s.degree(Eend,Z)==0
    polyZ=s.Poly(E,Z)
    # Every positive Z coefficient has one or more endpoint factors.
    assert all(s.expand(polyZ.nth(j).subs(A,end))==0 for j in range(1,n+1))
    lc=polyZ.nth(n)
    assert s.diff(lc,A).subs(A,end)!=0
    assert s.discriminant(Eend,Y)!=0
    for U,V in [(X**2+X+1,s.Integer(1)),(X**2+1,X**2-X+2)]:
        comp=s.Poly(s.cancel(V**n*Eend.subs(Y,U/V)),X)
        assert comp.degree()==n*max(s.degree(U,X),s.degree(V,X))
        assert s.gcd(comp,comp.diff()).degree()==0
    paired.append(n)
checks['paired_q_identity_endcap_and_squarefree_pullback']=paired
# Exact coordinate identities for q-Racah and Wilson.
alpha,beta,gamma,delta,a0,b0,c0,d0=s.symbols('alpha beta gamma delta a0 b0 c0 d0')
for n in range(1,7):
    ar=A/q; br=D/(T*q); gr=B/q; dr=T/B
    assert s.cancel(ar*br*q**(n+1)-A*D*q**(n-1)/T)==0
    assert s.cancel(gr*dr*q-T)==0
    assert s.cancel(br*dr*q-D/B)==0
    b0=A-a0;c0=B-a0;d0=D-B-a0
    assert s.expand(n+a0+b0+c0+d0-1-(n+A+D-2*a0-1))==0
checks['coordinate_identity_degrees']=list(range(1,7))
def json_ok(v):
    if isinstance(v,dict): return {k:json_ok(w) for k,w in v.items()}
    if isinstance(v,list): return [json_ok(w) for w in v]
    if isinstance(v,s.Integer): return int(v)
    return v
out=Path(__file__).with_name('denominator_template_diagnostics.json')
out.write_text(json.dumps(json_ok(checks),indent=2))
print(json.dumps({'status':'all exact diagnostics passed','fixed_shape_factorizations':len(facs),'degenerate_identities':len(deg),'output':str(out)}))
