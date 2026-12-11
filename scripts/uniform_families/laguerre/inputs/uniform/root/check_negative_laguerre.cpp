// Exact Newton-polygon degree exclusions for all 2<=n<m<=1000.
// The integral polynomial is g_{n,r}=n!F_{n,r}, r=m-n-1.
// Uses only integer arithmetic.  This is a finite proof certificate generator
// and independent replay target; no polynomial factorization is used here.
#include <algorithm>
#include <bitset>
#include <chrono>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
using namespace std;
constexpr int B=2000;
vector<int> primes;
vector<vector<int>> val;
bitset<B+1> masks[B+1];

bitset<B+1> degrees(int n,int r,int ip){
 const auto& v=val[ip];
 vector<pair<int,int>> hull; hull.reserve(n+1);
 for(int i=0;i<=n;i++){
  int y=v[n]-v[i]-v[n-i]+v[r+i]-v[r];
  while(hull.size()>1){
   auto a=hull[hull.size()-2],b=hull.back();
   if(1LL*(b.second-a.second)*(i-b.first)<1LL*(y-b.second)*(b.first-a.first))break;
   hull.pop_back();
  }
  hull.push_back({i,y});
 }
 bitset<B+1> ans;ans[0]=1;
 for(size_t j=1;j<hull.size();j++){
  int h=hull[j].first-hull[j-1].first;
  int g=gcd(h,abs(hull[j].second-hull[j-1].second));
  int step=h/g;
  // Binary grouping implements the bounded subset sum exactly.
  for(int block=1;g>0;block*=2){int t=min(block,g);ans|=ans<<(t*step);g-=t;}
  ans&=masks[n/2];
 }
 return ans;
}

int main(int argc,char**argv){
 int maxm=argc>1?stoi(argv[1]):1000;
 string out=argc>2?argv[2]:"negative_laguerre_np.tsv";
 if(maxm>B||maxm<3)return 2;
 auto start=chrono::steady_clock::now();
 for(int p=2;p<=maxm;p++){
  bool ok=true;for(int d=2;d*d<=p;d++)if(p%d==0){ok=false;break;}
  if(ok)primes.push_back(p);
 }
 for(int p:primes){vector<int> v(maxm+1);for(int i=1;i<=maxm;i++){int t=i,z=0;while(t%p==0){t/=p;z++;}v[i]=v[i-1]+z;}val.push_back(v);}
 for(int i=0;i<=maxm;i++){if(i)masks[i]=masks[i-1];masks[i][i]=1;}
 ofstream f(out),rem(out+".remaining");
 f<<"n\tr\tused_primes\tremaining_degrees\n";
 rem<<"n\tr\tremaining_degrees\n";
 long long total=0,resolved=0,real=0,left=0;
 for(int n=2;n<maxm;n++)for(int r=0;n+r<maxm;r++){
  total++;auto D=masks[n/2];vector<int> used;
  for(size_t i=0;i<primes.size()&&primes[i]<=n+r;i++){
   auto E=D&degrees(n,r,i);
   if(E!=D){used.push_back(primes[i]);D=E;}
   if(D.count()==1)break;
  }
  if(D.count()==1)resolved++;
  else if(D.count()==2&&D[1]&&(n%2==0||n==3))real++;
  else{left++;rem<<n<<'\t'<<r<<'\t';for(int j=1;j<=n/2;j++)if(D[j])rem<<j<<',';rem<<'\n';}
  f<<n<<'\t'<<r<<'\t';for(int p:used)f<<p<<',';f<<'\t';for(int j=1;j<=n/2;j++)if(D[j])f<<j<<',';f<<'\n';
 }
 double seconds=chrono::duration<double>(chrono::steady_clock::now()-start).count();
 cout<<"max_shape="<<maxm<<" cases="<<total<<" np_resolved="<<resolved<<" real_root_resolved="<<real<<" remaining="<<left<<" seconds="<<seconds<<'\n';
}
