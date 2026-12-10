// Primes yielding Jordan cycles. All r at once except in the fallback loop.
#include <vector>
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
using namespace std;
using U=std::uint64_t;
int main(){
    constexpr int N=150000000;
    vector<bool> prime(N+1,true);
    prime[0]=prime[1]=false;
    for(int i=2;i*i<=N;++i)if(prime[i])
        for(int j=i*i;j<=N;j+=i)prime[j]=false;
    vector<int> prev(300001);
    for(int i=1;i<=300000;++i) prev[i]=prime[i]?i:prev[i-1];
    U small=0,single=0,extra=0;
    for(int d=2;d<500;++d) for(int m=65;m<300000;++m){
        int h=prev[m-3];
        if(h>d*d && h*(d+1)>d*m+d-1){
            ++small;continue;
        }
        // For s=d*h and consecutive primes a<=s<b, b-a<=d
        // ensures (s-d+r,s+r] contains a prime for every 0<=r<d.
        bool found=false;
        for(int j=h;j>(m+1)/2;j=prev[j-1]){
            int a=d*j,b=a+1;
            while(!prime[a])--a;
            while(!prime[b])++b;
            if(b-a<=d){found=true;break;}
        }
        if(found){++single;continue;}
        ++extra;
        for(int r=0;r<d;++r){
            bool got=false;
            for(int j=h;j>(m+1)/2&&!got;j=prev[j-1]){
                for(int t=d*j+r;t>d*(j-1)+r;--t)
                    if(prime[t]){got=true;break;}
            }
            if(!got){
                printf("Missing d=%d m=%d r=%d\n",d,m,r);
                return 1;
            }
        }
    }
    printf("Small place: %llu\nSingle large-place interval: %llu\nIndividual remainders: %llu\n",(unsigned long long)small,(unsigned long long)single,(unsigned long long)extra);
}
