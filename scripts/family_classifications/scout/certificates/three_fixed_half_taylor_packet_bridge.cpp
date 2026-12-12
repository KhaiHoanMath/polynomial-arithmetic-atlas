#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
int main(){
 constexpr int cutoff=1<<20,lim=2*cutoff+5;
 std::vector<bool> prime(lim+1,true);prime[0]=prime[1]=false;
 for(int p=2;p*p<=lim;p++)if(prime[p])for(int j=p*p;j<=lim;j+=p)prime[j]=false;
 std::cout<<"{\"cutoff\":"<<cutoff<<",\"rows\":[";
 bool first=true;
 for(int a:{-1,3,5}){
  std::vector<std::pair<int,int>> bad;long long checks=0;
  for(int n=4;n<cutoff;n++){
   int g=0;
   for(int q=n+1;q<=2*n+a-2;q++)if(prime[q]){
    int j=(q-a)/2;if(j<1||j>=n)continue;
    assert(a+2*j==q&&1LL*q*q>a+2*n);
    int v=j/std::gcd(n,j);g=std::gcd(g,v);checks++;
    if(g==1)break;
   }
   if(g!=1)bad.push_back({n,g});
  }
  if(!first)std::cout<<",";first=false;
  std::cout<<"{\"a\":"<<a<<",\"checked_indices\":"<<cutoff-4<<",\"prime_records_examined\":"<<checks<<",\"exceptions\":[";
  for(unsigned i=0;i<bad.size();i++){if(i)std::cout<<",";std::cout<<"["<<bad[i].first<<","<<bad[i].second<<"]";}
  std::cout<<"]}";
 }
 std::cout<<"]}\n";
}
