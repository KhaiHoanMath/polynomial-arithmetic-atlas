"""Additional checks for second row equal to three.
Place this file alongside verify_wronskian.py and run with Python 3.9+
without -O. All arithmetic is exact and no dependencies are needed.
"""
from verify_wronskian import (folded, prime, derivative, simple_nonzero,
    xpower, gcd, modulo, add, divrem, mul)
from math import lcm

# n, irreducibility, T, L, K, unit root
certificates = """
3 5 13 13 59 0
4 13 13 7 29 5
5 17 67 7 7 3
6 11 13 13 29 5
7 5 19 23 101 0
8 13 43 11 11 5
9 19 43 37 37 5
10 13 61 47 19 7
11 41 31 13 73 5
12 71 37 19 67 5
13 29 103 11 11 5
14 29 67 53 43 11
15 53 19 47 43 7
16 41 109 47 19 7
17 41 31 37 37 5
18 29 73 31 37 7
19 31 43 103 41 7
20 23 157 71 71 11
21 101 43 163 89 11
22 37 199 47 59 13
23 37 61 59 101 7
24 43 73 61 61 11
25 137 67 61 73 11
26 59 31 67 61 11
27 139 103 43 47 11
28 43 37 89 139 11
29 59 367 31 149 11
30 61 757 41 167 11
31 59 349 193 37 11
32 139 67 131 41 13
33 179 271 131 73 13
34 83 61 53 127 13
35 71 151 83 41 11
36 53 73 127 83 13
37 41 61 79 53 13
38 43 73 89 619 17
39 107 277 97 263 17
40 71 73 193 137 17
41 149 229 97 97 13
42 89 577 293 53 17
43 157 97 277 71 17
44 67 103 101 101 17
45 61 109 59 127 17
46 107 79 83 151 17
47 53 397 269 277 17
48 139 79 307 173 17
49 59 337 61 61 17
50 103 79 61 107 19
51 67 229 251 73 19
52 397 151 197 107 19
53 89 199 509 67 17
54 79 61 173 71 19
55 137 271 257 787 19
56 67 271 103 71 23
57 509 103 197 257 23
58 127 223 281 107 23
59 197 349 439 149 19
60 181 163 89 73 23
61 229 199 311 163 23
62 139 127 71 347 23
63 149 211 163 103 23
64 109 103 307 89 23
65 79 223 67 97 23
66 337 151 263 523 23
67 71 127 443 569 23
68 73 109 71 71 29
69 359 1009 547 109 29
70 229 109 127 367 29
71 173 367 401 79 23
72 139 421 1439 83 29
73 271 433 257 251 29
74 173 331 139 127 29
75 233 163 241 167 29
76 457 79 241 89 29
77 419 151 131 79 29
78 349 367 313 113 29
79 503 199 191 101 29
80 547 601 157 157 29
81 139 967 631 113 29
82 113 193 311 127 29
83 1291 223 661 127 29
84 229 1741 491 103 29
85 239 109 277 223 29
86 107 331 293 193 31
87 167 373 89 103 31
88 107 271 173 149 31
89 193 151 1327 251 29
90 409 229 191 211 31
91 1063 439 131 101 31
92 97 457 107 103 37
93 179 463 233 107 37
94 179 709 107 167 37
95 241 313 257 277 31
96 337 277 179 113 37
97 467 769 151 151 37
98 151 139 839 197 37
99 281 139 113 103 37
100 269 409 349 349 37
101 157 181 179 197 37
102 149 499 367 173 37
103 149 139 127 137 37
104 347 727 829 113 37
105 317 631 271 113 37
106 479 487 1439 491 37
107 113 313 163 281 37
108 857 577 269 131 37
109 991 433 827 151 37
110 151 379 967 127 41
111 257 499 149 271 41
112 139 331 241 179 41
113 397 727 487 487 37
114 1021 211 337 151 41
115 991 151 751 149 41
116 313 571 461 127 41
117 283 139 211 149 41
118 251 157 227 197 41
119 1291 211 317 571 41
120 439 757 269 229 41
121 977 421 431 157 41
122 491 367 293 151 43
123 1567 907 179 131 43
124 229 157 167 167 43
125 311 337 317 127 41
126 179 163 701 167 43
127 631 181 431 227 43
128 311 313 233 233 47
129 293 709 641 397 47
130 433 211 307 257 47
131 379 271 233 137 43
132 197 307 359 239 47
133 173 241 349 197 47
134 337 157 541 163 47
135 1907 283 2707 227 47
136 409 277 503 317 47
137 337 283 179 179 47
138 811 457 191 283 47
139 331 163 367 269 47
140 751 211 281 167 53
141 587 193 691 157 53
142 491 163 157 331 53
143 317 163 227 199 47
144 373 1063 653 463 53
145 241 439 331 193 53
146 2593 433 151 179 53
147 617 181 431 599 53
148 181 313 379 251 53
149 1861 421 1021 181 53
"""

def check(f,p,criterion):
    """Check I, T, L or K by distinct-degree factorization.

    For speed, compute X^(p^j) by iterating Frobenius as a linear map.
    In the K column only, test the square classes on each component.
    """
    assert prime(p) and p>2
    F = modulo(f,p)
    d = len(F)-1
    assert F[0] and gcd(F, derivative(F),p)==[1]
    x = [0,1]
    xp = xpower(p,F,p)
    columns = [[1]]
    for _ in range(1,d):
        columns.append(divrem(mul(columns[-1],xp),F,p)[1])
    def frobenius(y):
        z = [0]*d
        for i,a in enumerate(y):
            for j,b in enumerate(columns[i]):
                z[j] += a*b
        return modulo(z,p)
    parts = {}
    y = x
    r = F
    for j in range(1,d+1):
        y = frobenius(y)
        g = gcd(r,add(y,x,b=-1),p)
        if len(g)>1:
            assert (len(g)-1)%j==0
            parts[j] = g
            r,rem = divrem(r,g,p)
            assert not rem
        if r==[1]:
            break
    assert r==[1]
    if criterion=='I':
        assert d in parts
    elif criterion=='T':
        assert sum(len(g)-1 for j,g in parts.items() if j%2==0)==2
    elif criterion=='L':
        assert d-1 in parts
    else:
        assert criterion=='K'
        M = lcm(*parts)
        weight = 0
        for j,g in parts.items():
            if (M//j)%2:
                if len(g)==j+1:
                    # One monic irreducible. Its root and the norm of
                    # that root have the same quadratic character.
                    assert g[-1] == 1
                    if pow((-1)**j * g[0], (p-1)//2, p) == p-1:
                        weight += j
                else:
                    factor = gcd(g,add(xpower((p**j-1)//2,g,p),[1]),p)
                    weight += len(factor)-1
        assert weight%2==1 and weight<d

def verify():
    rows = [list(map(int,row.split())) for row in certificates.strip().splitlines()]
    assert [row[0] for row in rows] == list(range(3,150))
    for n,p,t,l,k,u in rows:
        f=folded(n,3)
        for prime_used,criterion in zip((p,t,l,k),'ITLK'):
            check(f,prime_used,criterion)
        assert t%3 == 1  # -3 square but discriminant nonsquare
        if n != 3:
            if u:
                assert prime(u) and simple_nonzero(f,u)
            else:
                assert n == 7 and f==[63,189,-294,126,-21,1]
    for N,p,t,d in [(225,107,11,5),(2401,13,9,4),
                    (4375,31,4,3),(352,19,10,6)]:
        assert N%p==t
        J=folded(t-1,3)
        assert len(J)==d+1
        check(J,p,'I')
    chains = {
        1:[137,269,521,1033,2053,4093,8161,16301,32573,65141,130261],
        3:[139,271,523,1039,2063,4111,8191,16363,32719,65423,130811]}
    for r,chain in chains.items():
        x=75
        for p in chain:
            assert prime(p) and p%4==r and x<p<2*x-3
            x=p
        assert x>106706
    print("All 147 cases with second row of length three passed.")

if __name__=='__main__':
    verify()
