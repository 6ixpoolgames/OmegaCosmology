"""Exact finite checks for the strict local comparison criterion."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

rng = Random(122126)


def graph(centre):
    menu = list(product((0,2),(0,2),centre))
    edges = {x:set() for x in menu}
    for a,b in product(menu,repeat=2):
        if sum(a)<sum(b) and any(x==y for x,y in zip(a,b)):
            edges[a].add(b)
    closure = {a:edges[a].copy() for a in menu}
    for a in sorted(menu,key=sum,reverse=True):
        for b in edges[a]:
            closure[a].update(closure[b])
    strict = {(a,b) for a,b in product(menu,repeat=2) if sum(a)<sum(b)}
    missing = {(a,b) for a,b in strict if b not in closure[a]}
    levels = sorted(set(map(sum,menu)))
    direct = all(b in edges[a] for a,b in strict if levels.index(sum(b))-levels.index(sum(a))==1)
    assert direct == (not missing)
    return edges,missing,len(strict)


a,b,c = (2,2,0),(0,0,3),(2,0,F(3,2))
edges,missing,n = graph((0,3))
count = lambda x:sum(2**u for u in x)
assert all(count(x)<count(y) for x in edges for y in edges[x])
assert (b,a) in missing and count(a)==9 and count(b)==10
print("Three switches:",n,"strict comparisons,",len(missing),"not implied.")
print("Raw history count agrees on all local improvements, ranks B above A.")
edges,missing,n = graph((0,F(3,2),3))
assert c in edges[b] and a in edges[c] and (b,a) not in missing
print("Added 1.5-bit setting: B -> C -> A verified.")
print("Differences in root bits:",(sum(c)-sum(b))/3,(sum(a)-sum(c))/3)
for k in range(6):
    for extra in combinations([F(i,2) for i in range(1,6)],k):
        graph((0,3)+extra)
print("Adjacent-level test verified on 32 nested-menu variants.")


def bridge(start,end,d,grid):
    k = len(d)
    S = end-start+sum(d)
    assert S>0 and grid[-1]-grid[0]>=max(d)-min(d)
    unit = F(S,k)
    x = start
    prev = start
    todo = list(d)
    while todo:
        i = next(i for i,y in enumerate(todo) if grid[0]<=x+unit-y<=grid[-1])
        y = todo.pop(i)
        x += unit-y
        rounded = max(g for g in grid if g<=x)
        assert y+rounded-prev>0
        prev = rounded
    assert prev==end


runs = 0
for trial in range(30000):
    grid = sorted({0,20}|{i for i in range(1,20) if rng.random()<.6})
    start,end = rng.choices(grid,k=2)
    k = rng.randint(2,8)
    d = [rng.randint(-10,10) for _ in range(k)]
    gap = max(y-x for x,y in zip(grid,grid[1:]))
    if end-start+sum(d)>=k*gap:
        bridge(start,end,d,grid)
        runs+=1
assert runs>1000
print("Exact ordered, rounded constructions with irregular gaps:",runs)
print("All checks passed.")
