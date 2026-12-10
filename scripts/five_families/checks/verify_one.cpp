// Deterministic certificate for folded Lommel irreducibility at order 1.
// g++ -O3 -std=c++17 verify_one.cpp -lgmpxx -lgmp -o verify_one
// ./verify_one
//
// Requires GMP with C++ bindings and GNU C++17 (unsigned __int128).
// All checks are exact, including the dyadic interval comparisons.
// An unmet inequality or an unexcluded candidate terminates the run.
// A successful run ends with "All order-one irreducibility checks passed."
#include <gmpxx.h>
#include <algorithm>
#include <numeric>

#include <cstdlib>
#include <iostream>

#include <map>
#include <vector>

using namespace std;
using Z = mpz_class;
using ll = long long;
constexpr int limit = 2200000, top = 224;
vector<int> primes;
int lp[limit + 1];
Z P2(int h) { return Z(1) << h; }
Z power(int p, int r) {
  Z x;
  mpz_ui_pow_ui(x.get_mpz_t(), p, r);
  return x;
}
int bits(const Z &n) { return (int)mpz_sizeinbase(n.get_mpz_t(), 2); }
int modp(const Z &n, int p) { return (int)mpz_fdiv_ui(n.get_mpz_t(), p); }
Z inv(const Z &a, const Z &q) {
  Z res;
  if (!mpz_invert(res.get_mpz_t(), a.get_mpz_t(), q.get_mpz_t()))
    abort();
  return res;
}
int vf(int i, int p) {
  int ans = 0;
  while (i)
    ans += i /= p;
  return ans;
}
int ceildiv(ll a, int b) { return (int)((a + b - 1) / b); }
void sieve() {
  for (int i = 2; i <= limit; i++)
    if (!lp[i]) {
      primes.push_back(i);
      for (int j = i; j <= limit; j += i)
        lp[j] = i;
    }
  if (primes.back() < 690000)
    abort();
}
// Offset lemma. Here b bounds 2h-e and Pj denotes p^r times j.
int tau(int k, int p, int b, int Pj) {
  int u = Pj - b + 1;
  int t = ceildiv((ll)u * (p - 1) - 2LL * k * (u - 1), k * (p - 1));
  if (u <= p)
    t = max(t, min(ceildiv(u, k), ceildiv(p, k) - 2));
  return t;
}
struct Event {
  int p, r, P, t, j;
  Z z, c; // m+h=c modulo z
};
// Search(k) uses the k consecutive offsets m+e+1,...,m+e+k.
// The optional constants are used for the first offset at k=1,2.
// sm = primes up to T, bound[p] = greatest allowed p^r above T,
// large = the stronger congruences for the CRT or first-offset test.
struct Search {
  int k, T, b;
  vector<int> sm;
  vector<Event> large;
  map<int, int> bound;
  Z factorial = 1;
  Z cache[top + 1];
  Search(int k_, int TT = 0, int bb = 0)
      : k(k_), T(TT ? TT : 3 * k + 1), b(bb ? bb : 2 * k + 1) {
    for (int i = 1; i < k; i++)
      factorial *= i;
    for (int p : primes) {
      if (p <= T) {
        sm.push_back(p);
        continue;
      }
      if (p > 3 * k * top + b)
        break;
      if (p <= 2 * k + 1 || p - b + 1 <= k)
        abort();
      if (tau(k, p, b, p) > top || bits(power(p, tau(k, p, b, p))) > top)
        break;
      // At k>66 the product bound alone always succeeds. No CRT lists needed.
      for (int r = 1, P = p;; r++) {
        int t = tau(k, p, b, P);
        if (t > top || bits(power(p, t)) > top)
          break;
        bound[p] = P;
        for (int j = 1; k <= 66; j++) {
          t = tau(k, p, b, P * j);
          if (t <= r)
            abort();
          if (t > top)
            break;
          Z z = power(p, t);
          if (bits(z) > top)
            break;
          if (j % p)
            large.push_back({p, r, P, t, j, z, (P * j + ((P * j & 1) ? z : Z(0))) / 2});
        }
        if (P > (3 * k * top + b) / p)
          break;
        P *= p;
      }
    }
  }
  // bound for D using all prime powers whose event size < 2^H
  Z prod(int H) {
    if (cache[H] > 0)
      return cache[H];
    Z out = 1;
    for (auto [p, P] : bound) {
      while (P > 1 && bits(power(p, tau(k, p, b, P))) > H)
        P /= p;
      out *= P;
    }
    return cache[H] = out;
  }
  bool plain(int L, int H) {
    return (int)sm.size() < k && P2((L - 1) * (k - sm.size())) > factorial * prod(H);
  }
  // If there is no pair of strong events, every product of two event sizes
  // is < 2^(H-1+d). Bound all small primes together, allowing one exception
  // among the large primes.
  bool paired(int L, int H, int d) {
    int U = H - 1 + d, s = sm.size();
    if (s < 2)
      return false;
    Z lo = 1;
    for (auto [p, P] : bound) {
      while (P > 1) {
        Z z = power(p, tau(k, p, b, P));
        if (z * z <= P2(U))
          break;
        P /= p;
      }
      lo *= P;
    }
    Z lower = P2(2 * k * (L - 1)), base = factorial * lo;
    base *= base;
    if (lower <= base * P2(U * s))
      return false;
    for (auto [p, P] : bound) {
      while (P > 1) {
        Z z = power(p, tau(k, p, b, P));
        if (z * z <= P2(U))
          break;
        if (bits(z) <= H) {
          Z y;
          mpz_pow_ui(y.get_mpz_t(), z.get_mpz_t(), 2 * s);
          if (lower * y <= base * P * P * P2(2 * U * s))
            return false;
        }
        P /= p;
      }
    }
    return true;
  }
  // Compress a small-prime event to its first power reaching 2^A.
  vector<Event> events(int A, int H) {
    vector<Event> E;
    for (int p : sm) {
      int t = 1;
      Z z = p;
      while (z < P2(A))
        t++, z *= p;
      if (bits(z) <= H)
        E.push_back({p, t, 0, t, 0, z, 0});
    }
    for (const auto &a : large)
      if (bits(a.z) > A && bits(a.z) <= H)
        E.push_back(a);
    return E;
  }
  // Necessary tests on one offset; b is allowed to be the worst value.
  bool admissible(Z x) {
    for (int p : sm)
      while (modp(x, p) == 0)
        x /= p;
    if (x == 1)
      return true;

    for (auto [p, P] : bound) {
      if (modp(x, p))
        continue;
      int v = 1;
      while (!modp(x, p)) {
        if (v > P / p)
          return false;
        v *= p;
        x /= p;
      }
      if (x == 1)
        return true;
    }
    return false;
  }
  ll cnt = 0, passed = 0, candidates = 0;
  // Test a possible first event location x. It must belong to a full run
  // of k consecutive admissible integers with m in [2^(L-1), 2^(H-1)).
  void check(const Z &x, int L, int H) {
    candidates++;
    if (!admissible(x))
      return;
    int left = 0, right = 0;
    while (left + 1 < k && admissible(x - left - 1))
      left++;
    while (right + 1 < k && admissible(x + right + 1))
      right++;
    if (left + right + 1 < k)
      return;
    for (int i = k - 1 - right; i <= left; i++)
      for (int e = 0; e <= 1; e++) {
        Z m = x - i - 1 - e;
        if (bits(m) >= L && bits(m) < H) {
          passed++;
          cout << "candidate " << k << " " << 2 * m + e << "\n";
        }
      }
  }
  void crt(int L, int H, int d) {
    for (int A = 0; A <= H - 1; A += d) {
      vector<Event> f = events(A, H), g = events(H - 1 - A, H);
      for (const auto &a : f)
        for (const auto &b : g) {
          if (a.p == b.p)
            continue;
          cnt++;
          // step = 0 modulo a.z, 1 modulo b.z.  Increasing the difference
          // dh = h2-h1 subtracts step from the CRT representative of x1.
          Z step = a.z * inv(a.z, b.z), M = a.z * b.z;
          Z y = (a.c + step * (b.c - a.c + k - 1)) % M;
          if (y < 0)
            y += M;
          Z high = P2(H - 1) + k + 1, low = P2(L - 1);
          for (int dh = 1 - k; dh < k; dh++) {
            if (y >= low && y <= high)
              check(y, L, H);
            if (y + M <= high)
              check(y + M, L, H);
            y -= step;
            if (y < 0)
              y += M;
          }
        }
    }
  }
  void run() {
    int L = 22;
    while (L < top) {
      int H = min(top, L + max(1, L / 16));
      while (H > L && !plain(L, H))
        H--;
      if (H > L) {
        L = H;
        continue;
      }
      int D = 0;
      for (H = min(top, L + max(1, L / 10)); H > L; H--)
        if (paired(L, H, 1)) {
          D = 1;
          while (D < H && paired(L, H, D + 1))
            D++;
          break;
        }
      if (!D) {
        cerr << "MASS FAILURE k=" << k << " L=" << L << "\n";
        abort();
      }
      if (k > 66)
        abort(); // verifies no missing CRT lists are ever used
      crt(L, H, D);
      L = H;
    }
    if (passed)
      abort();
  }
};
int vp(int n, int p) {
  int r = 0;
  while (n % p == 0)
    n /= p, r++;
  return r;
}
int vp(Z n, int p) {
  int r = 0;
  while (modp(n, p) == 0)
    n /= p, r++;
  return r;
}
// Small folded degrees.  Use Newton polygons and unit roots mod p.
// unit[p][m mod p][e] records a nonzero root of F modulo p.
bool unit[152][152][2];
int bin[1000][1000];
void setunit(int p) {
  int fac[1000];
  fac[0] = 1;
  for (int i = 0; i < p; i++) {
    if (i)
      fac[i] = fac[i - 1] * i % p;
    bin[i][0] = bin[i][i] = 1;
    for (int j = 1; j < i; j++)
      bin[i][j] = (bin[i - 1][j] + bin[i - 1][j - 1]) % p;
    for (int j = i + 1; j < p; j++)
      bin[i][j] = 0;
  }
  for (int e = 0; e <= 1; e++)
    for (int m = 0; m < p; m++) {
      int A[1000], d = (p - e - 1) / 2;
      for (int j = 0; j <= d; j++) {
        int c = bin[(m + j + e) % p][2 * j + e];
        A[j] = c * c % p * fac[2 * j + e] % p;
      }
      for (int x = 1; x < p; x++) {
        int y = 0;
        for (int j = d; j >= 0; j--)
          y = (y * x + A[j]) % p;
        if (!y) {
          unit[p][m][e] = 1;
          break;
        }
      }
    }
}
bool slope1(int p, const Z &n, int k) {
  // Is there a positive slope >= 1/k? (p>2k+1)
  int J = bits(n), uMax = J * k * (p - 1) / (p - 1 - 2 * k);
  // The initial bound comes from d_u <= 2u/(p-1)+J.
  if (n < 2 * uMax)
    uMax = mpz_get_ui(n.get_mpz_t()) / 2;
  if (modp(n, p) >= uMax)
    return false;
  int d = 0;
  for (int u = 1; u <= uMax; u++) {

    Z a = n - u + 1, b = n - 2 * u + 2, c = b - 1;
    d += 2 * vp(u, p) + 2 * vp(a, p) - vp(b, p) - vp(c, p);
    if (k * d >= u)
      return true;
  }
  return false;
}
bool exclude1(const Z &m, int e) {
  Z n = 2 * m + e;
  for (int p : primes) {
    if (p > 151)
      break;
    if (p < 5)
      continue;
    int r = modp(m, p);
    if ((e && r == p - 1) || unit[p][r][e])
      continue;
    if (!slope1(p, n, 1))
      return true;
  }
  return false;
}
using U = unsigned __int128;
// Bit k of the mask means the polygon allows a factor of degree k.
U polygon(int m, int e, int p, U possible, int K) {
  vector<pair<int, int>> h;
  for (int i = 0; i <= m; i++) {
    int v = 2 * vf(m + i + e, p) - 2 * vf(m - i, p) - vf(2 * i + e, p);
    while (h.size() > 1) {
      auto [a, b] = h[h.size() - 2];
      auto [c, d] = h.back();
      if ((d - b) * (i - c) < (v - d) * (c - a))
        break;
      h.pop_back();
    }
    h.push_back({i, v});
  }
  U mask = 1;
  for (int i = 1; i < (int)h.size(); i++) {
    int l = h[i].first - h[i - 1].first, r = abs(h[i].second - h[i - 1].second);
    int d = l / gcd(l, r);
    for (int j = d; j <= min(l, K); j += d)
      mask |= mask << d;
  }
  return mask & possible;
}
void small() {
  int surv = 0;
  for (int n = 4; n < 16384; n++) {
    int m = n / 2, e = n % 2;
    int q = m + e + 1;
    while (lp[q] != q)
      q++;
    int K = m / 2;
    if (q < n && n + 1 - q > K)
      K = q - m - e - 1;
    if (K > 125)
      abort();
    U f = (U(1) << (K + 1)) - 2;
    int biggest = 0;
    for (int j = 1; j <= K; j++) {
      biggest = max(biggest, lp[m + e + j]);
      if (biggest > 3 * j + e && biggest * biggest > n)
        f &= ~(U(1) << j);
    }
    for (int p : primes) {
      if (!f)
        break;
      if (p > 151)
        break;
      if (p <= n && f != 2)
        f = polygon(m, e, p, f, K);
      if (p > 3 && (f & 2) && !(e && m % p == p - 1) && !unit[p][m % p][e] &&
          !slope1(p, n, 1))
        f &= ~U(2);
    }
    for (int h = e + 1; f && h <= K + e; h++) {
      int t = m + h;
      while (t > 1) {
        int p = lp[t];
        f = polygon(m, e, p, f, K);
        while (t % p == 0)
          t /= p;
      }
    }
    for (int j = 1; j <= K; j++)
      if ((f >> j) & 1) {
        cout << "small " << n << " " << j << "\n";
        surv++;
      }
  }
  cerr << "small survivors " << surv << "\n";
  if (surv)
    abort();
}
void medium() {
  // For the entire range 2^14 <= n < 2^22 compute the largest
  // permissible prime factor for each k. The sieve checks all offsets.
  int B[250];
  for (int k = 3; k < 250; k++) {
    B[k] = 3 * k + 1;
    for (int p : primes)
      if (p > B[k]) {
        int t = tau(k, p, 2 * k + 1, p);
        if (t > 22 || bits(power(p, t)) > 22)
          break;
        B[k] = p;
      }
  }
  for (int n = 16384; n < (1 << 22); n++) {
    int m = n / 2, e = n % 2;
    int q = m + e + 1;
    while (lp[q] != q)
      q++;
    int K = q - m - e - 1;
    if (K >= 250 || K >= m / 2)
      abort();
    int biggest = 0;
    for (int k = 1; k <= K; k++) {
      biggest = max(biggest, lp[m + e + k]);
      if (k < 3 || biggest > B[k])
        continue;
      cerr << "Unexcluded medium pair " << n << " " << k << "\n";
      abort();
    }
  }
  cerr << "Medium range passed.\n";
}
// For each possible largest prime power (ordered by M_P), bound the
// complementary product by taking the largest earlier power per prime.
struct Row {
  int p, r, P;
  Z modulus, bound;
  vector<pair<Z, int>> pairs;
};
struct First {
  int k;
  Search S;
  map<int, int> extra;
  vector<Row> rows;
  ll num = 0, surv = 0;
  First(int kk) : k(kk), S(k, 2 * k + 1, 3) {
    if (k == 2) {
      Search E(2);
      for (auto [p, P] : E.bound)
        extra[p] = P;
    }
    for (auto &a : S.large)
      if (a.j == 1)
        rows.push_back({a.p, a.r, a.P, a.z / a.P, Z(1), {}});
    sort(rows.begin(), rows.end(), [](auto &x, auto &y) { return x.modulus < y.modulus; });
    map<int, int> prev;
    for (auto &row : rows) {
      for (auto [p, P] : prev)
        if (p != row.p)
          row.bound *= P;
      prev[row.p] = max(prev[row.p], row.P);
      for (auto &a : S.large)
        if (a.P == row.P)
          row.pairs.push_back({a.z / a.P, a.j});

      if (row.bound >= row.modulus)
        abort();
    }
  }
  void check(Z x) {
    if (bits(x) < 14 || bits(x) > top)
      return;
    num++;
    if (k == 1) {
      for (int e = 0; e < 2; e++) {
        Z m = x - 1 - e;
        if (bits(m) < 14 || bits(m) >= top)
          continue;
        if (!exclude1(m, e)) {
          cout << "first " << k << " " << 2 * m + e << "\n";
          surv++;
        }
      }
    } else {
      // At k=2 the second offset is x+1. Its prime powers above
      // seven have the extra necessary condition p^tau <= n < 2x.
      Z y = x + 1;
      for (int p : {2, 3, 5, 7})
        while (modp(y, p) == 0)
          y /= p;
      for (auto [p, P] : extra) {
        if (y == 1)
          break;
        int d = 1;
        while (!modp(y, p)) {
          d *= p;
          if (d > P)
            return;
          y /= p;
        }
        if (d > 1 && power(p, tau(2, p, 5, d)) > 2 * x)
          return;
      }
      if (y == 1) {
        cout << "second " << x << "\n";
        surv++;
      }
    }
  }
  void run() {
    // x=m+1+e. Remove 2,3 (and 5 for k=2).
    for (Z a = 1; bits(a) <= top; a *= 2)
      for (Z b = a; bits(b) <= top; b *= 3)
        for (Z x = b; bits(x) <= top; x *= 5) {
          check(x);
          if (k == 1)
            break;
        }
    for (const auto &row : rows)
      for (const auto &[M, j] : row.pairs) {
        Z i2 = inv(2, M), i3 = inv(3, M), i5 = 1;
        if (k == 2)
          i5 = inv(5, M);
        // w = j/(2x) modulo M, updated as x is multiplied by a small prime.
        Z lim = (P2(top) - 1) / row.P;
        for (Z a = 1, wa = (i2 * j) % M; a <= lim; a *= 2, wa = wa * i2 % M)
          for (Z b = a, wb = wa; b <= lim; b *= 3, wb = wb * i3 % M)
            for (Z x = b, w = wb; x <= lim; x *= 5, w = w * i5 % M) {
              if (w > 0 && w <= row.bound && modp(w, row.p) && modp(w, 2) && modp(w, 3) &&
                  (k == 1 || modp(w, 5)) && S.admissible(w))
                check(x * row.P * w);
              if (k == 1)
                break;
            }
      }
    cerr << "degree " << k << " tested " << num << " survivors " << surv << "\n";
    if (surv)
      abort();
  }
};

int main() {
  sieve();
  for (int p : primes) {
    if (p > 151)
      break;
    setunit(p);
  }
  small();
  medium();
  First(1).run();
  First(2).run();
  ll pairs = 0, candidates = 0;
  for (int k = 3; k < 1000; k++) {
    Search S(k);
    S.run();
    pairs += S.cnt;
    candidates += S.candidates;
    if (k % 10 == 0 && k <= 70)
      cerr << "Through k = " << k << ": " << pairs << " CRT pairs, " << candidates
           << " interval tests.\n";
  }
  // Check the logarithmic bound on s in the large-degree proof.
  int prev = 2;
  for (int p : primes) {
    if (p - prev >= 100)
      abort();
    if (p > 16384) {
      if (p > 16420)
        abort();
      break;
    }
    prev = p;
  }
  for (int k = 1000; k < 10000; k++) {
    int s = upper_bound(primes.begin(), primes.end(), 3 * k + 1) - primes.begin();
    if (10 * s * bits(Z(100 * k)) > 76 * k)
      abort();
  }
  cout << "All order-one irreducibility checks passed.\n";
}
