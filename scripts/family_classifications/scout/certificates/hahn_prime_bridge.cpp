#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

// Exact finite bridge for the centered Hahn pair group.
// For shape r=0,...,13, n=2m+eps, P=n+2r+1+eps is odd.
// A prime q=P+2k gives a single (m-k)-cycle.  Two witnesses,
// gcd(k,m)=1 and m-k even, with 3<=k<m/2, prove primitivity,
// alternating containment by Jones, and oddness.
int main() {
  constexpr int C = 1<<20;
  constexpr int L = 3*C/2+100;
  std::vector<bool> prime(L+1,true);
  prime[0]=prime[1]=false;
  for(int p=2;p*p<=L;p++) if(prime[p])
    for(int j=p*p;j<=L;j+=p) prime[j]=false;
  uint64_t total=0, success=0, failure=0;
  std::cout<<"{\"cutoff\":"<<C<<",\"shapes\":[";
  for(int r=0;r<=13;r++) {
    if(r) std::cout<<",";
    uint64_t s=0;std::vector<int> bad;
    for(int eps=0;eps<=1;eps++) for(int m=1;;m++) {
      int n=2*m+eps,P=n+2*r+1+eps;
      if(P>=C) break;
      bool primitive=false,odd=false;
      for(int k=3;2*k<m;k++) if(prime[P+2*k]) {
        if(std::gcd(k,m)==1) primitive=true;
        if((m-k)%2==0) odd=true;
        if(primitive&&odd)break;
      }
      ++total;
      if(primitive&&odd){++s;++success;}
      else{bad.push_back(n);++failure;}
    }
    std::sort(bad.begin(),bad.end());
    std::cout<<"{\"r\":"<<r<<",\"successes\":"<<s<<",\"exceptions\":[";
    for(size_t i=0;i<bad.size();i++){if(i)std::cout<<",";std::cout<<bad[i];}
    std::cout<<"]}";
  }
  std::cout<<"],\"total_cases\":"<<total<<",\"successes\":"<<success<<",\"exceptions\":"<<failure<<"}\n";
}
