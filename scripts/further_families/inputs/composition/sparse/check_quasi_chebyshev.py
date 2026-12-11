"""Independent exact diagnostics for the integer quasi-Chebyshev theorem.

Recurrences, Laurent identities, and trace-cyclotomic products are rebuilt
here independently of the proof text. These are diagnostics, not inputs to
the uniform proof.
"""
import json
from functools import lru_cache
from pathlib import Path
import sympy as s

y, z, a, x = s.symbols('y z a x')

@lru_cache(None)
def family(kind, n):
    if n == 0: return s.Integer(2 if kind == 'D' else 1)
    if n == 1:
        return {'D': y, 'E': y, 'V': y-1, 'W': y+1}[kind]
    return s.expand(y*family(kind, n-1)-family(kind, n-2))

@lru_cache(None)
def psi(h):
    assert h >= 3
    f = s.Poly(s.cyclotomic_poly(h,z),z)
    m = f.degree()//2
    return s.expand(f.nth(m)+sum(f.nth(m+j)*family('D',j)
                                for j in range(1,m+1)))

def prod(values):
    return s.expand(s.prod(values))

def products(n):
    return {
      'A': prod(psi(h) for h in s.divisors(4*n) if (2*n)%h),
      'B': prod(psi(h) for h in s.divisors(2*n+2) if h>2),
      'C': prod(psi(h) for h in s.divisors(2*n+1) if h>1),
      'Ct': prod(psi(2*h) for h in s.divisors(2*n+1) if h>1),
      'J': prod(psi(h) for h in s.divisors(2*n) if h>2),
      'K': prod(psi(h) for h in s.divisors(2*n-1) if h>1),
      'Kt': prod(psi(2*h) for h in s.divisors(2*n-1) if h>1)
    }

def q(kind,n,param):
    return s.Poly(family(kind,n)-param*family(kind,n-1),y)

def L(kind,n,param):
    if kind=='D' and n%3==0 and abs(param)==2:
        return y-(1 if param==2 else -1)
    if kind=='V' and n%3==1 and param==-2: return y+1
    if kind=='W' and n%3==1 and param==2: return y-1
    return s.Integer(1)

def run():
    counts={'symbolic_laurent_identities':0,'cyclotomic_tables':0,
            'integer_parameter_residuals':0,'even_D_power_residuals':0}
    for n in range(1,17):
        for kind,N,sign,prefactor in [
                ('D',2*n,1,1),('E',2*n+2,-1,z*z-1),
                ('V',2*n+1,1,z+1),('W',2*n+1,-1,z-1)]:
            f=z**(N-1)*(z-a)+sign*(1-a*z)
            lhs=z**n*prefactor*q(kind,n,a).as_expr().subs(y,z+1/z)
            assert s.cancel(lhs-f)==0,(kind,n)
            counts['symbolic_laurent_identities']+=1
        P=products(n)
        table={
          'D':{0:P['A'],1:(y-2)*P['K'],-1:(y+2)*P['Kt']},
          'E':{0:P['B'],1:P['Ct'],-1:P['C']},
          'V':{0:P['Ct'],1:(y-2)*P['J'],-1:P['A']},
          'W':{0:P['C'],1:P['A'],-1:(y+2)*P['J']}}
        for kind,row in table.items():
            for param,rhs in row.items():
                assert s.expand(q(kind,n,param).as_expr()-rhs)==0,(kind,n,param)
                assert s.gcd(q(kind,n,param),q(kind,n,param).diff()).degree()==0
                counts['cyclotomic_tables']+=1
    for n in range(1,26):
        for param in [-8,-5,-3,-2,2,3,5,8]:
            for kind in ['D','E','V','W']:
                Q=q(kind,n,param)
                R=s.exquo(Q,s.Poly(L(kind,n,param),y))
                assert R.degree()==0 or R.is_irreducible,(kind,n,param)
                assert s.gcd(Q,Q.diff()).degree()==0,(kind,n,param,'simple')
                counts['integer_parameter_residuals']+=1
    for n in [2,4,6,8]:
        for param in [-3,-2,2,3]:
            R=s.exquo(q('D',n,param),s.Poly(L('D',n,param),y))
            assert abs(R.nth(0))==2
            for u in range(1,7):
                Ru=s.Poly(R.as_expr().subs(y,x**u),x)
                assert Ru.is_irreducible,(n,param,u)
                counts['even_D_power_residuals']+=1
    result={'status':'passed',**counts}
    out=Path(__file__).with_suffix('.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(out.read_text())

if __name__=='__main__': run()
