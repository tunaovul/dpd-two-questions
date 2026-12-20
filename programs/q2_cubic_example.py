# Check the cubic example exactly as described in words in RESULT_2.md:
# two 117-cycles, corresponding vertices joined; markers at positions
# 0,9,36,54 on both cycles and 3,12,39,57 on the second cycle only.
from collections import deque
L = 117
V = [(c, x) for c in (0, 1) for x in range(L)]
ix = {v: i for i, v in enumerate(V)}
adj = [[] for _ in V]
for c, x in V:
    for w in ((c, (x + 1) % L), (c, (x - 1) % L), (1 - c, x)):
        adj[ix[(c, x)]].append(ix[w])
assert all(len(a) == 3 for a in adj)
M = [(c, x) for x in (0, 9, 36, 54) for c in (0, 1)] + [(1, x) for x in (3, 12, 39, 57)]
def bfs(s):
    d = [-1] * len(V); d[s] = 0; q = deque([s])
    while q:
        v = q.popleft()
        for w in adj[v]:
            if d[w] < 0: d[w] = d[v] + 1; q.append(w)
    return d
pats = [set() for _ in V]
for m in M:
    for i, dv in enumerate(bfs(ix[m])): pats[i].add(dv)
print("markers", len(M), "vertices", len(V), "distinct patterns", len({frozenset(p) for p in pats}))
# Also: is there any smaller prism C_L x K2 with a DPD set of the same shape (scaled)?
