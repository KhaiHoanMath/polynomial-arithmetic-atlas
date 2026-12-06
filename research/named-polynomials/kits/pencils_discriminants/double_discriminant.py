import json, sys, math
from flint import fmpz_mpoly_ctx
def check(n,k):
 c=fmpz_mpoly_ctx.get(['x']+['a'+str(i) for i in range(n+1)],ordering='degrevlex')
 x,*a=c.gens()
 f=sum(t*x**j for j,t in enumerate(a))
 d1=f.discriminant('x')
 d2=d1.discriminant('a'+str(k))
 N=n-1 if k in (0,n) else n
 true=int(d2.content())
 pred=2**(4*((n-1)//2)) if k in (0,n) else 4**(n-(k%2==0)-((n-k)%2==0))*math.gcd(k**k,(n-k)**(n-k))**2
 print(n,k,N,true,pred,len(d2),true==pred,flush=True)
 assert true==pred
for n in range(2,7):
 for k in range((n//2)+1): check(n,k)
