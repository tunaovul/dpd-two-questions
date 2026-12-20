"""Exhaustive small-base stress test of the two lemmas. No graph packages."""
from itertools import combinations
from pathlib import Path
import signal
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util as _ilu, os as _os
_spec = _ilu.spec_from_file_location('p481_census', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'p481_census.py'))
_census = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_census)
neighbours = _census.neighbours
patterns = _census.patterns
representatives = _census.representatives
solve = _census.solve
twins = _census.twins


def check_twins(graph, solutions):
    pairs = twins(graph)
    for i, j in pairs:
        assert all((i in s) != (j in s) for s in solutions)
    return pairs


def check_lift(base, base_result, marked):
    n = len(base)
    original_d, base_good, original_dist = base_result
    projection = tuple(range(n)) + marked
    graph = [[j for j, y in enumerate(projection) if y in base[x]] for x in projection]
    d, good, dist = solve(graph)
    assert d == (max(2, original_d) if marked else original_d)
    pairs = check_twins(graph, good)
    # Include distances between two new vertices, even above adjacent sites.
    for i, x in enumerate(projection):
        for j, y in enumerate(projection):
            expected = 2 if x == y and i != j else original_dist[x][y]
            assert dist[i][j] == expected
    if marked:
        f = patterns(dist, marked)
        assert f[:n] == patterns(original_dist, marked)
        for j, x in enumerate(marked, n):
            assert (x, j) in pairs and j not in graph[x]
            assert f[j] == (f[x] - {0}) | {2}
    if good:
        assert len(good[0]) >= len(marked)
        assert (len(good[0]) == len(marked)) == (marked in good)
    if marked in good:
        assert marked in base_good and len(good[0]) == len(marked)
    return (2**len(graph) - 1, int(marked in base_good), int(marked in good),
            int(bool(good) and len(good[0]) > len(marked) and bool(marked)))


def run():
    totals = [0] * 6
    print('n  bases  variants(incl empty)  tested subsets  base-success  lift-success  strict-lower-bound(nonempty M)')
    for n in range(2, 7):
        counts = [0] * 6
        for matrix in representatives(n):
            base = neighbours(matrix)
            result = solve(base)
            if not result:
                continue
            check_twins(base, result[1])
            counts[0] += 1
            for size in range(n + 1):
                for marked in combinations(range(n), size):
                    counts[1] += 1
                    for index, value in enumerate(check_lift(base, result, marked), 2):
                        counts[index] += value
        print(n, *counts)
        totals = [a + b for a, b in zip(totals, counts)]
    print('total', *totals)
    print('All twin, distance, pattern, diameter and minimum assertions passed.')


if __name__ == '__main__':
    signal.alarm(280)
    if not __debug__:
        raise RuntimeError('Run without -O for lemma assertions')
    run()
