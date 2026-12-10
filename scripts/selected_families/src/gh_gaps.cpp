// A gap bound for the finite part of the Gould-Hopper argument.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <vector>
using U=std::uint64_t;
int main(){
    const U last=30000001001ULL, cap=174000, width=1<<17;
    static_assert(U(174000)*174000>30000001001ULL);
    std::vector<unsigned char> v(cap+1,1),r(width);
    std::vector<U> primes;
    for(U p=3;p<=cap;p+=2) if(v[p]){
        primes.push_back(p);
        for(U i=p*p;i<=cap;i+=p*2)v[i]=0;
    }
    U prev=2,best=0,first=0,count=1;
    for(U a=3;a<=last;a+=2*width){
        std::fill(r.begin(),r.end(),1);
        U end=std::min(last+1,a+2*width);
        for(U p:primes){
            if(p*p>=end)break;
            U t=std::max(p*p,(a+p-1)/p*p);
            if(!(t&1))t+=p;
            for(U i=(t-a)/2;i<width;i+=p)r[i]=0;
        }
        for(U j=0;a+2*j<end;++j)if(r[j]){
            ++count;
            U p=a+2*j;
            if(p-prev>best){
                best=p-prev;first=prev;
                std::fprintf(stderr,"new gap %llu after %llu\n",(unsigned long long)best,(unsigned long long)first);
            }
            prev=p;
        }
    }
    std::printf("Primes through 30000001001: %llu\nMaximum gap: %llu after %llu\nLast prime: %llu\n",(unsigned long long)count,(unsigned long long)best,(unsigned long long)first,(unsigned long long)prev);
    if(best>500||prev<=30000000000ULL)return 1;
    return 0;
}
