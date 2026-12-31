"""Recover the ordered pairs in Lemma 6.1, through genus five."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial

def require(b,msg):
    if not b: raise ValueError(msg)

def compose(p,q):
    return tuple(p[y] for y in q)

def cyclic(p):
    a=set()
    x=0
    while x not in a:
        a.add(x)
        x=p[x]
    return x==0 and len(a)==len(p)

def step(p,x,y):
    z=list(p)
    z[0],z[x],z[y]=p[x],p[y],p[0]
    return tuple(z)

def test(g):
    n=2*g+1
    one=tuple(range(n))
    v=one[1:]+(0,)
    inputs=list(permutations(range(1,g+1)))
    records=set()
    for sigma in inputs:
        for tau in inputs:
            p=one
            for x,j in zip(sigma,tau):
                y=j+g
                legal=[b for b in (step(p,x,y),step(p,y,x)) if cyclic(compose(v,b))]
                require(len(legal)==1,'cyclic update')
                p=legal[0]
            u=compose(v,p)
            require(all(map(cyclic,(p,u,v))),'three cycles')
            require(u not in records,'collision')
            records.add(u)
            # Read the pair in its physical order. Undo its three-cycle.
            back=[]
            for _ in range(g):
                a=p[0]
                b=p[a]
                require(min(a,b)<=g<max(a,b),'tags')
                back.append((min(a,b),max(a,b)-g))
                p=step(p,b,a)
            require(p==one and back[::-1]==list(zip(sigma,tau)),'reverse')
    require(len(records)==factorial(g)**2,'count')
    print('PASS. Genus',g,'recovered',len(records),'ordered input pairs.')


for g in range(6): test(g)
