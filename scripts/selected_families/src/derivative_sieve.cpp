// Uniform derivative range for n<10^6. Compile with g++ -O3 -std=c++17.
// Every inequality is checked with integer arithmetic. Default stdout:
// exceptional pairs n,k for use in derivative_last.py.
#ifdef NDEBUG
#error "assertions are required"
#endif
#include <cassert>
#include <algorithm>
#include <iostream>
#include <vector>
#include <cstdint>
#include <utility>
using namespace std;
using Z=int64_t;
constexpr int N=1000000;
constexpr Z S=1000000000;
Z L[N+1];
int sp[N+1],seen[N+1],vp[N+1];

int main(){
  L[2]=693147180;
  for(int j=3;j<=N;j++){
    L[j]=L[j/2]+L[2];
    if(j&1){
      Z b=2*j-1,v=S/b;
      for(int a=1;a<=19;a+=2){
        L[j]+=2*v/a;v/=b*b;
      }
    }
  }
  // allow 900 units for rounding terms in the recurrence
  for(int p=N;p>=2;p--)for(int j=p;j<=N;j+=p)sp[j]=p;
  int a=0,b=0,limmax=0;
  Z num=0,exceptions=0;
  vector<int> primes;
  vector<pair<int,Z>> weights;
  for(int n=5;n<N;n++){
    if(sp[n]==n){b=a;a=n;}
    int lim=(n-1)/2;
    if(4*b>3*n && n-a+n-b<(n-1)/2)lim=min(lim,n-b-1);
    limmax=max(limmax,lim);
    assert(lim<=150);
    if(lim<2)continue;
    primes.clear();
    Z B=0;
    for(int k=0;k<=lim;k++){
      if(k)B+=L[n-k]-L[k];
      for(int q=n-k;q>1;q/=sp[q]){
        int p=sp[q];
        if(seen[p]!=n){primes.push_back(p);seen[p]=n;vp[p]=0;}
        vp[p]++;
      }
      for(int q=k;q>1;q/=sp[q]){assert(seen[sp[q]]==n);vp[sp[q]]--;}
      if(k<2)continue;
      num++;
      int d=n-k-1;
      const Z err=900;
      Z M=(B+err*k+k*(L[2]+err)+(4*S*k+d)/(d+1)+d)/(d+1);
      // lower bound for the degree from |g(0)| >= 2
      int first=(L[2]+M-1)/M, last=d/2;
      if(first>last)continue;
      Z linear=0;
      weights.clear();
      for(auto p:primes)if(vp[p]){
        const Z u=L[p]+err;
        int e=vp[p];
        if(p<=k){
          int z=1+(p==2);
          for(int j=k;j>=p;j/=p)z++;
          linear+=u*min(e,z);
          for(int m=n;z<e;z++){m/=p;weights.emplace_back(m,u);}
        }else{
          int m=n;
          for(int i=1;i<e;i++){m/=p;weights.emplace_back(m,u);}
          m/=p;assert(m>=1);
          if(m>=2)weights.emplace_back(min(m-1,k-1),u);
        }
      }
      auto pass=[&](int s){
        Z l=s*(B-err*k+L[n]-L[2*s]-err-(s+k+1)*M-linear);
        for(auto [m,c]:weights)l-=min(s,m)*c;
        return l>0;
      };
      bool ok=pass(first)&&pass(last);
      if(ok)for(auto [m,c]:weights)if(first<m&&m<last&&!pass(m)){ok=false;break;}
      if(!ok){cout<<n<<" "<<k<<"\n";exceptions++;}
    }
  }
  cerr<<"upper k "<<limmax<<"; pairs "<<num<<"; unresolved "<<exceptions<<"\n";
}
