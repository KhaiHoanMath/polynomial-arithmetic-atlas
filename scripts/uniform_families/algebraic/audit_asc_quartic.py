"""Independent sixteen-term discriminant and mod-7 certificate audit.
No symbolic resultant or discriminant routine is called.
"""
import json
from pathlib import Path
import sympy as s
q,x=s.symbols('q x')
A=q**6
B=-q**3*(1+q+q*q+q**3)*(x-1)
C=q*(1+q+2*q*q+q**3+q**4)*(x-1)*(x-q)
D=-(1+q+q*q+q**3)*(x-1)*(x-q)*(x-q*q)
E=(x-1)*(x-q)*(x-q*q)*(x-q**3)
disc=(256*A**3*E**3-192*A**2*B*D*E**2-128*A**2*C**2*E**2
 +144*A**2*C*D**2*E-27*A**2*D**4+144*A*B**2*C*E**2
 -6*A*B**2*D**2*E-80*A*B*C**2*D*E+18*A*B*C*D**3
 +16*A*C**4*E-4*A*C**3*D**2-27*B**4*E**2
 +18*B**3*C*D*E-4*B**3*D**3-4*B**2*C**3*E+B**2*C**2*D**2)
scale=q**8*(q-1)**6*(q+1)**2*(x-1)**3*(x-q)**2*(x-q*q)
R=s.cancel(disc/scale)
assert s.denom(R)==1
poly=s.Poly(R,x)
assert poly.degree()==6
coef=[s.factor(poly.nth(j)) for j in range(7)]
assert s.expand(coef[6]-(q-1)**6*(q+1)**2*(q*q+q+1)**2)==0
b=s.cancel(coef[5]/(2*coef[6]))
c=s.cancel((coef[4]/coef[6]-b*b)/2)
d=s.cancel((coef[3]/coef[6]-2*b*c)/2)
num0=s.factor(s.together(coef[2]/coef[6]-c*c-2*b*d).as_numer_denom()[0])
num1=s.factor(s.together(coef[1]/coef[6]-2*c*d).as_numer_denom()[0])
p=s.Poly(s.cancel(-num0/((q-1)**8*(q+1)**4*(q*q+q+1)**4)),q)
r=s.Poly(s.cancel(num1/((q-1)**5*(q+1)**3*(q*q+q+1))),q)
assert p.degree()==17 and r.degree()==20
assert p.LC()==405 and r.LC()==243
P=[4,2,2,1,2,1,1,4,3,3,2,1,6,1,1,3,3,6]
Q=[3,1,6,0,3,2,4,3,6,2,3,4,1,4,1,4,3,2,2,4,5]
U=[3,4,6,0,5,1,6,2,3,4,0,4,4,0,5,6,5,6,3,5]
V=[1,4,5,6,1,3,0,4,2,1,3,6,6,1,5,1,1]
assert [int(p.nth(j))%7 for j in range(18)]==P
assert [int(r.nth(j))%7 for j in range(21)]==Q
out=[0]*max(len(P)+len(U)-1,len(Q)+len(V)-1)
for left,right in [(P,U),(Q,V)]:
 for i,a in enumerate(left):
  for j,b in enumerate(right):out[i+j]=(out[i+j]+a*b)%7
assert out==[1]+[0]*(len(out)-1)
result={'status':'PASS','method':'sixteen-term quartic discriminant, exact division, independent mod-7 convolution','square_obstruction_degrees':[17,20],'leading_coefficients':[405,243],'no_resultant_or_discriminant_routine':True,'sympy_version':s.__version__}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
