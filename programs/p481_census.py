"""Independent DPD census. Run with Python 3.10+ (no packages)."""
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial
import signal


def add_edge(rows, u, v):
    r = list(rows)
    r[u] |= 1 << v
    r[v] |= 1 << u
    return tuple(r)


def neighbours(rows):
    return [tuple(j for j in range(len(rows)) if r & (1 << j)) for r in rows]


@cache
def translate(order):
    # Lookup from any old row mask to the same row in the new column order.
    inverse = [None] * len(order)
    for new, old in enumerate(order):
        inverse[old] = 1 << new
    table = [0]
    for bit in inverse:
        table += [x | bit for x in table]
    return bytes(table)


def canonical(rows):
    """Least adjacency matrix over orders sorted by degree, sum of neighbour
    degrees and number of incident triangles. Count all minimizing orders.
    """
    blocks = defaultdict(list)
    for i, adj in enumerate(neighbours(rows)):
        total = sum(rows[j].bit_count() for j in adj)
        tri = sum((rows[i] & rows[j]).bit_count() for j in adj) // 2
        blocks[len(adj), total, tri].append(i)
    choices = [permutations(blocks[key]) for key in sorted(blocks)]
    best = None
    multiplicity = 0
    for parts in product(*choices):
        order = sum(parts, ())
        table = translate(order)
        matrix = tuple(table[rows[i]] for i in order)
        if best is None or matrix < best:
            best, multiplicity = matrix, 1
        elif matrix == best:
            multiplicity += 1
    return best, multiplicity


def representatives(n):
    """All simple graphs including disconnected ones, by edge addition."""
    pairs = list(combinations(range(n), 2))
    layer = {(0,) * n: factorial(n)}
    for edges in range(len(pairs) + 1):
        labelled = 0
        for adj, aut in layer.items():
            assert factorial(n) % aut == 0
            labelled += factorial(n) // aut
            yield adj
        assert labelled == comb(len(pairs), edges), (n, edges, labelled)
        following = {}
        for adj in layer:
            for i, j in pairs:
                if not adj[i] & (1 << j):
                    key, aut = canonical(add_edge(adj, i, j))
                    old = following.setdefault(key, aut)
                    assert old == aut
        layer = following
    translate.cache_clear()


def bfs(graph, source):
    dist = [-1] * len(graph)
    dist[source] = 0
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def patterns(dist, markers):
    return [frozenset(row[m] for m in markers) for row in dist]


def solve(graph):
    n = len(graph)
    dist = [bfs(graph, 0)]
    if -1 in dist[0]:
        return None
    dist.extend(bfs(graph, i) for i in range(1, n))
    good = []
    checked = 0
    # No pruning, even after the first success. The empty set is excluded.
    for size in range(1, n + 1):
        for markers in combinations(range(n), size):
            if len(set(patterns(dist, markers))) == n:
                good.append(markers)
            checked += 1
    assert checked == 2**n - 1
    return max(map(max, dist)), good, dist


def twins(graph):
    return [(i, j) for i, j in combinations(range(len(graph)), 2)
            if set(graph[i]) - {j} == set(graph[j]) - {i}]


def example(n, edgelist):
    rows = (0,) * n
    for uv in edgelist.split():
        rows = add_edge(rows, *map(int, uv))
    graph = neighbours(rows)
    d, good, dist = solve(graph)
    print(f'edges {edgelist}   d={d} twins={twins(graph)} all DPD-sets={good}')
    print('  patterns at first solution', [sorted(p) for p in patterns(dist, good[0])])


def census(n):
    all_graphs = connected = 0
    histogram, free = Counter(), Counter()
    for rows in representatives(n):
        all_graphs += 1
        graph = neighbours(rows)
        result = solve(graph)
        if result is None:
            continue
        connected += 1
        d, good, _ = result
        if good:
            rho = len(good[0])
            histogram[d, rho] += 1
            if rho > d and not twins(graph):
                free[d, rho] += 1
    excess = sum(num for (d, r), num in histogram.items() if r > d)
    print(n, all_graphs, connected, connected * (2**n - 1),
          sum(histogram.values()), excess, sum(free.values()), flush=True)
    print('  (diam, rho)', dict(sorted(histogram.items())))
    if free:
        print('  twin-free excess', dict(sorted(free.items())))
    return sum(histogram.values()), excess


if __name__ == '__main__':
    signal.alarm(280)
    if not __debug__:
        raise RuntimeError('Run without -O for census assertions')
    example(7, '01 12 15 16 23 34 45 46')
    example(8, '01 12 13 14 17 36 37 45 47')
    example(8, '01 07 12 13 14 36 37 45 57')
    print('n  all  connected  subsets  DPD  excess  twin-free-excess')
    counts = [census(n) for n in range(1, 9)]
    for start in (1, 2):
        print(f'{start}..7  DPD, excess', tuple(map(sum, zip(*counts[start-1:7]))))
    print('All orbit sums matched the labelled count for every n and edge count.')
