"""Small exceptional Zernike groups. Independent coordinates by (Y,1-Y) at a=0."""
from math import comb,lcm,gcd
from fractions import Fraction
from flint import fmpz_poly,nmod_poly
from zernike_check import qpoly,prime
P=[p for p in range(3,20000,2) if prime(p)]
def factor_mod(f,p):
 a=nmod_poly([int(x)%p for x in f],p)
 if a.degree()!=f.degree() or a[0]==0:return []
 ff=a.factor()[1]
 return [h for h,e in ff] if all(e==1 for h,e in ff) else []
def elementary(h): return tuple(int(v) for v in h)
def one_vector(f,k,p):
 hs=factor_mod(f,p)
 if not hs:return None
 n=f.degree()
 M=lcm(*(h.degree() for h in hs))
 lookup={elementary(h):h for h in hs};seen=set();flags=[]
 while lookup:
  t,h=lookup.popitem();d=h.degree()
  if k%2 and d==1 and int(h[0])==(p-1)//2:
   half=(M%2)*int(pow((p+1)//2,(p-1)//2,p)==p-1);continue
  y=nmod_poly([1,p-1],p);hh=h(y)*((-1)**d)
  back=elementary(hh);b=(M//d%2)*int(pow((-1)**d*int(h[0]),(p-1)//2,p)==p-1)
  if back==t:
   assert d%2==0;flags += [(b,b)]*(d//2)
  else:
   u=lookup.pop(back);c=(M//d%2)*int(pow((-1)**d*int(u[0]),(p-1)//2,p)==p-1)
   flags += [(b,c)]*d
 vec=sum(((a<<(2*i))|(b<<(2*i+1))) for i,(a,b) in enumerate(flags))
 assert len(flags)==k//2
 if k%2:vec|=half<<(k-1)
 return vec
def closure(v,basis,k):
 generators=[(2*i,2*i+1) for i in range(k//2)]+[(2*i,2*i+2,2*i+1,2*i+3) for i in range(k//2-1)]
 todo=[v]
 while todo:
  z=todo.pop()
  for bit in sorted(basis,reverse=True):
   if z>>bit&1:z^=basis[bit]
  if not z:continue
  basis[z.bit_length()-1]=z
  for g in generators:
   zz=z
   for a,b in zip(g[::2],g[1::2]):
    if (z>>a^z>>b)&1:zz^=1<<a|1<<b
   todo.append(zz)
def signed_witness(k,a):
 f=qpoly(k,a)
 for p in P:
  ff=factor_mod(f,p)
  if not ff:continue
  M=lcm(*(h.degree() for h in ff))
  w=sum(h.degree() for h in ff if M//h.degree()%2 and pow(int(h[0])*(-1)**h.degree(),(p-1)//2,p)==p-1)
  if 0<w<k and w%2==(1 if k==3 else 0):return p,w
 raise ValueError((k,a))
def folded_leg(k):
 # Q((T+1)/2) up to scalar equals Legendre P_k(T); parity gives degree floor(k/2) in T².
 f=qpoly(k,0);Y=fmpz_poly([1,1]);r=sum((int(f[j])*2**(k-j)*Y**j for j in range(k+1)),fmpz_poly([]))
 a=[int(r[i]) for i in range(k%2,k+1,2)];g=gcd(*a)
 return fmpz_poly([v//g for v in a])
def pair_group(k):
 f=folded_leg(k);m=k//2;ws=[0,0,0,0]
 for p in P:
  ff=factor_mod(f,p)
  if not ff:continue
  ds=[h.degree() for h in ff];M=lcm(*ds)
  w=sum(d for h,d in zip(ff,ds) if M//d%2 and pow((-1)**d*int(h[0]),(p-1)//2,p)==p-1)
  for i,test in enumerate([ds==[m],m-1 in ds,ds.count(2)==1 and all(d==2 or d%2 for d in ds),w%2 and (m==1 or w<m)]):
   if test and ws[i]==0:ws[i]=p
  if ws[0] and ws[3] and (m<3 or ws[1] and ws[2]):return ws
 raise ValueError(('pair group',k,ws))
if __name__=='__main__':
 for k,a in [(3,4),(3,70),(4,6),(10,6)]:
  print('Exceptional group flip',k,a,*signed_witness(k,a))
 for k in range(3,13):
  f=qpoly(k,0);base={};cert=[]
  ws=pair_group(k)
  for p in P:
   v=one_vector(f,k,p)
   if v is None:continue
   old=len(base);closure(v,base,k)
   if old<len(base):cert.append(p)
   if len(base)==k:break
  assert len(base)==k
  print('Legendre lift',k,'block-witnesses',ws,'kernel rank',len(base),'inertia-free primes',cert)
