// Independent replay: ordinary (not reciprocal) coefficient orientation;
// Legendre factorial valuations; sliding-window packet cardinalities.
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>
using namespace std;

void require(bool condition,const string& message){if(!condition)throw runtime_error(message);}
int fv(int n,int p){int answer=0;while(n){n/=p;answer+=n;}return answer;}
bool prime(int p){if(p<2)return false;for(int d=2;d*d<=p;++d)if(p%d==0)return false;return true;}
vector<int> parse(const string& s){vector<int>a;stringstream in(s);string v;while(getline(in,v,','))if(!v.empty())a.push_back(stoi(v));return a;}

vector<char> local_degrees(int n,int r,int p){
    const int k=n/2;
    vector<pair<int,int>> vertices;
    const int base=fv(n,p)-fv(r,p);
    for(int j=0;j<=n;++j){
        // Coefficient of X^j in n! sum binom(n+r-j,n-j) X^j/j!.
        const int y=base-fv(j,p)+fv(n+r-j,p)-fv(n-j,p);
        while(vertices.size()>1){
            auto a=vertices[vertices.size()-2],b=vertices.back();
            long long cross=1LL*(b.first-a.first)*(y-a.second)
                           -1LL*(b.second-a.second)*(j-a.first);
            if(cross>0)break;
            vertices.pop_back();
        }
        vertices.emplace_back(j,y);
    }
    vector<char> possible(k+1,false);possible[0]=true;
    for(size_t i=1;i<vertices.size();++i){
        int width=vertices[i].first-vertices[i-1].first;
        int height=abs(vertices[i].second-vertices[i-1].second);
        int multiplicity=gcd(width,height),step=width/multiplicity;
        vector<char> next(k+1,false);
        // Exact bounded convolution, by a separate sliding window in
        // every residue class modulo the packet's degree denominator.
        for(int residue=0;residue<step&&residue<=k;++residue){
            int count=0;
            for(int degree=residue;degree<=k;degree+=step){
                count+=possible[degree];
                int expired=degree-(multiplicity+1)*step;
                if(expired>=0)count-=possible[expired];
                next[degree]=(count>0);
            }
        }
        possible.swap(next);
    }
    return possible;
}

int main(int argc,char**argv){
    try{
        require(argc>=2,"Supply TSV certificate path");
        const int B=argc>=3?stoi(argv[2]):1000;
        ifstream input(argv[1]);require(bool(input),"Cannot open certificates");
        string line;getline(input,line);
        require(line=="n\tr\tused_primes\tremaining_degrees","Wrong header");
        long long rows=0,local_checks=0,np_only=0,real_only=0,left=0;
        vector<tuple<int,int,vector<int>>> leftovers;
        for(int n=2;n<B;++n)for(int r=0;n+r<B;++r){
            require(bool(getline(input,line)),"Certificate rows missing");
            stringstream in(line);string sn,sr,sp,sd;
            getline(in,sn,'\t');getline(in,sr,'\t');getline(in,sp,'\t');getline(in,sd,'\t');
            require(stoi(sn)==n&&stoi(sr)==r,"Incorrect/duplicate/omitted index");
            auto ps=parse(sp),expected=parse(sd);
            vector<char> permitted(n/2+1,true);
            int previous=0;
            for(int p:ps){
                require(prime(p)&&p>previous&&p<=n+r,"Invalid prime witness");previous=p;
                auto fresh=local_degrees(n,r,p);
                bool changed=false;
                for(size_t k=0;k<permitted.size();++k){
                    if(permitted[k]&&!fresh[k])changed=true;
                    permitted[k]=permitted[k]&&fresh[k];
                }
                require(changed,"Redundant witness in declared witness list");
                ++local_checks;
            }
            vector<int> actual;
            for(int k=1;k<=n/2;++k)if(permitted[k])actual.push_back(k);
            require(actual==expected,"Newton degree list mismatch");
            require(permitted[0],"Lost degree zero");
            if(actual.empty())++np_only;
            else if(actual==vector<int>{1}&&(n%2==0||n==3))++real_only;
            else{++left;leftovers.emplace_back(n,r,actual);}
            ++rows;
        }
        require(!getline(input,line),"Unexpected extra rows");
        require(rows==1LL*(B-2)*(B-1)/2,"Wrong triangle cardinality");
        if(B==1806){
            const vector<tuple<int,int,vector<int>>> expected_leftovers{
                {5,95,{1}}, {5,1295,{1}}, {7,1023,{1}},
                {9,47,{2}}, {15,111,{1}}
            };
            require(leftovers==expected_leftovers,"Unexpected residual case outside the five exact certificates");
            require(rows==1628110&&np_only==1627861&&real_only==244&&left==5,
                    "Incorrect complete 1806 classification counts");
            require(local_checks==6184009,"Incorrect prime-witness count");
        }
        cout<<"rows="<<rows<<" prime_witnesses="<<local_checks<<" np_only="<<np_only
            <<" real_or_cubic="<<real_only<<" leftovers="<<left<<'\n';
        for(const auto& item:leftovers){
            cout<<get<0>(item)<<' '<<get<1>(item)<<':';
            for(int k:get<2>(item))cout<<' '<<k;
            cout<<'\n';
        }
        cout<<"Independent complete replay passed.\n";
    }catch(const exception&e){cerr<<e.what()<<'\n';return 1;}
}
