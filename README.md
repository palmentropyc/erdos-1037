# Erdős problem 1037: the largest trivial subgraph of a graph with n−k distinct degrees

Chen and Erdős asked whether a graph with n vertices, every degree at most twice and more than (1/2+ε)n distinct degrees must contain a clique or an independent set much larger than log n. Cambie, Chan and Hunter (2025) answered no, with (3/4−o(1))n distinct degrees.

**Result.** Let H(n,k) be the smallest possible size of the largest clique or independent set in a graph with n vertices, at least n−k distinct degrees and every degree at most twice. Then H(n,k) has the order (n/k)·log n/log(n/k) for all 1 ≤ k ≤ n/2, with explicit constants. So a trivial subgraph much larger than log n is forced exactly when k = o(n). (For k = o(n/log n) this already follows from a clique bound of Yang and Zeng, 2026, and the negative answer for k = δn is a small step from the known construction.) For k = o(√n), k → ∞, H(n,k) = (1+o(1))n/k, and for fixed k the constant is determined too.

* `PROOF.md`: statements, earlier work, complete proof by hand (it uses the theorem of Erdős and Szemerédi on sparse graphs, in an explicit form of Liu, 2026).
* `code/check_lemma.py`: the counting lemma and a lower bound on all graphs with 2 to 8 vertices; exact small values.
* `code/small_graphs.cpp`: exact values for n ≤ 10 (C++17, about one minute, not run by `run_all.sh`; output in `logs/small_graphs.log`).
* `code/check_construction.py`: the constructions as explicit graphs.
* `code/check_order.py`: the numerical inequalities.
* `run_all.sh`: runs everything and four controls that must be rejected (about 15 seconds, Python 3.9 or later, no packages).
* `NOTES.md`: sources, searches, doubts.

The programs test single steps. The proof does not depend on them.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the programs and the text at the request of Daniel Seijo. No human mathematician has checked it.
