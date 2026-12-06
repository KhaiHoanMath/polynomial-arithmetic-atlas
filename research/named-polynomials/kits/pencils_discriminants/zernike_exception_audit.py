"""Independent proof check for the exceptional Zernike group certificates."""
from math import comb, gcd, isqrt,lcm
from fractions import Fraction
from collections import Counter
from flint import fmpz_poly,nmod_poly
from pathlib import Path
import re,sys
P=fmpz_poly([0,1])
def q(k,a):
    return sum((comb(k,j)*comb(k+a,k-j)*(P-1)**(k-j)*P**j for j in range(k+1)),fmpz_poly())
def factors(f,p):
    G=nmod_poly([int(t) for t in f],p)
    assert G.degree()==f.degree() and G[0]!=0
    _,data=G.factor()
    assert all(e==1 for g,e in data)
    return [g for g,e in data]
def signed_degree(g):
    p=g.modulus()
    T=nmod_poly([0,1],p)
    _,L=g(T**2).factor()
    lengths=sorted((h.degree(),e) for h,e in L)
    assert lengths in [[(2*g.degree(),1)],[(g.degree(),1)]*2]
    return len(lengths)==1
def weights(f,p):
    ls=factors(f,p);M=lcm(*(g.degree() for g in ls))
    return sum(g.degree() for g in ls if (M//g.degree())%2 and signed_degree(g))
def orbit_descriptor(z,k):
    return (int(k%2 and (z>>(k-1))),tuple(sorted(((z>>(2*i))&3).bit_count() for i in range(k//2))))
def descriptor(f,k,p):
    fs=factors(f,p);M=lcm(*(g.degree() for g in fs))
    T=nmod_poly([0,1],p)
    todo=fs.copy(); center=None if k%2 else 0; pairs=[]
    def flag(h): return int(M% (2*h.degree())!=0 and signed_degree(h))
    while todo:
      h=todo.pop(0); d=h.degree(); v=flag(h)
      partner=(-1)**d*h(1-T)
      if h==partner and d==1:
          assert k%2 and center is None and (int(h[0])*2+1)%p==0
          center=v
      elif h==partner:
          assert d%2==0
          pairs.extend([2*v]*(d//2))
      else:
          assert partner in todo
          todo.remove(partner)
          pairs.extend([v+flag(partner)]*d)
    assert center is not None and len(pairs)==k//2
    return center,tuple(sorted(pairs))
def rank(rows):
    pivots={}
    for row in rows:
      while row:
        j=(row & -row).bit_length()-1
        if j not in pivots: pivots[j]=row;break
        row^=pivots[j]
    return len(pivots)
def verify(path):
    data=Path(path).read_text().splitlines()
    for line in data[:4]:
        ks,as_,ps,ws=line.split()[-4:]
        k,a,p,w=map(int,[ks,as_,ps,ws]);F=q(k,a)
        D=int(F.resultant(F.derivative())//F.leading_coefficient())*(-1)**(k*(k-1)//2)
        assert weights(F,p)==w
        if k==3: assert isqrt(D)**2==D and len(F.factor()[1])==1
        else:
          N=Fraction(abs(int(F[0])),int(F.leading_coefficient()))
          nd=N*D
          assert isqrt(nd.numerator)**2==nd.numerator and isqrt(nd.denominator)**2==nd.denominator
          assert isqrt(D)**2!=D
        print(f'({k},{a}): verified signed weight {w} and discriminant relations.')
    for line in data[4:]:
      k=int(re.search(r'Legendre lift (\d+)',line).group(1));m=k//2
      primes=list(map(int,re.search(r'primes \[([^]]+)\]',line).group(1).split(', ')))
      ws=list(map(int,re.search(r'block-witnesses \[([^]]+)\]',line).group(1).split(', ')))
      F=q(k,0)
      leg=sum((int(F[i])*2**(k-i)*(P+1)**i for i in range(k+1)),fmpz_poly())
      assert all(not leg[i] for i in range(1-(k%2),k+1,2))
      H=fmpz_poly([int(leg[i]) for i in range(k%2,k+1,2)])
      assert [g.degree() for g in factors(H,ws[0])]==[m]
      if m>=3:
          assert m-1 in [g.degree() for g in factors(H,ws[1])]
          ds=[g.degree() for g in factors(H,ws[2])]
          assert ds.count(2)==1 and [d for d in ds if d%2==0]==[2]
      w=weights(H,ws[3])
      assert w%2 and (m==1 or w<m)
      types={descriptor(F,k,p) for p in primes}
      orbit_vectors=[z for z in range(1<<k) if orbit_descriptor(z,k) in types]
      got=rank(orbit_vectors)
      assert got==k
      print(f'k={k}: folded W_{m}, kernel rank {got} from {len(orbit_vectors)} distinct vectors.')
if __name__=='__main__':
    verify(sys.argv[1])
