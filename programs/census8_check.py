"""Independent order-eight check written by the referee (GPT-6.3 Astra), using vertex addition
to the NetworkX atlas. Needs numpy and networkx. Run with python3 -I -B census8_check.py.
"""
from collections import Counter, defaultdict
from itertools import combinations

import networkx as nx
import numpy as np


def augmentations():
    # Every connected graph has a vertex whose removal preserves connectivity
    # (a leaf in a spanning tree). Try every neighbourhood for that vertex.
    adjacent = (np.arange(1, 128)[:, None] >> np.arange(7)) & 1
    distances = np.zeros((127, 8, 8), dtype=np.uint8)
    patterns = np.zeros((127, 256, 8), dtype=np.uint16)
    sizes = np.array([s.bit_count() for s in range(256)])
    for graph in nx.graph_atlas_g():
        if len(graph) != 7 or not nx.is_connected(graph):
            continue
        D = nx.floyd_warshall_numpy(graph, nodelist=range(7)).astype(np.uint8)
        # All paths shortened by the new vertex go through it exactly once.
        new = np.min(np.where(adjacent[:, :, None], D[None, :, :]+1, 10), axis=1)
        distances[:, 7, :7] = distances[:, :7, 7] = new
        distances[:, :7, :7] = np.minimum(D[None, :, :], new[:, :, None]+new[:, None, :])
        # Add markers one bit at a time, recording the support of each distance set.
        for j in range(8):
            block = 1 << j
            patterns[:, block:2*block] = patterns[:, :block] | (1 << distances[:, None, :, j])
        ordered = np.sort(patterns, axis=-1)
        good = np.all(ordered[:, :, 1:] != ordered[:, :, :-1], axis=2)
        assert not good[:, 0].any()
        for i in np.flatnonzero(np.any(good, axis=1)):
            G = graph.copy()
            G.add_edges_from((7, j) for j in range(7) if adjacent[i, j])
            yield G, (int(distances[i].max()), int(sizes[good[i]].min()))


def run():
    # Use exact isomorphism only after testing every labelled extension.
    # The signature speeds up comparisons but cannot identify two different graphs.
    reps = defaultdict(list)
    hist = Counter()
    tf = Counter()
    successes = 0
    for G, stats in augmentations():
        successes += 1
        degrees = dict(G.degree())
        signature = tuple(sorted(tuple(sorted(degrees[w] for w in G[v])) for v in G))
        for H, prior in reps[signature]:
            if nx.is_isomorphic(G, H):
                assert prior == stats
                break
        else:
            reps[signature].append((G, stats))
            hist[stats] += 1
            d, rho = stats
            if rho > d and all(set(G[u])-{v} != set(G[v])-{u}
                               for u, v in combinations(G, 2)):
                tf[stats] += 1
    print("DPD extensions before deduplication", successes)
    print("DPD classes", sum(hist.values()), sorted(hist.items()))
    print("Excess", sum(c for (d, r), c in hist.items() if r>d))
    print("Twin-free excess", sorted(tf.items()))
    assert hist == {(3,3):89,(3,4):45,(4,3):371,(4,4):112,(4,5):14,
                    (5,3):105,(5,4):11,(6,3):12,(7,1):1}
    assert tf == {(3,4):23, (4,5):4}


if __name__ == '__main__':
    run()
    print('all assertions passed')
