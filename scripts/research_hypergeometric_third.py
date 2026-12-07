#!/usr/bin/env python3
"""Exact certificates for the quadratic and higher Gould--Hopper ranges.

The accompanying proof uses Dusart's published prime-interval theorem for the
infinite ranges. This file checks the finite prime-gap bridge, all 6,345 bounded
parameter pairs, every exceptional modular factorization, and the exceptional
Kummer arguments. It also checks all 15,224 bounded quadratic height cases.
Finite-field factors are multiplied back and independently checked by Rabin's
criterion; no Galois-group black box is used.
"""

from bisect import bisect_right
from fractions import Fraction
from math import comb, gcd, isqrt, prod

import sympy as sp

from research_gould_hopper_band import (
    Z, assert_mod_irreducible, folded, newton_vertices, valuation, vals,
)


def sieve(limit):
    flags = bytearray(b'\x01') * (limit + 1)
    flags[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            start = p*p
            flags[start::p] = b'\x00' * (((limit-start)//p)+1)
    return [p for p in range(2, limit + 1) if flags[p]]


PRIMES = sieve(90000)


def window_prime(lower, upper, minimum=0):
    index = bisect_right(PRIMES, max(lower, minimum))
    p = PRIMES[index]
    return p if p <= upper else None


def factorial_valuation(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def factorial_profile(n, d, p):
    m = n//d
    return [factorial_valuation(n, p)-factorial_valuation(m-i, p)
            -factorial_valuation(n-d*(m-i), p) for i in range(m+1)]


def windows(n, d):
    m, r = divmod(n, d)
    result = {'eis': window_prime(n-d, n),
              'kummer': window_prime(n-2*d, n-d)}
    if m == 6:
        result['extra_a'] = window_prime(
            max(Fraction(n, 5), Fraction(n-d, 4), Fraction(n-2*d, 4),
                Fraction(n-3*d, 3), Fraction(n-4*d, 2), n-5*d),
            min(Fraction(n, 4), Fraction(n-d, 3), Fraction(n-2*d, 3),
                Fraction(n-3*d, 2), n-4*d), 6)
        result['extra_b'] = window_prime(Fraction(n-2*d, 2), n-4*d, 6)
        for key in ['extra_a', 'extra_b']:
            if result[key] and result[key]**2 <= n:
                result[key] = None
    else:
        result['five'] = window_prime(max(Fraction(n, 2), n-(m-4)*d),
                                      n-(m-5)*d)
    return result


# Explicit discovery output. Coefficients of each monic factor are listed
# from highest to lowest degree, in {0,...,p-1}. The verifier below does not
# call a factorization algorithm: it checks these factors independently.
MODULAR_CERTIFICATES = {(12, 2): {'extra': [31, [[1, 5], [1, 15, 3], [1, 19, 26, 22]]],
           'five': [13, [[1, 7], [1, 8, 8, 12, 10, 10]]]},
 (13, 2): {'extra': [19, [[1, 8], [1, 1, 9], [1, 14, 1, 2]]]},
 (14, 2): {'five': [17, [[1, 5], [1, 7], [1, 0, 9, 5, 0, 1]]]},
 (15, 2): {'irreducible': [17, [[1, 6, 9, 7, 7, 1, 9, 15]]]},
 (16, 2): {'five': [19, [[1, 16], [1, 5, 3], [1, 10, 1, 10, 5, 9]]],
           'irreducible': [61, [[1, 57, 2, 27, 28, 33, 43, 4, 1]]]},
 (17, 2): {},
 (18, 3): {'extra': [23, [[1, 2], [1, 20, 9], [1, 21, 17, 2]]]},
 (19, 3): {'five': [41, [[1, 32], [1, 1, 17, 14, 34, 9]]]},
 (20, 3): {'extra': [23, [[1, 19], [1, 13, 6], [1, 0, 6, 14]]]},
 (22, 3): {'five': [31, [[1, 13], [1, 27], [1, 24, 8, 4, 9, 23]]],
           'irreducible': [23, [[1, 17, 15, 10, 12, 3, 13, 15]]]},
 (24, 4): {'extra': [41, [[1, 40, 34], [1, 5, 20, 13, 12]]]},
 (25, 3): {'five': [41, [[1, 18], [1, 9, 23], [1, 38, 35, 28, 32, 6]]]},
 (25, 4): {'extra': [29, [[1, 16], [1, 18, 2], [1, 23, 14, 19]]]},
 (26, 3): {'irreducible': [67, [[1, 56, 48, 29, 33, 63, 10, 11, 49]]]},
 (26, 4): {'extra': [41, [[1, 15], [1, 24], [1, 34], [1, 18, 25, 4]]]},
 (27, 4): {'irreducible': [97, [[1, 26, 6, 2, 84, 69, 57]]]},
 (28, 4): {'irreducible': [29, [[1, 24, 5, 22, 4, 21, 22, 5]]]},
 (30, 5): {'extra': [43, [[1, 24], [1, 9, 5], [1, 17, 0, 19]]]},
 (31, 4): {},
 (32, 4): {},
 (32, 5): {'extra': [37, [[1, 6], [1, 21], [1, 33], [1, 27, 15, 33]]]},
 (33, 5): {'five': [43, [[1, 37], [1, 7, 37, 8, 34, 8]]]},
 (35, 4): {'irreducible': [103, [[1, 40, 1, 11, 8, 24, 24, 80, 57]]]},
 (36, 5): {'irreducible': [59, [[1, 23, 29, 41, 54, 55, 33, 6]]]},
 (36, 6): {'extra': [43, [[1, 0, 41], [1, 27, 21, 23, 8]]]},
 (38, 5): {'five': [47, [[1, 20, 43], [1, 29, 0, 5, 20, 37]]]},
 (38, 6): {'extra': [89, [[1, 6], [1, 65, 62], [1, 27, 85, 2]]]},
 (39, 6): {'extra': [47, [[1, 43, 41], [1, 35, 43, 14, 13]]]},
 (40, 6): {'extra': [41, [[1, 33], [1, 35, 39], [1, 37, 18, 12]]]},
 (41, 5): {},
 (42, 7): {'extra': [47, [[1, 11, 9], [1, 25, 42, 30, 16]]]},
 (43, 5): {'five': [101, [[1, 31], [1, 62, 44], [1, 88, 82, 16, 63, 13]]]},
 (43, 7): {'extra': [53, [[1, 43], [1, 8, 51], [1, 42, 40, 25]]]},
 (44, 7): {'extra': [71, [[1, 37], [1, 65], [1, 69], [1, 20, 68, 18]]]},
 (48, 8): {'extra': [53, [[1, 12], [1, 15], [1, 51], [1, 6, 6, 12]]]},
 (54, 8): {'extra': [61, [[1, 5], [1, 44, 59], [1, 59, 58, 43]]]},
 (54, 9): {'extra': [67, [[1, 8], [1, 31], [1, 40], [1, 47, 18, 18]]]},
 (56, 9): {'extra': [67, [[1, 50, 2], [1, 3, 5, 48, 31]]]},
 (58, 9): {'extra': [71, [[1, 10, 4], [1, 51, 70, 12, 62]]]},
 (62, 10): {'extra': [67, [[1, 26, 5], [1, 56, 51, 12, 19]]]},
 (66, 10): {'extra': [67, [[1, 27], [1, 2, 36], [1, 51, 50, 35]]]},
 (66, 11): {'extra': [67, [[1, 3], [1, 40], [1, 61], [1, 21, 21, 16]]]},
 (67, 10): {'extra': [73, [[1, 42, 46], [1, 23, 18, 31, 2]]]},
 (68, 10): {'extra': [71, [[1, 18], [1, 38, 7], [1, 65, 33, 53]]]},
 (68, 11): {'extra': [71, [[1, 53], [1, 11, 26], [1, 67, 42, 68]]]},
 (69, 11): {'extra': [97, [[1, 79], [1, 80], [1, 81], [1, 43, 67, 62]]]},
 (70, 11): {'extra': [83, [[1, 33, 29], [1, 16, 77, 5, 46]]]},
 (71, 11): {'extra': [79, [[1, 56], [1, 77, 46], [1, 52, 63, 54]]]},
 (72, 11): {'extra': [83, [[1, 43], [1, 66, 43], [1, 77, 30, 56]]]},
 (72, 12): {'extra': [101, [[1, 10], [1, 48, 43], [1, 33, 91, 41]]]},
 (73, 12): {'extra': [79, [[1, 27], [1, 7, 15], [1, 61, 34, 24]]]},
 (74, 12): {'extra': [89, [[1, 11], [1, 55, 87], [1, 52, 25, 68]]]},
 (84, 14): {'extra': [101, [[1, 93], [1, 79, 92], [1, 23, 77, 41]]]},
 (88, 13): {'extra': [89, [[1, 6], [1, 22, 63], [1, 75, 25, 15]]]},
 (90, 14): {'extra': [97, [[1, 50, 71], [1, 35, 42, 8, 3]]]},
 (91, 14): {'extra': [103, [[1, 98, 58], [1, 49, 45, 10, 35]]]},
 (92, 14): {'extra': [101, [[1, 33, 10], [1, 76, 100, 20, 8]]]},
 (92, 15): {'extra': [101, [[1, 28], [1, 92, 41], [1, 100, 92, 50]]]},
 (93, 15): {'extra': [97, [[1, 21], [1, 3, 90], [1, 87, 72, 40]]]},
 (94, 15): {'extra': [97, [[1, 75], [1, 33, 34], [1, 56, 57, 12]]]},
 (95, 15): {'extra': [109, [[1, 55], [1, 20, 98], [1, 61, 56, 17]]]},
 (96, 15): {'extra': [113, [[1, 105, 71], [1, 106, 79, 61, 62]]]},
 (96, 16): {'extra': [109, [[1, 24, 59], [1, 61, 99, 51, 4]]]},
 (97, 16): {'extra': [101, [[1, 5, 70], [1, 10, 70, 30, 17]]]},
 (98, 16): {'extra': [113, [[1, 72, 29], [1, 66, 24, 59, 74]]]},
 (99, 16): {'extra': [109, [[1, 13], [1, 89, 102], [1, 108, 99, 107]]]},
 (100, 16): {'extra': [103, [[1, 29], [1, 42, 85], [1, 68, 77, 61]]]},
 (102, 17): {'extra': [107, [[1, 32], [1, 84, 62], [1, 53, 54, 48]]]},
 (108, 17): {'extra': [157, [[1, 94], [1, 112, 56], [1, 66, 102, 146]]]},
 (110, 18): {'extra': [113, [[1, 22, 98], [1, 63, 37, 104, 10]]]},
 (111, 18): {'extra': [127, [[1, 5], [1, 78], [1, 124], [1, 12, 118, 75]]]},
 (112, 18): {'extra': [127, [[1, 96, 99], [1, 119, 19, 18, 120]]]},
 (114, 19): {'extra': [127, [[1, 64], [1, 61, 75], [1, 73, 41, 92]]]},
 (115, 19): {'extra': [127, [[1, 25, 34], [1, 109, 91, 27, 15]]]},
 (116, 19): {'extra': [151, [[1, 64], [1, 106, 61], [1, 86, 74, 31]]]},
 (120, 20): {'extra': [149, [[1, 43], [1, 53], [1, 92], [1, 91, 83, 146]]]},
 (122, 20): {'extra': [149, [[1, 74, 90], [1, 136, 74, 116, 132]]]},
 (126, 20): {'extra': [137, [[1, 8], [1, 84, 72], [1, 100, 56, 16]]]},
 (126, 21): {'extra': [149, [[1, 3, 5], [1, 145, 112, 132, 21]]]},
 (128, 21): {'extra': [179, [[1, 13], [1, 64, 31], [1, 71, 127, 174]]]},
 (136, 21): {'extra': [151, [[1, 37, 5], [1, 48, 146, 24, 37]]]},
 (148, 24): {'extra': [173, [[1, 51, 86], [1, 51, 3, 47, 80]]]},
 (150, 25): {'extra': [151, [[1, 126], [1, 92, 130], [1, 61, 78, 106]]]},
 (151, 25): {'extra': [163, [[1, 85], [1, 151, 92], [1, 83, 19, 96]]]},
 (152, 25): {'extra': [157, [[1, 93, 104], [1, 34, 107, 26, 4]]]},
 (154, 24): {'extra': [167, [[1, 119, 100], [1, 45, 110, 95, 72]]]},
 (156, 25): {'extra': [173, [[1, 11, 19], [1, 18, 90, 101, 54]]]},
 (156, 26): {'extra': [197, [[1, 183], [1, 28, 98], [1, 177, 188, 159]]]},
 (157, 25): {'extra': [163, [[1, 24], [1, 90], [1, 109], [1, 7, 111, 30]]]},
 (158, 25): {'extra': [227, [[1, 28, 17], [1, 143, 19, 221, 60]]]},
 (158, 26): {'extra': [167, [[1, 10, 52], [1, 81, 46, 166, 42]]]},
 (159, 26): {'extra': [179, [[1, 11], [1, 128, 79], [1, 130, 76, 95]]]},
 (160, 26): {'extra': [179, [[1, 153], [1, 6, 21], [1, 58, 57, 19]]]},
 (161, 26): {'extra': [181, [[1, 52], [1, 87], [1, 92], [1, 86, 175, 49]]]},
 (162, 26): {'extra': [163, [[1, 35, 154], [1, 81, 50, 73, 16]]]},
 (162, 27): {'extra': [163, [[1, 11, 120], [1, 117, 161, 136, 114]]]},
 (163, 27): {'extra': [173, [[1, 119, 145], [1, 141, 144, 126, 156]]]},
 (164, 27): {'extra': [167, [[1, 61, 66], [1, 10, 86, 92, 54]]]},
 (178, 28): {'extra': [179, [[1, 162, 45], [1, 31, 85, 105, 171]]]},
 (180, 29): {'extra': [181, [[1, 51], [1, 78, 103], [1, 56, 179, 82]]]},
 (180, 30): {'extra': [193, [[1, 123, 104], [1, 31, 153, 81, 10]]]},
 (182, 30): {'extra': [193, [[1, 162, 179], [1, 104, 63, 71, 60]]]},
 (206, 34): {'extra': [211, [[1, 85], [1, 90], [1, 152], [1, 179, 103, 29]]]},
 (210, 35): {'extra': [211, [[1, 95, 46], [1, 200, 178, 89, 181]]]},
 (225, 37): {'extra': [233, [[1, 129], [1, 186, 1], [1, 54, 55, 118]]]},
 (226, 37): {'extra': [227, [[1, 78], [1, 121], [1, 176], [1, 203, 25, 193]]]},
 (228, 38): {'extra': [229, [[1, 149], [1, 64, 162], [1, 179, 210, 112]]]},
 (229, 38): {'extra': [239, [[1, 177, 170], [1, 195, 43, 70, 115]]]},
 (230, 38): {'extra': [233, [[1, 154], [1, 228, 128], [1, 98, 74, 36]]]},
 (234, 38): {'extra': [239, [[1, 61], [1, 111, 5], [1, 29, 32, 37]]]},
 (234, 39): {'extra': [251, [[1, 44], [1, 161], [1, 237], [1, 137, 176, 65]]]},
 (236, 39): {'extra': [257, [[1, 75, 238], [1, 17, 63, 76, 154]]]},
 (254, 42): {'extra': [263, [[1, 226], [1, 105, 1], [1, 8, 198, 135]]]},
 (255, 42): {'extra': [263, [[1, 256], [1, 233, 162], [1, 228, 38, 30]]]},
 (256, 42): {'extra': [263, [[1, 43, 142], [1, 97, 188, 261, 147]]]},
 (258, 43): {'extra': [277, [[1, 166], [1, 35, 4], [1, 247, 21, 269]]]},
 (259, 43): {'extra': [283, [[1, 67], [1, 265, 197], [1, 1, 234, 67]]]},
 (260, 43): {'extra': [263, [[1, 153, 183], [1, 237, 203, 21, 22]]]},
 (264, 44): {'extra': [269, [[1, 264, 117], [1, 263, 60, 231, 214]]]},
 (292, 48): {'extra': [307, [[1, 299, 53], [1, 118, 79, 189, 29]]]},
 (294, 49): {'extra': [313, [[1, 191], [1, 301, 284], [1, 173, 90, 26]]]},
 (295, 49): {'extra': [307, [[1, 227], [1, 59, 261], [1, 201, 21, 113]]]},
 (296, 49): {'extra': [313, [[1, 274], [1, 292, 141], [1, 61, 82, 191]]]},
 (300, 50): {'extra': [331, [[1, 323, 98], [1, 198, 193, 104, 329]]]},
 (326, 50): {'extra': [337, [[1, 205, 268], [1, 80, 250, 321, 70]]]},
 (328, 51): {'extra': [349, [[1, 36], [1, 235], [1, 311], [1, 151, 179, 267]]]},
 (329, 51): {'extra': [331, [[1, 136, 220], [1, 100, 54, 200, 183]]]},
 (330, 51): {'extra': [349, [[1, 145, 113], [1, 246, 76, 172, 24]]]},
 (333, 52): {'extra': [337, [[1, 327], [1, 167, 247], [1, 301, 93, 145]]]},
 (334, 52): {'extra': [337, [[1, 96, 164], [1, 315, 20, 311, 125]]]},
 (338, 53): {'extra': [349, [[1, 312], [1, 281, 20], [1, 1, 165, 325]]]},
 (348, 56): {'extra': [353, [[1, 326], [1, 251, 118], [1, 86, 148, 351]]]},
 (349, 57): {'extra': [367, [[1, 211, 11], [1, 178, 2, 149, 343]]]},
 (350, 57): {'extra': [353, [[1, 250], [1, 256, 69], [1, 138, 77, 80]]]},
 (350, 58): {'extra': [379, [[1, 107], [1, 214, 113], [1, 303, 182, 248]]]},
 (351, 58): {'extra': [367, [[1, 52, 317], [1, 6, 302, 29, 339]]]},
 (352, 58): {'extra': [353, [[1, 249], [1, 286, 280], [1, 209, 272, 108]]]},
 (354, 59): {'extra': [367, [[1, 102, 256], [1, 105, 76, 110, 291]]]},
 (398, 66): {'extra': [439, [[1, 107, 214], [1, 285, 260, 111, 213]]]},
 (426, 70): {'extra': [433, [[1, 166], [1, 174, 170], [1, 212, 225, 364]]]},
 (427, 70): {'extra': [439, [[1, 346], [1, 311, 286], [1, 355, 169, 386]]]},
 (427, 71): {'extra': [431, [[1, 278], [1, 310, 133], [1, 8, 302, 52]]]},
 (428, 70): {'extra': [439, [[1, 114], [1, 70, 418], [1, 219, 145, 266]]]},
 (428, 71): {'extra': [431, [[1, 22], [1, 80], [1, 423], [1, 35, 280, 11]]]},
 (429, 71): {'extra': [431, [[1, 367], [1, 366, 418], [1, 227, 69, 102]]]},
 (430, 71): {'extra': [431, [[1, 324, 244], [1, 264, 308, 99, 231]]]},
 (431, 71): {'extra': [439, [[1, 257, 186], [1, 225, 26, 296, 335]]]},
 (432, 71): {'extra': [449, [[1, 20], [1, 222, 227], [1, 434, 344, 215]]]},
 (432, 72): {'extra': [433, [[1, 312, 332], [1, 311, 222, 149, 18]]]},
 (433, 72): {'extra': [457, [[1, 133, 255], [1, 325, 182, 117, 316]]]},
 (434, 72): {'extra': [439, [[1, 236], [1, 254], [1, 290], [1, 382, 331, 217]]]},
 (540, 88): {'extra': [541, [[1, 508], [1, 67, 261], [1, 260, 451, 384]]]},
 (541, 88): {'extra': [547, [[1, 126], [1, 420], [1, 481], [1, 497, 278, 169]]]},
 (541, 89): {'extra': [547, [[1, 265], [1, 466, 188], [1, 421, 458, 532]]]},
 (542, 88): {'extra': [547, [[1, 322], [1, 192, 91], [1, 62, 508, 97]]]},
 (542, 89): {'extra': [547, [[1, 38], [1, 259, 439], [1, 288, 0, 415]]]},
 (542, 90): {'extra': [547, [[1, 243], [1, 308, 454], [1, 253, 433, 339]]]},
 (543, 89): {'extra': [547, [[1, 3], [1, 59, 541], [1, 369, 462, 248]]]},
 (543, 90): {'extra': [599, [[1, 372], [1, 299, 417], [1, 492, 408, 353]]]},
 (544, 89): {'extra': [563, [[1, 224, 279], [1, 533, 494, 495, 318]]]},
 (544, 90): {'extra': [563, [[1, 399, 409], [1, 43, 154, 274, 381]]]},
 (545, 89): {'extra': [563, [[1, 397, 291], [1, 25, 44, 523, 110]]]},
 (545, 90): {'extra': [557, [[1, 552], [1, 312, 21], [1, 315, 405, 126]]]},
 (546, 89): {'extra': [571, [[1, 377], [1, 422, 519], [1, 376, 157, 229]]]},
 (546, 90): {'extra': [563, [[1, 76], [1, 227], [1, 288], [1, 117, 138, 282]]]},
 (546, 91): {'extra': [563, [[1, 54], [1, 169], [1, 554], [1, 35, 96, 357]]]},
 (547, 90): {'extra': [569, [[1, 468, 407], [1, 303, 547, 521, 216]]]},
 (547, 91): {'extra': [557, [[1, 21, 250], [1, 388, 506, 187, 491]]]},
 (548, 90): {'extra': [557, [[1, 210, 462], [1, 416, 438, 234, 154]]]},
 (548, 91): {'extra': [563, [[1, 18], [1, 468], [1, 562], [1, 79, 46, 507]]]},
 (549, 90): {'extra': [557, [[1, 39], [1, 542, 462], [1, 550, 207, 298]]]},
 (549, 91): {'extra': [557, [[1, 142], [1, 195, 89], [1, 225, 273, 111]]]},
 (550, 90): {'extra': [601, [[1, 288], [1, 414, 107], [1, 126, 30, 314]]]},
 (550, 91): {'extra': [593, [[1, 191, 88], [1, 571, 428, 107, 225]]]},
 (551, 91): {'extra': [587, [[1, 90], [1, 413, 506], [1, 249, 398, 139]]]},
 (552, 91): {'extra': [563, [[1, 42], [1, 298], [1, 475], [1, 209, 306, 446]]]},
 (552, 92): {'extra': [557, [[1, 400], [1, 286, 507], [1, 505, 474, 337]]]},
 (553, 91): {'extra': [563, [[1, 358], [1, 241, 167], [1, 149, 323, 204]]]},
 (553, 92): {'extra': [601, [[1, 439], [1, 595, 582], [1, 331, 448, 19]]]},
 (554, 91): {'extra': [569, [[1, 394, 246], [1, 30, 311, 185, 507]]]},
 (554, 92): {'extra': [557, [[1, 137], [1, 299], [1, 380], [1, 356, 247, 457]]]},
 (555, 92): {'extra': [557, [[1, 313], [1, 285, 398], [1, 138, 453, 413]]]},
 (556, 92): {'extra': [569, [[1, 149], [1, 388], [1, 528], [1, 514, 532, 47]]]},
 (557, 92): {'extra': [571, [[1, 562, 364], [1, 324, 96, 235, 221]]]},
 (558, 92): {'extra': [571, [[1, 17], [1, 19], [1, 110], [1, 464, 383, 45]]]},
 (558, 93): {'extra': [571, [[1, 147], [1, 380], [1, 548], [1, 540, 232, 513]]]},
 (559, 93): {'extra': [563, [[1, 372, 14], [1, 287, 561, 18, 457]]]},
 (560, 93): {'extra': [569, [[1, 272, 117], [1, 46, 41, 81, 40]]]},
 (561, 93): {'extra': [563, [[1, 255, 180], [1, 474, 191, 344, 267]]]},
 (562, 93): {'extra': [577, [[1, 68, 411], [1, 131, 218, 519, 467]]]},
 (564, 94): {'extra': [569, [[1, 117], [1, 530, 259], [1, 62, 33, 319]]]},
 (565, 94): {'extra': [571, [[1, 209], [1, 319], [1, 363], [1, 231, 188, 293]]]},
 (566, 94): {'extra': [569, [[1, 270], [1, 344, 35], [1, 163, 285, 311]]]},
 (570, 95): {'extra': [571, [[1, 209], [1, 421, 418], [1, 94, 309, 23]]]},
 (666, 110): {'extra': [677, [[1, 119, 492], [1, 516, 159, 57, 37]]]},
 (668, 111): {'extra': [683, [[1, 351], [1, 612, 209], [1, 141, 67, 645]]]}}


def check_prime_bridge():
    """From Dusart's x>=89693 theorem to both small real thresholds."""
    assert PRIMES[-1] > 89693
    for threshold, numerator, denominator in [(48, 9, 8), (140, 16, 15)]:
        first = window_prime(threshold, Fraction(numerator*threshold, denominator))
        assert first is not None
        for p, q in zip(PRIMES, PRIMES[1:]):
            if threshold <= p <= 89693:
                assert denominator*q <= numerator*p, (threshold, p, q)
    # For x>=89693, log x>3, so 1/log^3 x<1/27<1/15<1/8.
    assert 89693 > 27
    # The exact analytic statement is Proposition 5.4 in the cited paper.


def check_modular_certificate(n, d, kind, certificate):
    p, coefficients = certificate
    assert p in PRIMES
    factors = [sp.Poly.from_list(row, Z, modulus=p) for row in coefficients]
    target = folded(n, d).set_modulus(p)
    product = sp.Poly(1, Z, modulus=p)
    for factor in factors:
        assert factor.LC() == 1
        assert_mod_irreducible(factor, p)
        product *= factor
    assert product == target
    assert sp.gcd(target, target.diff()).degree() == 0
    degrees = sorted(f.degree() for f in factors)
    m = n//d
    if kind == 'irreducible':
        assert degrees == [m]
    elif kind == 'five':
        assert degrees.count(5) == 1
        assert all(degree % 5 for degree in degrees if degree != 5)
    elif kind == 'extra':
        assert m == 6
        assert degrees == [2, 4] or (
            degrees.count(3) == 1
            and all(degree % 3 for degree in degrees if degree != 3))
    else:
        raise AssertionError(kind)


def check_bounded_pairs():
    counts = {}
    used = set()
    for m, threshold in [(6, 112), (7, 12), (8, 12)]:
        count = exceptional = certificates = 0
        for d in range(2, threshold):
            for n in range(m*d, (m+1)*d):
                count += 1
                ws = windows(n, d)
                required = set()
                if not ws['eis']:
                    required.add('irreducible')
                else:
                    p = ws['eis']
                    assert p > max(m, d) and p*p > n
                    assert factorial_profile(n, d, p) == [1]*m+[0]
                if ws['kummer']:
                    p = ws['kummer']
                    assert p > max(m, d) and p*p > n
                    assert factorial_profile(n, d, p) == [1]*(m-1)+[0, 0]
                elif m == 6:
                    required.add('five')
                if m == 6:
                    if not (ws['extra_a'] or ws['extra_b']):
                        required.add('extra')
                    if ws['extra_a']:
                        p = ws['extra_a']
                        assert p > 6 and p*p > n
                        profile = factorial_profile(n, d, p)
                        assert profile == [4, 4, 3, 2, 1, 1, 0]
                        assert newton_vertices(profile) == [(0, 4), (4, 1), (6, 0)]
                    if ws['extra_b']:
                        p = ws['extra_b']
                        assert p > 6 and p*p > n
                        profile = factorial_profile(n, d, p)
                        assert profile == [2, 2, 1, 1, 1, 0, 0]
                        assert newton_vertices(profile) == [(0, 2), (2, 1), (5, 0), (6, 0)]
                elif ws['five']:
                    p = ws['five']
                    assert p > max(m, d) and p*p > n
                    assert factorial_profile(n, d, p) == [1]*5+[0]*(m-4)
                else:
                    required.add('five')
                if required or not ws['kummer']:
                    exceptional += 1
                    key = (n, d)
                    used.add(key)
                    assert key in MODULAR_CERTIFICATES, key
                    recorded = MODULAR_CERTIFICATES[key]
                    assert set(recorded) == required, (key, required, recorded)
                    for kind, certificate in recorded.items():
                        check_modular_certificate(n, d, kind, certificate)
                        certificates += 1
        counts[m] = (count, exceptional, certificates)
    assert used == set(MODULAR_CERTIFICATES)
    assert counts == {6: (6215, 181, 182), 7: (65, 7, 7), 8: (65, 8, 6)}
    return counts


def check_cluster(n, d, p, k, expected_cofactor=None):
    g = folded(n, d)
    m = g.degree()
    assert p > k and d % p != 0
    assert vals(g, p) == [1]*k+[0]*(m+1-k)
    h = sp.Poly(sum(g.nth(j)*Z**(j-k) for j in range(k, m+1)), Z, modulus=p)
    assert h.TC() != 0
    assert sp.gcd(h, h.diff()).degree() == 0
    if expected_cofactor is not None:
        assert h == sp.Poly(expected_cofactor, Z, modulus=p)
    return h


def check_exceptional_kummer():
    rows = [
        (12, 2, 7, 4, Z**2-Z-3),
        (19, 3, 11, 4, Z**2-5*Z+4),
        (33, 5, 17, 3, Z**3-Z**2+7*Z-3),
        (31, 4, 17, 4, Z**3+3*Z**2-5*Z-5),
        (17, 2, 11, 5, Z**3-3*Z**2+4*Z-1),
        (25, 3, 17, 6, Z**2-4*Z-1),
        (32, 4, 23, 6, Z**2+11*Z-7),
        (41, 5, 23, 5, Z**3-9*Z**2+11*Z+7),
    ]
    missing = {(n, d) for n, d in MODULAR_CERTIFICATES if not windows(n, d)['kummer']}
    assert missing == {(n, d) for n, d, p, k, h in rows}
    for n, d, p, k, h in rows:
        check_cluster(n, d, p, k, h)
        possible = [a for a in range(d) if k*a % d == 0 and (n//d)*a % d == 0]
        if (n, d) == (12, 2):
            assert possible == [0, 1]
        elif (n, d) == (32, 4):
            assert possible == [0, 2]
        else:
            assert possible == [0]
    for n, d, p, expected_B, expected_D in [(12, 2, 3, 3, 18), (32, 4, 7, 3, 22)]:
        g = folded(n, d)
        discriminant = sp.discriminant(g)
        assert valuation(g.TC(), p) == expected_B
        assert valuation(discriminant, p) == expected_D
        assert expected_B % 2 == 1 and expected_D % 2 == 0


def check_exceptional_cyclotomic_intersections():
    # m even uses the odd m-cycle at the Eisenstein prime; m odd uses
    # the odd (m-1)-cycle at the ordinary Kummer prime. These four pairs
    # instead have the following odd tame inertia cycles, away from d.
    rows = [(27, 4, 17, 4), (31, 4, 17, 4),
            (26, 3, 19, 6), (35, 4, 19, 4)]
    needed = set()
    for n, d in MODULAR_CERTIFICATES:
        m = n//d
        ws = windows(n, d)
        odd_prime = ws['eis'] if m % 2 == 0 else ws['kummer']
        if not odd_prime and d != 2:
            needed.add((n, d))
    assert needed == {(n, d) for n, d, p, k in rows}
    for n, d, p, k in rows:
        assert k % 2 == 0 and p > d
        check_cluster(n, d, p, k)


def cycle_type(permutation):
    seen, lengths = set(), []
    for point in range(len(permutation)):
        if point in seen:
            continue
        here, length = point, 0
        while here not in seen:
            seen.add(here)
            here = permutation[here]
            length += 1
        lengths.append(length)
    return sorted(lengths)


def check_projective_obstruction():
    """Replay the elementary PGL_2(F5) cycle-type exclusion exactly."""
    elements = set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if (a*d-b*c) % 5 == 0:
                        continue
                    values = []
                    for x in range(6):  # infinity is represented by 5
                        numerator = a if x == 5 else (a*x+b) % 5
                        denominator = c if x == 5 else (c*x+d) % 5
                        values.append(5 if denominator == 0 else numerator*pow(denominator, -1, 5) % 5)
                    elements.add(tuple(values))
    assert len(elements) == 120
    types = {tuple(cycle_type(element)) for element in elements}
    assert (2, 4) not in types
    assert (1, 1, 4) in types and (1, 5) in types and (6,) in types


def check_jordan_prime_lemma():
    # Nagura supplies the prime for m>=51. These are every smaller case.
    witnesses = [(8, 9, 5), (10, 13, 7), (14, 21, 11), (22, 25, 13),
                 (26, 33, 17), (34, 37, 19), (38, 45, 23), (46, 50, 29)]
    checked = set()
    for lo, hi, p in witnesses:
        assert p in PRIMES
        for m in range(lo, hi+1):
            assert m < 2*p and p <= m-3
            checked.add(m)
    assert checked == set(range(8, 51))


def ceil_cuberoot(value):
    """The least integer whose cube is >= value, using integers alone."""
    assert value > 0
    lower, upper = 0, 1 << ((value.bit_length()+2)//3)
    while lower+1 < upper:
        middle = (lower+upper)//2
        if middle**3 >= value:
            upper = middle
        else:
            lower = middle
    assert (upper-1)**3 < value <= upper**3
    return upper


def check_quadratic_range():
    # Nagura supplies a prime in (n-d,n] for every d>=26. Check the
    # entire bounded remainder.
    count = 0
    for d in range(2, 26):
        for n in range(2*d, 3*d):
            q = window_prime(n-d, n)
            assert q is not None and q > d
            assert factorial_profile(n, d, q) == [1, 1, 0]
            count += 1
    assert count == 324
    # For d>=175, Rosser--Schoenfeld gives P_(n,d)>2^d. The height
    # comparison is then uniform, because the following inequality
    # persists for every d>=30 after multiplication by 32/27>1.
    assert 32**30 > 125*27**30
    # Check every remaining quadratic pair. Ceiling cube roots give
    # a stronger, entirely integral, sufficient inequality.
    failures = {}
    count = 0
    for d in range(2, 175):
        for n in range(2*d, 3*d):
            two_s = Fraction(2*comb(n, d), comb(n-d, d))
            numerator, denominator = two_s.numerator, two_s.denominator
            qs = PRIMES[bisect_right(PRIMES, n-d):bisect_right(PRIMES, n)]
            prime_product = prod(qs)
            for q in qs:
                assert valuation(numerator, q) == 1
                assert denominator % q
            if prime_product <= ceil_cuberoot(numerator)+3*ceil_cuberoot(denominator):
                failures[n, d] = numerator, denominator, prime_product
            count += 1
    assert count == 15224
    assert failures == {
        (4, 2): (12, 1, 3), (5, 2): (20, 3, 5),
        (6, 3): (40, 1, 5), (8, 3): (56, 5, 7),
        (9, 4): (252, 5, 7), (10, 4): (28, 1, 7),
        (11, 4): (132, 7, 11),
        (10, 5): (504, 1, 7), (12, 5): (528, 7, 11),
    }
    # Five failures have no odd prime divisor of d. In two others,
    # V=H^ell is impossible. The last two are integer-trace cases.
    assert sum(d in (2, 4) for n, d in failures) == 5
    assert failures[8, 3][1] == 5 and 1 < 5 < 2**3
    assert failures[12, 5][1] == 7 and 1 < 7 < 2**5
    t = sp.Symbol('t')
    dickson3 = t**3-3*t
    dickson5 = t**5-5*t**3+5*t
    assert 2*(comb(6, 3)-1) == 38
    assert 2*(comb(10, 5)-1) == 502
    assert [dickson3.subs(t, j) for j in (3, 4)] == [18, 52]
    assert [dickson5.subs(t, j) for j in (3, 4)] == [123, 724]
    assert sp.expand((t+2)*(t-1)**2) == dickson3+2
    assert sp.expand((t+2)*(t*t-t-1)**2) == dickson5+2


def main():
    check_prime_bridge()
    counts = check_bounded_pairs()
    check_exceptional_kummer()
    check_exceptional_cyclotomic_intersections()
    check_projective_obstruction()
    check_jordan_prime_lemma()
    check_quadratic_range()
    print('PASS: prime-gap bridge to x>=48 (9/8) and x>=140 (16/15)')
    print('PASS: all bounded parameter pairs and modular certificates:', counts)
    print('PASS: eight exceptional Kummer proofs and four odd-inertia replacements')
    print('PASS: PGL2(F5) exclusion and every bounded Jordan-prime case')
    print('PASS: all 324 quadratic prime windows, 15,224 height cases, and all nine small exceptions')


if __name__ == '__main__':
    main()
