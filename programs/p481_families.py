"""Check the graph families directly. No manuscript software or packages."""
from pathlib import Path
import re
import signal
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util as _ilu, os as _os
_spec = _ilu.spec_from_file_location('p481_census', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'p481_census.py'))
_census = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_census)
bfs = _census.bfs


def marks_g(h, L):
    depths = set(range(2, h + 1, 2))
    last = {max(depths)}
    return [last, depths - last] + [depths] * (L - 1)


def marks_h(L):
    middle = [{k % 2, 2} for k in range(3, L - 2)]
    return [{1}, set(), set()] + middle + [set(), {1}, {0, 1, 2}]


def graph_for(h, C):
    # Each site has one original plus a second vertex iff marked.
    sites = {}
    labels = []
    graph = []
    markers = []
    for k, depths in enumerate(C):
        for x in range(h + 1):
            copies = []
            for copy in range(1 + (x in depths)):
                copies.append(len(graph))
                graph.append([])
                labels.append((k, x, copy))
            sites[k, x] = copies
            if len(copies) == 2:
                markers.append(copies[0])
            if k or x:
                parent = (k, x - 1) if x else (k - 1, 0)
                for u in copies:
                    for v in sites[parent]:
                        graph[u].append(v)
                        graph[v].append(u)
    for m in markers:
        assert labels[m+1] == labels[m][:2] + (1,)
        assert m + 1 not in graph[m] and set(graph[m]) == set(graph[m+1])
    return graph, labels, markers


def interval(lo, hi):
    return set(range(lo, hi + 1))


def lemma_q(k, L, h):  # Lemma 7 of the note (named Lemma Q in an earlier draft)
    e = h - h % 2
    top = max(k, L - k) + e
    result = interval(3, top)
    if 2*k > L:
        result.remove(top - 1)
    return result


def lemma_p(k, L):
    # The referee supplement extends the profile formulas to L=7 and
    # replaces exactly two rows at L=6.
    if L == 6 and k in (3, 4):
        return interval(6 - k, 5)
    if k == 0:
        return interval(4, L + 2)
    if k in (1, 2):
        return interval(2, L - k + 2)
    if k == L - 2:
        return interval(2 - L % 2, L - 3) | {L - 1}
    if k == L - 1:
        return interval(1, L - 2) | {L}
    if k == L:
        return interval(2, L - 1) - {3 + L % 2} | {L + 1}
    result = interval(1, max(k + 1, L - k + 2)) - {1 + k % 2}
    if 2*k > L + 2:
        result.remove(k)
    return result


def published_tables():
    # Read only the two tables in the article as claims to compare to BFS.
    article = (Path(__file__).resolve().parent / 'HL_tables.md').read_text()

    def rows(header):
        body = article.split(header + '\n')[1].split('\n\n')[0]
        for line in body.splitlines()[1:]:
            yield [s.strip() for s in line.strip('|').split('|')]

    def signatures(cell):
        values = [set(map(int, s.split(','))) for s in re.findall(r'\{([0-5,]+)\}', cell)]
        assert len(values) == 1 or (len(values) == 2 and '(L even)' in cell and '(L odd)' in cell)
        return values[0], values[-1]

    bulk, ends = {}, {}
    for name, sig in rows('| type | sig |'):
        kind, label = name.replace('copy ', '').replace(' (marker)', '').split(', ')
        bulk[kind, label] = signatures(sig)[0]
    for names, sig, tops, gap in rows('| vertex | sig | top | gap |'):
        names = names.replace(' (marker)', '').split(', ')
        for name, top in zip(names, tops.split(', '), strict=True):
            assert top.startswith('L') and gap in ('yes', 'no')
            ends[name] = signatures(sig), int(top[1:] or '0'), gap == 'yes'
    assert len(bulk) == 10 and len(ends) == 23
    return bulk, ends


def invariants_h(label, pattern, L, tables):
    bulk, ends = tables
    k, x, copy = label
    top = max(pattern)
    actual = (pattern & interval(0, 5), top, top - 1 not in pattern)
    def name(index):
        return 'sab'[x] + '_' + index + '*' * copy
    if 3 <= k <= L - 3:
        key = ('odd k' if k % 2 else 'even k', name('k'))
        sig = bulk[key]
        expected = (sig, x + max(L - k + 2, k + 1), 2*k > L + 2)
    else:
        index = str(k) if k <= 2 else ('L' if k == L else f'(L-{L-k})')
        sigs, delta, gap = ends[name(index)]
        expected = (sigs[L % 2], L + delta, gap)
    # Supplement to the printed tables for 6 <= L <= 11.
    if L in (6, 7) and label == (5, 0, 0):
        expected = ({1, 2, 3, 4}, 6, True)
    if L == 6 and k == 4:
        expected = (expected[0], expected[1], False)
    if L == 6 and k == 3:
        short = {(1, 0): {0, 1, 4, 5}, (2, 0): {0, 1, 5}, (2, 1): {1, 2, 5}}
        expected = (short.get((x, copy), expected[0]), expected[1], expected[2])
    assert actual == expected, (L, label, actual, expected)
    return (frozenset(actual[0]), top, actual[2])


def invariants_g(label, pattern, h, L):
    k, x, copy = label
    top = max(pattern)
    gap = top - 1 not in pattern
    assert gap == (2*k > L)
    if k:
        low = min(pattern)
        assert low <= x + 2 and low % 2 == x % 2
        depth = min(d for d in pattern if (d - low) % 2) - 3
        extent = top - depth - 2*(h//2)
        position = extent if gap else L - extent
        assert (position, depth) == (k, x)
    else:
        assert top == x + L + 2*(h//2)
        assert len({d for d in pattern if d < x + 3}) <= 1


def check(h, L, tables=None, positive=True):
    is_h = tables is not None
    C = marks_h(L) if is_h else marks_g(h, L)
    assert len(C) == L + 1
    graph, labels, markers = graph_for(h, C)
    assert len(markers) == (2*L - 5 if is_h else L*(h//2))
    assert len(graph) == (h + 1)*(L + 1) + len(markers)
    patterns = []
    profiles = {}
    diameter = 0
    for u, (k, x, copy) in enumerate(labels):
        dist = bfs(graph, u)
        assert -1 not in dist
        diameter = max(diameter, max(dist))
        patterns.append(frozenset(dist[m] for m in markers))
        if x == 0 and not copy:
            profiles[k] = {dist[m] for m in markers if labels[m][0] != k}
    assert diameter == L + 2*h
    for m in markers:
        assert patterns[m + 1] == (patterns[m] - {0}) | {2}
    if not positive:
        assert len(set(patterns)) < len(graph)
        if is_h:
            pairs = [(labels[i], labels[j], sorted(patterns[i])) for i in range(len(graph))
                     for j in range(i) if patterns[i] == patterns[j]]
            print('H(5) collisions (column, depth, copy flag)', pairs)
        else:
            middle = L // 2
            assert profiles[middle] == profiles[middle + 1]
            assert patterns[labels.index((middle, 0, 0))] == patterns[labels.index((middle + 1, 0, 0))]
        return
    assert len(set(patterns)) == len(graph), (h, L)
    if is_h and L < 12:
        print(f'H({L})  n={len(graph)} pairs={len(markers)} d={diameter} distinct={len(set(patterns))}')
    for k, profile in profiles.items():
        pred = lemma_p(k, L) if is_h else lemma_q(k, L, h)
        assert profile == pred, (h, L, k, profile ^ pred)
    triples = set()
    for label, pattern in zip(labels, patterns):
        k, x, copy = label
        local = {abs(y - x) for y in C[k] if not copy or y != x}
        if copy:
            local.add(2)
        assert pattern == local | {x + t for t in profiles[k]}
        if is_h:
            triples.add(invariants_h(label, pattern, L, tables))
        else:
            invariants_g(label, pattern, h, L)
    if is_h:
        assert len(triples) == len(graph)


def run():
    cases = [(h, L) for h in (4, 5, 6, 7) for L in range(6, 31, 2)]
    cases += [(h, L) for h in (8, 9, 10, 12, 16) for L in (6, 8, 10, 16, 20, 24, 32)]
    cases += [(20, 40)]
    for h, L in cases:
        check(h, L)
    print('G explicit BFS and decoding passed', len(cases), 'instances')
    n = 0
    for h in range(4, 21):
        for L in range(6, 61, 2):
            C = marks_g(h, L)
            for k in range(L + 1):
                direct = {abs(j - k) + y for j, depths in enumerate(C) if j != k for y in depths}
                assert direct == lemma_q(k, L, h)
                n += 1
    print('Lemma 7 from definition passed', n, 'columns in 476 instances')
    for h in range(4, 11):
        for L in range(7, 20, 2):
            check(h, L, positive=False)
    print('G middle spine collisions confirmed for 49 odd-L instances')
    tables = published_tables()
    for L in range(6, 121):
        check(2, L, tables)
    print('H explicit BFS and triples passed 6..120, published profiles and tables passed 12..120, supplement passed 6..11')
    check(2, 5, tables, positive=False)


if __name__ == '__main__':
    signal.alarm(280)
    if not __debug__:
        raise RuntimeError('Run without -O for family assertions')
    run()
