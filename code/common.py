"""Small helpers. Failures raise CheckError explicitly, so python -O changes nothing. Graphs are lists of integer bit sets."""
import sys


class CheckError(Exception):
    pass


def need(condition, text):
    if not condition:
        raise CheckError(text)


def run(main):
    try:
        main()
    except CheckError as error:
        print("FAILED:", error)
        sys.exit(1)


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def pop(x):
    return bin(x).count("1")


def add(g, x, y):
    g[x] |= 1 << y
    g[y] |= 1 << x


def remove(g, x, y):
    g[x] &= ~(1 << y)
    g[y] &= ~(1 << x)


def complement(g):
    full = (1 << len(g)) - 1
    return [full & ~a & ~(1 << i) for i, a in enumerate(g)]


def degrees(g):
    return [pop(a) for a in g]


def distinct(g):
    return len(set(degrees(g)))


def at_most_twice(g):
    d = degrees(g)
    return all(d.count(x) <= 2 for x in set(d))


def clique_number(g):
    """Branch and bound with a greedy colouring as upper bound. Exact."""
    best = 0

    def grow(cand, size):
        nonlocal best
        if size > best:
            best = size
        order, colour, left, c = [], [], cand, 0
        while left:
            c += 1
            free = left
            while free:
                v = (free & -free).bit_length() - 1
                order.append(v)
                colour.append(c)
                left &= ~(1 << v)
                free &= ~(1 << v) & ~g[v]
        for i in range(len(order) - 1, -1, -1):
            if size + colour[i] <= best:
                return
            v = order[i]
            grow(cand & g[v], size + 1)
            cand &= ~(1 << v)

    grow((1 << len(g)) - 1, 0)
    return best


def independence_number(g):
    return clique_number(complement(g))


def trivial(g):
    """h(G): the largest number of vertices of a clique or an independent set."""
    return max(clique_number(g), independence_number(g))
