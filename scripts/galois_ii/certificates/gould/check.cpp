/* Run with g++ -std=c++17 -O2 check.cpp -o check && ./check > exceptions.txt */
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
#include <cassert>
using namespace std;
using ll=long long;
vector<int> primes;
bool test(ll v){
 for(int p:primes){
   if(ll(p)*p>v)return true;
   if(v%p==0)return false;
 }
 assert(false);
 return false;
}
int main(){
  int limit=1476*100;
  vector<char> prime(limit,1); prime[0]=prime[1]=0;
  vector<int> prev(limit);
  for(int j=2;j<limit;j++){
    if(prime[j]){
      primes.push_back(j);
      for(int i=2*j;i<limit;i+=j) prime[i]=0;
    }
    prev[j]=prime[j]?j:prev[j-1];
  }
  ll count=0,exceptions=0;
  for(int d=2;d<1476;d++)for(int m=3;m<100;m++)for(int n=m*d;n<m*d+d;n++){
    count++;
    if(prev[n-d]>max(n/2,n-2*d)) continue;
    if(m==4)assert(d==3&&n==13);
    int g=0;for(int p=prev[n];p>n/2&&g!=1;p=prev[p-1]) g=gcd(g,(n-p)/d);
    if(g!=1){exceptions++;cout<<n<<" "<<d<<" "<<m<<" "<<g<<"\n";}
  }
  cerr<<count<<" small triples, "<<exceptions<<" exceptions\n";
  int blocks=0;
  for(int d=2;d<1476;d++){
    for(ll M=100*d; M<20000000000LL;M=M*3/2){
      blocks++;
      vector<ll> v;
      bool chain=false;
      ll start=0;
      for(ll q=M;q*4>M*3 && v.size()<150;q--){
        if(!test(q))continue;
        if(v.empty()||v.back()-q>d)start=q;
        v.push_back(q);
        if(start-q>=d){chain=true;break;}
      }
      assert(v.size());
      if(chain)continue;
      for(int r=0;r<d;r++){
        ll g=0;
        for(ll q:v)g=gcd(g,(v[0]-r+d-1)/d-(q-r+d-1)/d);
        if(g!=1&&!(g==2&&d==3&&r==1)){
          cerr<<M<<" "<<d<<" "<<r<<" "<<g<<"\n";
          assert(false);
        }
      }
    }
  }
  cerr<<blocks<<" large blocks checked\n";
}
