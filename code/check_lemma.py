"""All graphs with at most 8 vertices: Lemma 1, the lower bound of Theorem 2, and a table of the exact minima H(n,k) and H*(n,k).
Every graph with n + 1 vertices is a graph with n vertices plus one vertex, so the lists below contain every graph up to isomorphism."""
import sys
from fractions import Fraction
from itertools import permutations, product
from common import need, run, bits, pop, degrees, at_most_twice, trivial


def canonical(g):
    """Smallest edge code over all orderings that respect a refined degree partition. Equal codes mean isomorphic graphs."""
    n = len(g)
    colour = degrees(g)
    for _ in range(n):
        key = [(colour[v], tuple(sorted(colour[u] for u in bits(g[v])))) for v in range(n)]
        names = {k: i for i, k in enumerate(sorted(set(key)))}
        colour = [names[k] for k in key]
    classes = [[v for v in range(n) if colour[v] == c] for c in sorted(set(colour))]
    best = None
    for parts in product(*(permutations(c) for c in classes)):
        order = [v for p in parts for v in p]
        code = 0
        for i in range(n):
            for j in range(i):
                code = code << 1 | (g[order[i]] >> order[j] & 1)
        if best is None or code < best:
            best = code
    return best


def extensions(graphs, n):
    for g in graphs:
        for s in range(1 << n):
            yield [a | (s >> v & 1) << n for v, a in enumerate(g)] + [s]


def phi(k):
    return Fraction(2, k + 1) if k % 2 else Fraction(2 * (k + 1), k * (k + 2))


def wrong_pairs(g, order):
    """Non-adjacent pairs in the top half plus edges in the bottom half."""
    n, half = len(g), len(g) // 2
    top = sum(1 << v for v in order[n - half:])
    low = sum(1 << v for v in order[:half])
    inside_top = sum(pop(g[v] & top) for v in bits(top)) // 2
    inside_low = sum(pop(g[v] & low) for v in bits(low)) // 2
    return half * (half - 1) // 2 - inside_top + inside_low


def main():
    control = "control-lemma" in sys.argv
    graphs, counts = [[0]], [1]
    table = {}
    tight = 0
    for n in range(2, 9):
        half, new, seen, total = n // 2, [], set(), 0
        for g in extensions(graphs, n - 1):
            total += 1
            d = degrees(g)
            k = n - len(set(d))
            need(k >= 1, "a graph with all degrees different")
            for sign in (1, -1):
                m = wrong_pairs(g, sorted(range(n), key=lambda v: (d[v], sign * v)))
                need(2 * m <= (k - 1 - control) * half, "Lemma 1: too many wrong pairs")
                tight += 2 * m == (k - 1) * half
            h = trivial(g)
            need(h >= phi(k) * half, "Theorem 2 (a): trivial subgraph too small")
            for j in range(k, n):
                for name, ok in (("H", at_most_twice(g)), ("H*", True)):
                    if ok:
                        table[name, n, j] = min(table.get((name, n, j), n), h)
            if n < 8:
                code = canonical(g)
                if code not in seen:
                    seen.add(code)
                    new.append(g)
        if n < 8:
            graphs = new
            counts.append(len(new))
        print(f"n = {n}: {total} graphs tested; H(n,k) for k = 1.." + str(n // 2) + ":",
              [table["H", n, k] for k in range(1, n // 2 + 1)], " H*(n,k):", [table["H*", n, k] for k in range(1, n // 2 + 1)])
    need(counts == [1, 2, 4, 11, 34, 156, 1044], "number of graphs up to isomorphism")
    need(tight > 0, "Lemma 1 is never tight")
    print("graphs up to isomorphism, n = 1..7:", counts, " cases of equality in Lemma 1:", tight)
    print("OK check_lemma")


if __name__ == "__main__":
    run(main)
