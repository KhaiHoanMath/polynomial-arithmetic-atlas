"""Independent exact audit of q-Meixner quartic eliminants.

Uses integer Sylvester determinants at33 integer specializations plus proven
degree bounds, rather than symbolic resultant calculation. The coprimality
check is separately verified by multiplication over F7.
"""
import sympy as s
z,v=s.symbols('z v')
W=v*v+2*v+3
N=27*z*(z+2)*W;D=8*(z+1)*(v-4)**2
V=(z+1)*(v**4-4*v**3)+27*(z+2)
E3=2*(z+2)*(v-4)*W**2-v*(z+1)*(D-N)
E4=32*(z+2)*(v-4)**2*W**3-z*(D-N)*((z+1)*D-(z+2)*N)
P13=[17537553,220738284,1236391911,4050371558,8560393931,12093283728,11339571129,6610849926,1885284900,-65102952,-43277520,178258464,114650048,22164608]
P25=[307565765227809,6563934397001718,65458339826154750,405078719442663312,1742171388864641001,5525865524049433650,13381748422146101936,25253439371820625440,37531136659200527712,43995907487374193728,40302760114689837312,28055175049131783168,13781215638155714816,3640266514216677888,-571513098629468160,-840546969620733952,93233908413382656,705559149045940224,735584769385431040,469863125378531328,204827729664147456,58544242404884480,9042935380180992,132883836567552,-121440590364672,4458050224128]

def value(coefficients,t):
 a=0
 for c in coefficients:a=a*t+c
 return a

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

def resultant(P,Q):
 m=len(P)-1;n=len(Q)-1
 rows=[]
 for i in range(n):rows.append([0]*i+P+[0]*(n-i-1))
 for i in range(m):rows.append([0]*i+Q+[0]*(m-i-1))
 return determinant(rows)

for E,target,factor,exponent in [(E3,P13,19683,2),(E4,P25,531441,3)]:
 dc=s.degree(E,v)*s.degree(V,z)+s.degree(V,v)*s.degree(E,z)
 assert dc<=32
 pc=s.Poly(V,v).all_coeffs();qc=s.Poly(E,v).all_coeffs()
 for t in range(33):
  pp=[int(c.subs(z,t)) for c in pc];qq=[int(c.subs(z,t)) for c in qc]
  assert resultant(pp,qq)==factor*(t+2)**exponent*value(target,t)
 print('Exact resultant identity verified by33 integer evaluations; degree bound',dc)

p=7
f=s.Poly.from_list(P13,z,modulus=p);g=s.Poly.from_list(P25,z,modulus=p)
a,b,h=s.gcdex(f,g)
assert h.degree()==0
scale=int(h.LC())%p
a=[int(c)*pow(scale,-1,p)%p for c in reversed(a.all_coeffs())]
b=[int(c)*pow(scale,-1,p)%p for c in reversed(b.all_coeffs())]
ff=[c%p for c in reversed(P13)];gg=[c%p for c in reversed(P25)]
out=[0]*(max(len(a)+len(ff),len(b)+len(gg))-1)
for c,d in [(a,ff),(b,gg)]:
 for i,x in enumerate(c):
  for j,y in enumerate(d):out[i+j]=(out[i+j]+x*y)%p
assert out[0]==1 and all(x==0 for x in out[1:])
assert P13[0]%p and P25[0]%p
print('Coprime mod7: ascending-coefficient Bezout A=',a,'B=',b)
