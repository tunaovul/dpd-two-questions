# The prism C_11 x K_2 (22 vertices, cubic) with the 4 markers A0, A1, B2, B8.
# A_i and B_i are the two 11-cycles, B_i is joined to A_i. Plain BFS, literal sets of distances.
from collections import deque
n = 11
V = [(c, i) for c in 'AB' for i in range(n)]
ix = {v: j for j, v in enumerate(V)}
adj = [[] for _ in V]
def edge(u, v):
    adj[ix[u]].append(ix[v]); adj[ix[v]].append(ix[u])
for c in 'AB':
    for i in range(n):
        edge((c, i), (c, (i + 1) % n))
for i in range(n):
    edge(('A', i), ('B', i))
def bfs(s):
    d = [-1] * len(V); d[s] = 0; q = deque([s])
    while q:
        v = q.popleft()
        for w in adj[v]:
            if d[w] < 0:
                d[w] = d[v] + 1; q.append(w)
    return d
D = [bfs(s) for s in range(len(V))]
assert all(len(a) == 3 for a in adj) and all(min(r) >= 0 for r in D)
M = [ix[('A', 0)], ix[('A', 1)], ix[('B', 2)], ix[('B', 8)]]
pats = {frozenset(D[u][m] for m in M) for u in range(len(V))}
print('vertices', len(V), 'cubic', True, 'diameter', max(map(max, D)), 'markers', len(M), 'distinct patterns', len(pats))
assert len(pats) == len(V)
