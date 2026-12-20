# Independent verifier for the blow-up instances (plain BFS, no networkx, no shared code).
# Input: base graph edges, marker set M. Build G' = G with every marker m replaced by two
# non-adjacent copies (m,0), (m,1) with the same neighbourhood (both copies of adjacent markers
# are joined). Check: (1) every pair {(m,0),(m,1)} is a twin pair in G', so rho(G') >= |M| by the
# twin lemma; (2) M' = {(m,0)} is a DPD-set of G'; (3) report diam(G').
import sys, json
from collections import deque
def verify(n, E, M):
    M=set(M)
    V=[(v,0) for v in range(n)]+[(m,1) for m in sorted(M)]
    copies=lambda v: [(v,0),(v,1)] if v in M else [(v,0)]
    adj={x:set() for x in V}
    for a,b in E:
        for x in copies(a):
            for y in copies(b): adj[x].add(y); adj[y].add(x)
    def bfs(s):
        d={s:0}; q=deque([s])
        while q:
            v=q.popleft()
            for w in adj[v]:
                if w not in d: d[w]=d[v]+1; q.append(w)
        return d
    D={x:bfs(x) for x in V}
    assert all(len(D[x])==len(V) for x in V), 'not connected'
    for m in M:
        assert adj[(m,0)]==adj[(m,1)], 'not twins'
    diam=max(max(d.values()) for d in D.values())
    Mp=[(m,0) for m in M]
    pats={}
    for x in V:
        p=frozenset(D[x][y] for y in Mp)
        if p in pats: return False, diam, len(V)
        pats[p]=x
    return True, diam, len(V)
if __name__=='__main__':
    if len(sys.argv)<2:
        print('usage: python3 -I -B dpd_481_blowup_verify.py instances.json, a JSON list of objects with keys name, n, edges, M.')
        print('This module is imported by p481_HL_check.py and p481_GhL_check.py.')
        sys.exit(0)
    data=json.load(open(sys.argv[1]))
    for inst in data:
        ok,diam,nv=verify(inst['n'],inst['edges'],inst['M'])
        print(inst['name'],'order',nv,'diam',diam,'twin pairs',len(inst['M']),'DPD',ok,'certified rho - diam >=',len(inst['M'])-diam if ok else None)
