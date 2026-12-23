"""Exact checks for the two graphs in Section 2. Run with Python 3."""
import itertools

V = range(17)
parts = ((0, 5, 7, 15), (1, 8, 16, 14), (2, 4, 6, 9), (3, 13, 12, 11))
shifts = dict(E=0, A=1, D=2, L=3)


def require(condition):
    if not condition:
        raise ValueError("Inconsistent graph data")


def graph(blocks, hub_part):
    rows = [set() for _ in V]
    for group, line in zip(parts, blocks):
        for target, block in zip(parts, line.split()):
            for t, u in enumerate(group):
                for letter in block.strip("-"):
                    rows[u].add(target[t ^ shifts[letter]])
    for u in parts[hub_part]:
        rows[u].add(10)
        rows[10].add(u)
    for i in V:
        require(i not in rows[i] and len(rows[i]) == 4)
        require(all(i in rows[j] for j in rows[i]))
    return rows


H = graph(["- E EA E", "E AD - A", "EA - - A", "E A A A"], 2)
K = graph(["AD A D -", "A - A DL", "D A D E", "- DL E -"], 3)


def automorphisms(g, partial):
    if len(partial) == len(V):
        yield tuple(partial[i] for i in V)
        return
    # Every extension must preserve adjacency and nonadjacency to all placed vertices.
    i = max(set(V) - partial.keys(), key=lambda u: len(g[u] & partial.keys()))
    for j in set(V) - set(partial.values()):
        if all((x in g[i]) == (y in g[j]) for x, y in partial.items()):
            partial[i] = j
            yield from automorphisms(g, partial)
            del partial[i]


def translation(t):
    p = list(V)
    for group in parts:
        for i, x in enumerate(group):
            p[x] = group[i ^ t]
    return tuple(p)


def walks(g, v, length):
    counts = [int(u == v) for u in V]
    for _ in range(length):
        counts = [sum(counts[x] for x in g[u]) for u in V]
    return counts[v]


if __name__ == "__main__":
    for i, j in itertools.product(V, repeat=2):
        require(len(H[i] & K[j]) == int(i != j))
    print("Both graphs are simple and 4-regular. All 289 product entries agree with J-I.")
    values = (walks(H, 0, 3), walks(H, 1, 3), walks(K, 0, 4), walks(K, 2, 4))
    require(values == (2, 0, 40, 42))
    print("Closed walks H^3 at 0,1 and K^4 at 0,2:", values)
    translations = {translation(t) for t in range(4)}
    for graph_rows in (H, K):
        require(set(automorphisms(graph_rows, {})) == translations)
    print("Each automorphism group consists of the four translations fixing vertex 10.")
