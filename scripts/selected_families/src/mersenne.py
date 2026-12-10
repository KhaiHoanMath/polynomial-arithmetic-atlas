"""Exact final comparison for the two-block Mersenne case."""
from fractions import Fraction as F
from gutkin import lo,hi
n=8191;A=4095;D=n-3;a=13
assert A==3**2*5*7*13
S=sum(hi(p)/F(p-1) for p in [3,5,7,13])
low=((F(D,2)-1)*lo(n)-2*hi(A)-2*(n-1)*S
     +(D*(a-3)-2*(a-2))*lo(2)-D*hi(D//2))/D
assert low>F('.134')
margin=F('.297')*11-2*hi(2)-F('.015')-F('2.01')*F('.812')
assert margin>F('.23')
print('Mersenne two-block comparison at 8191 exceeds 0.134, and the infinite-range margin exceeds 0.23.')
