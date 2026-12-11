from fractions import Fraction as F

def add(a,b):
    q=[F(0)]*max(len(a),len(b))
    for i,v in enumerate(a): q[i]+=v
    for i,v in enumerate(b): q[i]+=v
    while len(q)>1 and q[-1]==0:q.pop()
    return q

def mul(a,b):
    q=[F(0)]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):q[i+j]+=u*v
    return q

# Coefficients in W, in ascending order.
c=[F(1,10),F(1,10),F(4,3),F(1,10),F(6,5)]
b=[F(-192,5),F(-48,5),F(0),F(4,5),F(1)]
lam=[[-u*v,u] for u,v in zip(c,b)]
S=[F(0)]
for l in lam:S=add(S,l)
Q=[F(0)]
for i in range(5):
    for j in range(i+2,5):Q=add(Q,mul(lam[i],lam[j]))
C=mul(mul(lam[0],lam[2]),lam[4])

# q6=Y^3-S*Y^2+Q*Y-C, Y=X^2, by path matchings.
# Claimed factorization is (Y-W)*(Y^2-A*Y+B).
A=[F(88,25),F(11,6)]
B=[F(-768,125),F(748,125),F(4,25)]
W=[F(0),F(1)]
assert S==add(A,W)
assert Q==add(B,mul(A,W))
assert C==mul(B,W)
print('Exact independent matching-coefficient verification passed.')
