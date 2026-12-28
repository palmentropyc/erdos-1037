"""The constructions, built as explicit graphs: Proposition 3 with random and with clustered R and R', Theorem 2 (b) and (c),
and the extension by dominating and isolated vertices."""
import random
import sys
from fractions import Fraction
from itertools import combinations
from common import need, run, pop, add, remove, degrees, distinct, at_most_twice, clique_number, independence_number, trivial


def staircase(r, s, sort=True):
    """Proposition 3: the complement of r on T, s on B, and t_i joined to s_j if i + j > p (indices from 1)."""
    p, q = len(r), len(s)
    top = sorted(range(p), key=lambda v: -pop(r[v])) if sort else list(range(p))
    low = sorted(range(q), key=lambda v: pop(s[v])) if sort else list(range(q))
    g = [0] * (p + q)
    for i in range(p):
        for j in range(i):
            if not r[top[i]] >> top[j] & 1:
                add(g, i, j)
        for j in range(q):
            if i + 1 + j + 1 > p:
                add(g, i, p + j)
    for i in range(q):
        for j in range(i):
            if s[low[i]] >> low[j] & 1:
                add(g, p + i, p + j)
    return g


def cliques(sizes):
    g, first = [0] * sum(sizes), 0
    for m in sizes:
        for i in range(first, first + m):
            for j in range(first, i):
                add(g, i, j)
        first += m
    return g


def cut(p, m):
    return [m] * (p // m) + ([p % m] if p % m else [])


def even_graph(e, m, repair=True):
    """Theorem 2 (c): n' = 4e(e+1)m vertices, k = 2e. T: cliques of the complement K_(e+1) on the low indices, K_e on the high ones.
    B: K_e on the low indices, K_(e+1) on the high ones; a perfect matching between the high halves is deleted."""
    y = e * (e + 1) * m
    size = 2 * y
    r = cliques([e + 1] * (e * m) + [e] * ((e + 1) * m))
    s = cliques([e] * ((e + 1) * m) + [e + 1] * (e * m))
    g = staircase(r, s, sort=False)
    if repair:
        for i in range(y, size):
            need(g[i] >> (size + i) & 1, "the matching is not in the half graph")
            remove(g, i, size + i)
    return g


def extend(g, r):
    """Adds r vertices one by one: a dominating vertex if there is none, otherwise an isolated vertex."""
    g = list(g)
    for _ in range(r):
        n, d = len(g), degrees(g)
        if n - 1 not in d:
            g = [a | 1 << n for a in g] + [(1 << n) - 1]
        else:
            need(0 not in d, "a dominating and an isolated vertex")
            g = g + [0]
    return g


def main():
    control_sort = "control-sort" in sys.argv
    control_matching = "control-matching" in sys.argv
    rng = random.Random(1037)
    for _ in range(500):
        n, density = rng.randint(1, 10), rng.random()
        g = [0] * n
        for i in range(n):
            for j in range(i):
                if rng.random() < density:
                    add(g, i, j)
        brute = max(size for size in range(n + 1) if any(all(g[a] >> b & 1 for a, b in combinations(c, 2)) for c in combinations(range(n), size)))
        need(brute == clique_number(g), "clique number against brute force")
    tested = 0
    for _ in range(400):
        q = rng.randint(3, 16)
        p = q + rng.randint(0, 1)
        parts = []
        for size in (p, q):
            g, density = [0] * size, rng.choice((0.1, 0.3, 0.5, 0.8))
            for i in range(size):
                for j in range(i):
                    if rng.random() < density:
                        add(g, i, j)
            parts.append(g)
        r, s = parts
        big = max(degrees(r) + degrees(s))
        g = staircase(r, s, sort=not control_sort)
        need(at_most_twice(g), "Proposition 3: a degree occurs three times")
        need(distinct(g) >= p + q - (2 * big + 1), "Proposition 3: too few distinct degrees")
        need(clique_number(g) <= independence_number(r) + clique_number(s), "Proposition 3: clique number")
        need(independence_number(g) <= clique_number(r) + independence_number(s), "Proposition 3: independence number")
        tested += 1
    print("Proposition 3:", tested, "random pairs R, R'")
    count = 0
    for k in range(1, 12, 2):
        for n in range(max(2, 2 * k), 61):
            p, q, m = (n + 1) // 2, n // 2, (k + 1) // 2
            g = staircase(cliques(cut(p, m)), cliques(cut(q, m)))
            need(len(g) == n and at_most_twice(g) and distinct(g) >= n - k, "Theorem 2 (b): degrees")
            h, upper, lower = trivial(g), -(-p // m) + m, Fraction(2 * q, k + 1)
            need(lower <= h <= upper, "Theorem 2 (b): bounds")
            count += 1
    print("Theorem 2 (b):", count, "pairs (n, k), k odd")
    count = 0
    for e, m in ((1, 1), (1, 3), (1, 7), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)):
        k, g = 2 * e, even_graph(e, m, repair=not control_matching)
        n = len(g)
        need(n == 4 * e * (e + 1) * m, "Theorem 2 (c): order")
        need(sorted(set(degrees(g))) == list(range(e, n - e)), "Theorem 2 (c): degrees")
        need(at_most_twice(g), "Theorem 2 (c): a degree occurs three times")
        h = trivial(g)
        need((2 * e + 1) * m <= h <= (2 * e + 1) * m + e + 1, "Theorem 2 (c): bounds")
        for r in (1, 2, 5, 4 * e * (e + 1) - 1):
            big = extend(g, r)
            need(at_most_twice(big) and distinct(big) == n + r - k, "extension: degrees")
            need(trivial(big) <= h + (r + 1) // 2, "extension: trivial subgraph")
        print(f"Theorem 2 (c): k = {k}, n = {n}: h(G) = {h}, lower bound {(2 * e + 1) * m}")
        count += 1
    print("OK check_construction")


if __name__ == "__main__":
    run(main)
