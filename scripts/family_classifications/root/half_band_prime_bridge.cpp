#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
// Exact finite S_n criterion for alpha=a/2, a=-35,-33,...,91.
// Each prime q>n with j=(q-a)/2 in [1,n-1] gives one tame j-cycle.
// A gcd-one set of cycles j>n/2 proves primitivity; one cycle fixing
// at least three points gives A_n by Jones; one even j gives S_n.
int main(){
 constexpr int C=1<<20, LIM=2*C+100;
 std::vector<bool> prime(LIM+1,true);prime[0]=prime[1]=false;
 for(int p=2;p*p<=LIM;p++)if(prime[p])for(int k=p*p;k<=LIM;k+=p)prime[k]=false;
 uint64_t total=0,success=0;
 std::cout<<"{\"cutoff\":"<<C<<",\"shapes\":[";
 bool first=true;
 for(int a=-35;a<=91;a+=2){
  if(!first)std::cout<<",";first=false;
  std::vector<int> bad,packet_bad;
  for(int n=5;n<C;n++){
   int dg=n;bool odd=false,jones=false,packet=false;
   int lo=std::max(n+1,a+2);if(lo%2==0)++lo;
   int hi=2*n+a-2;
   for(int q=lo;q<=hi;q+=2)if(prime[q]){
    int j=(q-a)/2;assert(j>=1&&j<n);
    packet=true;
    if(j%2==0)odd=true;
    if(j>=2&&j<=n-3)jones=true;
    if(2*j>n)dg=std::gcd(dg,j);
    if(dg==1&&odd&&jones)break;
   }
   total++;
   if(dg==1&&odd&&jones)success++;else bad.push_back(n);
   if(!packet)packet_bad.push_back(n);
  }
  std::cout<<"{\"a\":"<<a<<",\"exceptions\":[";
  for(size_t i=0;i<bad.size();i++){if(i)std::cout<<",";std::cout<<bad[i];}
  std::cout<<"],\"packet_exceptions\":[";
  for(size_t i=0;i<packet_bad.size();i++){if(i)std::cout<<",";std::cout<<packet_bad[i];}
  std::cout<<"]}";
 }
 std::cout<<"],\"total_cases\":"<<total<<",\"successes\":"<<success<<",\"exceptions\":"<<(total-success)<<"}\n";
}
