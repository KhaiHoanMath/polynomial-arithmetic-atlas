// Independent modular-polynomial verification for the large-degree Taylor range.
// g++ -O3 -std=c++17 verify_taylor.cpp -o verify_taylor && ./verify_taylor 1000000
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using Poly=std::vector<int>;
int power(int b,int e,int p) {
    int64_t r=1,a=b;
    for(;e;e/=2,a=a*a%p) if(e%2) r=r*a%p;
    return int(r);
}
void trim(Poly& f) { while(!f.empty() && f.back()==0) f.pop_back(); }
bool separable(int degree,int delta,int p) {
    if(degree<2)return true;
    Poly a(degree+1,1),b(degree);
    for(int j=degree;j>=1;j--) {
        int64_t v=2*j+delta;
        a[j-1]=int(a[j]*v%p*(v-1)%p);
        b[j-1]=int(int64_t(j)*a[j]%p);
    }
    while(b.size()>1) {
        auto inv=power(b.back(),p-2,p);
        while(a.size()>=b.size()){
            size_t start=a.size()-b.size();
            int64_t w=int64_t(inv)*a.back()%p;
            for(size_t j=0;j<b.size();j++){
                auto c=(a[start+j]-w*b[j])%p;
                a[start+j]=int(c<0?c+p:c);
            }
            trim(a);
        }
        std::swap(a,b);
    }
    return !b.empty();
}
int main(int argc,char**argv){
    int limit=argc>1?std::stoi(argv[1]):10000;
    if(limit<16 || limit>20000000)throw std::invalid_argument("range 16..20000000");
    int top=2*limit+1;
    std::vector<bool> prime(top+1,true); prime[0]=prime[1]=false;
    for(int i=2;i<=top/i;i++)if(prime[i])for(int j=i*i;j<=top;j+=i)prime[j]=false;
    int exceptions=0;
    for(int m=1;m<=limit;m++){
        int upper=std::min(m-3,(2*m+1)/3),q=upper;
        while(q>m/2 && !prime[q])q--;
        bool jordan=q>m/2 && q>=3 && int64_t(q)*q>2*m+1;
        for(int d=0;d<=1;d++){
            std::array<bool,2> found{};
            for(int p=2*m+d;p>m && !(found[0]&&found[1]);p--){
                if(p==2 || !prime[p])continue;
                int k=(p+1-2*d)/2,odd=k%2;
                if(found[odd]|| (odd && k==m))continue;
                if(separable(m-k,1-d,p))found[odd]=true;
            }
            if(!jordan || !found[0] || !found[1]){
                std::cout<<m<<" "<<d<<"\n";exceptions++;
                if(m>7 && m!=14 && m!=15)return 1;
            }
        }
    }
    std::cout<<"Verified both parities for every m through "<<limit
             <<"; "<<exceptions<<" small instances use the separate certificate.\n";
    return exceptions==18?0:2;
}
