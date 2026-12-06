// Independent replay: Euler's criterion and primes searched in ascending order.
// Usage: c++ -O3 -std=c++17 replay_logarithms.cpp -o replay && ./replay 1000000000
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = std::uint64_t;

Integer modular_power(Integer base, Integer exponent, Integer p) {
    Integer value = 1;
    for (Integer bit = Integer(1) << 31; bit; bit >>= 1) {
        value = value * value % p;
        if (exponent & bit) value = value * base % p;
    }
    return value;
}

bool nonresidue(Integer a, Integer p) {
    return modular_power(a % p, (p - 1) / 2, p) == p - 1;
}

int main(int argc, char** argv) {
    const Integer limit = argc == 2 ? std::stoull(argv[1]) : 100000000;
    if (limit < 25 || limit > 1000000000) throw std::invalid_argument("25 <= limit <= 10^9 required");
    std::vector<bool> prime(limit / 2 + 1, true);
    prime[0] = false;
    for (Integer p = 3; p * p <= limit; p += 2) if (prime[p / 2]) {
        for (Integer s = p * p; s <= limit; s += 2 * p) prime[s / 2] = false;
    }
    Integer odd_witnesses = 0, remaining = 0, nontrivial_dyadic = 0;
    for (Integer low = 8; low <= limit; low *= 2) {
        // In each quarter, only one of the two residues 1,5 mod 8 can remain,
        // and in the quarters with w=3 or 7 neither residue remains.
        for (unsigned part = 0; part < 4; ++part) {
            const Integer begin = low + part * low / 4;
            const Integer end = std::min(limit + 1, begin + low / 4);
            const std::array<Integer,4> correction = {3,7,1,5};
            for (Integer n = begin + (5 - begin % 4) % 4; n < end; n += 4) {
                if (n == 25) continue;
                if (n % 8 != correction[part]) { ++nontrivial_dyadic; continue; }
                bool found = false;
                const Integer root = Integer(std::sqrt(double(n)));
                if (root * root != n) {
                    const Integer start = (n / 2 + 1) | 1;
                    for (Integer p = start; p < n; p += 2) {
                        if (prime[p / 2] && nonresidue(n, p)) { found = true; break; }
                    }
                }
                const Integer start = (n / 3 + 1) | 1;
                for (Integer p = start; !found && 2 * p <= n; p += 2) {
                    if (p < 5 || p * p <= n || n % p == 0 || !prime[p / 2]) continue;
                    const Integer inv_three = (2 * p % 3 == 2) ? (2 * p + 1) / 3 : (p + 1) / 3;
                    // Compute n*(2^n+1)/3 itself up to the square factor 2^(n-1).
                    const Integer unit = ((modular_power(2, n, p) + 1) % p * inv_three % p) * (n % p) % p;
                    if (nonresidue(unit, p)) found = true;
                }
                if (found) ++odd_witnesses;
                else { ++remaining; std::cerr << "Unresolved degree " << n << '\n'; }
            }
        }
    }
    const Integer needed = (limit - 1) / 4 + 1 - 3; // remove 1, 5 and 25
    std::cout << "dyadic=" << nontrivial_dyadic << " odd=" << odd_witnesses << " unresolved=" << remaining << '\n';
    return (nontrivial_dyadic + odd_witnesses == needed && remaining == 0) ? 0 : 1;
}
