"""Corollary 9: X = C_L box K_m with m = 2^b and L = 13(6b+3).

Checks by BFS on the explicitly built graph, for each b given on the command line (default 1 2 3):
  * X is simple, connected and (m+1)-regular on L*m vertices
  * diam X = 39b + 20 (BFS from every vertex)
  * X has no pair of twins (N(u) = N(v) or N[u] = N[v] for distinct u, v)
  * the marker set of Theorem 1 for H = K_m is a DPD-set (all n patterns distinct sets)
  * the label-swap argument: random marker sets that avoid two clique labels i, j
    give (x, i) and (x, j) equal patterns for every x
Standard library only. Run: python3 -I -B q2_twinfree_growth.py [b ...]
"""
import random, sys
from collections import deque


def build(b):
    m = 2 ** b
    D, W = 1, 3
    R = b * W + D
    U = 2 * R + 1
    L = 13 * U
    assert L == 13 * (6 * b + 3)
    idx = lambda x, i: (x % L) * m + i
    n = L * m
    adj = [[] for _ in range(n)]
    for x in range(L):
        for i in range(m):
            u = idx(x, i)
            adj[u].append(idx(x + 1, i))
            adj[u].append(idx(x - 1, i))
            adj[u].extend(idx(x, j) for j in range(m) if j != i)
    B = [list(range(m))] + [[z for z in range(m) if (z >> (t - 1)) & 1] for t in range(1, b + 1)]
    assert all(B[t] for t in range(b + 1))
    M = set()
    for c in (0, 1, 4, 6):
        for t in range(b + 1):
            a = (c * U + t * W) % L
            M.update(idx(a, z) for z in B[t])
    return m, L, n, adj, idx, sorted(M)


def bfs(adj, s):
    dist = [-1] * len(adj)
    dist[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        du = dist[u] + 1
        for w in adj[u]:
            if dist[w] < 0:
                dist[w] = du
                q.append(w)
    return dist


def check(b, rng):
    m, L, n, adj, idx, M = build(b)
    for u in range(n):
        assert len(adj[u]) == m + 1 and len(set(adj[u])) == m + 1 and u not in adj[u]
        assert all(u in adj[w] for w in adj[u])
    # diameter by BFS from every vertex
    diam = 0
    for s in range(n):
        d = bfs(adj, s)
        assert min(d) >= 0, "disconnected"
        diam = max(diam, max(d))
    assert diam == 39 * b + 20, (b, diam)
    # twin-freeness
    open_n = {}
    closed_n = {}
    for u in range(n):
        open_n.setdefault(frozenset(adj[u]), []).append(u)
        closed_n.setdefault(frozenset(adj[u] + [u]), []).append(u)
    assert all(len(g) == 1 for g in open_n.values()), "nonadjacent twins"
    assert all(len(g) == 1 for g in closed_n.values()), "adjacent twins"
    # DPD-set of Theorem 1
    dist = {v: bfs(adj, v) for v in M}
    pats = {frozenset(dist[v][u] for v in M) for u in range(n)}
    assert len(pats) == n, "patterns collide"
    # label-swap argument on random marker sets avoiding labels i, j
    swaps = 0
    for _ in range(20):
        i, j = rng.sample(range(m), 2)
        allowed = [idx(x, z) for x in range(L) for z in range(m) if z not in (i, j)]
        S = rng.sample(allowed, rng.randint(1, min(len(allowed), 3 * m + 3))) if allowed else []
        if not S:
            continue
        ds = [bfs(adj, v) for v in S]
        for x in range(L):
            assert {d[idx(x, i)] for d in ds} == {d[idx(x, j)] for d in ds}
        swaps += 1
    print(f"b={b}: m={m}, L={L}, n={n}, (m+1)-regular, diam={diam}=39b+20, twin-free, "
          f"|M|={len(M)} gives {len(pats)} distinct patterns, {swaps} label-swap tests passed, "
          f"so 2^b-1={m - 1} <= rho <= {len(M)}")


if __name__ == "__main__":
    rng = random.Random(9)
    bs = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for b in bs:
        check(b, rng)
    print("all checks passed")
