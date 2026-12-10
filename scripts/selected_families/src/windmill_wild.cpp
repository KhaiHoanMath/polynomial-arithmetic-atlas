// All odd n == 1 (mod 8) up to 4,000,000,000 and all odd primes p | n-1.
// Compile: g++ -O3 -std=c++17 windmill_wild.cpp -o windmill_wild
// For n=8k+1, test p^2*n^n + p*(8k)^(8k) for quadratic nonresidues.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>

using u64 = std::uint64_t;
using u32 = std::uint32_t;

static constexpr u64 top = 500000000ULL;  // largest k allowed (one extra at equality)
static constexpr u32 bound = 23000;        // >= sqrt(top)
static_assert(u64(bound)*bound >= top);
static_assert(u64(bound)*bound < (u64(1)<<33));

// e>0 in all calls. q<=10000, all multiplications in the loop are <10^8.
static inline u32 power(u64 b, u64 e, u32 q) {
    u32 a=b%q;
    if (!a) return 0;
    u32 r=1;
    for (u32 j=e%(q-1); j; j>>=1) {
        if (j&1) r=r*a%q;
        a=a*a%q;
    }
    return r;
}

template<u32 Q> struct Table {
    // m=8k. Changing k by period fixes m modulo Q and Q-1.
    static constexpr u32 period=Q*((Q-1)/std::gcd(Q-1,8u));
    std::array<unsigned char,period*Q> ok{};
    Table() {
        std::array<unsigned char,Q> sq{};
        for (u32 i=0;i<Q;++i) sq[(i*i)%Q]=1;
        for (u32 k=1;k<=period;++k) {
            u32 m=8*k, a=power(m+1,m+1,Q), b=power(m,m,Q);
            for (u32 p=0;p<Q;++p)
                ok[(k%period)*Q+p]=sq[(p*p*a+p*b)%Q];
        }
    }
    inline bool test(u64 k,u64 p) const {return ok[(k%period)*Q+p%Q];}
};

static const Table<3> f3;
static const Table<5> f5;
static const Table<7> f7;
static const Table<11> f11;
static const Table<13> f13;
static const Table<17> f17;
static const Table<19> f19;
static const Table<23> f23;
static const Table<29> f29;
static const Table<31> f31;
static const Table<37> f37;
static const Table<41> f41;

static std::vector<u32> primes;
static u64 np=0, pairs=0, passed=0, failed=0;
static u32 last=0;
static void finish(u64 k,u64 p) {
    ++passed;
    u64 m=8*k;
    for (u32 q:primes) {
        if (q<=41) continue;
        if (q>10000) break;
        u64 t=p%q;
        u64 c=(t*t*power(m+1,m+1,q)+t*power(m,m,q))%q;
        if (power(c,(q-1)/2,q)==q-1) {
            last=std::max(last,q);
            return;
        }
    }
    std::printf("unresolved n=%llu p=%llu\n",(unsigned long long)m+1,(unsigned long long)p);
    ++failed;
}
static void run_prime(u64 p) {
    ++np;
    pairs+=top/p;
    for (u64 k=p;k<=top;k+=p) {
        if (!(f17.test(k,p) & f13.test(k,p) & f11.test(k,p) & f7.test(k,p))) continue;
        if (!(f19.test(k,p) & f5.test(k,p) & f23.test(k,p) & f3.test(k,p))) continue;
        if (!(f29.test(k,p) & f31.test(k,p) & f37.test(k,p) & f41.test(k,p))) continue;
        finish(k,p);
    }
}

int main() {
    std::vector<bool> sieved(bound+1,false);
    for (u32 p=3;p<=bound;p+=2) if (!sieved[p]) {
        primes.push_back(p);
        for (u64 t=u64(p)*p;t<=bound;t+=2*p) sieved[t]=true;
    }
    constexpr u32 block=1u<<18;
    std::vector<unsigned char> composite(block);
    for (u64 lo=3;lo<=top;lo+=2*block) {
        std::fill(composite.begin(),composite.end(),0);
        u64 hi=std::min(lo+2*block,top+1);
        for (u64 p:primes) {
            if (p*p>=hi) break;
            u64 t=std::max(p*p,((lo+p-1)/p)*p);
            if (!(t&1)) t+=p;
            for (;t<hi;t+=2*p) composite[(t-lo)/2]=1;
        }
        for (u64 p=lo;p<hi;p+=2) if (!composite[(p-lo)/2]) run_prime(p);
        if (((lo-3)/(2*block))%512==0) {
            std::fprintf(stderr,"p through %llu, %llu pairs, %llu unresolved\n",
             (unsigned long long)hi-1,(unsigned long long)pairs,(unsigned long long)failed);
        }
    }
    std::printf("Odd primes: %llu\nPairs: %llu\nPassed through 41: %llu\nLargest witness prime: %u\nUnresolved: %llu\n",
           (unsigned long long)np,(unsigned long long)pairs,(unsigned long long)passed,last,(unsigned long long)failed);
    if (failed!=0) return 1;
    std::puts("All odd wild windmill tests passed.");
}
