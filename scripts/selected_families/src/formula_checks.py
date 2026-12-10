"""Independent exact checks of displayed formulas and the group utility.
This is a consistency check, complementary to the proof certificates.
"""
from flint import fmpz_poly, fmpq_poly, fmpq
from math import comb
from fractions import Fraction
from groups import signed,square,windmill,perron,mignotte,second

x=fmpz_poly([0,1])
for n in range(4,101):
    eps=n%2
    A=(n-1)//(1+eps)
    B=(n+1)//(1+eps)
    W=x**n*(A*x-B)+B*x-A
    divisor=(x-1)**3*(x+1)**eps
    f,rem=divmod(W,divisor)
    assert rem==0
    U,V=int(f(1)),int(f(-1))
    assert U==n*A*B//6
    assert V==(n//2 if not eps else A*B//2)
    m=n//2-1
    R=sum((-1)**(m-i)*(n-1-2*m+2*i)*comb(n-1-m+i,m-i)*(x+2)**i for i in range(m+1))
    R,rem=divmod(R,fmpz_poly([1+eps]))
    assert rem==0
    d=Fraction((n*A*B)**m,A*U*V)
    assert d.denominator==1 and int(R.discriminant())==d.numerator,(n,d)
    assert int(f.discriminant())==int(R(2)*R(-2))*int(R.discriminant())**2,n
    for kind,N in [('gutkin',Fraction((-1)**m*U*V)),('gegenbauer',Fraction(V,A))]:
        z=signed(n,kind)
        a=Fraction(z['norm_square_class_representative'],N)
        assert a>0 and square(a.numerator) and square(a.denominator)
        b=Fraction(z['discriminant_square_class_representative'],d)
        assert b>0 and square(b.numerator) and square(b.denominator)

for n in range(4,81):
    d=n-3;A=comb(n-1,2);C=n*A
    f=sum(comb(2+j,j)*x**(d-j) for j in range(d+1))
    disc=int(f.discriminant())
    assert disc==(-1)**(d*(d-1)//2)*3*C**(d-1)//A,n
    if n!=7:
        assert second(n)['group'].startswith('A')==square(disc),n

for n in range(4,100000):
    m=n//2-1;l=n//2
    A=(n-1)//(1+n%2);B=(n+1)//(1+n%2)
    delta=(3*B if m%2 else 3*n*A) if n%2 else (6*A*l if m%2 else 3*B)
    r=n%4
    if r==0:c=square(n) and (n-1)%3==0 and square((n-1)//3)
    elif r==1:c=(n+1)%6==0 and square((n+1)//6)
    elif r==2:c=(n+1)%3==0 and square((n+1)//3)
    else:c=n%3==0 and square(n//3) and square((n-1)//2)
    assert square(delta)==c,n

assert signed(10,'gutkin')['order']==48
assert signed(15,'gegenbauer')['order']==23040
assert windmill(10,2499980317)['group']=='A_10'
assert perron(17,17*16)['group']=='S_17'
assert perron(3,-3)['group']=='A_3'
assert perron(2,3,-1)['group']=='S_2'
assert mignotte(17,0)['order']==272
assert second(244)['group']=='A_241'
print('Exact discriminants, norm classes, square-class table and utility examples passed.')
