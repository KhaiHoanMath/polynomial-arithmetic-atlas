// An exhaustive square-class certificate for F_n = 1 + sum_{j=1}^n X^j/j.
// Build: c++ -O3 -std=c++17 logarithm_sieve.cpp -o logarithm_sieve
// Run:   ./logarithm_sieve 100000000
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;

int jacobi(U a, U b) {
    if (b == 0 || b % 2 == 0) throw std::invalid_argument("positive odd denominator required");
    int value = 1;
    a %= b;
    while (a != 0) {
        while (a % 2 == 0) {
            a /= 2;
            if (b % 8 == 3 || b % 8 == 5) value = -value;
        }
        if (a % 4 == 3 && b % 4 == 3) value = -value;
        const U old_b = b;
        b = a;
        a = old_b % b;
    }
    return b == 1 ? value : 0;
}

U power_mod(U a, U n, U modulus) {
    U value = 1;
    while (n) {
        if (n % 2) value = value * a % modulus;
        a = a * a % modulus;
        n /= 2;
    }
    return value;
}

int main(int argc, char** argv) {
    U limit = argc == 2 ? std::stoull(argv[1]) : 100000000;
    if (limit < 9 || limit > 1000000000) throw std::invalid_argument("limit must lie in [9, 1000000000]");
    std::vector<bool> composite(limit + 1);
    composite[0] = composite[1] = true;
    for (U p = 2; p * p <= limit; ++p) {
        if (!composite[p]) for (U k = p * p; k <= limit; k += p) composite[k] = true;
    }
    enum { published, dyadic, single_term, two_terms, uncovered };
    std::array<U, 5> counts{};
    U binary_power = 1;
    U next_square_root = 1;
    for (U n = 1; n <= limit; ++n) {
        if (2 * binary_power <= n) binary_power *= 2;
        if (next_square_root * next_square_root < n) ++next_square_root;
        if (n == 1 || n % 4 != 1 || n == 5 || n == 25) {
            ++counts[published];
            continue;
        }
        constexpr std::array<U, 4> unit = {3, 7, 1, 5};
        const U piece = (4 * n) / binary_power - 4;
        if ((n * unit.at(piece)) % 8 != 1) {
            ++counts[dyadic];
            continue;
        }
        bool found = false;
        if (next_square_root * next_square_root != n) {
            for (U p = n - 2; 2 * p > n; p -= 2) {
                if (!composite[p] && jacobi(n, p) == -1) {
                    ++counts[single_term];
                    found = true;
                    break;
                }
            }
        }
        if (found) continue;
        U p = n / 2;
        if (p % 2 == 0) --p;
        for (; p >= 5 && 3 * p > n; p -= 2) {
            if (composite[p] || p * p <= n || n % p == 0) continue;
            // The inverse of 3 and 3 define the same quadratic character.
            const U a = (n % p) * (3 * (1 + power_mod(2, n, p)) % p) % p;
            if (jacobi(a, p) == -1) {
                ++counts[two_terms];
                found = true;
                break;
            }
        }
        if (!found) {
            std::cout << "No witness for " << n << '\n';
            ++counts[uncovered];
        }
    }
    std::cout << "range 1.." << limit << "\npublished " << counts[published]
              << "\ndyadic " << counts[dyadic] << "\nsingle term " << counts[single_term]
              << "\ntwo terms " << counts[two_terms] << "\nuncovered " << counts[uncovered] << '\n';
    return counts[uncovered] == 0 ? EXIT_SUCCESS : EXIT_FAILURE;
}
