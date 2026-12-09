#!/usr/bin/env python3
"""Exact finite certificates for every cube-root Taylor polynomial.

For B_{-1/3,n}(x)=sum((-1/3)_j*x^j/j!), verify all finite inputs to
cube-root-complete.html using Python's standard library only. Coefficients
are independently reconstructed; modular factors are multiplied and checked
by Rabin's irreducibility criterion. The 41 prime rows use exact trial
primality, gcds and endpoint inequalities, and overlap the analytic range
n>=10^9. Finite identities are normalization checks, not a proof by sampling.
No third-party modules, external data or network access are needed.
Run: python scripts/check_cube_root_complete.py
"""
from fractions import Fraction
from math import comb, gcd, isqrt, lcm
import json

DATA = {'irreducibility': {'2': 2,
                    '3': 17,
                    '4': 7,
                    '5': 41,
                    '6': 5,
                    '7': 13,
                    '8': 37,
                    '9': 53,
                    '10': 2,
                    '11': 47,
                    '12': 19,
                    '13': 31,
                    '14': 71,
                    '15': 53,
                    '16': 5,
                    '17': 89,
                    '18': 83,
                    '19': 13,
                    '20': 43,
                    '21': 241,
                    '22': 11,
                    '23': 89,
                    '24': 193},
 'small_local': {'7': [11, 4],
                 '9': [11, 4],
                 '11': [13, 9],
                 '13': [17, 6],
                 '15': [19, 13],
                 '16': [19, 13],
                 '17': [19, 13],
                 '18': [19, 13],
                 '19': [23, 8],
                 '21': [23, 8],
                 '23': [29, 10],
                 '25': [31, 21],
                 '26': [31, 21],
                 '27': [29, 10],
                 '28': [37, 25],
                 '29': [31, 21],
                 '31': [37, 25],
                 '32': [37, 25],
                 '33': [37, 25],
                 '34': [37, 25],
                 '35': [43, 29],
                 '36': [37, 25],
                 '37': [41, 14],
                 '38': [43, 29],
                 '39': [41, 14],
                 '40': [43, 29],
                 '41': [43, 29],
                 '42': [43, 29],
                 '43': [47, 16],
                 '44': [61, 41],
                 '45': [47, 16],
                 '46': [61, 41],
                 '47': [53, 18],
                 '48': [61, 41],
                 '49': [53, 18],
                 '50': [61, 41],
                 '51': [59, 20],
                 '52': [61, 41],
                 '53': [59, 20],
                 '54': [61, 41],
                 '55': [61, 41],
                 '56': [61, 41],
                 '57': [59, 20],
                 '58': [61, 41],
                 '59': [61, 41],
                 '60': [61, 41],
                 '61': [67, 45],
                 '62': [67, 45],
                 '63': [79, 53],
                 '64': [67, 45],
                 '65': [71, 24],
                 '66': [73, 49],
                 '67': [71, 24],
                 '68': [73, 49],
                 '69': [73, 49],
                 '70': [79, 53],
                 '71': [73, 49],
                 '72': [73, 49],
                 '73': [79, 53],
                 '74': [79, 53],
                 '75': [79, 53],
                 '76': [79, 53],
                 '77': [79, 53],
                 '78': [79, 53],
                 '79': [83, 28],
                 '80': [103, 69],
                 '81': [83, 28],
                 '82': [97, 65],
                 '83': [89, 30],
                 '84': [97, 65],
                 '85': [103, 69],
                 '86': [97, 65],
                 '87': [97, 65],
                 '88': [97, 65],
                 '89': [97, 65],
                 '90': [109, 73],
                 '91': [101, 34],
                 '92': [97, 65],
                 '93': [97, 65],
                 '94': [97, 65],
                 '95': [101, 34],
                 '96': [97, 65],
                 '97': [101, 34],
                 '98': [103, 69],
                 '99': [101, 34],
                 '100': [103, 69],
                 '101': [103, 69],
                 '102': [109, 73],
                 '103': [107, 36],
                 '104': [109, 73],
                 '105': [109, 73],
                 '106': [109, 73],
                 '107': [109, 73],
                 '108': [109, 73],
                 '109': [113, 38],
                 '110': [139, 93],
                 '111': [113, 38],
                 '112': [127, 85],
                 '113': [127, 85],
                 '114': [127, 85],
                 '115': [131, 44],
                 '116': [127, 85],
                 '117': [127, 85],
                 '118': [127, 85],
                 '119': [131, 44],
                 '120': [151, 101],
                 '121': [127, 85],
                 '122': [127, 85],
                 '123': [127, 85],
                 '124': [127, 85],
                 '125': [131, 44],
                 '126': [127, 85],
                 '127': [131, 44],
                 '128': [139, 93],
                 '129': [131, 44],
                 '130': [139, 93],
                 '131': [137, 46],
                 '132': [151, 101],
                 '133': [137, 46],
                 '134': [139, 93],
                 '135': [137, 46],
                 '136': [139, 93],
                 '137': [139, 93],
                 '138': [151, 101],
                 '139': [149, 50],
                 '140': [151, 101],
                 '141': [149, 50],
                 '142': [151, 101],
                 '143': [149, 50],
                 '144': [151, 101],
                 '145': [151, 101],
                 '146': [151, 101],
                 '147': [149, 50],
                 '148': [151, 101],
                 '149': [151, 101],
                 '150': [151, 101],
                 '151': [157, 105],
                 '152': [157, 105],
                 '153': [163, 109],
                 '154': [163, 109],
                 '155': [163, 109],
                 '156': [163, 109],
                 '157': [163, 109],
                 '158': [163, 109],
                 '159': [163, 109],
                 '160': [163, 109],
                 '161': [163, 109],
                 '162': [163, 109],
                 '163': [167, 56],
                 '164': [181, 121],
                 '165': [167, 56],
                 '166': [181, 121],
                 '167': [173, 58],
                 '168': [181, 121],
                 '169': [173, 58],
                 '170': [181, 121],
                 '171': [173, 58],
                 '172': [181, 121],
                 '173': [179, 60],
                 '174': [181, 121],
                 '175': [181, 121],
                 '176': [193, 129],
                 '177': [181, 121],
                 '178': [181, 121],
                 '179': [181, 121],
                 '180': [181, 121],
                 '181': [191, 64],
                 '182': [193, 129],
                 '183': [191, 64],
                 '184': [193, 129],
                 '185': [191, 64],
                 '186': [199, 133],
                 '187': [191, 64],
                 '188': [193, 129],
                 '189': [191, 64],
                 '190': [193, 129],
                 '191': [193, 129],
                 '192': [199, 133],
                 '193': [197, 66],
                 '194': [199, 133],
                 '195': [199, 133],
                 '196': [211, 141],
                 '197': [199, 133],
                 '198': [199, 133],
                 '199': [211, 141]},
 'exceptions': [5, 6, 8, 10, 12, 14, 20, 22, 24, 30],
 'intervals': [[200, 240, [241, 271, 277]],
               [241, 312, [313, 331, 337]],
               [313, 420, [421, 433, 439]],
               [421, 540, [541, 547, 571]],
               [541, 738, [739, 751, 757]],
               [739, 1038, [1039, 1051, 1063]],
               [1039, 1458, [1459, 1471, 1483]],
               [1459, 2082, [2083, 2089, 2113]],
               [2083, 2970, [2971, 3001, 3049]],
               [2971, 4338, [4339, 4357, 4363]],
               [4339, 6372, [6373, 6379, 6397]],
               [6373, 9420, [9421, 9433, 9439]],
               [9421, 13920, [13921, 13933, 13963]],
               [13921, 20598, [20599, 20611, 20641]],
               [20599, 30642, [30643, 30649, 30661]],
               [30643, 45672, [45673, 45691, 45697]],
               [45673, 68052, [68053, 68059, 68113]],
               [68053, 101610, [101611, 101641, 101653]],
               [101611, 151896, [151897, 151903, 151909]],
               [151897, 227232, [227233, 227251, 227257]],
               [227233, 340110, [340111, 340117, 340129]],
               [340111, 509262, [509263, 509281, 509287]],
               [509263, 762666, [762667, 762721, 762823]],
               [762667, 1142592, [1142593, 1142599, 1142677]],
               [1142593, 1712172, [1712173, 1712197, 1712203]],
               [1712173, 2566236, [2566237, 2566261, 2566279]],
               [2566237, 3846840, [3846841, 3846877, 3846943]],
               [3846841, 5767188, [5767189, 5767207, 5767213]],
               [5767189, 8647062, [8647063, 8647123, 8647129]],
               [8647063, 12966072, [12966073, 12966097, 12966139]],
               [12966073, 19443672, [19443673, 19443679, 19443691]],
               [19443673, 29158650, [29158651, 29158681, 29158747]],
               [29158651, 43729788, [43729789, 43729801, 43729813]],
               [43729789, 65584638, [65584639, 65584663, 65584669]],
               [65584639, 98364708, [98364709, 98364727, 98364733]],
               [98364709, 147532110, [147532111, 147532141, 147532159]],
               [147532111, 221279748, [221279749, 221279791, 221279923]],
               [221279749, 331897122, [331897123, 331897231, 331897309]],
               [331897123, 497818212, [497818213, 497818231, 497818273]],
               [497818213, 746693802, [746693803, 746693809, 746693821]],
               [746693803, 1119999618, [1119999619, 1119999667, 1119999679]]],
 'modular': [[3, 7, [[5, 1], [6, 1, 1]], [1, 2]],
             [4, 23, [[9, 1], [18, 15, 4, 1]], [1, 3]],
             [5, 23, [[18, 17, 1], [6, 0, 22, 1]], [2, 3]],
             [6, 13, [[2, 1], [12, 3, 8, 2, 3, 1]], [1, 5]],
             [6, 31, [[10, 1], [14, 3, 1], [9, 11, 6, 1]], [1, 2, 3]],
             [8, 2, [[1, 0, 1, 1], [1, 1, 0, 1, 1, 1]], [3, 5]],
             [10, 59, [[7, 1], [40, 1], [50, 1], [9, 38, 7, 28, 3, 48, 4, 1]], [1, 1, 1, 7]],
             [12, 71, [[4, 17, 66, 18, 59, 1], [60, 9, 36, 2, 14, 15, 22, 1]], [5, 7]],
             [14, 11, [[1, 1], [9, 3, 1], [10, 9, 2, 6, 5, 10, 7, 4, 10, 0, 0, 1]], [1, 2, 11]],
             [20,
              13,
              [[6, 1], [6, 3, 8, 0, 5, 2, 1], [2, 11, 12, 12, 12, 2, 1, 12, 9, 2, 7, 2, 7, 1]],
              [1, 6, 13]],
             [22,
              79,
              [[11, 1],
               [41, 1],
               [54, 44, 11, 77, 71, 20, 36, 1],
               [28, 15, 70, 3, 9, 41, 12, 74, 43, 46, 66, 6, 15, 1]],
              [1, 1, 7, 13]],
             [24,
              19,
              [[5, 12, 18, 6, 16, 4, 17, 1],
               [5, 18, 2, 3, 8, 7, 0, 10, 3, 17, 3, 5, 18, 18, 14, 16, 12, 1]],
              [7, 17]],
             [30,
              101,
              [[80, 13, 1],
               [7, 25, 27, 43, 51, 84, 18, 99, 84, 1],
               [35, 87, 36, 17, 75, 79, 13, 20, 85, 6, 31, 0, 35, 66, 80, 16, 6, 63, 99, 1]],
              [2, 9, 19]]]}

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def is_prime(p):
    if p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    return all(p % d for d in range(3, isqrt(p) + 1, 2))

def prime_divisors(n):
    divisors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            divisors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        divisors.append(n)
    return divisors

def trim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return f

def normalize(f, p):
    return trim([a % p for a in f])

def subtract(f, g, p):
    result = [0] * max(len(f), len(g))
    for i, a in enumerate(f):
        result[i] += a
    for i, a in enumerate(g):
        result[i] -= a
    return normalize(result, p)

def multiply(f, g, p):
    if not f or not g:
        return []
    result = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            result[i + j] += a * b
    return normalize(result, p)

def remainder(f, g, p):
    f, g = normalize(f, p), normalize(g, p)
    require(bool(g), "Polynomial division by zero")
    inverse = pow(g[-1], -1, p)
    while len(f) >= len(g):
        shift = len(f) - len(g)
        coefficient = f[-1] * inverse % p
        for i, a in enumerate(g):
            f[i + shift] = (f[i + shift] - coefficient * a) % p
        f = trim(f)
    return f

def monic(f, p):
    f = normalize(f, p)
    require(bool(f), "Cannot normalize zero")
    inverse = pow(f[-1], -1, p)
    return [(a * inverse) % p for a in f]

def polynomial_gcd(f, g, p):
    while g:
        f, g = g, remainder(f, g, p)
    return monic(f, p)

def power_mod(f, e, modulus, p):
    result = [1]
    f = remainder(f, modulus, p)
    while e:
        if e & 1:
            result = remainder(multiply(result, f, p), modulus, p)
        f = remainder(multiply(f, f, p), modulus, p)
        e //= 2
    return result

def irreducible(f, p):
    f = monic(f, p)
    degree = len(f) - 1
    if degree < 1:
        return False
    x = remainder([0, 1], f, p)
    current = x
    checkpoints = {degree // q for q in prime_divisors(degree)}
    for i in range(1, degree + 1):
        current = power_mod(current, p, f, p)
        if i in checkpoints and polynomial_gcd(
                f, subtract(current, x, p), p) != [1]:
            return False
    return current == x

def valuation(value, p):
    value = Fraction(value)
    require(value != 0, "Zero valuation was requested")
    numerator, denominator = abs(value.numerator), value.denominator
    answer = 0
    while numerator % p == 0:
        numerator //= p
        answer += 1
    while denominator % p == 0:
        denominator //= p
        answer -= 1
    return answer

def bareiss_determinant(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    if not n:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            row = next((i for i in range(k + 1, n) if a[i][k]), None)
            if row is None:
                return 0
            a[k], a[row] = a[row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                require(numerator % previous == 0, "Nonexact Bareiss division")
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]

def discriminant_by_sylvester(f):
    n = len(f) - 1
    derivative = [i * f[i] for i in range(1, n + 1)]
    size = 2 * n - 1
    rows = []
    for i in range(n - 1):
        rows.append([0] * i + list(reversed(f)) + [0] * (n - 2 - i))
    for i in range(n):
        rows.append([0] * i + list(reversed(derivative)) + [0] * (n - 1 - i))
    require(all(len(row) == size for row in rows), "Bad Sylvester dimensions")
    resultant = bareiss_determinant(rows)
    require(resultant % f[-1] == 0, "Nonintegral discriminant")
    return (-1) ** (n * (n - 1) // 2) * resultant // f[-1]


def coefficients(n):
    c = [Fraction(1)]
    for j in range(1, n + 1):
        c.append(c[-1] * Fraction(3*j - 4, 3*j))
    return c


def integral_polynomial(n):
    c = coefficients(n)
    denominator = lcm(*(a.denominator for a in c))
    f = [int(-denominator*a) for a in c]
    content = 0
    for a in f:
        content = gcd(content, abs(a))
    require(content == 1 and f[-1] > 0, (n, "primitive normalization"))
    return f, denominator


def check():
    counts = {}
    for degree, p in DATA['irreducibility'].items():
        n = int(degree)
        f, _ = integral_polynomial(n)
        require(is_prime(p) and f[-1] % p != 0 and irreducible(f, p),
                (n, p, "small irreducibility"))
    require({int(n) for n in DATA['irreducibility']} == set(range(2, 25)),
            "Incomplete small irreducibility range")
    counts['small_irreducibility_reductions'] = len(DATA['irreducibility'])
    previous = 199
    for u, v, primes in DATA['intervals']:
        require(u == previous + 1 and u <= v and u > 64, (u, v, "coverage"))
        require(all(is_prime(p) and p % 3 == 1 and p > v for p in primes),
                (u, v, primes, "prime witnesses"))
        indices = [(2*p+1)//3 for p in primes]
        require(all(3*j-1 == 2*p for j,p in zip(indices,primes)), "Indices")
        require(all(gcd(indices[i], indices[j]) == 1
                    for i in range(3) for j in range(i)), (u,v,"gcd"))
        lo, hi = min(indices), max(indices)
        require(u > hi and (u-hi)**2 > u and v < 2*lo, (u,v,"index bounds"))
        require(2*max(primes) <= 3*u-1, (u,v,"denominator inclusion"))
        previous = v
    require(previous >= 10**9, "Gap below the analytic range")
    counts['prime_interval_rows'] = len(DATA['intervals'])
    counts['finite_bridge_endpoint'] = previous
    local_degrees = {int(n) for n in DATA['small_local']}
    exceptions = set(DATA['exceptions'])
    require(local_degrees | exceptions == set(range(5,200)) and not local_degrees & exceptions,
            "Small group coverage")
    valuations = 0
    for degree, witness in DATA['small_local'].items():
        n = int(degree); p,j = witness
        require(is_prime(p) and p > n and gcd(n,j)==1 and 2 <= min(j,n-j)
                and 2*min(j,n-j) < n, (n,p,j,"local cycle"))
        require(3*j-1 in (p,2*p), (n,p,j,"pole"))
        for k in range(n+1):
            coefficient=Fraction((-1)**(k+1)*comb(n,k),3*k-1)
            require(valuation(coefficient,p) == (-1 if k==j else 0),
                    (n,p,k,"Newton valuation"))
            valuations += 1
    counts['ordinary_small_local_witnesses'] = len(local_degrees)
    counts['coefficient_valuation_checks'] = valuations
    cycles = {}
    for n,p,factors,expected in DATA['modular']:
        f,_=integral_polynomial(n)
        require(is_prime(p) and f[-1]%p, (n,p,"good prime degree"))
        product=[1]; normalized=[monic(g,p) for g in factors]
        for i,g in enumerate(normalized):
            require(irreducible(g,p), (n,p,g,"Rabin"))
            require(all(polynomial_gcd(g,h,p)==[1] for h in normalized[:i]),
                    (n,p,"repeated factor"))
            product=multiply(product,g,p)
        require(product==monic(f,p), (n,p,"factor product"))
        ds=sorted(len(g)-1 for g in normalized)
        require(ds==expected, (n,p,"factor degrees"))
        cycles.setdefault(n,[]).append(ds)
    require(set(cycles)=={3,4}|exceptions, "Exceptional group coverage")
    require(cycles[3]==[[1,2]] and cycles[4]==[[1,3]] and cycles[5]==[[2,3]],
            "Smallest groups")
    require(sorted(cycles[6])==sorted([[1,5],[1,2,3]]), "Sextic group")
    for n in exceptions-{5,6}:
        require(any(any(is_prime(q) and 2*q>n and q<=n-3 for q in ds)
                    for ds in cycles[n]), (n,"Jordan witness"))
    counts['group_modular_factorizations'] = len(DATA['modular'])
    identity_count=0
    for n in range(1,31):
        c=coefficients(n); gamma=sum(c); s=Fraction(-1,3)
        for j in range(n+1):
            lhs=(-1)**j*sum(c[k]*comb(k,j) for k in range(j,n+1))
            rhs=gamma*Fraction((-1)**(j+1)*comb(n,j),3*j-1)
            require(lhs==rhs, (n,j,"translated identity"))
            derivative=((j+1)*c[j+1] if j<n else 0)-(s+j)*c[j]
            require(derivative==(-(s+n)*c[-1] if j==n else 0),
                    (n,j,"differential identity"))
            identity_count+=1
    for n in range(1,13):
        c=coefficients(n); f,D=integral_polynomial(n); s=Fraction(-1,3)
        expected=(-1)**(n*(n-1)//2)*s*(s+n)**(n-1)*c[-1]**(n-2)*D**(2*n-2)
        actual=discriminant_by_sylvester(f)
        require(expected==actual, (n,"Sylvester discriminant"))
        if n%2==0:
            ratio=Fraction(actual,(-1)**(n//2+1)*(3*n-1))
            require(ratio>0 and isqrt(ratio.numerator)**2==ratio.numerator
                    and isqrt(ratio.denominator)**2==ratio.denominator,
                    (n,"square class"))
    counts['affine_identity_coefficient_checks']=identity_count
    counts['independent_discriminants']=12
    counts['status']='all exact finite checks passed'
    print(json.dumps(counts,indent=2))


if __name__ == '__main__':
    check()
