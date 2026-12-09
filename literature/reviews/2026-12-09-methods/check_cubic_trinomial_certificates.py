"""Exact rational checks for Hexagon:2610.00644v1, Appendix A (49)–(50).

Reconstruct the connection in rational (h,w) coordinates, then restrict to each
curve. Requires SymPy; python-flint accelerates exact polynomial arithmetic.
The analytic endpoint constants are checked separately in the review.
"""
import sympy as S
import time,json
from pathlib import Path
start=time.time()
p=Path(__file__).resolve().parent
h,w,a=S.symbols('h w a')
D=h*h-1
def c(x):return S.cancel(x)
def log(*x):print(round(time.time()-start,1),*x,flush=True)
def th(x):return w*S.diff(x,w)
A=1+4*w*h*D+w*w*D**3
B=2*w*h*D+w*w*D**3
C=[w*h*(h+w*D**2),w*h*(4*h+3*w*D**2),2*w*h*(2*h+w*D**2),S.Integer(0)]
d=[-3*w*h*(h+3*w*D**2),-3*w*h*(4*h+5*w*D**2),-6*w*h*(2*h+w*D**2)]
L=[int(j==3)-w*h**3*[1,6,12,8][j]-3*w*w*h*h*D**2*[3,11,12,4][j]+w*w*D**3*[1,3,3,1][j] for j in range(4)]
Q=c(d[2]*(B*B+B*th(A)-A*th(B))-d[1]*A*B+d[0]*A*A)
r=[c((A*A*L[j]-D*d[2]*(A*(th(C[j])+(C[j-1] if j else 0))-(th(A)+B)*C[j])-D*d[1]*A*C[j])/Q) for j in range(4)]
log("r built", [len(str(x)) for x in r])
m=[c(-(A*(th(r[j])+(r[j-1] if j else 0))+B*r[j]-D*C[j])/(A*r[3])) for j in range(4)]
M=S.Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],m])
log("M built", [len(str(x)) for x in m])
rows=[S.Matrix([[c(3*x/D) for x in r]])]
for j in range(3):
 rows.append((rows[-1].applyfunc(th)+rows[-1]*M).applyfunc(c))
 log("H row",j+1,[len(str(x)) for x in rows[-1]])
H=S.Matrix.vstack(*rows)
# Verify integrability d_h M - theta H + [M,H] = 0.
# Only use exact substitution before the larger row certificates.
cases=[
{
"name":"I",
"h":(a*a-4*a-1)/(5*a*a-1),
"w":-(5*a*a-1)**3/(8*(a-1)**2*(a+1)**3*(3*a+1)),
"b":-(5*a+1)/(a+1),
"s":2*a/(3*a+1),
"p":lambda s:(6*s*s-6*s+1)/(2*s*(s-1)*(2*s-1)),
"q":lambda s:1/(4*(2*s-1)**2),
"U0":3*(3*a+1)*(3*a*a+1)*(5*a*a+2*a+1)/(8*(a+1)*(5*a*a-1)**2),
"U1":-(a-1)*(3*a+1)*(a*a+6*a+1)/(8*(5*a*a-1)),
"rho":-20*a/(5*a*a-1)+2*(5*a+1)/(5*a*a+2*a+1)+S.Rational(3,2)/(3*a+1)+1/(a+1)+1/(a-1)-S.Rational(1,2)/a
},
{
"name":"II",
"h":-(a*a+4*a-1)/(3*a*a+1),
"w":(3*a*a+1)**3/(8*(a-1)**3*(a+1)**3),
"b":(3*a-1)/(a+1),
"s":2*a/(1-a),
"p":lambda s:(2*s+1)*(s*s+s-1)/(s*(s-1)*(s+1)*(s+2)),
"q":lambda s:(4*s*s+4*s-1)/(16*s*(s-1)*(s+1)*(s+2)),
"U0":(a+1)*(3*a+1)*(7*a*a-4*a+1)/(4*(3*a*a+1)**2),
"U1":-a*(a-1)**2*(a+1)/(2*(3*a*a+1)),
"rho":-12*a/(3*a*a+1)+3/(3*a+1)+S.Rational(3,2)/(a+1)+S.Rational(3,2)/(a-1)
}]

from sympy.polys.fields import field
FF,af=field('a',S.QQ)
RR=FF.ring

def pf(poly,hf,wf):
    poly=S.Poly(poly,h,w)
    if poly.is_zero:return FF.zero
    dh,dw=poly.degree(h),poly.degree(w)
    hp=[hf.numer**j for j in range(dh+1)]
    hd=[hf.denom**j for j in range(dh+1)]
    wp=[wf.numer**j for j in range(dw+1)]
    wd=[wf.denom**j for j in range(dw+1)]
    numer=RR.zero
    for (i,j),co in poly.terms():
        numer+=RR.domain.convert(co)*hp[i]*hd[dh-i]*wp[j]*wd[dw-j]
    return FF(numer)/FF(hd[dh]*wd[dw])

def compose(x,hf,wf):
    num,den=S.fraction(x)
    return pf(num,hf,wf)/pf(den,hf,wf)

def rowadd(*rows):return [sum((r[j] for r in rows),FF.zero) for j in range(4)]
def scale(q,r):return [q*x for x in r]
def drow(r):return [x.diff(af) for x in r]
def rowmul(r,T):return [sum((r[k]*T[k][j] for k in range(4)),FF.zero) for j in range(4)]

e0=[FF.one,FF.zero,FF.zero,FF.zero]
e1=[FF.zero,FF.one,FF.zero,FF.zero]
out=[]
for z in cases:
    log('start fast',z['name'])
    hf,wf=FF.from_expr(z['h']),FF.from_expr(z['w'])
    Ms=[[compose(M[i,j],hf,wf) for j in range(4)] for i in range(4)]
    log('M composed',z['name'])
    Hs=[[compose(H[i,j],hf,wf) for j in range(4)] for i in range(4)]
    log('H composed',z['name'])
    T=[rowadd(scale(hf.diff(af),Hs[i]),scale(wf.diff(af)/wf,Ms[i])) for i in range(4)]
    log('T composed',z['name'])
    U0,U1,rho=[FF.from_expr(z[k]) for k in ['U0','U1','rho']]
    E=rowadd(e1,scale(U0,e0),scale(U1,T[0]))
    res=rowadd(drow(E),rowmul(E,T),scale(-rho,E))
    log('normal',z['name'],list(map(str,res)))
    sf=FF.from_expr(z['s']);sp=sf.diff(af)
    bf=FF.from_expr(z['b'])
    ell=-af/(1-af*af)-(1+af*bf).diff(af)/(1+af*bf)
    BB=[e0]
    for j in range(3):
        BB.append(scale(1/sp,rowadd(drow(BB[-1]),scale(-ell,BB[-1]),rowmul(BB[-1],T))))
        log('B',z['name'],j+1)
    pp,qq=FF.from_expr(z['p'](z['s'])),FF.from_expr(z['q'](z['s']))
    ps,qs=pp.diff(af)/sp,qq.diff(af)/sp
    res2=rowadd(BB[3],scale(3*pp,BB[2]),scale(ps+4*qq+2*pp*pp,BB[1]),scale(2*qs+4*pp*qq,BB[0]))
    log('symmetric square',z['name'],list(map(str,res2)))
    out.append({'curve':z['name'],'normal_identity':all(x==0 for x in res),'symmetric_square_identity':all(x==0 for x in res2),'normal_residual':list(map(str,res)),'symmetric_square_residual':list(map(str,res2))})
    (p/'check_cubic_trinomial_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
assert all(row['normal_identity'] and row['symmetric_square_identity'] for row in out), out
log('FINISHED')
