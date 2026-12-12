#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
int oddpart(int v){while(v%2==0)v/=2;return v;}
int main(){
 constexpr int cutoff=1<<20,lim=2*cutoff;
 std::vector<bool> prime(lim+1,true);prime[0]=prime[1]=false;
 for(int p=2;p*p<=lim;p++)if(prime[p])for(int j=p*p;j<=lim;j+=p)prime[j]=false;
 std::vector<std::pair<int,int>> badw,badx,badz;long long checks=0;
 for(int m=2;m<cutoff;m++){
  int gw=0,gx=0,gz=0;
  for(int q=m+1;q<=2*m-1;q++)if(prime[q]){
   int j=(q-1)/2;assert(1<=j&&j<m);
   int vw=(m-j)/std::gcd(m,j),vx=2*j/std::gcd(2*j,m-j),vz=j/std::gcd(m,j);
   assert(oddpart(vx)==oddpart(vz));
   gw=std::gcd(gw,vw);gx=std::gcd(gx,oddpart(vx));gz=std::gcd(gz,oddpart(vz));checks++;
   if(gw==1&&gx==1&&gz==1)break;
  }
  if(gw!=1)badw.push_back({m,gw});
  if(gx!=1)badx.push_back({m,gx});
  if(gz!=1)badz.push_back({m,gz});
 }
 auto out=[](const std::vector<std::pair<int,int>>&v){
  std::cout<<"[";for(unsigned i=0;i<v.size();i++){if(i)std::cout<<",";std::cout<<"["<<v[i].first<<","<<v[i].second<<"]";}std::cout<<"]";
 };
 std::cout<<"{\"cutoff\":"<<cutoff<<",\"checked_indices\":"<<cutoff-2<<",\"prime_records_examined\":"<<checks<<",\"fold_exceptions\":";
 out(badw);std::cout<<",\"x_odd_exceptions\":";out(badx);std::cout<<",\"z_odd_exceptions\":";out(badz);std::cout<<"}\n";
}
