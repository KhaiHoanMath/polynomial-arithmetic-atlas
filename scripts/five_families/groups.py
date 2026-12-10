"""Apply the classification in the five Atlas families.

This convenience program is separate from the proofs. It requires
python-flint for its exact operations. Use --help for input formats.
The pencil command supports coefficients in Q and Q(i) via two lists.
"""
import argparse
from fractions import Fraction
from flint import fmpz, fmpz_poly
from math import comb,isqrt,factorial

def require(b,msg):
    if not b: raise ValueError(msg)

def square(a):
    return a>=0 and isqrt(a)**2==a

def odd_square(a):
    return a%2==1 and square(a)

def truncation(n,d):
    require(1<=d<=15 and n>=d+2,"Use 1 <= d <= 15 and n >= d+2.")
    return {(4,7):"Dihedral of order 8",
            (6,8):"PGL(2,5) on six points", (6,10):"PGL(2,5) on six points",
            (12,16):"A_12"}.get((d,n),f"S_{d}")

def cesaro(n):
    require(n>=1,"The degree must be positive.")
    if n==6:return "PGL(2,5) on six points"
    if n==1:return "Trivial"
    return f"A_{n}" if odd_square((n+2)//2) else f"S_{n}"

def windmill(n,p):
    require(n>=2 and p>=3 and p%2 and fmpz(p).is_prime(),"Use n >= 2 and an odd prime p.")
    wild=(n-1)%p==0
    if (not wild and n%8==2) or (wild and n%8==1):
        t=p*n**n+(n-1)**(n-1)
        if square(t//p if wild else t):return f"A_{n}"
    return f"S_{n}"

def eulerian(n,derangement=False):
    require(n>=(2 if derangement else 3),"Check the lower index bound.")
    N=n-int(derangement)
    m=(N-1)//2
    factors=("T " if derangement else "")+("(1+T)" if N%2==0 else "")
    return dict(remove=factors.strip() or "1", degree=2*m,
                group=f"C2^{m} semidirect S_{m}" if m else "Trivial (constant residual)")

def pencil(d,real,imaginary):
    require(d>=3,"Use d >= 3.")
    H=[(a,b) for a,b in zip_pad(real,imaginary)]
    while H and H[-1]==(0,0):H.pop()
    require(H,"The coefficient H must be nonzero.")
    if (d,H)==(3,[(0,0),(1,0)]):return "(X+Y)(X^2+Y)",'C2','C2'
    if (d,H)==(4,[(0,0),(6,0)]):return "Irreducible",'A_4','S_4'
    if (d,H)==(3,[(3,0)]):return "Irreducible",'C3','S_3'
    if d==4 and len(H)==1 and H[0][0]==2 and abs(H[0][1])==2:
        return "Irreducible","Dihedral of order 8","Dihedral of order 8"
    return "Irreducible",f"S_{d}",f"S_{d}"

def zip_pad(a,b):
    length=max(len(a),len(b))
    return zip(a+[0]*(length-len(a)), b+[0]*(length-len(b)))

def lommel(n,a):
    a=Fraction(a)
    require(n>=2 and a in [Fraction(1,2),1,Fraction(3,2)],"Use n >= 2 and a = 1/2, 1 or 3/2.")
    m,e=divmod(n,2)
    if a==1:
        co=[(-1)**i*comb(m+i+e,2*i+e)**2*factorial(2*i+e) for i in range(m+1)]
        A=factorial(n)
    else:
        N=n+int(a>1)
        b=1
        co=[]
        for j in range(N+1):
            if j%2==e and j<=2*m+e:co.append((-1)**(j//2)*b)
            if j<N:b=b*(N-j)*(N+j+1)//(2*j+2)
        A=b*co[0]
    f=fmpz_poly(co)
    D,r=divmod((-1)**(m*(m-1)//2)*int(f.resultant(f.derivative())),co[-1])
    assert r==0 and D>0 and not square(A)
    sd=square(D)
    sa=square(A*D)
    perm=f"A_{m}" if sd else f"S_{m}"
    if sa:
        group=f"Subgroup of C2^{m} semidirect S_{m} with (-1)^(number of flips) = sign(permutation)"
    else: group=f"C2^{m} semidirect {perm}"
    return dict(remove="X" if e else "1",degree=2*m,squares=perm,group=group,
                disc_is_square=sd,product_times_disc_is_square=sa)

def parse_coeff(x):
    return [Fraction(y) for y in x.split(',')]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    actions=ap.add_subparsers(dest='cmd',required=True)
    for key,params in [('truncation','n d'),('cesaro','n'),('eulerian','n'),
                       ('derangement','n'),('windmill','n p'),('lommel','n a')]:
        cmd=actions.add_parser(key)
        for name in params.split():
            cmd.add_argument(name,type=Fraction if name=='a' else int)
    cmd=actions.add_parser('pencil')
    cmd.add_argument('d',type=int)
    cmd.add_argument('real',type=parse_coeff,help='Real parts of H, comma-separated in ascending degree')
    cmd.add_argument('--imaginary',type=parse_coeff,default=[0],help='Imaginary parts of H in the same order')
    args=vars(ap.parse_args())
    op=args.pop('cmd')
    try:
        if op=='pencil':
            fact,g,a=pencil(**args)
            print(fact)
            print("Geometric group",g)
            print("Arithmetic group over Q(Y) or Q(i)(Y) as appropriate",a)
            return
        if op=='derangement':result=eulerian(**args,derangement=True)
        else:result=globals()[op](**args)
        if isinstance(result,dict):
            for k,v in result.items():print(k.replace('_',' '),v)
        else:print("Irreducible, group",result)
    except ValueError as e:ap.error(str(e))
if __name__=='__main__':main()
