"""Check the face-pairing and subdivision correction of Corollary 5.3.

This finite test stops before applying the surface filling theorem.
It exercises repeated original edges, split vertices and different pairings.
"""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random


def bd(chain):
    out = set()
    for simplex in chain:
        for face in combinations(simplex, len(simplex) - 1):
            out.symmetric_difference_update([frozenset(face)])
    return out


def check(z, rng):
    assert not bd(z)
    faces = sorted(tuple(sorted(s)) for s in z)
    occurrences = defaultdict(list)
    parent = {}
    for i, f in enumerate(faces):
        for v in f:
            parent[(i, v)] = (i, v)
        for e in combinations(f, 2):
            occurrences[e].append(i)

    def root(c):
        while c != parent[c]:
            c = parent[c]
        return c

    pairs = []
    for e, hits in occurrences.items():
        assert len(hits) % 2 == 0
        rng.shuffle(hits)
        for i, j in zip(hits[::2], hits[1::2]):
            pairs.append((e, i, j))
            for x in e:
                parent[root((i, x))] = root((j, x))
    flags = set()
    correction = set()
    for i, f in enumerate(faces):
        correction.add(frozenset([('f', i), *f]))
    for index, (e, i, j) in enumerate(pairs):
        for t in (i, j):
            for x in e:
                flags.add(frozenset([root((t, x)), ('m', index), ('f', t)]))
            correction.add(frozenset([('f', t), ('m', index), *e]))
    assert len(flags) == 6 * len(z) and len(correction) == 4 * len(z)
    assert not bd(flags)
    links = defaultdict(lambda: defaultdict(set))
    for f in flags:
        for v in f:
            x, y = f - {v}
            links[v][x].add(y)
            links[v][y].add(x)
    for graph in links.values():
        assert all(len(a) == 2 for a in graph.values())
        todo, seen = [next(iter(graph))], set()
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo.extend(graph[x])
        assert seen == set(graph)

    def project(x):
        return x[1] if isinstance(x[0], int) else x

    image = set()
    for f in flags:
        image.symmetric_difference_update([frozenset(map(project, f))])
    assert (bd(correction) ^ image) == z
    degree = Counter(x for f in z for x in f)
    old = Counter(project(x) for f in flags for x in f)
    extra = Counter(x for t in correction for x in t)
    for x, d in degree.items():
        assert old[x] == 2*d and extra[x] == 3*d
    for x in links:
        if x[0] == 'f':
            assert (old[x], extra[x]) == (6, 4)
        elif x[0] == 'm':
            assert (old[x], extra[x]) == (4, 2)


if __name__ == '__main__':
    rng = Random(299)
    for i in range(200):
        # At least two tetrahedral boundaries share the edge 01.
        cells = {(0, 1, 2, 3), (0, 1, 4, 5)}
        if i >= 4:
            cells.update(tuple(sorted(rng.sample(range(12), 4))) for _ in range(i % 37))
        check(bd(cells), rng)
    print("PASS. 200 binary cycles with seeded side pairings.")
