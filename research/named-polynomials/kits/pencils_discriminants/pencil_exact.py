import sys
import flint
from flint import fmpq_mpoly_ctx, fmpz_mpoly_ctx, fmpz_poly, fmpq, fmpz
from math import gcd
def normcert(d, show=False):
 q=d-1; L=(3*q-1)//2
 c=fmpz_mpoly_ctx.get(['x','h','y'],ordering='lex')
 x,h,y=c.gens()
 F=x**d+h*(y+sum(x**j for j in range(1,d)))
 U=F.discriminant('x')//(h**q)
 c2=fmpq_mpoly_ctx.get(['a','b'],ordering='lex')
 a,b=c2.gens()
 power={0:[c2.constant(1)]}
 for i in range(1,q+1):
  arr=power[i-1]; nxt=[c2.constant(0) for _ in range(len(arr)+2)]
  for j,co in enumerate(arr):
   nxt[j]+=co; nxt[j+1]+=co*a; nxt[j+2]+=co*b
  power[i]=nxt
 us=[c2.constant(0) for _ in range(2*L+1)]
 for (px,ph,py),cc in U.to_dict().items():
  for j,co in enumerate(power[ph]): us[j+py]+=cc*co
 u0=us[0].to_dict()[(0,0)]
 us=[p/u0 for p in us]
 z=[c2.constant(1)]
 for j in range(1,L+1):
  z.append((us[j]-sum((z[k]*z[j-k] for k in range(1,j)),c2.constant(0)))/2)
 eq=[us[j]-sum((z[k]*z[j-k] for k in range(j-L,L+1)),c2.constant(0)) for j in range(L+1,2*L+1)]
 print('d',d,'sqrtdegree',L,'constraints',len(eq),flush=True)
 if hasattr(eq[0],'numer'):
  print('!',eq[0].numer(),flush=True)
 c3=fmpz_mpoly_ctx.get(['a','b'],ordering='lex')
 eqz=[]
 for p in eq:
  dd=p.to_dict()
  den=1
  for v in dd.values(): den=(den*int(v.q))//gcd(den,int(v.q))
  e=c3.from_dict({mon:int(v.p)*(den//int(v.q)) for mon,v in dd.items()})
  eqz.append(e//e.content())
 resg=None
 for i in range(1,len(eqz)):
  res=eqz[0].resultant(eqz[i],'b')
  if res: res=res//res.content()
  dd=res.to_dict()
  deg=max((t[0] for t in dd),default=-1)
  if deg<0: continue
  P=fmpz_poly([dd.get((j,0),0) for j in range(deg+1)])
  resg=P if resg is None else resg.gcd(P)
  if show: print(i,deg,resg.degree(),resg if resg.degree()<5 else '',flush=True)
  if resg.degree()==0:
   print('UNIT certificate i=',i,'eliminant_degree',deg,'equations',L+1,L+1+i,flush=True)
   return True
 print('remaining',resg,flush=True)
 return False
if __name__=='__main__':
 for d in [int(j) for j in sys.argv[1:]]:
  assert normcert(d,True)
