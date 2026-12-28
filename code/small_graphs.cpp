// Exact minima H(n,k) and H*(n,k) for n <= 10 (definitions in PROOF.md). Every graph with n+1 vertices is a graph with n vertices plus a vertex,
// so it is enough to extend one graph of every isomorphism class. Control: the numbers of classes 1, 2, 4, 11, 34, 156, 1044, 12346, 274668.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <unordered_set>
#include <vector>
using namespace std;
typedef vector<int> Graph;                      // adjacency bit sets
static int n;
static uint64_t best;
static void refine(const Graph &g, vector<int> &c) {      // colour refinement; colours are invariant names 0, 1, ...
  for (;;) {
    vector<pair<vector<int>, int>> key(n);
    for (int v = 0; v < n; v++) {
      vector<int> k;
      for (int u = 0; u < n; u++) if (g[v] >> u & 1) k.push_back(c[u]);
      sort(k.begin(), k.end()); k.insert(k.begin(), c[v]); key[v] = {k, v};
    }
    sort(key.begin(), key.end());
    vector<int> d(n); int names = 0;
    for (int i = 0; i < n; i++) { if (i && key[i].first != key[i - 1].first) names = i; d[key[i].second] = names; }
    if (d == c) return;
    c = d;
  }
}
static void search(const Graph &g, vector<int> c) {
  refine(g, c);
  vector<int> size(n, 0);
  for (int v = 0; v < n; v++) size[c[v]]++;
  int cell = -1;
  for (int i = 0; i < n; i++) if (size[i] > 1) { cell = i; break; }
  if (cell < 0) {
    vector<int> at(n); uint64_t code = 0;
    for (int v = 0; v < n; v++) at[c[v]] = v;
    for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) code = code << 1 | (g[at[i]] >> at[j] & 1);
    best = min(best, code); return;
  }
  vector<int> done;
  for (int v = 0; v < n; v++) if (c[v] == cell) {
    bool twin = false;                          // exchanging twins is an automorphism, so one of them is enough
    for (int u : done) { int m = ~(1 << u | 1 << v); if ((g[u] & m) == (g[v] & m)) twin = true; }
    if (twin) continue;
    done.push_back(v);
    vector<int> d = c;
    for (int u = 0; u < n; u++) if (u != v && c[u] == cell) d[u] = cell + 1;
    search(g, d);
  }
}
static int clique(const Graph &g, int cand) {
  int r = 0;
  while (cand) { int v = __builtin_ctz(cand); cand &= cand - 1; r = max(r, 1 + clique(g, cand & g[v])); }
  return r;
}
int main() {
  vector<Graph> graphs = {{0}};
  for (int m = 1; m <= 9; m++) {                // extend graphs with m vertices
    int H[2][12]; for (auto &r : H) fill(r, r + 12, 99);
    unordered_set<uint64_t> seen; vector<Graph> next;
    for (const Graph &g : graphs) for (int s = 0; s < 1 << m; s++) {
      Graph h = g; h.push_back(s);
      for (int v = 0; v < m; v++) if (s >> v & 1) h[v] |= 1 << m;
      n = m + 1;
      int count[12] = {0}, w = 0, most = 0;
      for (int v = 0; v < n; v++) { int d = __builtin_popcount(h[v]); if (!count[d]++) w++; most = max(most, count[d]); }
      int k = n - w, full = (1 << n) - 1;
      if (H[0][k] > 2 || H[1][k] > 2) {
        Graph co(n); for (int v = 0; v < n; v++) co[v] = full & ~h[v] & ~(1 << v);
        int t = max(clique(h, full), clique(co, full));
        H[1][k] = min(H[1][k], t); if (most <= 2) H[0][k] = min(H[0][k], t);
      }
      if (n < 10) { best = ~0ull; search(h, vector<int>(n, 0)); if (seen.insert(best).second) next.push_back(h); }
    }
    for (auto &r : H) for (int k = 1; k < 12; k++) r[k] = min(r[k], r[k - 1]);
    printf("n = %d  H(n,k), k = 1..%d:", m + 1, (m + 1) / 2); for (int k = 1; k <= (m + 1) / 2; k++) printf(" %d", H[0][k]);
    printf("   H*(n,k), k = 1..%d:", m); for (int k = 1; k <= m; k++) printf(" %d", H[1][k]);
    if (n < 10) printf("   classes: %zu", next.size());
    puts(""); fflush(stdout);
    graphs.swap(next);
  }
}
