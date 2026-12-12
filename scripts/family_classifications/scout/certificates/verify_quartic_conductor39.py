"""Exact arithmetic certificate for an order of discriminant 3^2*13^3."""
from fractions import Fraction as Q
import itertools
def mul(a,b):
    z=[Q(0)]*7
    for i,x in enumerate(a):
      for j,y in enumerate(b):z[i+j]+=x*y
    for i in range(6,3,-1):
      z[i-2]+=78*z[i];z[i-4]-=1053*z[i];z[i]=0
    return z[:4]
def add_scaled(B,c):return [sum(c[j]*B[j][i] for j in range(4)) for i in range(4)]
def det(A):
    ans=Q(0)
    for p in itertools.permutations(range(len(A))):
      sign=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
      z=Q(sign)
      for i,j in enumerate(p):z*=A[i][j]
      ans+=z
    return ans
B=[[Q(1),0,0,0],[Q(1,2),Q(1,2),0,0],[Q(1,4),0,Q(1,12),0],[Q(1,8),Q(1,24),Q(1,24),Q(1,72)]]
table={(1,1):[-1,1,3,0],(1,2):[0,0,-1,3],(1,3):[-9,0,6,2],(2,2):[-9,0,7,0],(2,3):[-3,-3,0,7],(3,3):[-21,-3,11,7]}
for ij,c in table.items():assert mul(B[ij[0]],B[ij[1]])==add_scaled(B,c)
# Newton sums for X^4-78X^2+1053: Tr(1)=4,Tr(beta)=0,
# Tr(beta^2)=156,Tr(beta^3)=0.  This determines every product trace.
tr=[4,0,156,0]
G=[[sum(a*b for a,b in zip(mul(x,y),tr)) for y in B] for x in B]
assert det(G)==19773==3**2*13**3
assert 16*1053*(78**2-4*1053)**2==2**12*3**8*13**3
print('PASS: closed integral order, all six products, discriminant19773, polynomial discriminant.')
