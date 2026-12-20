# Independent check (no networkx): plain BFS and all subsets.
import itertools
E=[(0,1),(1,2),(1,5),(1,6),(2,3),(3,4),(4,5),(4,6)]
n=7; adj={i:set() for i in range(n)}
for a,b in E: adj[a].add(b); adj[b].add(a)
def bfs(s):
    d={s:0}; q=[s]
    for v in q:
        for w in adj[v]:
            if w not in d: d[w]=d[v]+1; q.append(w)
    return d
D=[bfs(s) for s in range(n)]
assert all(len(D[s])==n for s in range(n)), 'not connected'
diam=max(max(D[s].values()) for s in range(n))
ok={r:[M for M in itertools.combinations(range(n),r) if len({frozenset(D[u][m] for m in M) for u in range(n)})==n] for r in range(1,n+1)}
print('diameter',diam,'degrees',sorted(len(adj[v]) for v in range(n)))
for r in range(1,n+1): print('size',r,'DPD-sets:',len(ok[r]), ok[r][:3])
M=(0,2,3,5); print('patterns for',M,[sorted({D[u][m] for m in M}) for u in range(n)])
