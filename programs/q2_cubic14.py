# Seeded search for a connected cubic graph on 14 vertices with a DPD-set, then exact minimum and a BFS re-check.
# The minimum uses Floyd-Warshall distances in the fixed node order 0..13 and bit masks over all 2^14 - 1 marker sets.
# The witness found with networkx 3.7 at seed 4 is archived in ARCHIVED below and is always checked as well,
# so the result does not depend on the random generator of a particular networkx version.
import numpy as np, networkx as nx
from collections import deque

ARCHIVED = [(0, 1), (0, 6), (0, 7), (1, 6), (1, 12), (2, 4), (2, 8), (2, 12), (3, 8), (3, 10),
            (3, 11), (4, 9), (4, 11), (5, 10), (5, 11), (5, 13), (6, 7), (7, 12), (8, 13), (9, 10), (9, 13)]


def dpd_sets(G):
    n = G.number_of_nodes()
    assert sorted(G.nodes()) == list(range(n))
    D = np.array(nx.floyd_warshall_numpy(G, nodelist=range(n)), dtype=np.int64); d = int(D.max())
    ind = [(D == i).astype(np.int32) for i in range(d + 1)]
    ms = np.arange(1, 1 << n, dtype=np.int64)
    M = ((ms[:, None] >> np.arange(n)) & 1).astype(np.int32)
    pat = np.zeros((len(ms), n), dtype=np.int64)
    for i in range(d + 1):
        pat |= ((M @ ind[i].T) > 0).astype(np.int64) << i
    s = np.sort(pat, axis=1); good = np.all(s[:, 1:] != s[:, :-1], axis=1)
    return [int(x) for x in ms[good]]


def bfs_recheck(G, M):
    adj = {v: list(G[v]) for v in G}
    def bfs(s):
        d = {s: 0}; q = deque([s])
        while q:
            v = q.popleft()
            for w in adj[v]:
                if w not in d: d[w] = d[v] + 1; q.append(w)
        return d
    ds = {m: bfs(m) for m in M}
    pats = [frozenset(ds[m][u] for m in M) for u in range(G.number_of_nodes())]
    return len(set(pats)) == G.number_of_nodes()


def report(G, label):
    assert G.number_of_nodes() == 14 and nx.is_connected(G) and set(dict(G.degree()).values()) == {3}
    sols = dpd_sets(G)
    assert sols, label
    rho = min(bin(x).count('1') for x in sols)
    first = min((x for x in sols if bin(x).count('1') == rho))
    M = [v for v in range(14) if first >> v & 1]
    ok = bfs_recheck(G, M)
    assert ok and rho == 5
    print(label, "edges", sorted(tuple(sorted(e)) for e in G.edges()))
    print("number of DPD-sets", len(sols), "smallest size", rho, "a minimum set", M,
          "BFS re-check distinct:", ok, "diameter", nx.diameter(G))
    return sorted(tuple(sorted(e)) for e in G.edges())


found = None
for seed in range(6):
    G = nx.random_regular_graph(3, 14, seed=seed)
    G = nx.convert_node_labels_to_integers(G, ordering="sorted")
    if not nx.is_connected(G): continue
    if dpd_sets(G):
        found = report(G, f"seed {seed}")
        break
print("seeded search found a witness:", found is not None)
report(nx.Graph(ARCHIVED), "archived witness")
print("all assertions passed")
