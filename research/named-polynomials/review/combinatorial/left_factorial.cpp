// Verify the shifted Eisenstein condition for the derangement polynomial d_(p+1)/X.
// Usage: c++ -std=c++17 -O3 left_factorial.cpp -o check && ./check [limit]
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

int main(int argc, char** argv) {
    int limit = argc > 1 ? std::stoi(argv[1]) : 100000;
    if (limit < 3 || limit > 1000000) return 2;
    std::vector<bool> prime(limit + 1, true);
    for (int d = 2; d <= limit / d; ++d)
        if (prime[d]) for (int i = d*d; i <= limit; i += d) prime[i] = false;
    int count = 0;
    for (int p = 3; p <= limit; p += 2) {
        if (!prime[p]) continue;
        ++count;
        int factorial = 1, total = 1;
        for (int k = 1; k < p; ++k) {
            factorial = int(std::int64_t(factorial) * k % p);
            total += factorial;
            if (total >= p) total -= p;
        }
        if (factorial != p-1) return 1;
        if (total == 1) std::cout << "exception " << p << '\n';
    }
    std::cout << count << " odd primes through " << limit << '\n';
}
