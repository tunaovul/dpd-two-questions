# Independent check of Theorem 1: C_L x H with the stated marker set.
# Written from the statement in RESULT_2.md, not from verify_2.py.
import sys, random, time
from collections import deque

def bfs(adj, s):
    d = [-1] * len(adj); d[s] = 0; q = deque([s])
    while q:
        v = q.popleft()
        for w in adj[v]:
            if d[w] < 0:
                d[w] = d[v] + 1; q.append(w)
    return d

def params(H):
    m = len(H)
    D = max(max(bfs(H, v)) for v in range(m))
    b = 0
    while (1 << b) < m: b += 1          # ceil(log2 m)
    W = 2 * D + 1; R = b * W + D; U = 2 * R + 1; L = 13 * U
    return m, D, b, W, R, U, L

def build(H, C=(0, 1, 4, 6), mod=13, Wfun=None, Ufun=None):
    m, D, b, W, R, U, L = params(H)
    if Wfun: W = Wfun(D); R = b * W + D; U = 2 * R + 1
    if Ufun: U = Ufun(R)
    L = mod * U
    idx = lambda x, h: (x % L) * m + h
    adj = []
    for x in range(L):
        for h in range(m):
            nb = {idx(x - 1, h), idx(x + 1, h)} | {idx(x, j) for j in H[h]}
            adj.append(nb)
    markers = []
    for c in C:
        for t in range(b + 1):
            a = c * U + t * W
            for h in range(m):
                if t == 0 or (h >> (t - 1)) & 1:
                    markers.append(idx(a, h))
    return adj, markers, (m, D, b, W, R, U, L)

def check(H, regular=None, **kw):
    adj, markers, P = build(H, **kw)
    n = len(adj)
    # sanity: simple, symmetric, connected, degree
    for v, nb in enumerate(adj):
        assert v not in nb and all(v in adj[w] for w in nb)
        if regular is not None: assert len(nb) == regular, (len(nb), regular)
    assert min(bfs(adj, 0)) == 0 and -1 not in bfs(adj, 0)
    assert len(set(markers)) == len(markers)
    pat = [0] * n
    for s in markers:
        for v, dv in enumerate(bfs(adj, s)):
            pat[v] |= 1 << dv
    distinct = len(set(pat)) == n
    return distinct, n, len(markers), P

def complete(m): return [set(range(m)) - {h} for h in range(m)]
def path(m): return [{j for j in (h - 1, h + 1) if 0 <= j < m} for h in range(m)]
def cycle(m): return [{(h - 1) % m, (h + 1) % m} for h in range(m)]
def star(m): return [set(range(1, m))] + [{0} for _ in range(1, m)]
def petersen():
    H = [set() for _ in range(10)]
    E = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
    for a, b in E: H[a].add(b); H[b].add(a)
    return H
def random_connected(m, p, rng):
    while True:
        H = [set() for _ in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < p: H[i].add(j); H[j].add(i)
        if -1 not in bfs(H, 0): return H

if __name__ == "__main__":
    mode = sys.argv[1]
    t0 = time.time()
    if mode == "regular":
        for k in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            ok, n, nm, P = check(complete(k - 1), regular=k)
            b = (k - 2).bit_length()          # ceil(log2(k-1)), computed here and not taken from check()
            formula = 13 * (k - 1) * (6 * b + 3)
            assert ok and n == formula, (k, ok, n, formula)
            print(f"k={k} ok={ok} n={n} formula={formula} match={n == formula} markers={nm} (m,D,b,W,R,U,L)={P}", flush=True)
    elif mode == "bases":
        cases = []
        for m in range(2, 10): cases.append((f"P{m}", path(m)))
        for m in range(3, 10): cases.append((f"C{m}", cycle(m)))
        for m in range(3, 10): cases.append((f"Star{m}", star(m)))
        cases.append(("Petersen", petersen()))
        rng = random.Random(1)
        for i in range(12):
            m = rng.randint(2, 9); cases.append((f"rand{m}_{i}", random_connected(m, rng.choice([0.25, 0.4, 0.7]), rng)))
        for name, H in cases:
            ok, n, nm, P = check(H)
            assert ok and n == P[0] * P[6], (name, ok, n)
            print(f"{name:10s} ok={ok} n={n} markers={nm} D={P[1]} b={P[2]} L={P[6]}", flush=True)
    print("all assertions passed, time", round(time.time() - t0, 1))
