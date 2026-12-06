// Replay square degrees with descending primes, Euler's criterion, and
// deterministic strong-prime tests. Requires GCC or Clang with 128-bit integers.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

using Integer = std::uint64_t;

Integer modular_product(Integer x, Integer y, Integer modulus) {
    return static_cast<Integer>(static_cast<__uint128_t>(x) * y % modulus);
}

Integer modular_power(Integer base, Integer power, Integer modulus) {
    Integer result = 1;
    while (power != 0) {
        if (power & 1) result = modular_product(result, base, modulus);
        base = modular_product(base, base, modulus);
        power >>= 1;
    }
    return result;
}

bool is_prime(Integer n) {
    // Sorenson and Webster, Math. Comp. 86 (2017), Theorem 1.1:
    // the least strong pseudoprime for these twelve bases exceeds 2^64.
    constexpr std::array<Integer, 12> bases = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    for (Integer p : bases) if (n % p == 0) return n == p;
    Integer odd = n - 1;
    unsigned twists = 0;
    while (odd % 2 == 0) {
        ++twists;
        odd /= 2;
    }
    for (Integer base : bases) {
        Integer value = modular_power(base, odd, n);
        if (value == 1 || value == n - 1) continue;
        unsigned j = 1;
        while (j < twists && value != n - 1) {
            value = modular_product(value, value, n);
            ++j;
        }
        if (value != n - 1) return false;
    }
    return true;
}

int main(int argc, char** argv) {
    Integer bound = argc == 2 ? std::stoull(argv[1]) : 100000000;
    if (bound < 5 || bound > 100000000) throw std::invalid_argument("5 <= root bound <= 100000000");
    Integer dyadic = 0, two_terms = 0, top = 8;
    for (Integer s = 3; s <= bound; s += 2) {
        const Integer n = s * s;
        if (n == 25) continue;
        while (2 * top <= n) top *= 2;
        // An odd square has dyadic square class exactly on this binary window.
        if (2 * n < 3 * top || 4 * n >= 7 * top) {
            ++dyadic;
            continue;
        }
        Integer p = (n - 1) / 2;
        if (p % 2 == 0) --p;
        for (; 3 * p > n; p -= 2) {
            if (p < 5 || n % p == 0 || !is_prime(p)) continue;
            // The division by 3 computes a representative directly.
            const Integer inv_three = p % 3 == 1 ? (2 * p + 1) / 3 : (p + 1) / 3;
            const Integer unit = modular_product(modular_power(2, n, p) + 1, inv_three, p);
            if (modular_power(unit, (p - 1) / 2, p) == p - 1) break;
        }
        if (3 * p <= n) throw std::runtime_error("no witness at degree " + std::to_string(n));
        ++two_terms;
    }
    const Integer literature = bound / 2 + 2;  // even squares and degrees 1,25
    std::cout << "Square degrees " << bound << ", published " << literature
              << ", dyadic " << dyadic << ", two-term " << two_terms << '\n';
    return literature + dyadic + two_terms == bound ? 0 : 1;
}
