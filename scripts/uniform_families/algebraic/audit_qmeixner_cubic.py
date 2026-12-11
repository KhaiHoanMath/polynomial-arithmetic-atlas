"""Independent exact checks for the q-Meixner cubic classification."""
import sympy as s
q,B,u,v,w,Z=s.symbols('q B u v w Z')
S=q*q+q+1
E=S*S*(v+1)*(v-1)**2+9*q*q*(v+1)**2-3*q*S*(v+2)
L=3*q*q*(v+2)*(1-B*q)-(q+1)*S*(v+1)*(v-1)**2*(1-B*q*q)
P=9*q**4+10*q**3+6*q*q+3*q-1
A=5*q**5+13*q**4+27*q**3+25*q*q+8*q+3
Pr=s.expand(q**4*P.subs(q,1/q));Ar=s.expand(q**5*A.subs(q,1/q))
Sigma=-B**3*q**9*(q+1)*Pr+B*B*q**6*A+B*q**3*Ar-(q+1)*P
expected=243*q**3*(q-1)**3*(q+1)**2*S*Sigma

def determinant(M):
 M=[row[:] for row in M];n=len(M);old=1;sign=1
 for i in range(n-1):
  if M[i][i]==0:
   j=next((j for j in range(i+1,n) if M[j][i]),None)
   if j is None:return 0
   M[i],M[j]=M[j],M[i];sign=-sign
  pivot=M[i][i]
  for j in range(i+1,n):
   for k in range(i+1,n):
    numerator=M[j][k]*pivot-M[j][i]*M[i][k]
    assert numerator%old==0
    M[j][k]=numerator//old
  for j in range(i+1,n):M[j][i]=0
  old=pivot
 return sign*M[-1][-1]

pc=s.Poly(E,v).all_coeffs();qc=s.Poly(L,v).all_coeffs()
assert s.degree(E,v)*s.degree(L,q)+s.degree(L,v)*s.degree(E,q)<=27
assert s.degree(E,v)*s.degree(L,B)+s.degree(L,v)*s.degree(E,B)<=3
for x in range(2,30):
 for y in range(4):
  pp=[int(c.subs({q:x,B:y})) for c in pc]
  qq=[int(c.subs({q:x,B:y})) for c in qc]
  rows=[]
  for i in range(3):rows.append([0]*i+pp+[0]*(2-i))
  for i in range(3):rows.append([0]*i+qq+[0]*(2-i))
  assert determinant(rows)==int(expected.subs({q:x,B:y}))
print('Cubic elimination identity certified by112 integer Sylvester determinants.')

# Independently obtain the parameter norm polynomial by multiplication matrix.
mod=u**3-3*u-w;r=(u-1)*(u-v)
M=s.zeros(3)
for j in range(3):
 rem=s.Poly(s.rem(r*u**j,mod,u),u)
 for i in range(3):M[i,j]=rem.nth(i)
char=M.charpoly(Z).as_expr()
claimed=Z**3-3*(v+2)*Z**2+3*(v+1)*(w+2)*Z+(w+2)*(v**3-3*v-w)
assert s.expand(char-claimed)==0
Norm=(u-1)*(u+2)*(u*u+u*v+v*v-3)
Trace=3*(v+2)-r
assert s.expand(Trace**2-4*Norm+3*(u-2)*(u+2)*(u+v+1)**2)==0
print('Cubic norm, residual trace/norm, and discriminant identities verified.')
