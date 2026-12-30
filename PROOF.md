# Erdős problem 1037: how large a trivial subgraph do many distinct degrees force?

All logarithms have base 2. Graphs are finite and simple. A trivial subgraph is a clique or an independent set. α(G) and ω(G) are the independence number and the clique number, h(G) = max(α(G), ω(G)), and w(G) is the number of distinct degrees of G. A graph with n ≥ 2 vertices has w(G) ≤ n − 1.

## 1. The question and what was known

Problem 1037 (asked by Chen and Erdős, printed in Erdős 1993): let G be a graph with n vertices in which every degree occurs at most twice and w(G) > (1/2+ε)n. Must G contain a trivial subgraph much larger than log n? According to the problem page of the plasma-ai wiki, the 1993 paper also asks this with (2/3+ε)n.

Cambie, Chan and Hunter (forum comment, September 2025) answered no: there are such graphs with w(G) ≥ (3/4−o(1))n and h(G) = O(log n). This refutes the first version for ε < 1/4 and the second for ε < 1/12. Two Lean formalisations exist (plby/lean-proofs, and lefttosolve2/open-math-agents with at least 3n/4 for all large n). We found no theorem stated for more than 3n/4 distinct degrees. But the direct Lean proof in lefttosolve2/open-math-agents (file Erdos1037.erdos_1037.variants.cambie_chan_hunter.lean) puts a random graph of density 1/8 and its complement on the two halves, and its count gives n − ⌊9⌈n/2⌉/20⌋ − 2, about 0.775n, although only 3n/4 is stated. With a sparser random graph the same argument gives (1−δ)n distinct degrees and h(G) = O_δ(log n) for every fixed δ > 0. So this qualitative statement is a small step from what was known.

In the other direction, Yang and Zeng (arXiv:2610.09649, proof of Theorem 1.2) show for the clique number that ω(G) ≥ 1 + 2w(w−1)/(4wk+(k−1)²) with w = w(G) and k = n − w, which is at least n/(2k). So the positive answer for k = o(n/log n) already follows from their paper.

The remaining question is: for which number of distinct degrees is there always a trivial subgraph much larger than log n, and how large is it? This note answers the first question, and the second up to constant factors. New, as far as we know, are the positive answer for k between n/log n and o(n), and with it the exact borderline; the order of magnitude for all k ≤ n/2 (Theorem 1); and the asymptotics for small k (Theorem 2).

**Definition.** For 1 ≤ k ≤ n−1 let H\*(n,k) be the minimum of h(G) over all graphs G with n vertices and w(G) ≥ n−k, and H(n,k) the same minimum over those graphs in which, in addition, every degree occurs at most twice (this forces w(G) ≥ n/2). Clearly H\*(n,k) ≤ H(n,k), and both are non-increasing in k.

## 2. Results

**Theorem 1.** For all n ≥ 2 and 1 ≤ k ≤ n/2,

  (1/250) · (n/k) · log n / log(n/k) ≤ H\*(n,k) ≤ H(n,k) ≤ 10 · (n/k) · log n / log(n/k).

**Corollary.** Let 1 ≤ k(n) ≤ n/2. Then H(n,k(n))/log n → ∞ if and only if k(n)/n → 0, and the same holds for H\*. In particular, for every fixed 0 < δ ≤ 1/2 there are, for every n ≥ 2/δ, graphs with n vertices, at least (1−δ)n distinct degrees, every degree at most twice, and no trivial subgraph with more than C(δ) log n vertices.

So the answer to the question is no for every ε < 1/2 in the version (1/2+ε)n and for every ε < 1/3 in the version (2/3+ε)n, and it becomes yes exactly when all but o(n) of the vertices have to have different degrees. Precisely: let 1 ≤ k(n) ≤ n/2. The statement "for every C there is n₀ such that every graph G with n ≥ n₀ vertices, w(G) ≥ n−k(n) and every degree at most twice has h(G) > C log n" is true if and only if k(n)/n → 0. For ε ≥ 1/2 the printed question is vacuous, because w(G) ≤ n−1 (for ε = 1/2 it asks for w(G) > n).

For small k the constant can be determined. Let φ(k) = 2/(k+1) for odd k and φ(k) = 2(k+1)/(k(k+2)) for even k.

**Theorem 2.** 
(a) H\*(n,k) ≥ φ(k)·⌊n/2⌋ for all 1 ≤ k ≤ n−1.
(b) If k is odd and k ≤ n/2, then H(n,k) ≤ ⌈2⌈n/2⌉/(k+1)⌉ + (k+1)/2.
(c) If k is even and n ≥ k(k+2), then H(n,k) ≤ φ(k)·n/2 + (k+1)(k+2)/2.

Hence H(n,k) = φ(k)n/2 + O(k²) for every k with k(k+2) ≤ n, with the coefficients 1/2, 3/8, 1/4, 5/24, 1/6, … of n for k = 1, 2, 3, 4, 5, …; and H(n,k) = (1+o(1))n/k if k → ∞ and k = o(√n) (for even k use H(n,k) ≤ H(n,k−1) and (b)).

## 3. The lower bounds

**Lemma 1.** Let G have n ≥ 2 vertices and w(G) ≥ n−k, and let N = ⌊n/2⌋. Order the vertices v₁, …, v_n so that the degrees do not decrease. Let B be the set of the first N vertices and T the set of the last N. Let M be the number of non-adjacent pairs inside T plus the number of edges inside B. Then M ≤ (k−1)N/2.

*Proof.* Let 1 ≤ i ≤ N and j = n+1−2i ≥ 1. The segment v_i, …, v_{n+1−i} has j+1 vertices. The other n−j−1 vertices have at most n−j−1 different degrees, so there are at least j+1−k different degrees in the segment, and d(v_{n+1−i}) − d(v_i) ≥ j−k. (If j < k this is trivial.) Adding over i, and using Σ(n+1−2i) = N(n+1) − N(N+1) = N(n−N),

  S := Σ_{v∈T} d(v) − Σ_{v∈B} d(v) ≥ N(n−N) − kN.

On the other hand an edge inside T adds 2 to S, an edge inside B adds −2, an edge between T and B adds 0. If n is odd, there is one more vertex, and its edges add at most N. So S ≤ 2e(T) − 2e(B) + N(n−2N). With e(T) = N(N−1)/2 − (number of non-adjacent pairs in T) this is S ≤ N(N−1) − 2M + N(n−2N). Together 2M ≤ N(N−1+n−2N−n+N+k) = N(k−1). ∎

**Proof of Theorem 2 (a).** Let φ̃ be the function on [0,∞) that is linear between consecutive integers and equals 1/(d+1) at every integer d. It is convex and decreasing, and φ̃((k−1)/2) = φ(k): for odd k the argument is an integer, and for even k the value is (2/k + 2/(k+2))/2. Let a and b be the average degrees of the complement of G[T] and of G[B]. By Lemma 1, a+b = 2M/N ≤ k−1. The theorem of Caro and Wei (α(F) ≥ Σ 1/(d_F(v)+1)) and convexity give ω(G[T]) ≥ Nφ̃(a) and α(G[B]) ≥ Nφ̃(b). So h(G) ≥ N(φ̃(a)+φ̃(b))/2 ≥ Nφ̃((a+b)/2) ≥ Nφ̃((k−1)/2) = φ(k)N. ∎

**Theorem (Erdős and Szemerédi 1972), in the explicit form of Liu (arXiv:2602.03865, Theorem 1 with C = 1/100).** Let N ≥ 3 and let t be real with 2 ≤ t ≤ 100N/3. If a graph F with N vertices has at least (1−1/t)·N(N−1)/2 edges, then h(F) ≥ t log N/(100 log t).

We read Liu's proof and checked it. Two steps are slightly inexact, and both are easy to repair. First, the number of vertices of degree less than (1−2/k)n in Case 3 is at most n(n−1)/(2n−k), which can exceed n/2 by a little. With 100 < k < √n it is at most 0.503n, and |A| < 0.01n in that case, so |B| − n/5 ≥ (1 − 0.503 − 0.01 − 0.2)n = 0.287n > n/4, which is what the proof needs. Second, with s = 10|A|/k the number of subsets of A with at most s elements is bounded there by s·C(|A|,s), which is false for s = 1 and can fail for s < 1. The number is 1 if s < 1, and at most (e|A|/s)^s = (ek/10)^s ≤ k^s ≤ n^{1/10} if s ≥ 1, because s < log n/(10 log k). This is below the n^{1/3} that the proof needs.

**Proof of the lower bound of Theorem 1.** For n ≤ 5 the left side is smaller than 1. Let n ≥ 6, so N = ⌊n/2⌋ ≥ 3 and 1 ≤ k ≤ N. By Lemma 1 the complement of G[T] or the graph G[B] has at most M/2 ≤ (k−1)N/4 edges. This is at most the fraction (k−1)/(2(N−1)) ≤ k/(2N) of all pairs, because k ≤ N. So G[T] or the complement of G[B] satisfies the hypothesis of the theorem with t = 2N/k, and 2 ≤ t ≤ 2N. Trivial subgraphs of these graphs are trivial subgraphs of G, so

  h(G) ≥ (1/100)·(2N/k)·log N/log(2N/k).

Here 2N ≥ 6n/7, log(2N/k) ≤ log(n/k), and log N ≥ 0.56 log n (the worst case is n = 7, with log 3/log 7 = 0.5645…). The product of the constants is 0.0048 > 1/250. ∎

## 4. The construction

The construction is the one of Cambie, Chan and Hunter with other graphs inside the two halves. In their case the complement of G[T] and the graph G[B] consist of two disjoint copies of a random graph of density 1/2. The direct Lean proof in lefttosolve2/open-math-agents already uses one sparse random graph (density 1/8) in one half and its complement in the other.

**Proposition 3.** Let n ≥ 2, p = ⌈n/2⌉ and q = ⌊n/2⌋. Let R and R' be graphs with p and q vertices and maximum degree at most D. Then there is a graph G with n vertices such that every degree occurs at most twice, w(G) ≥ n − (2D+1), ω(G) ≤ α(R) + ω(R') and α(G) ≤ ω(R) + α(R').

*Proof.* Let t₁, …, t_p be the vertices of R in an order in which the degrees in R do not increase, and s₁, …, s_q the vertices of R' in an order in which the degrees in R' do not decrease. G has these n vertices. On T = {t_i} it is the complement of R, on B = {s_j} it is R', and t_i s_j is an edge if and only if i+j > p. Then t_i has i−(p−q) neighbours in B (for p = q+1 and i = 1 this is 0) and s_j has j neighbours in T. Hence

  d(t_i) = q−1+i−d_R(t_i),  d(s_j) = j + d_{R'}(s_j).

Both sequences are strictly increasing, so every degree occurs at most twice. The first one lies in [q−D, n−1], the second one in [1, q+D]. Common values lie in [q−D, q+D], so there are at most 2D+1 of them. A clique of G meets T in an independent set of R and B in a clique of R'; an independent set of G meets T in a clique of R and B in an independent set of R'. ∎

**Proof of Theorem 2 (b).** Take D = (k−1)/2 and for R and R' disjoint unions of cliques with D+1 vertices (the last one may be smaller). Then ω ≤ D+1 and α ≤ ⌈p/(D+1)⌉ for both graphs, and 2D+1 = k. ∎

**Proof of Theorem 2 (c).** Let k = 2E.

*Step 1: n = 4E(E+1)m with m ≥ 1.* Put y = E(E+1)m and N = 2y. Let G₀ have the vertices t₁, …, t_N and s₁, …, s_N, with t_i s_j an edge if and only if i+j > N. The non-edges inside T form disjoint cliques: K_{E+1}'s on {t_i : i ≤ y} and K_E's on {t_i : i > y}. The edges inside B form disjoint cliques: K_E's on {s_j : j ≤ y} and K_{E+1}'s on {s_j : j > y}. All t_i, s_j with i, j > y are adjacent. Delete the perfect matching {t_i s_i : i > y}. The degrees are now

  d(t_i) = N−1−E+i for i ≤ y, and N−1−(E−1)+i−1 = N−1−E+i for i > y,
  d(s_j) = E−1+j for j ≤ y, and E+j−1 for j > y.

So the degrees are the integers from N−E to 2N−1−E, each once in T, and the integers from E to N+E−1, each once in B. Together they are all integers from E to 2N−1−E, which are 2N−2E = n−k values, and no degree occurs three times. A clique of G has at most y/(E+1) + y/E = (2E+1)m vertices in T and at most E+1 in B, and an independent set has at most E+1 vertices in T and (2E+1)m in B. Since φ(k)n/2 = (2E+1)m, we have h(G) ≤ φ(k)n/2 + E+1.

*Step 2: all n.* A graph with at least two vertices cannot have both a dominating and an isolated vertex. If it has no dominating vertex, add one; otherwise add an isolated vertex. The new vertex has a new degree, the old degrees all grow by 1 or all stay, so n−w does not change and still no degree occurs three times. After adding a dominating vertex there is no isolated one, and after adding an isolated vertex there is no dominating one, so the two kinds alternate. A clique with an added isolated vertex u consists of u and dominating vertices added later, and an independent set with an added dominating vertex v consists of v and isolated vertices added later; all other cliques gain only dominating vertices, all other independent sets only isolated ones. So after r steps h has grown by at most ⌈r/2⌉. Start with the largest multiple n' ≤ n of 4E(E+1) = k(k+2). Then r < 4E(E+1), and H(n,k) ≤ φ(k)n'/2 + E+1 + 2E(E+1) ≤ φ(k)n/2 + (k+1)(k+2)/2. ∎

**Lemma 4.** Let n ≥ 4 and √n < k ≤ n/2, and put x = n/k and L = log n/log x, so 2 ≤ x < √n and L > 2. For every 1 ≤ m ≤ n/2 there is a graph Q with m vertices, α(Q) ≤ 4L+1 and ω(Q) ≤ 1.4√x log n + 1.

*Proof.* Let every pair be an edge with probability 1−η, independently, with η = x^{−1/2}. Note log m ≤ log n − 1. Put a = ⌈4L⌉+1. The expected number of independent sets with a vertices is at most m^a η^{a(a−1)/2} = 2^{a(log m − (a−1)(log x)/4)} ≤ 2^{a(log n − 1 − L log x)} = 2^{−a} ≤ 1/4. Put c = ⌈1.4√x log n⌉+1. The expected number of cliques with c vertices is at most m^c(1−η)^{c(c−1)/2} ≤ 2^{c(log m − (log e)η(c−1)/2)}, and (log e)η(c−1)/2 ≥ 0.7·(log e)·log n ≥ log n, as log e > 1.4426. So it is at most 2^{−c} ≤ 1/4. Some graph has neither. ∎

**Proof of the upper bound of Theorem 1.** Let x = n/k ≥ 2, L = log n/log x ≥ 1, D = ⌊(k−1)/2⌋ and m = D+1 = ⌊(k+1)/2⌋, so k/2 ≤ m ≤ (k+1)/2. Let R and R' be disjoint unions of graphs with m vertices (one of them may be smaller), as below. Their maximum degree is at most D and 2D+1 ≤ k, so Proposition 3 gives H(n,k) ≤ max(α(R)+ω(R'), ω(R)+α(R')). The number of parts is at most ⌈p/m⌉ ≤ (n+1)/k + 1 = x + 1 + 1/k.

*Case 1: k ≤ √n.* The parts are complete. Then α(R), α(R') ≤ x+1+1/k ≤ x+2 and ω(R), ω(R') ≤ (k+1)/2 ≤ (x+1)/2. The sum is at most 1.5x+2.5 ≤ 2.75x ≤ 10xL.

*Case 2: k > √n.* Then n > 4, k ≥ 3, L > 2, and m ≤ n/4+1/2 ≤ n/2. The parts are copies of the graph Q of Lemma 4 (for a smaller part, an induced subgraph of Q). There are at most x+4/3 ≤ 5x/3 parts, so α(R), α(R') ≤ (5x/3)(4L+1) ≤ (5x/3)(4.5L) = 7.5xL. The function log x/√x has its maximum at x = e², with value 2(log e)/e < 1.0615, so √x log n = xL·(log x)/√x ≤ 1.0615xL and ω(R), ω(R') ≤ 1.4862xL + 1 ≤ 1.74xL, because xL > 4. The sum is less than 10xL. ∎

**Proof of the Corollary.** By Theorem 1, H(n,k)/log n and H\*(n,k)/log n lie between constant multiples of x/log x with x = n/k ≥ 2. This is bounded if x is bounded and tends to infinity with x. For the last sentence take k = ⌊δn⌋ ≥ 1, so x < 2/δ if δn ≥ 2. ∎

## 5. Remarks

1. *Relation to a problem of Melnikov.* Lemma 1 and Turán's theorem also give ω(G) ≥ ⌊n/2⌋/(n−w(G)). Bounds of this kind for the chromatic number and the clique number alone are known: Yang and Zeng (arXiv:2610.09649) prove a slightly stronger one in the proof of their Theorem 1.2 (quoted in Section 1), which gives the positive answer to the question for k = o(n/log n). Ferudun (doi:10.5281/zenodo.23261539) has a counting argument with Turán's theorem. Theorem 2 is about cliques and independent sets together, and for large k its constant is about twice as large.
2. *Another problem with a similar name.* Narayanan and Tomon, Jenssen, Keevash, Long and Yepremyan, and Long and Ploscaru study the largest number of distinct degrees in an induced subgraph of G when h(G) is given. There few distinct degrees force a large trivial subgraph. Here the degrees are those of G itself and many distinct degrees force it.
3. *What limits Theorem 1.* The constant depends on the best constant in the theorem of Erdős and Szemerédi, which is not known. For k ≥ √n we have the order of H(n,k) and no asymptotic formula.

## 6. Computations

They are not used in the proof. `code/check_lemma.py` tests Lemma 1 (with two ways to break ties) and Theorem 2 (a) on all graphs with 2 to 8 vertices. It also gives the exact values for n ≤ 8 and k ≤ n/2. The values for n = 9 and 10 were computed by a referee (also an AI system); `code/small_graphs.cpp` is our own program and gives the same numbers (about one minute; it is not part of `run_all.sh`, its output is `logs/small_graphs.log`). Table of H(n,k):

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| k = 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 | 6 |
| k = 2 | | | 2 | 3 | 3 | 3 | 4 | 4 | 5 |
| k = 3 | | | | | 3 | 3 | 3 | 4 | 4 |
| k = 4 | | | | | | | 3 | 3 | 4 |
| k = 5 | | | | | | | | | 3 |

For n ≤ 9 and k ≤ n/2 we have H\*(n,k) = H(n,k). For n = 10 they differ: H\*(10,2) = 4 and H\*(10,4) = 3.

`code/check_construction.py` builds the graphs of Proposition 3 and of Theorem 2 (b), (c) explicitly and computes their degrees, clique numbers and independence numbers exactly. `code/check_order.py` evaluates the numerical inequalities of the proof of Theorem 1 for all n ≤ 2500 and for a sample up to 2^60, and builds four examples.

## 7. References

* S. Cambie, K. Chan, Z. Hunter, construction in the discussion of problem 1037, September 2025; read in the description on the plasma-ai wiki (page E1037 and its claim page).
* P. Erdős, Some of my favorite solved and unsolved problems in graph theory, Quaestiones Math. (1993), 333–350. Not read; quoted after the plasma-ai wiki and formal-conjectures.
* P. Erdős, A. Szemerédi, On a Ramsey type theorem, Period. Math. Hungar. 2 (1972), 295–299. Not read; used in the form of the next item.
* D. Liu, Remarks on a theorem of Erdős and Szemerédi, arXiv:2602.03865v2. Read in full.
* J. Fox, B. Sudakov, Induced Ramsey-type theorems, arXiv:0706.4112. Only the passages on the theorem of Erdős and Szemerédi.
* Z. Yang, Q. Zeng, Melnikov's valency variety problem, arXiv:2610.09649. Read: introduction, statements and the proofs of Theorem 1.2 and Corollary 1.3.
* lefttosolve2/open-math-agents (GitHub), proofs/Erdos1037.erdos_1037.variants.cambie_chan_hunter.lean. Statement, construction and counting of degrees read; not compiled.
* A. Ferudun, A negative answer to Melnikov's valency-variety problem, doi:10.5281/zenodo.23261539. Abstract read.
* E. Long, L. Ploscaru, Distinct degrees and homogeneous sets, arXiv:2204.05932, and part II, arXiv:2409.14134. Only seen in search results.
