"""Targeted algebra checks for three translated-power corollaries."""
from sympy import symbols, factorial, binomial, rf, ff, cancel, discriminant
from flint import fmpz_mpoly_ctx
from math import prod,factorial as fac,comb
A,T,Y,n=symbols('A T Y n')
def D(m):return sum(rf(-m,j)*rf(T,j)*Y**j/(rf(A,j)*factorial(j)) for j in range(m+1))
def E(m):return sum(rf(-m,j)*rf(T,j)*Y**j/factorial(j) for j in range(m+1))
D2=D(2);E2=E(2)
assert cancel(D2.subs(Y,-A/2)-(T+1)*(4*(A+1)+A*T)/(4*(A+1)))==0
assert cancel(discriminant(D2,Y)-4*T*(T-A)/(A**2*(A+1)))==0
def ratio(f,w):
 return cancel(f.subs(Y,w)/(f.coeff(Y,2)*discriminant(f,Y)))
assert cancel(ratio(D2,-A/2).subs(A,-2)+1/T**2)==0
assert cancel(E2.subs(Y,-1/2)-(T+1)*(T+4)/4)==0
assert cancel(ratio(E2,-1/2)+(T+4)/(16*T**2))==0
P=1+3*n*Y+3*n*(n-1)*Y**2+n*(n-1)*(n-2)*Y**3
assert cancel(discriminant(P,Y)-108*n**2*(n-1))==0
assert cancel(P.subs(Y,-1/n)+2/n**2)==0
C=fmpz_mpoly_ctx.get(('Y','A','T'))
Y,A,T=C.gens()
def rising(a,i,j):return prod(a+k for k in range(i,j))
def clearedD(m,t,y):return sum(comb(m,j)*(-y)**j*rising(t,0,j)*rising(A,j,m) for j in range(m+1))
for m in range(1,36):
 assert clearedD(m,A,Y)==rising(A,0,m)*(1-Y)**m
 assert clearedD(m,T,1)==rising(A-T,0,m)
 assert clearedD(m,-T,-Y).subs({'A':-m})==(-1)**m*sum((fac(m)//fac(j))*prod(T-k for k in range(j))*Y**j for j in range(m+1))
 if m>=3:
  assert sum(comb(m,j)*(-Y)**j*rising(-3,0,j) for j in range(m+1))==1+3*m*Y+3*m*(m-1)*Y**2+m*(m-1)*(m-2)*Y**3
print('Symbolic quadratic and cubic identities checked, plus 138 exact terminating-sum identities through degree 35.')
