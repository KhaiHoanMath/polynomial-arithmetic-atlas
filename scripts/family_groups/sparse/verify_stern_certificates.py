"""Pure-Python replay of exact Stern seed certificates; no CAS dependency."""
from pathlib import Path
from functools import lru_cache
import json,math

def trim(a):
 a=list(a)
 while a and a[-1]==0:a.pop()
 return a

def add(a,b,q):return trim([((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%q for i in range(max(len(a),len(b)))])
def neg(a,q):return [(-x)%q for x in a]
def mul(a,b,q):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%q
 return trim(c)
def rem(a,b,q):
 a=trim([x%q for x in a]);b=trim([x%q for x in b]);inv=pow(b[-1],-1,q)
 while len(a)>=len(b):
  c=a[-1]*inv%q;j=len(a)-len(b)
  for i,x in enumerate(b):a[i+j]=(a[i+j]-c*x)%q
  a=trim(a)
 return a
def powmod(a,e,f,q):
 r=[1];a=rem(a,f,q)
 while e:
  if e&1:r=rem(mul(r,a,q),f,q)
  a=rem(mul(a,a,q),f,q);e//=2
 return r
def prime(n):
 if n<2:return False
 if n%2==0:return n==2
 return all(n%k for k in range(3,math.isqrt(n)+1,2))
def pfactors(n):
 out=[]
 for p in range(2,math.isqrt(n)+2):
  if n%p==0:
   out.append(p)
   while n%p==0:n//=p
 if n>1:out.append(n)
 return out
def determinant_bareiss(a):
 a=[row[:] for row in a];n=len(a);den=1;sgn=1
 for k in range(n-1):
  if a[k][k]==0:
   j=next((j for j in range(k+1,n) if a[j][k]),None)
   if j is None:return 0
   a[k],a[j]=a[j],a[k];sgn=-sgn
  pivot=a[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    v=a[i][j]*pivot-a[i][k]*a[k][j]
    assert v%den==0;a[i][j]=v//den
  for i in range(k+1,n):a[i][k]=0
  den=pivot
 return sgn*a[-1][-1]
def discriminant(f):
 n=len(f)-1;g=[i*f[i] for i in range(1,n+1)];fd=f[::-1];gd=g[::-1];size=2*n-1;mat=[]
 for j in range(n-1):mat.append([0]*j+fd+[0]*(size-j-len(fd)))
 for j in range(n):mat.append([0]*j+gd+[0]*(size-j-len(gd)))
 return (-1)**(n*(n-1)//2)*determinant_bareiss(mat)

@lru_cache(None)
def stern(n):
 if n<2:return (n,)
 if n%2==0:
  f=stern(n//2);a=[0]*(2*len(f)-1)
  for i,c in enumerate(f):a[2*i]=c
  return tuple(a)
 f=stern(n//2);g=stern(n//2+1);a=[0]*max(2*len(f),2*len(g)-1)
 for i,c in enumerate(f):a[2*i+1]+=c
 for i,c in enumerate(g):a[2*i]+=c
 return tuple(trim(a))

def gcdmod(a,b,q):
 while b:a,b=b,rem(a,b,q)
 return [(c*pow(a[-1],-1,q))%q for c in a]

def integer_product(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)

a=json.loads(Path(__file__).with_name('stern_seed_certificates.json').read_text());seeds={s['seed']:s for s in a['seeds']};records={}
factor_count=0
assert stern(1)==(1,) and stern(3)==(1,1) and stern(5)==(1,1,1)
reciprocal_primes={7:2,9:3,11:2,13:2,15:3,17:2,31:7}
for s in seeds.values():
 b=s['seed'];fc=s['coefficients']
 assert s['degree']==len(fc)-1 and fc[-1]==1 and fc[0]==1
 assert list(stern(b))==(integer_product([1,1,1,1,1],fc) if b==17 else fc)
 q=reciprocal_primes[b];assert gcdmod(fc,fc[::-1],q)==[1]
 assert discriminant(s['coefficients'])==s['discriminant']
 assert s['discriminant']%4==1 and s['discriminant'] not in [-1,-3]
 fac=s['discriminant_factorization'];prod=1
 for pp,e in fac.items():
  p=int(pp);assert p==-1 or prime(p);assert e==1;prod*=p**e
 assert prod==s['discriminant']
for rec in a['finite_field_records']:
 b=rec['seed'];q=rec['prime'];assert prime(q) and seeds[b]['discriminant']%q
 assert (b,q) not in records
 prod=[1]
 for fac in rec['factors']:
  g=fac['coefficients'];n=fac['degree'];assert len(g)==n+1 and g[-1]==1
  cert=fac['rabin'];assert powmod([0,1],q**n,g,q)==rem([0,1],g,q)==cert['final_remainder']
  assert sorted(t['ell'] for t in cert['tests'])==pfactors(n)
  for t in cert['tests']:
   rr=add(powmod([0,1],q**(n//t['ell']),g,q),[0,q-1],q)
   assert rr==t['remainder']
   assert add(mul(t['bezout_f'],g,q),mul(t['bezout_remainder'],rr,q),q)==[1]
  prod=mul(prod,g,q);factor_count+=1
 assert prod==[x%q for x in seeds[b]['coefficients']]
 assert rec['cycle_type']==sorted(f['degree'] for f in rec['factors'])
 records[b,q]=rec
for b,s in seeds.items():
 n=s['degree'];assert records[b,s['irreducible_prime']]['cycle_type']==[n]
 c=s['base_group_certificate']
 if c['kind']=='cubic_discriminant':assert n==3 and s['discriminant']<0
 elif c['kind']=='two_prime_cycles':
  assert records[b,c['prime']]['cycle_type']==[2,n-2] and prime(n-2) and n-2>n/2
 else:
  assert records[b,c['primitive']]['cycle_type']==[1,n-1]
  ty=records[b,c['transposition']]['cycle_type'];assert ty.count(2)==1 and all(d%2 for d in ty if d!=2)
 assert sorted(t['radical_prime'] for t in s['odd_kernel_certificates'])==[p for p in pfactors(n) if p%2]
 for ker in [s['kernel2']]+s['odd_kernel_certificates']:
  p=ker['radical_prime'];q=ker['test_prime'];rec=records[b,q];assert prime(p) and q%p==1
  assert len(rec['factors'])==len(ker['cycles'])
  z=ker['zeta'];assert pow(z,p,q)==1 and z!=1
  rho=math.lcm(*(f['degree'] for f in rec['factors']));assert rho==ker['base_order'];vec=[]
  for fac,cy in zip(rec['factors'],ker['cycles']):
   l=fac['degree'];norm=(-1)**l*fac['coefficients'][0]%q;res=pow(norm,(q-1)//p,q)
   assert cy['norm']==norm and cy['residue']==res and pow(z,cy['log'],q)==res
   v=cy['log']*(rho//l)%p;assert v==cy['coordinate'];vec.extend([v]*l)
  assert len(vec)==n and vec==ker['nonconstant_vector'] and len(set(vec))>1
result={'seeds':len(seeds),'stern_recurrence_and_reciprocal_gcds':True,'fundamental_discriminants':True,'finite_field_factorizations':len(records),'irreducible_factors_certified':factor_count,'nonconstant_kernel_witnesses':sum(1+len(s['odd_kernel_certificates']) for s in seeds.values()),'all_checks_passed':True,'verification':'pure Python integer and finite-field arithmetic; no CAS'}
Path(__file__).with_name('stern_certificate_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
