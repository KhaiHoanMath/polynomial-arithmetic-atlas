"""Inertia and signed actions for Lommel order one."""
from verify_half import primes
from math import gcd
from bisect import bisect_right, bisect_left
ps=primes(250000)
def longcycles(m,e):
  n=2*m+e
  # h=q−m−e−1
  q=ps[bisect_right(ps,m+e+1)]
  h=q-m-e-1
  P=False
  for p in ps[bisect_right(ps,(8*m+3*(e+1))//9):bisect_left(ps,m)]:
    s=m-p
    a=p-2*s-e-1;b=p-a
    if a*3>2*m and b>3*h and s>0 and p>2*s+e:
      P=True;break
  if not P or 4*h>=m:return False
  if e:
    J=ps[bisect_right(ps,m+e+3):bisect_right(ps,n)]
    return any(gcd(n+1-u,6)==1 and n+1-u>=5 for u in J)
  return any(2*(3*u-n-1)>u and m-u>=2 and gcd(n+1-2*u,6)==1 for u in ps[bisect_right(ps,4*m//5):bisect_left(ps,m)])
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Do not use -O.')
 for e in range(2):
    for m in range(157,120000):
        assert longcycles(m,e),(m,e)
 print('All order-one prime intervals passed.')
