"""Independent exact symbolic audit of the Charlier/Laguerre power chapter.

Requires SymPy.  The infinite irreducibility proof is geometric; these
checks audit its explicit algebra, local divisors, and denominator choices.
"""
from pathlib import Path
import json
import sympy as s

X,Y,A,H,J,W,Z,T=s.symbols('X Y A H J W Z T')
checks=[]

def same(label,left,right=0):
    error=s.factor(s.cancel(left-right))
    assert error==0,(label,error)
    checks.append(label)

def falling(z,j):
    return s.prod(z-k for k in range(j))

def charlier(n,y,a):
    return s.expand(sum(s.binomial(n,j)*(-a)**(n-j)*falling(y,j)
                        for j in range(n+1)))

def laguerre(n,y,a):
    return s.expand(sum(s.prod(a+k for k in range(j+1,n+1))
                        *(-y)**j/(s.factorial(n-j)*s.factorial(j))
                        for j in range(n+1)))

def reduce_quadratic(expr,w_squared):
    num,den=s.fraction(s.cancel(expr))
    assert not den.has(W)
    return s.rem(s.Poly(num,W),s.Poly(W*W-w_squared,W)).as_expr()/den

def pole_order(f,value):
    num,den=s.fraction(s.cancel(f))
    def order(g):
        p=s.Poly(g,H)
        k=0
        while p.eval(value)==0:
            p=s.div(p,s.Poly(H-value,H))[0];k+=1
        return k
    return order(den)-order(num)

for n in range(1,9):
    same(f'normalization identity n={n}',charlier(n,A+n,Y),s.factorial(n)*laguerre(n,Y,A))

same('Charlier quadratic',charlier(2,Y,A),(A-Y)**2-Y)
same('Laguerre quadratic',2*laguerre(2,Y,A),A*A+(3-2*Y)*A+Y*Y-4*Y+2)
same('Charlier cubic centered',charlier(3,Y,Y+Z),Y*(3*Z+2)-Z**3)
same('Laguerre cubic centered',6*laguerre(3,Y,Y-Z-3),-(Z**3+3*Z**2+(2-3*Y)*Z-2*Y))

R=H**3/(3*H+2)
S=H*(H+1)*(H+2)/(3*H+2)
Croot=S
Lroot=S-H-3
same('Charlier cubic rational root',charlier(3,R,Croot))
same('Laguerre cubic rational root',laguerre(3,S,Lroot))
same('Charlier root shift',Croot-R,H)
same('Laguerre root expression',Lroot,(H**3-9*H-6)/(3*H+2))

CQ=(A-R)**2+H*(A-R)+H**2-3*R
LQ=(S-A-3)**2+(H+3)*(S-A-3)+H**2+3*H+2-3*S
same('Charlier cubic full factor identity',charlier(3,R,A),-(A-Croot)*CQ)
same('Laguerre cubic full factor identity',6*laguerre(3,S,A),(A-Lroot)*LQ)
CN=H**2*(H-2)*(H+1)*(H**2-2*H-2)/(3*H+2)**2
LNnum=H**6+9*H**5+15*H**4-30*H**3-42*H**2+8
LN=LNnum/(3*H+2)**2
same('Charlier residual norm',CQ.subs(A,0),CN)
same('Laguerre residual norm',LQ.subs(A,0),LN)
same('Charlier residual discriminant',s.discriminant(CQ,A),H**2*3*(H-2)/(3*H+2))
same('Laguerre residual discriminant',s.discriminant(LQ,A),(3*H**3+12*H**2+15*H+2)/(3*H+2))
Hsplit=2*(J*J+3)/(3*(1-J*J))
same('Charlier split discriminant square',s.cancel((3*(H-2)/(3*H+2)).subs(H,Hsplit)),J*J)
same('Laguerre rational-root numerator discriminant',s.discriminant(H**3-9*H-6,H),1944)
same('Laguerre residual-norm numerator discriminant',s.discriminant(LNnum,H),267986092032)
same('Laguerre residual-norm numerator at pole',LNnum.subs(H,-s.Rational(2,3)),s.Rational(64,729))

for label,f in [('C spectral infinity branch',R),('C parameter infinity branch',S),
                ('L spectral infinity branch',S),('L parameter infinity branch',Lroot)]:
    assert pole_order(f,-s.Rational(2,3))==1,label
    checks.append(label)

for sign in [1,-1]:
    cr=H*H+sign*H
    lr=((H+sign)**2-8)/4
    same(f'Charlier split quadratic root {sign}',charlier(2,H*H,cr))
    same(f'Laguerre split quadratic root {sign}',laguerre(2,(H*H-1)/4,lr))
    assert s.discriminant(cr,H)!=0
    assert s.discriminant(lr,H)!=0
    checks.append(f'simple quadratic root divisors {sign}')

psiC=H**4/(4*(H*H-1))
KC=H*H/2-psiC
betaC=H/2+W/H
same('Charlier exceptional factor product',charlier(2,psiC,Z*Z),
     (Z*Z-H*Z+KC)*(Z*Z+H*Z+KC))
same('Charlier quadratic-field square root',reduce_quadratic(betaC**2-psiC-W,psiC))
same('Charlier extracted-root norm',reduce_quadratic(betaC*betaC.subs(W,-W),psiC),KC)
same('Charlier extracted-root norm divisor expression',KC,H*H*(H*H-2)/(4*(H*H-1)))

psiL=(H**4+6*H*H+1)/(4*(H*H-1))
KL=(H*H+3)/2-psiL
betaL=H/2+W/(2*H)
same('Laguerre exceptional factor product',2*laguerre(2,psiL,Z*Z),
     (Z*Z-H*Z+KL)*(Z*Z+H*Z+KL))
same('Laguerre quadratic-field square root',
     reduce_quadratic(betaL**2-(2*psiL-3+W)/2,4*psiL+1))
same('Laguerre extracted-root norm',reduce_quadratic(betaL*betaL.subs(W,-W),4*psiL+1),KL)
same('Laguerre extracted-root norm divisor expression',KL,(H**4-2*H*H-7)/(4*(H*H-1)))
same('Laguerre exceptional discriminant square class',(4*psiL+1)/(H*H),(H*H+7)/(H*H-1))

uex=(1-2*X-X*X)/(1+X*X)
vex=(1+2*X-X*X)/(1+X*X)
hex=(1+X*X)**2/(4*X*(X*X-1))
same('Charlier four-factor example conic identity',uex**2+vex**2,2)
same('Charlier four-factor example positive sign',(uex*hex)**2,hex**2+hex)
same('Charlier four-factor example negative sign',(vex*hex)**2,hex**2-hex)
same('Charlier four-factor example full identity',charlier(2,hex**2,Z**2),
     (Z-uex*hex)*(Z+uex*hex)*(Z-vex*hex)*(Z+vex*hex))

simple_polys={
 'Charlier cubic linear divisor':H*(H+1)*(H+2)*(3*H+2),
 'Charlier cubic residual four zeros':(H-2)*(H+1)*(H*H-2*H-2),
 'Laguerre cubic linear four divisor values':(H**3-9*H-6)*(3*H+2),
 'Laguerre cubic residual six zeros':LNnum,
 'Charlier extracted-root four divisor values':(H*H-2)*(H*H-1),
 'Laguerre extracted-root four zeros':H**4-2*H*H-7,
 'Laguerre exceptional discriminant four values':(H*H+7)*(H*H-1),
 'Laguerre both-square obstruction':((H+1)**2-8)*((H-1)**2-8),
}
for label,p in simple_polys.items():
    assert s.gcd(p,s.diff(p,H))==1,(label,'not squarefree')
    assert s.degree(p,H)>=4,(label,'fewer than four values')
    checks.append(label)

for n in range(2,9):
    for j in range(n):
        f=charlier(n,Y,A)
        # The finite zero-parameter point is smooth; parameter A is local.
        assert s.diff(f,Y).subs({Y:j,A:0})!=0
        fiber=s.Poly(f.subs(Y,j),A)
        valuation=min(k[0] for k,c in fiber.terms() if c)
        assert valuation==n-j,(n,j,valuation)
    checks.append(f'Charlier zero-parameter ramification ladder n={n}')
    ln=s.Poly(laguerre(n,Y,0),Y)
    assert ln.eval(0)==1 and s.gcd(ln,ln.diff()).degree()==0
    checks.append(f'Laguerre zero-parameter distinct nonzero spectral values n={n}')

out={'status':'PASS','exact_symbolic_checks':len(checks),'checks':checks,
     'scope':'Audits identities and local divisor inputs. Infinite irreducibility follows from the written geometric and norm proofs.',
     'additional_refinements':[
       'The Laguerre split quadratic case has at most three factors: its two parameter roots cannot both be squares.',
       'Every nonconstant exceptional Laguerre map psi_L(H) automatically has nonsquare 4G+1.'
     ]}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','exact_symbolic_checks':len(checks)},indent=2))
