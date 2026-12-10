import math
pr=[2,3,5,7,11]
def smooth(m):
 for p in pr:
  while not m%p:m//=p
 return m==1
def pell(d):
 x,a,y,b,s,t=1,0,0,1,0,1
 u=math.isqrt(d)
 while True:
  q=(u+s)//t
  x,a=q*x+a,x
  y,b=q*y+b,y
  if x*x-d*y*y==1:return x,y
  s=q*t-s
  t=(d-s*s)//t
def go(J):
 v=[]
 for mask in range(1,32):
  d=math.prod(p for i,p in enumerate(pr) if mask>>i&1)
  x,y=pell(d)
  if not smooth(y):continue
  a,b=1,0
  for j in range(1,J+1):
   a,b=a*x+b*y*d,a*y+b*x
   if smooth(b) and a%2:
    v.append(((a-1)//2,d,j))
 return sorted(v)
v=go(40)
print(len(v),[l for l,d,j in v if l>=500])
