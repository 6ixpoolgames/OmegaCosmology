"""Finite checks for Omega research note 31. Python 3.10+ standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import log2, fsum, isclose

bits = (0, 1)
inputs = tuple(product(bits, repeat=2))
tables = tuple(product(bits, repeat=4))


def ask(t, x, y):
    return t[2*x+y]


def do(t, x, y, connected):
    return ask(t, x if connected else 0, y)


def entropy(law):
    assert sum(law) == 1
    return -fsum(float(p)*log2(float(p)) for p in law if p)


def h(q):
    return entropy([q, 1-q])


def task_check():
    functions = [{tuple(do(t, x, y, flag) for x, y in inputs)
                  for t in tables} for flag in bits]
    assert len(functions[0]) == 4 and functions[0] < functions[1] == set(tables)
    # Even allowing a different optimal local rule for each instruction,
    # enumerating all four local replies gives no better success.
    success = Counter()
    for t in tables:
        baseline = sum(do(t, x, y, 0) == ask(t, x, y) for x, y in inputs)
        best = max(sum(a[y] == ask(t, x, y) for x, y in inputs)
                   for a in product(bits, repeat=2))
        assert baseline == best
        wired = sum(do(t, x, y, 1) == ask(t, x, y) for x, y in inputs)
        assert wired == 4 and best <= wired
        success[Q(best, 4)] += 1
    assert success == {Q(1,2):4, Q(3,4):8, Q(1):4}
    print('Implementable tables: disconnected 4, connected 16. Strict inclusion verified.')
    print('Best disconnected success across tasks:',
          ', '.join(f'{r} on {success[r]}' for r in sorted(success)))
    print('Connected succeeds on all 16. No task gets worse.')


def base(connected, copies):
    # Both sources and the common four-bit instruction are retained.
    for t, (x, y) in product(tables, inputs):
        received = tuple([x if connected else 0]*copies)
        result = tuple(do(t, r, y, 1) for r in received)
        yield (x, y, t, received, result), result[0] == ask(t, x, y)


def history_check():
    for connected in bits:
        for copies in (1, 2, 3, 7, 64):
            rows = list(base(connected, copies))
            assert len(rows)==64
            for size, k in enumerate((0,1,2,6,6,6)):
                hist = Counter(path[:size] for path, ok in rows)
                assert len(hist)==2**k and set(hist.values())=={64//2**k}
        mean = Q(sum(ok for path, ok in rows),64)
        assert mean == (Q(1) if connected else Q(3,4))
        values=[]
        for n in (0, 1, 2, 4):
            law={}
            for path, ok in base(connected,1):
                extra=n if ok else 0
                for fresh in product(bits,repeat=extra):
                    law[(path,fresh)]=Q(1,64*2**extra)
            v=entropy(law.values())
            assert isclose(v,6+float(mean)*n)
            values.append(f'{v:g}')
        print(('Connected' if connected else 'Disconnected')+
              f' mean {mean}. History bits for 0, 1, 2, 4 success-dependent draws: '+', '.join(values))
    print('Identical profiles with 1, 2, 3, 7 or 64 locked receivers, before fresh work.')


def independent_commands():
    print('Independent commands: k, complete bits, achievable response patterns,'
          ' probability of matching all commands when locked, mean matches when locked.')
    for k in range(2,13):
        laws=[Counter(),Counter()]
        replies=[Counter(),Counter()]
        matches=[0,0]
        all_honoured=[0,0]
        for x in product(bits,repeat=k):
            for policy,a in enumerate(((x[0],)*k,x)):
                laws[policy][(x,a)]+=1
                replies[policy][a]+=1
                matches[policy]+=sum(i==j for i,j in zip(x,a))
                all_honoured[policy]+=int(a==x)
        N=2**k
        for law in laws:
            assert len(law)==N and set(law.values())=={1}
        assert set(replies[0])<set(replies[1])
        assert [len(r) for r in replies]==[2,N]
        assert all_honoured==[2,N]
        assert matches==[N*(k+1)//2,N*k]
        print(k,k,(2,N),str(Q(2,N)),str(Q(matches[0],N)))
        successes=[0,0]
        for request in bits:
            for x in product(bits,repeat=k):
                goal=x if request else (x[0],)*k
                for enabled in bits:
                    reply=x if enabled and request else (x[0],)*k
                    if not request:
                        assert reply==(x[0],)*k
                    successes[enabled]+=int(reply==goal)
        assert successes==[N+2,2*N]
        if k==8:
            print('Eight stations with a fair mode request: locked',
                  Q(successes[0],2*N), 'enabled', Q(successes[1],2*N),
                  'and', k+1, 'history bits on both sides.')


def rivals():
    q=Q(1,64)
    price=0.25
    diff=h(q)
    assert 0.116<diff<0.117 and 2*diff<price<3*diff
    print('One independent 1/64 draw adds %.10f bits.' % diff)
    for name, premium in [('One per source', lambda k:price*int(k>0)),
                          ('One per receiver', lambda k:price*k)]:
        margins=[]
        for k in range(5):
            left=6+premium(k+1)
            right=6+premium(k)+diff
            margins.append(left-right)
        assert margins[0]>0 and ((margins[1]<0)==(name=='One per source'))
        print(name+': margins with 0, 1, 2, 3, 4 matching additions: '+
              ', '.join('%.7f'%v for v in margins))
    # Every outcome of both calibration laws has positive probability.
    for b in range(3,32):
        gain=h(Q(1,4)+Q(1,2**b))-h(Q(1,4))
        assert 0 < gain < price
    print('29 full-support strict reversals for the one-per-source rule.')


def chain():
    # Finite consistency check for the proof's replacement chain.
    # A row is (connected units, disconnected units, independent bonuses).
    checks=0
    for n in range(1,101):
        row=(n,0,0)
        for k in range(n):
            common=(n-1-k,k,k)
            left=tuple(i+j for i,j in zip(common,(1,0,0)))
            right=tuple(i+j for i,j in zip(common,(0,1,1)))
            assert left==row and sum(right[:2])==n
            row=right
            checks+=1
        assert row==(0,n,n)
    print(f'{checks} adjacent replacements checked through 100 receivers.')
    # With Shannon calibration as an illustration, nine 1/64 draws
    # exceed one fair draw. The ordinal proof does not assume this scale.
    assert 8*h(Q(1,64))<1<9*h(Q(1,64))
    print('All finite checks passed. The general argument is ordinal.')


if __name__ == '__main__':
    task_check()
    history_check()
    independent_commands()
    rivals()
    chain()
