#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
int main(){
 constexpr int cutoff=1<<20,lim=2*cutoff;
 std::vector<bool> prime(lim+1,true);prime[0]=prime[1]=false;
 for(int p=2;p*p<=lim;p++)if(prime[p])for(int j=p*p;j<=lim;j+=p)prime[j]=false;
 std::vector<int> bad;long long checks=0;
 for(int n=4;n<cutoff;n++){
  int g=0;
  for(int q=n+1;q<=2*n-3;q++)if(prime[q]){
   int j=(q+1)/2;assert(1<=j&&j<n);
   int v=(n-j)/std::gcd(n,j);g=std::gcd(g,v);checks++;
   if(g==1)break;
  }
  if(g!=1)bad.push_back(n);
 }
 std::cout<<"{\"cutoff\":"<<cutoff<<",\"checked_indices\":"<<cutoff-4<<",\"prime_records_examined\":"<<checks<<",\"exceptions\":[";
 for(unsigned i=0;i<bad.size();i++){if(i)std::cout<<",";std::cout<<bad[i];}
 std::cout<<"]}\n";
}
