**Who answered what, and what is added.** Problem 1037 (Chen and Erdős) asks: if G has n vertices, every degree occurs at most twice and there are more than (1/2+ε)n distinct degrees, must G contain a trivial subgraph (a clique or an independent set) much larger than log n? Cambie, Chan and Hunter answered no in September 2025, with graphs that have (3/4−o(1))n distinct degrees and only trivial subgraphs of size O(log n). Making the halves of their graph sparser gives (1−δ)n distinct degrees with O_δ(log n) by the same argument; a public Lean proof (open-math-agents) already uses sparse halves. In the other direction, a clique bound of Yang and Zeng gives a positive answer if all but k = o(n/log n) degrees are different. New here: the positive answer for k between n/log n and o(n), hence the exact borderline (a trivial subgraph much larger than log n is forced exactly when k = o(n)); the order of magnitude for all 1 ≤ k ≤ n/2; and the asymptotics for small k.

**Notation.** h(G) is the largest size of a clique or independent set of G. For 1 ≤ k ≤ n/2 let H(n,k) be the minimum of h(G) over all graphs with n vertices, at least n−k distinct degrees and every degree at most twice. Logarithms have base 2.

**Known.** The construction above refutes the question for ε < 1/4 (we know it from the plasma-ai wiki). There are Lean versions; one proves at least 3n/4 for all large n. We found no theorem stated for more than 3n/4. The direct Lean proof in lefttosolve2/open-math-agents puts a random graph of density 1/8 and its complement on the two halves, and its count gives about 0.775n, although only 3n/4 is stated.

**Result.**

Theorem 1. For all n ≥ 2 and 1 ≤ k ≤ n/2,
(1/250)·(n/k)·log n/log(n/k) ≤ H(n,k) ≤ 10·(n/k)·log n/log(n/k).

Corollary. H(n,k)/log n → ∞ if and only if k/n → 0. For every fixed 0 < δ ≤ 1/2 and every n ≥ 2/δ there are graphs with n vertices, at least (1−δ)n distinct degrees, every degree at most twice, and h(G) ≤ C(δ) log n. So the answer is no for every ε < 1/2 (for ε ≥ 1/2 there are no such graphs, because a graph has at most n−1 distinct degrees).

Theorem 2. Let φ(k) = 2/(k+1) for odd k and φ(k) = 2(k+1)/(k(k+2)) for even k. Then H(n,k) ≥ φ(k)·⌊n/2⌋ for all k ≤ n/2, and H(n,k) ≤ φ(k)·n/2 + O(k²) if k(k+2) ≤ n. So for fixed k = 1, 2, 3, 4, … the minimum is asymptotically n/2, 3n/8, n/4, 5n/24, …, and it is (1+o(1))n/k if k → ∞ and k = o(√n).

The lower bounds hold without the condition that every degree occurs at most twice.

**Method.** Lower bound: let T and B be the ⌊n/2⌋ vertices of largest and of smallest degree. Pairing the i-th smallest degree with the i-th largest shows that the number of non-adjacent pairs in T plus the number of edges in B is at most (k−1)⌊n/2⌋/2. So in T or in B at most a fraction k/(2⌊n/2⌋) of the pairs is wrong. For Theorem 1 we apply the theorem of Erdős and Szemerédi (1972) on trivial subgraphs of sparse graphs, in an explicit form of Liu (arXiv:2602.03865); for Theorem 2 the bound of Caro and Wei is enough.
Upper bound: take sparse graphs R and R' with maximum degree about k/2 on the two halves, use the complement of R on T and R' on B, and join T and B by a half graph after sorting by degree. Then all degrees in T differ, all degrees in B differ, and at most k values are common. For Theorem 1, R and R' are disjoint unions of random graphs with density 1−√(k/n) on about k/2 vertices (complete graphs if k ≤ √n); for Theorem 2 they are disjoint unions of cliques, and for even k a perfect matching is deleted from the half graph.

**How to check.** PROOF.md is a complete proof by hand, apart from the cited theorems (we also checked Liu's proof; two small inexact steps are repaired). `run_all.sh` (about 15 seconds, plain Python) tests the counting lemma and the lower bound of Theorem 2 on all graphs with 2 to 8 vertices, builds the graphs of the constructions and computes their degrees and h(G) exactly, and evaluates the numerical inequalities of Theorem 1 for n ≤ 2500 and a sample up to 2^60. Four wrong versions are controls and must be rejected.

**What is not ours.** The question; the idea of the construction (Cambie, Chan and Hunter use the same half graph with two blocks in each half); the sparse halves (open-math-agents); the theorem of Erdős and Szemerédi. For k = o(n/log n) the positive answer already follows from the clique bound of Yang and Zeng (arXiv:2610.09649, proof of Theorem 1.2); Ferudun (doi:10.5281/zenodo.23261539) also bounds the clique number.

**Limits.** The constants in Theorem 1 are not optimised, and a sharp constant for k proportional to n would need the best constant in the theorem of Erdős and Szemerédi. For k ≥ √n we have only the order. We did not read the forum discussion or the 1993 paper of Erdős.

**Status.** Refinement of a solved problem. Written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo. No human mathematician has checked it.
