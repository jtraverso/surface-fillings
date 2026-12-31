"""Independent construction of the three bands, checking the initial short cycles."""
from itertools import combinations, permutations
from collections import defaultdict, Counter, deque
from random import Random

def check(ok, name):
    if not ok:
        raise ArithmeticError(name)

def is_cycle(p):
    seen = set()
    x = 0
    while x not in seen:
        seen.add(x)
        x = p[x]
    return len(seen) == len(p) and x == 0

def make(g, s, t):
    n = 2*g+1
    p = list(range(n))
    for a, b in zip(s, t):
        b += g
        for i, j in [(a,b),(b,a)]:
            q = p[:]
            q[0], q[i], q[j] = p[i], p[j], p[0]
            if is_cycle([(x+1) % n for x in q]):
                p = q
                break
        else:
            raise ArithmeticError('insertion')
    # First n vertices are on the left, next n on the right, next 3n midpoints.
    ends, mid = {}, {}
    for i in range(n):
        for c,x in enumerate((i,(i+1)%n,(p[i]+1)%n)):
            m = (2+c)*n+i
            ends[m] = (i,n+x)
            mid[i,c] = mid[n+x,c] = m
    faces = []
    v = 5*n
    for color in range(3):
        x,c = 0,color
        walk = []
        for _ in range(2*n):
            m = mid[x,c]
            walk.extend((x,m))
            x = sum(ends[m])-x
            c = (c+(1 if x<n else -1))%3
        check((x,c)==(0,color) and len(set(walk))==4*n, 'simple orbit')
        for i,y in enumerate(walk):
            j = (i+1)%len(walk)
            z = walk[j]
            faces.extend([(y,z,v+i),(v+i,z,v+j)])
        cycle = deque(range(v,v+4*n))
        while len(cycle)>2:
            faces.append((cycle[0],cycle[-1],cycle[1] if len(cycle)%2==0 else cycle[-2]))
            if len(cycle)%2==0:
                cycle.popleft()
            else:
                cycle.pop()
        v += 4*n
    check(v==17*n and len(faces)==72*g+30, 'size')
    return faces

def inspect(faces, random):
    edges = Counter()
    triangles = set()
    graph = defaultdict(set)
    for face in faces:
        x = tuple(sorted(face))
        triangles.add(x)
        for a,b in combinations(x,2):
            graph[a].add(b)
            graph[b].add(a)
            edges[a,b] += 1
    check(len(triangles)==len(faces) and set(edges.values())=={2}, 'closed')
    check(max(map(len,graph.values()))<=9,'degree')
    for a,b in edges:
        for c in graph[a].intersection(graph[b]):
            if b<c:
                check((a,b,c) in triangles,'nonfacial triple')
    z = {x for x in graph if random.getrandbits(1)}
    e = sum(a in z and b in z for a,b in edges)
    f = sum(a in z and b in z and c in z for a,b,c in triangles)
    check(14*(e-f) <= 23*len(z), 'induced density')

if __name__ == '__main__':
    random = Random(312)
    total = 0
    for g in range(6):
        perms = list(permutations(range(1,g+1)))
        for s in perms:
            for t in perms:
                inspect(make(g,s,t),random)
                total += 1
        print('PASS. Genus',g,'input pairs',len(perms)**2,flush=True)
    print('PASS. All triangles facial and one sampled induced-set check per presentation.',total)
