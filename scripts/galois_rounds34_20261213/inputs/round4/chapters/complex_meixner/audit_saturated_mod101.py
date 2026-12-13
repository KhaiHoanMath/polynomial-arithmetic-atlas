#!/usr/bin/env python3
"""Independent finite-field determinant audit of the saturated certificates."""
from pathlib import Path
import json
from math import factorial

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent / "qfamilies" / "verify_krawtchouk_mason_extension.json"
TARGET = OUT / "audit_saturated_mod101.json"
records = json.loads(SOURCE.read_text())["squarefree_discriminant_certificates"]
assert [record["n"] for record in records] == list(range(2, 11))

def mul(a, b, prime):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] = (result[i+j] + x*y) % prime
    return result

def evaluate(coefficients, point, prime):
    answer = 0
    for coefficient in reversed(coefficients):
        answer = (answer*point + coefficient) % prime
    return answer

def determinant(matrix, prime):
    matrix = [row[:] for row in matrix]
    size = len(matrix)
    answer = 1
    for column in range(size):
        pivot = next((row for row in range(column, size)
                      if matrix[row][column] % prime), None)
        if pivot is None:
            return 0
        if pivot != column:
            matrix[pivot], matrix[column] = matrix[column], matrix[pivot]
            answer = -answer
        value = matrix[column][column] % prime
        answer = answer * value % prime
        inverse = pow(value, -1, prime)
        for row in range(column+1, size):
            multiplier = matrix[row][column] * inverse % prime
            for j in range(column, size):
                matrix[row][j] = (matrix[row][j] -
                                  multiplier*matrix[column][j]) % prime
    return answer % prime

def discriminant(coefficients, prime):
    n = len(coefficients) - 1
    assert coefficients[-1] % prime == 1
    derivative = [i*coefficients[i] % prime for i in range(1, n+1)]
    a, b = list(reversed(coefficients)), list(reversed(derivative))
    size = 2*n - 1
    matrix = []
    for shift in range(n-1):
        matrix.append([0]*shift + a + [0]*(size-shift-len(a)))
    for shift in range(n):
        matrix.append([0]*shift + b + [0]*(size-shift-len(b)))
    return (-1)**(n*(n-1)//2) * determinant(matrix, prime) % prime

answers = []
for record in records:
    n, prime = record["n"], record["prime"]
    assert prime == 101 and 2 <= n <= 10
    delta = [int(x) % prime for x in
             record["primitive_discriminant_integer_coefficients"]]
    assert len(delta)-1 == n*(n-1) < prime and delta[-1] != 0
    content = int(record["raw_discriminant_content"]) % prime
    assert content != 0
    derivative = [i*delta[i] % prime for i in range(1, len(delta))]
    left = mul(record["bezout_U_mod_prime"], delta, prime)
    right = mul(record["bezout_V_mod_prime"], derivative, prime)
    for i in range(max(len(left), len(right))):
        value = (left[i] if i < len(left) else 0)
        value += right[i] if i < len(right) else 0
        assert value % prime == int(i == 0)

    falling = [[1]]
    for k in range(1, n+1):
        falling.append(mul(falling[-1], [1-k, 1], prime))
    for point in range(prime):
        polynomial = [0] * (n+1)
        for k in range(n+1):
            scalar = (factorial(n) * pow(-point, n-k, prime) *
                      pow(factorial(k), -1, prime)) % prime
            for i, coefficient in enumerate(falling[k]):
                polynomial[i] = (polynomial[i] +
                                 scalar*coefficient) % prime
        actual = discriminant(polynomial, prime)
        claimed = content * evaluate(delta, point, prime) % prime
        assert actual == claimed, (n, point, actual, claimed)
    answers.append({"n": n, "prime": prime,
                    "degree": n*(n-1), "bezout_identity": "PASS",
                    "sylvester_determinant_evaluations": prime,
                    "all_determinants_match": True})

TARGET.write_text(json.dumps({
    "result": "PASS",
    "method": "Pure-integer modular Sylvester determinants and convolution",
    "interpretation": (
        "Every discriminant has parameter degree at most n(n-1)<101. "
        "Agreement at all 101 field elements therefore certifies its full "
        "reduction polynomial independently of the symbolic discriminant calculation."
    ),
    "results": answers,
}, indent=2) + "\n")
print(json.dumps(answers, indent=2))
