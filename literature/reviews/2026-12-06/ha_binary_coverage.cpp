// Verify the binary coefficient-prescription cases left by Chen, Theorem 1.1(c).
// Compile with a C++20 compiler and run:
//   c++ -std=c++20 -O3 ha_binary_coverage.cpp -o ha_binary_coverage
//   ./ha_binary_coverage
// No additional libraries, inputs, or network access are needed.

#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <random>

using Word = std::uint64_t;
constexpr int block_count = 40;
constexpr int witness_count = 64 * block_count;
using WitnessMask = std::array<Word, block_count>;

int degree(Word polynomial) {
    return static_cast<int>(std::bit_width(polynomial)) - 1;
}

Word polynomial_remainder(Word dividend, Word divisor) {
    while (dividend && degree(dividend) >= degree(divisor)) {
        dividend ^= divisor << (degree(dividend) - degree(divisor));
    }
    return dividend;
}

Word polynomial_gcd(Word first, Word second) {
    while (second) {
        Word remainder = polynomial_remainder(first, second);
        first = second;
        second = remainder;
    }
    return first;
}

Word square_mod(Word value, Word modulus, int n) {
    Word term = value;
    Word result = 0;
    while (value) {
        if (value & 1) result ^= term;
        value >>= 1;
        term <<= 1;
        if (term & (Word(1) << n)) term ^= modulus;
    }
    return result;
}

bool irreducible(Word polynomial, int n) {
    // A reducible degree-n polynomial has an irreducible factor of degree i <= n/2.
    // Each such factor divides X^(2^i) - X. This test also detects repeated factors.
    Word power = 2;  // The word 2 encodes X.
    for (int i = 1; i <= n / 2; ++i) {
        power = square_mod(power, polynomial, n);
        if (polynomial_gcd(polynomial, power ^ 2) != 1) return false;
    }
    return true;
}

Word binomial(int n, int k) {
    Word result = 1;
    for (int i = 1; i <= k; ++i) result = result * (n - i + 1) / i;
    return result;
}

struct CoverageCheck {
    int n;
    Word nonleading_positions;
    std::array<Word, witness_count> polynomials{};
    std::array<WitnessMask, 64> witnesses_with_one{};
    Word assignments_checked = 0;

    explicit CoverageCheck(int degree_to_test)
        : n(degree_to_test), nonleading_positions((Word(1) << n) - 1) {
        // The fixed seed makes the search reproducible. Coverage is tested exhaustively.
        std::mt19937_64 generator(n);
        for (int row = 0; row < witness_count; ++row) {
            Word polynomial;
            do {
                polynomial = (Word(1) << n) | (generator() & nonleading_positions) | 1;
            } while (!irreducible(polynomial, n));
            polynomials[row] = polynomial;
            for (int position = 1; position < n; ++position) {
                if ((polynomial >> position) & 1) {
                    witnesses_with_one[position][row / 64] |= Word(1) << (row % 64);
                }
            }
        }
    }

    bool verify(const WitnessMask& matching_rows, int first, int remaining) {
        if (remaining == 1) {
            // Among witnesses matching this prefix, each possible last position
            // must attain both 0 and 1. Accumulate all those checks in one word.
            Word eligible = nonleading_positions & (~Word(0) << first);
            Word seen_one = 0;
            Word seen_zero = 0;
            for (int block = 0; block < block_count; ++block) {
                for (Word rows = matching_rows[block]; rows; rows &= rows - 1) {
                    Word witness = polynomials[64 * block + std::countr_zero(rows)];
                    seen_one |= witness;
                    seen_zero |= ~witness;
                    if ((seen_one & seen_zero & eligible) == eligible) {
                        assignments_checked += 2 * (n - first);
                        return true;
                    }
                }
            }
            return false;
        }
        // Increasing indices give each chosen position set exactly one order.
        for (int position = first; position <= n - remaining; ++position) {
            WitnessMask matching_zero{}, matching_one{};
            for (int block = 0; block < block_count; ++block) {
                Word ones = witnesses_with_one[position][block];
                matching_one[block] = matching_rows[block] & ones;
                matching_zero[block] = matching_rows[block] & ~ones;
            }
            if (!verify(matching_zero, position + 1, remaining - 1) ||
                !verify(matching_one, position + 1, remaining - 1)) return false;
        }
        return true;
    }
};

int main() {
    for (int n : {52, 53, 60}) {
        int prescribed = n / 10;
        CoverageCheck check(n);
        WitnessMask all_rows{};
        all_rows.fill(~Word(0));
        Word expected_assignments = (Word(1) << prescribed) * binomial(n - 1, prescribed);
        if (!check.verify(all_rows, 1, prescribed) ||
            check.assignments_checked != expected_assignments) {
            std::cerr << "Coverage failed in degree " << n << '\n';
            return EXIT_FAILURE;
        }
        std::cout << "degree=" << n << " prescribed=" << prescribed
                  << " witnesses=" << witness_count
                  << " assignments_verified=" << check.assignments_checked << '\n';
    }
}
