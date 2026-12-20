"""Extra checks written by the referee (GPT-6.3 Astra), independent of the other programs.
Needs networkx. Run with python3 -I -B crosscheck.py from this folder. It reads the tables of
Appendix A from the note itself (README.md, one folder up).
"""
import re
from collections import Counter
from itertools import combinations, product
from pathlib import Path

import networkx as nx

root = Path(__file__).resolve().parent


def all_solutions(graph):
    distances = dict(nx.all_pairs_shortest_path_length(graph))
    diameter = max(max(ds.values()) for ds in distances.values())
    good = []
    for r in range(1, len(graph)+1):
        for markers in combinations(sorted(graph), r):
            pats = {tuple(sorted(set(row[m] for m in markers))) for row in distances.values()}
            if len(pats) == len(graph):
                good.append(markers)
    return diameter, good


def atlas_and_cubic():
    counts = Counter()
    excess = Counter()
    for g in nx.graph_atlas_g():
        if len(g) == 0 or not nx.is_connected(g):
            continue
        d, good = all_solutions(g)
        if good:
            counts[len(g)] += 1
            if len(good[0]) > d:
                excess[len(g)] += 1
                if len(g) > 1 and all(set(g[u]) - {v} != set(g[v]) - {u}
                                      for u, v in combinations(g, 2)):
                    print('Twin-free atlas example', g.name, sorted(g.edges()), d, good)
    print("Atlas DPD", sorted(counts.items()), "excess", sorted(excess.items()))
    assert list(counts.values()) == [1, 1, 1, 1, 3, 17, 99]
    assert excess == {1: 1, 7: 4}
    edges = [(0,1),(0,6),(0,7),(1,6),(1,12),(2,4),(2,8),(2,12),(3,8),(3,10),
             (3,11),(4,9),(4,11),(5,10),(5,11),(5,13),(6,7),(7,12),(8,13),(9,10),(9,13)]
    graph = nx.Graph(edges)
    assert set(dict(graph.degree()).values()) == {3}
    d, good = all_solutions(graph)
    print('Fixed cubic', d, Counter(map(len, good)), good[0])
    assert d == 6 and len(good) == 16 and len(good[0]) == 5 and (0,1,3,5,12) in good


def cycle_products():
    # Direct Cartesian metric. Includes tests for the optional extension to L >= 13U.
    cases = 0
    for m in (2,3,4,8):
        b = (m-1).bit_length()
        U = 6*b+3
        markers = [(c*U + 3*t, j) for c in (0,1,4,6) for t in range(b+1)
                   for j in range(m) if t == 0 or j & (1 << (t-1))]
        for extra in (0,1,2,17,76,77,78):
            L = 13*U+extra
            patterns = set()
            multisets = set()
            for x,h in product(range(L),range(m)):
                distances = [min(abs(x-a), L-abs(x-a)) + (h != j) for a,j in markers]
                patterns.add(frozenset(distances))
                multisets.add(tuple(sorted(distances)))
            assert len(patterns) == len(multisets) == L*m
            cases += 1
            if m == 3 and extra == 0:
                print('C195 square K3, markers / sets / multisets', len(markers),
                      len(patterns), len(multisets))
    print("Products passed", cases, "including", cases-4, "longer lengths")


def appendix():
    # Read the actual note, not HL_tables.md. Parse the labels, not the row order.
    article = (root.parent / 'README.md').read_text()
    def rows(header):
        table = article.split(header + '\n')[1].split('\n\n')[0]
        for row in table.splitlines()[1:]:
            yield [cell.strip() for cell in row.strip('|').split('|')]
    def parse_names(s):
        return [(('sab'.index(name), k.strip('{}'), bool(star))) for name,k,star in
                re.findall(r'([sab])_(\{L-\d\}|[Lk012])(\^\{\\ast\})?',s)]
    def sets(s):
        return [frozenset(map(int, group.split(','))) for group in re.findall(r'\{([\d,]+)\}',s)]
    bulk = {}
    for names, sigs in rows('| bulk vertex | signature |'):
        for (x,k,copy), sig in zip(parse_names(names), sets(sigs), strict=True):
            assert k == 'k'
            bulk[int(names.startswith('odd')), x, copy] = sig
    end = {}
    for names, sigs, tops, gap in rows('| vertex | signature | top | gap |'):
        for (x,k,copy), top in zip(parse_names(names),tops.split(', '),strict=True):
            assert gap in ('yes','no') and top.startswith('$L')
            end[k,x,copy] = (sets(sigs),int(top[2:-1] or 0),gap == 'yes')
    assert len(bulk) == 10 and len(end) == 23
    nchecked = 0
    for L in range(5,121):
        M = [(0,1),(L-1,1),(L,0),(L,1),(L,2)]
        for j in range(3,L-2):
            M.extend(((j,j%2),(j,2)))
        assert len(M) == len(set(M)) == 2*L-5
        F = {}
        for k,x in product(range(L+1),range(3)):
            p = frozenset(abs(x-y) if j == k else abs(j-k)+x+y for j,y in M)
            F[k,x,False] = p
            if (k,x) in M:
                F[k,x,True] = (p-{0}) | {2}
        if L == 5:
            assert F[2,0,False] == F[3,1,False] == {3,4,5}
            continue
        assert len(set(F.values())) == len(F) == 5*L-2
        if L < 12:
            print('H small, length / distinct', L,len(F))
            continue
        for (k,x,copy), pattern in F.items():
            t = max(pattern)
            seen = (pattern & set(range(6)),t,t-1 not in pattern)
            if 3 <= k <= L-3:
                pred = bulk[k%2,x,copy],x+max(L-k+2,k+1),2*k>L+2
            else:
                label = str(k) if k <= 2 else ('L' if k == L else f'L-{L-k}')
                sigs,shift,gap = end[label,x,copy]
                pred = sigs[(L%2) % len(sigs)],L+shift,gap
            assert pred == seen,(k,x,copy,L,pred,seen)
            nchecked += 1
    print('Actual Appendix A tables checked at', nchecked, 'vertices, L=12 through 120')


if __name__ == '__main__':
    atlas_and_cubic()
    cycle_products()
    appendix()
    print('all assertions passed')
