"""Independent tests for Lemma 8.4 using edge chains instead of corner potentials.

In the full edition, run python3 03_reproducibility/check_traces.py.
We split the actual links, cap both rims and retract spokes to paths on
each rim. A binary elimination checks independence modulo all original
face boundaries. The tests are diagnostics, not the universal proof.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations
from pathlib import Path
import runpy

bands = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                           '07_research/triangles.py'))
make, check = bands['make'], bands['check']


def edge(x, y):
    return (min(x, y), max(x, y))


def shell(row):
    return {edge(x, y) for x, y in zip(row, row[1:] + row[:1])}


def edges(faces):
    incident = defaultdict(list)
    for i, row in enumerate(faces):
        for e in shell(row):
            incident[e].append(i)
    check(all(len(v) == 2 for v in incident.values()), 'closed surface')
    return incident


def components(vertices, pairs):
    adj = defaultdict(set)
    for x, y in pairs:
        adj[x].add(y)
        adj[y].add(x)
    todo = set(vertices)
    while todo:
        stack, group = [min(todo)], set()
        while stack:
            x = stack.pop()
            if x in todo:
                todo.remove(x)
                group.add(x)
                stack.extend(adj[x])
        yield group


def choose(faces, root):
    # Try fundamental cycles through the most recent cap center first.
    E = edges(faces)
    adj = defaultdict(list)
    for x, y in sorted(E):
        adj[x].append(y)
        adj[y].append(x)
    paths = {root: [root]}
    queue = deque([root])
    candidates = []
    while queue:
        x = queue.popleft()
        for y in adj[x]:
            if y not in paths:
                paths[y] = paths[x] + [y]
                queue.append(y)
            elif x < y:
                a, b = paths[x], paths[y]
                j = sum(u == v for u, v in zip(a, b))
                cycle = a[j-1:] + b[j:][::-1]
                if len(cycle) >= 3:
                    candidates.append(cycle)
    for row in sorted(candidates, key=lambda c: (root not in c, len(c), c)):
        cut = shell(row)
        dual = (d for side, d in E.items() if side not in cut)
        if len(list(components(range(len(faces)), dual))) == 1:
            return row
    raise ValueError('expected positive genus')


def split(faces, row):
    E, cut = edges(faces), shell(row)
    fresh = max(max(t) for t in faces) + 1
    remap, collapse = {}, {}
    for v in row:
        star = [i for i, t in enumerate(faces) if v in t]
        pieces = list(components(star, (d for e,d in E.items() if v in e and e not in cut)))
        check(len(pieces) == 2, 'two intervals per link')
        for part in pieces:
            collapse[fresh] = v
            for i in part:
                remap[i,v] = fresh
            fresh += 1
    lifted = [tuple(remap.get((i,x),x) for x in t) for i,t in enumerate(faces)]
    rims = [s for s,k in Counter(s for t in lifted for s in shell(t)).items() if k == 1]
    spokes = {}
    for part in components((x for s in rims for x in s), rims):
        check(len(part) == len(row), 'two-sided cut')
        center, fresh = fresh, fresh+1
        arcs = [s for s in rims if s[0] in part]
        lifted.extend((x,y,center) for x,y in arcs)
        # Retract each spoke onto the rim tree rooted at min(part).
        paths = {min(part): set()}
        for _ in part:
            for x,y in arcs:
                if (x in paths) != (y in paths):
                    if y in paths:
                        x,y = y,x
                    paths[y] = paths[x] | {edge(x,y)}
        spokes[center] = paths
    check(len(spokes) == 2, 'two caps')
    edges(lifted)

    def back(chain):
        old = set()
        for x,y in chain:
            for u,v in (spokes[y][x] if y in spokes else {(x,y)}):
                old ^= {edge(collapse.get(u,u),collapse.get(v,v))}
        check(old <= E.keys(), 'projected edge')
        return old
    return lifted, back, max(spokes)


def check_rank(faces, chains):
    digits = {e: 1 << i for i,e in enumerate(edges(faces))}
    pivots = {}
    def insert(c):
        bits = sum(digits[e] for e in c)
        while bits:
            k = bits.bit_length()
            if k not in pivots:
                pivots[k] = bits
                return True
            bits ^= pivots[k]
        return False
    for t in faces:
        insert(shell(t))
    check(len(pivots) == len(faces)-1, 'rank of face boundaries')
    used = set()
    for c in chains:
        counts = Counter(x for e in c for x in e)
        check(all(v%2 == 0 for v in counts.values()), 'cycle')
        check(insert(c), 'independence modulo faces')
        used.update(counts)
    return len(used)


def test(g):
    start = make(g, range(1,g+1), range(g,0,-1))
    faces, root = start, 0
    chains, returns, lengths = [], [], []
    crossings = 0
    for _ in range(g):
        row = choose(faces, root)
        crossings += int(bool(returns) and root in row)
        lengths.append(len(row))
        c = shell(row)
        for back in reversed(returns):
            c = back(c)
        chains.append(c)
        support = check_rank(start, chains)
        check(support <= 4*(sum(lengths)-3*len(lengths)), 'support')
        faces, back, root = split(faces,row)
        returns.append(back)
    print(f'PASS. g={g}, cuts={lengths}, previous cap visits={crossings}, '
          f'rank gain={len(chains)}, support={support}.')
    return crossings


if __name__ == '__main__':
    n = sum(test(g) for g in range(1,9))
    check(n > 0, 'no interacting cuts exercised')
    print(f'PASS. {n} visits to the immediately preceding cap center.')
