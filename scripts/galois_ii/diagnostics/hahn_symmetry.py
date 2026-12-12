from math import prod,comb,gcd
from sympy import Rational as Q, symbols, factor, Poly, cancel
from flint import nmod_poly
from sympy import primerange
X,N=symbols('X N')
def F(x,j):return prod((x-h) for h in range(j))
def H(n,a,b):
 c=a+b-n+1
 f=0
 for j in range(n+1):
  if j==n:ratio=1
  elif a==b==n-1:ratio=Q(1,2)
  else:ratio=F(a-j,n-j)/F(c-j,n-j)
  f+=(-1)**(n-j)*comb(n,j)*ratio*F(X,j)*F(N-j,n-j)
 return Poly(f,X,N)
def tri(n,a,b):
 r=-a-1;s=-b-1;t=r+s
 p=1;h=X-N*(r+1)/(t+2)
 for j in range(1,n):
  if a==b:
   g=N*(N+2*r+2)/(4*(2*r+3)) if j==1 else j*(j+2*r)*(N-j+1)*(N+j+2*r+1)/(4*(2*j+2*r-1)*(2*j+2*r+1))
   b0=N/2
  else:
   b0=N/2-(r-s)/4+(r-s)*t*(2*N+t+2)/(4*(t+2*j)*(t+2*j+2))
   g=N*(r+1)*(s+1)*(N+t+2)/((t+2)**2*(t+3)) if j==1 else j*(N-j+1)*(t+j)*(r+j)*(s+j)*(t+N+j+1)/((t+2*j-1)*(t+2*j)**2*(t+2*j+1))
  p,h=h,Poly((X-b0)*h-g*p,X,N).as_expr()
 return Poly(h,X,N)
def grid(n,b):
 # Coefficient of t at crossing using cancellation as in the paper.
 t=symbols('t')
 a=n-2+t
 c=a+b-n+1
 for i in range(n-1):
  M=n-1+(b-n+t)*Q(n-1-i,n)
  # rational expression termwise limits.
  f=sum((-1)**(n-j)*comb(n,j)*F(i,j)*cancel(F(M-j,n-j)*F(a-j,n-j)/(F(c-j,n-j)*t)) for j in range(i+1))
  assert cancel(f).subs(t,0)!=0
def check():
 cnt=cntgrid=0
 for n in range(2,11):
  for a,b in [(n,n+1),(n,n),(n-1,n-1),(n-Q(5,4),n-Q(5,4)),(n+Q(1,3),n-Q(2,5)),(-1,-2),(-Q(1,4),-Q(1,2)),(-Q(2,3),-Q(1,3)),(-Q(3,2),-Q(1,2)),(-Q(4,3),-Q(4,3))]:
   a,b=Q(a),Q(b)
   h=H(n,a,b)
   assert (h-tri(n,a,b)).is_zero
   assert (h-Poly((-1)**n*h.as_expr().subs({X:a-X,N:a+b-N},simultaneous=True),X,N)).is_zero
   assert (h-Poly((-1)**n*H(n,b,a).as_expr().subs(X,N-X),X,N)).is_zero
   cnt+=1
  for b in [n,n+Q(1,5),-Q(1,3),n-Q(2,5)]:
   grid(n,Q(b));cntgrid+=n-1
 print(cnt,'Hahn recurrence/symmetry tests and',cntgrid,'transverse derivative tests.')
if __name__=='__main__':check()
