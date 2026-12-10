"""Independent rational endpoint checks for estimates in the Lommel chapters.

The derivative and monotonicity arguments are in the text. Bounds for logarithms
use 24 terms of the atanh series on [1,2], plus the geometric remainder.
"""
from fractions import Fraction as Q

def unit_log(x):
    assert 1<=x<=2
    t=Q(x-1,x+1)
    y=sum(2*t**j/j for j in range(1,48,2))
    return y,y+2*t**49/(49*(1-t*t))

L,U=unit_log(Q(2))

def logbounds(x):
    x=Q(x); i=0
    assert x>=1
    while x>=2:
        x/=2; i+=1
    a,b=unit_log(x)
    return a+i*L,b+i*U

def lo(x):return logbounds(x)[0]
def hi(x):return logbounds(x)[1]

def half():
    assert lo(3000)>8 and lo(128)>Q('4.8') and 3072*L>2048
    # Prime bounds, psi at 1000 (and the weaker version at 620 in order 1).
    for x,sqrt_down,cubert_down,upper in [(1000,31,10,'1.3'),(620,24,8,'1.5')]:
        assert sqrt_down**2<=x and cubert_down**3<=x and lo(x)>3*Q(1,2)
        assert 1+1/(2*lo(x))+Q(3,2*sqrt_down)+Q(3,2)*hi(x)/L/cubert_down**2<Q(upper)
    assert Q('1.256')*Q('3.002')<Q('3.78')
    assert 3*(1-Q(1,16))>Q('2.8')
    assert 1+Q(1,16)<Q('1.063')
    # (2 K + 1) log(K+1) - 2K log K <= log K + 2 + 1/K.
    assert hi(1000)+2+Q(1,1000)<10
    assert 2*lo(Q(10,7))-Q('.01')>Q('.70')
    y=Q('4.19')
    assert lo(Q(200,3))>y and 2*y+Q('.787')-Q('5.73')*(1+y/8)>Q('.43')
    # K below 1000. Check each K; monotonicity in U follows by differentiation.
    V=2048
    for K in range(2,1000,2):
        assert Q(2*K+1,K)*hi(K+1)<15
        assert Q(31,K)*hi(2*K*V)+Q('1.3')*(3+Q('1.5')*V/Q('4.8'))+30<V//2-18
    assert Q(31,2*V)+Q('1.3')*Q('1.5')/Q('4.8')<Q(1,2)
    print("Half-integral estimates passed.")

def one():
    # The two large-k comparisons
    assert Q('3.78')*(1+hi(Q(100,3))/8)<Q('5.5')
    assert Q('7.6')*U<Q('5.5') and lo(100)+1-Q(1,1000)>Q('5.5')
    assert lo(3)-Q('.694')+1-Q(1,1000)>Q('1.39')
    assert 8+Q('1.39')-2*Q('3.78')>Q('1.063')*Q('4.001')-Q('2.8')
    assert (1-Q('7.68')/8)*2000>1
    # Large n estimates. In this check D exceeds 2^200 and N < 5D.
    assert 224*L>155 and Q(2**224,201)>2**200
    assert U+Q(1,2**223)<Q('.694')
    assert Q(2*4002*155**2,1)/L<2**223//10
    assert Q(6*155,4*155-1)<Q('1.6')
    assert Q('7.5')+hi(3)<9
    assert 16*hi(17)+4*hi(15*2**200)/2**200<Q('46.5')
    assert 93+8*(hi(Q(17*201,8))+1)<150
    # exp(r/(8D)) < 2; exp(10)>2^14
    assert Q(2**200+44,8*2**200)<L and 14*U<10
    assert Q(2*17*201,8*2**14)<Q(1,2)
    # coefficient growth: log(N) <= U and z<=n*exp(h/2)
    assert 44*(2*155+hi(18))+155<2**223//201
    assert 93+hi(18)+1<100
    assert -2*155+226+4*hi(4*1000*155)<-30
    print("Order-one estimates passed.")

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use assertions.')
    half(); one()
