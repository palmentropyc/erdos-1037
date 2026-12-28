# Notes on problem 1037

## Sources
- plasma-ai/erdos, page E1037 and the claim page 2025_09_22_cambie_chan_hunter: read in full. Statement, the version with (2/3+ε)n, the construction, the count 3n/4 − O(√(n log n)).
- google-deepmind/formal-conjectures, ErdosProblems/1037.lean: read. "A question of Chen and Erdős".
- oneski/left-to-solve-dossiers, Erdos1037...md, and lefttosolve2/open-math-agents, reductions/Erdos1037...R1.lean: read. At least 3n/4 for all large n, with eight copies.
- lefttosolve2/open-math-agents, proofs/Erdos1037.erdos_1037.variants.cambie_chan_hunter.lean: missed in the first search, found by the referee, then read (statement, construction, count of degrees; not compiled). One random graph of density 1/8 with maximum degree less than M/5, M = ⌈n/2⌉, on one half and its complement on the other half, joined by a half graph. The two degree sets have m = ⌊n/2⌋ and M − ⌊9M/20⌋ − 2 elements and are disjoint, together about 0.775n; the theorem states 3n/4.
- plby/lean-proofs, Erdos1037.lean: only through the description on the claim page.
- D. Liu, arXiv:2602.03865v2: read in full, proof checked (see PROOF.md, Section 3, for the two inexact steps and their repair).
- J. Fox, B. Sudakov, arXiv:0706.4112: the passages on the theorem of Erdős and Szemerédi.
- Z. Yang, Q. Zeng, arXiv:2610.09649: abstract, introduction, and the proofs of Theorem 1.2 and Corollary 1.3. The clique bound ω ≥ 1 + 2w(w−1)/(4wk+(k−1)²) ≥ n/(2k) is in the proof of Theorem 1.2 (and the direct calculation after it). A. Ferudun, doi:10.5281/zenodo.23261539: abstract.
- erdosproblemaday.com, page 1037: only through a search result. erdosproblems.com was not opened, so the forum discussion is known only second-hand.

## Searches (28 December 2026)
- DataCite: '"distinct degrees" graph homogeneous' (3: Long–Ploscaru I and II, one unrelated); '"distinct degrees" "trivial subgraph"' 0; '"distinct degrees" Ramsey graph logarithmic' 0; '"distinct degrees" clique independent set logarithm' 0; 'Erdős 1037' 1 (unrelated); '"Problem 1037"' 0; '"degree occurs at most twice"' 0; 'graphs many distinct degrees large homogeneous set' 81 (nothing relevant in the first page); '"different degrees" Ramsey graph' 0; '"degree sequence" "homogeneous sets" graph threshold' 0; 'antiregular graph clique independence' 0; '"repeated degrees" graph Ramsey' 0; '"distinct vertex degrees" graph' 6 (Melnikov's problem: Yang–Zeng, Ferudun); '"repetition number" graph degrees' 3 (Caro–Zarb); '"few repeated degrees"' 0; '"number of distinct degrees" graph' 9; 'Ramsey graphs induced subgraphs distinct degrees' 0; 'Erdős Chen degrees trivial subgraph logarithmic' 0; 'graph "all degrees distinct" clique "log n"' 0.
- GitHub code and repositories for "Erdos1037", 'distinct degrees', 'distinct degrees homogeneous', 'erdos 1037', 'antiregular graph': the Lean files above, no theorem stated for more than 3n/4 (but see the direct proof in open-math-agents).
- Web, two searches (graphs with many distinct degrees and logarithmic trivial subgraphs; n−k distinct degrees and homogeneous sets): nothing beyond 3n/4.
- mathmining.xyz: no submission for 1037.

## How it was found
- First remark: the construction of Cambie, Chan and Hunter is a half graph between two halves, and the complement of the upper half and the lower half are sparse (density 1/4). With more blocks the density goes to 0 and the proportion of distinct degrees goes to 1.
- Then: if n−k degrees are different, the average degrees of G[B] and of the complement of G[T] add up to at most k−1 (Lemma 1), so the question is the theorem of Erdős and Szemerédi on sparse graphs.
- A first version of Lemma 1 used |d(v_i) − (i−1)| ≤ k for every i and lost a factor 2. Pairing v_i with v_(n+1−i) gives the sharp form, and then the bounds for small k meet.
- For even k, cliques of two sizes with the plain half graph give k+1 repetitions, one too many. Deleting a perfect matching between the two high halves repairs this.

## Doubts
- The upper bound of the qualitative statement (O(log n) for (1−δ)n distinct degrees) is a small change of the known construction; somebody may have remarked it in the forum discussion, which we did not read.
- The lower bound rests on the theorem of Erdős and Szemerédi. Theorem 2 does not.
- The constants 1/250 and 10 are not optimised.

## Review before publication
- A referee (another AI agent, not a human) rederived every step and found no gap. The referee wrote independent programs: all labelled graphs with non-decreasing degrees for n ≤ 8, exact H and H* for n ≤ 10, random pairs for Proposition 3, the chain of constants for n ≤ 6000. The values for n = 9 and 10 were then confirmed with `code/small_graphs.cpp`.
- Changes after the review: the sparse halves of open-math-agents and the clique bound of Yang and Zeng are credited, and the first paragraph says what remains new; the second inexact step in Liu's proof with its repair; the remark on ε ≥ 1/2; exact quantifiers in the Corollary; the table up to n = 10.
- rjwalters/lean-genius (data file on problem 1037), reported by the referee: calls 3/4 "essentially the maximum" fraction of distinct degrees with multiplicity at most two. This is not correct, n−1 distinct degrees are possible.
- Two of the four controls are weak: control-lemma already fails at n = 2, and control-constant shows only that the estimates of the proof fail with 3 in place of 10.
- Not opened: the forum discussion and erdosproblems.com; Erdős 1993; Erdős and Szemerédi 1972; Erdős, Chen, Rousseau and Schelp (about monochromatic complete graphs whose vertices have nearly equal degrees, a different question, known through arXiv:1503.07891); the full text of Ferudun. No Lean file was compiled.
