from math import prod, comb
from flint import fmpz_mpoly_ctx, fmpz_poly, nmod_poly
from sympy import primitive_root
from itertools import accumulate, permutations
from fractions import Fraction as F
from collections import Counter
def sextic():
 C=fmpz_mpoly_ctx.get(('Y','w','q'))
 Y,w,q=C.gens()
 B=q*q+q+1
 E=q**4+q**3+q*q+q+1
 L=q*q*(3*w*w-3*w+1)-3*q*w+q+1
 H=3*q*q*w-B
 M=q**6+q**5-q**4+q**3-q**2+q+1
 R=3*q*q*M*w*w-(q**8+5*q**7-2*q**6+q**5-q**4+q**3+7*q*q+5*q+1)*w+3*B
 V=-(q+1)**2*(q*q+1)*H*H+q*B*E*L+q**3*B*H*(q*q-1)
 coeffs=[q**6*(w-1)**3*B*V,-q**3*V*(q+1)*(q*q+1)*L, q*V*B*(q*q+1)*H,-V*B*(q+1)*(q*q+1),-B**3*H]
 G=sum(a*prod(q**i*Y-1 for i in range(j)) for j,a in enumerate(coeffs))
 D=G.discriminant('Y')
 denominator=3**18*q**62*(q-1)**36*B**30*E**6
 quotient=R.resultant(D,'w')/denominator
 assert quotient.degrees()==(0,0,84)
 U=fmpz_poly([quotient[0,0,i] for i in range(85)])
 assert U[0]==-98415 and U[84]==1296
 assert len(U.factor()[1])==1
 for p, degrees in ((11,[5,9,11,24,35]),(13,[6,20,27,31]),(17,[2,13,22,47])):
  g=nmod_poly([int(c)%p for c in U.coeffs()],p)
  assert sorted(h.degree() for h,m in g.factor()[1])==degrees
 print('FLINT directly factored the integral sextic eliminant and its three reductions.')
def qblocks():
 # brute-force finite inputs, computing Gaussian polynomials by q-Pascal
 # at all roots of unity of order through 16, including order one
 counts=Counter()
 for l,p in [(1,97),(2,97),(3,97),(4,97),(5,101),(6,97),(7,113),(8,97),(9,109),(10,101),(11,89),(12,97),(13,79),(14,113),(15,61),(16,97)]:
  q=pow(int(primitive_root(p)),(p-1)//l,p)
  def poch(x,i,j):return prod((1-x*pow(q,k,p))%p for k in range(i,j))%p
  for (A,B,T) in [(1,2,3),(2,3,4),(q,pow(q,-1,p),6),(0,4,q),(7,1,2)]:
   b=[1];Y=nmod_poly([0,1],p);data=[]
   for n in range(4*l+3):
    coeff=[(-1)**j*pow(q,j*(j-1)//2-(n-1)*j,p)*v*poch(T,0,j)*poch(A,j,n)%p for j,v in enumerate(b)]
    little=nmod_poly(coeff,p)
    hahn=sum((v*poch(B,j,n)*prod(1-Y*pow(q,i,p) for i in range(j)) for j,v in enumerate(coeff)), Y*0)
    m,r=divmod(n,l)
    data.append((little,hahn))
    k1=1-pow(A,l,p)-(1-pow(T,l,p))*Y**l
    k2=(1-pow(A,l,p))*(1-pow(B,l,p))-(1-pow(T,l,p))*(1-Y**l)
    assert little==k1**m*data[r][0] and hahn==k2**m*data[r][1]
    counts[l]+=2
    b=[1]+[(b[j]+pow(q,n+1-j,p)*b[j-1])%p for j in range(1,n+1)]+[1]
 print('Verified',sum(counts.values()),'q-Pascal block identities including singular data.')
if __name__=='__main__':sextic();qblocks()
