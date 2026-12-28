"""Theorem 1: the numerical inequalities of the proof for all 1 <= k <= n/2, n <= 2500, and for a sample of larger n;
the random graphs of Lemma 4 on small examples. Logarithms have base 2."""
import random
import sys
from math import log2, ceil, isqrt
from common import need, run, add, degrees, distinct, at_most_twice, clique_number, independence_number
from check_construction import staircase

C_LOW, C_HIGH = 1 / 250, 10


def parameters(n, k):
    x = n / k
    ell = log2(n) / log2(x)
    return x, ell, x ** -0.5, ceil(4 * ell) + 1, ceil(1.4 * x ** 0.5 * log2(n)) + 1


def upper(n, k, high):
    """The upper bound of the proof, with every estimate used there."""
    p, m = (n + 1) // 2, (k + 1) // 2
    x, ell, eta, a, c = parameters(n, k)
    need(2 * ((k - 1) // 2) + 1 <= k and m == (k - 1) // 2 + 1, "block size")
    blocks = -(-p // m)
    need(blocks * k <= n + k + 1, "number of blocks")
    if k * k <= n:
        need(blocks + m <= high * x * ell, "Theorem 1: upper bound, small k")
        return
    need(2 * m <= n, "block too large")
    need(a * log2(m) + a * (a - 1) / 2 * log2(eta) <= -a + 1e-6 * a, "Lemma 4: expected number of independent sets")
    need(c * log2(m) + c * (c - 1) / 2 * log2(1 - eta) <= -c + 1e-6 * c, "Lemma 4: expected number of cliques")
    need(blocks * (a - 1) + c - 1 <= high * x * ell, "Theorem 1: upper bound, large k")


def lower(n, k):
    """0.01 k' log N / log k' with k' = 2N/k, against the lower bound of Theorem 1, for n >= 6."""
    x, ell, half = n / k, log2(n) / log2(n / k), n // 2
    t = 2 * half / k
    need(2 <= t <= 33 * half, "range of the Erdos-Szemeredi theorem")
    need((k - 1) * half <= k * (half - 1), "density")
    need(0.01 * t * log2(half) / log2(t) >= C_LOW * x * ell, "Theorem 1: lower bound")


def main():
    high = 3 if "control-constant" in sys.argv else C_HIGH
    pairs = 0
    for n in range(2, 2501):
        for k in range(1, n // 2 + 1):
            upper(n, k, high)
            if n >= 6:
                lower(n, k)
            else:
                need(C_LOW * n / k * log2(n) / log2(n / k) < 1, "small n")
            pairs += 1
    print("all pairs with n <= 2500:", pairs)
    rng, sample = random.Random(1), 0
    for e in range(12, 60):
        for _ in range(300):
            n = rng.randrange(2 ** e, 2 ** (e + 1))
            k = min(n // 2, max(1, int(2 ** rng.uniform(0, log2(n) - 1))))
            for kk in (k, n // 2, n // 3, isqrt(n), isqrt(n) + 1):
                upper(n, kk, high)
                lower(n, kk)
                sample += 1
    print("sampled pairs with 2^12 <= n < 2^60:", sample)
    for n, k in ((60, 20), (90, 30), (120, 25), (150, 40)):
        x, ell, eta, a, c = parameters(n, k)
        m = (k + 1) // 2
        sides = []
        for size in ((n + 1) // 2, n // 2):
            g = [0] * size
            for i in range(size):
                for j in range(i):
                    if i // m == j // m and rng.random() < 1 - eta:
                        add(g, i, j)
            sides.append(g)
        r, s = sides
        need(max(degrees(r) + degrees(s)) <= m - 1, "maximum degree")
        g = staircase(r, s)
        w, h1, h2 = distinct(g), clique_number(g), independence_number(g)
        need(w >= n - k and at_most_twice(g), "Theorem 1: degrees of the example")
        need(max(h1, h2) <= C_HIGH * x * ell, "Theorem 1: example")
        print(f"example n = {n}, k = {k}: {w} distinct degrees, clique number {h1}, independence number {h2}")
    print("OK check_order")


if __name__ == "__main__":
    run(main)
