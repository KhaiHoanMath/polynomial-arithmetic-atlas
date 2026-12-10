from itertools import product
from math import gcd,isqrt,prod
from collections import Counter
def squares(n):
    return isqrt(n)**2==n
P=[2,3,5]; B=[prod(p**v for p,v in zip(P,u)) for u in product([0,1],repeat=3)]
def test():
  V=[()]
  for j in range(4):
     L=[]
     for U in V:
       for a in B:
        if any((j-i)%gcd(a,b)!=0 for i,b in enumerate(U)):continue
        if a in U[-2:]:continue
        L.append(U+(a,))
     V=L
     for q in [64,9,25,49,121]:
        W={a:{a*i*i%q for i in range(q)} for a in B}
        V=[U for U in V if any(all((x+i)%q in W[a] for i,a in enumerate(U)) for x in W[U[0]])]
     print(j+1,len(V))
  V=[u for u in V if squares(30*prod(u))]
  print(len(V),V[:20])
  assert set(V)=={(5,1,2,3),(2,3,1,5)}
if __name__=='__main__':test()
