// Independent verification of all negative integral base cases.
// Compile with g++ -std=c++17 -O3 laguerre_triangle.cpp -o triangle
// Run with ./triangle
#include <algorithm>
#include <bitset>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>
using namespace std;

constexpr int N = 1805;
using Bits = bitset<N/2+1>;
int fact[N+1][N+1];  // fact[p][n] is v_p(n!)
struct Point { int x, y; };

Bits polygon(int n, int r, int p) {
    int* V = fact[p];
    int top = 0;
    Point H[N+1];
    for (int j=0; j<=n; j++) {
        int y = V[n]-V[j]+V[n+r-j]-V[n-j]-V[r];
        while (top >= 2) {
            Point a = H[top-2], b = H[top-1];
            if ((b.x-a.x)*(y-b.y) > (j-b.x)*(b.y-a.y)) break;
            top--;
        }
        H[top++] = {j,y};
    }
    Bits S;
    S[0] = 1;
    for (int i=1; i<top; i++) {
        int len = H[i].x-H[i-1].x, drop = H[i-1].y-H[i].y;
        int mult = gcd(len,drop), step = len/mult;
        // Select between 0 and mult copies of step by binary splitting.
        for (int a=1; mult>0; a*=2) {
            int b = min(a,mult);
            S |= S << (b*step);
            mult -= b;
        }
    }
    return S;
}

int main() {
    vector<int> divs[N+1], primes;
    for (int p=2; p<=N; p++) {
        if (!divs[p].empty()) continue;
        primes.push_back(p);
        for (int j=p; j<=N; j+=p) divs[j].push_back(p);
        for (int j=1; j<=N; j++) {
            int u = j;
            fact[p][j] = fact[p][j-1];
            while (u%p == 0) {
                u /= p;
                ++fact[p][j];
            }
        }
    }
    int total=0, trivial=0;
    vector<tuple<int,int,int>> residual;
    for (int n=2; n<=N; n++) {
        int q = *prev(upper_bound(primes.begin(),primes.end(),n));
        for (int r=0; r+n<=N; r++) {
            total++;
            Bits D;
            D.set();
            D >>= (N/2-n/2);
            D[0] = 0;
            bool used[N+1] = {};
            auto test = [&](int p) {
                if (!used[p] && D.any()) {
                    used[p] = true;
                    D &= polygon(n,r,p);
                }
            };
            // Try a few useful primes first. Then exhaust all others
            // unless the intersection has already become empty.
            test(q);
            for (int j=0; j<min(12,n) && D.any(); j++) {
                for (int p:divs[n-j]) test(p);
                for (int p:divs[n+r-j]) test(p);
            }
            if (D.any()) for (int p:primes) {
                if (!D.any() || p>n+r) break;
                test(p);
            }
            if (D.count()==1 && D[1] && (n%2==0 || n==3)) trivial++;
            else if (D.any()) {
                for (int j=1; j<=n/2; j++)
                    if (D[j]) residual.emplace_back(n,r,j);
            }
        }
    }
    cout<<"Total pairs "<<total<<", elementary linear cases "<<trivial<<endl;
    for (auto [n,r,k]:residual) cout<<"Residual n,r,k "<<n<<" "<<r<<" "<<k<<endl;
    vector<tuple<int,int,int>> expected = {
        {5,95,1},{5,1295,1},{7,1023,1},{9,47,2},{15,111,1}
    };
    if (total!=1628110 || trivial!=244 || residual!=expected) return 1;
    cout<<"All triangle checks passed."<<endl;
    return 0;
}
