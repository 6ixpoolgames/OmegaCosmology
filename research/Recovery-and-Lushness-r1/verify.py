"""Reproduce the finite counterexample. Python 3 standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import fsum, log2, sqrt, isclose

half, quarter, third = F(1, 2), F(1, 4), F(1, 3)
# The letters 0,1,2,3 mean 00,01,10,11 in the order (first site, second site).
C = frozenset((2, 3))
D = frozenset((1, 2, 3))


def law(e):
    return ((1-e)/2, e/2, e/2, (1-e)/2)


def entropy(ps):
    return fsum(-float(x)*log2(x) for x in ps if x)


def check(a, b):
    assert isclose(a, b, rel_tol=1e-11, abs_tol=1e-11), (a,b)


def test_unitary(e):
    # Rotate the second input, mix the first, then xor the first into the second.
    x, y = sqrt(1-e), sqrt(e)
    rotation = ((x, -y), (y, x))
    hadamard = ((sqrt(.5), sqrt(.5)), (sqrt(.5), -sqrt(.5)))
    def column(c):
        a, b = divmod(c, 2)
        return [hadamard[i][a]*rotation[i^j][b] for i,j in product(range(2),repeat=2)]
    cols = list(map(column,range(4)))
    for i,j in product(range(4),repeat=2):
        check(fsum(a*b for a,b in zip(cols[i],cols[j])),float(i==j))
    for a,p in zip(cols[0],law(e)):
        check(a*a,float(p))


def waiting(rule, er):
    return sum(p for i,p in enumerate(law(er)) if i not in rule)


def closed(n, rule, er, ew, d):
    # u_1=1 and u_{t+1}=d+(1-d)qu_t. Return expected work ticks and full H.
    a = (1-d)*waiting(rule,er)
    if a == 1:
        pending = F(n)
    else:
        steady = d/(1-a)
        pending = n*steady+(1-steady)*(1-a**n)/(1-a)
    h = n*(entropy((d,1-d))+entropy(law(ew))) + float(pending)*(entropy(law(er))-entropy(law(ew)))
    return n-pending,h


def enumerate_law(n, rule, er, ew, d):
    # Retain each physical site pair and each shock. Distinct paths stay distinct.
    # The mode, response and previous mode are uniquely computable from each prefix.
    shocks = [(v,p) for v,p in enumerate((1-d,d)) if p]
    def walk(k, active, jobs, mass):
        if k == n:
            yield mass, jobs, active
            return
        for symbol,p in enumerate(law(ew if active else er)):
            if not p:
                continue
            for shock,b in shocks:
                yield from walk(k+1,(active or symbol in rule) and not shock,jobs+int(active),mass*p*b)
    paths=list(walk(0,False,0,F(1)))
    assert sum(z[0] for z in paths)==1
    assert len(paths)==(4*len(shocks))**n
    ns=sum(prob*jobs for prob,jobs,_ in paths)
    hh=entropy(prob for prob,_,_ in paths)
    expected=closed(n,rule,er,ew,d)
    assert ns==expected[0]
    check(hh,expected[1])
    if d==0:
        assert sum(prob for prob,_,ok in paths if ok)==1-waiting(rule,er)**n
    return len(paths)


def main():
    for e in [quarter, half, F(3,4)]:
        test_unitary(e)
        r=law(e)
        assert sum(r)==1 and min(r)>0 and r[0]+r[1]==r[0]+r[2]==half
    print('Both local outputs are fair. All joint labels have positive weight.')
    print('Four-column orthogonality and Born weights verified for each source setting.')
    size=0
    for er,ew in [(half,quarter),(half,half),(quarter,half)]:
        for d in [F(0),third]:
            for n in range(1,6):
                for rule in [C,D]:
                    size+=enumerate_law(n,rule,er,ew,d)
                jc,hc=closed(n,C,er,ew,d)
                jd,hd=closed(n,D,er,ew,d)
                assert jd>=jc
                check(hc-hd,float(jd-jc)*(entropy(law(er))-entropy(law(ew))))
                if n>1:
                    assert jd>jc
                    if er==ew:
                        check(hc,hd)
                    else:
                        assert (hc>hd)==(er==half)
    print('Exhaustive finite checks passed.',size,'terminal records over 60 comparisons with the formula.')
    print('No shocks, independent repair results, work disagreement probability 1/4')
    print(' n     P(C up)      P(D up)       E(extra work D)     H(C)-H(D)')
    gap=2-entropy(law(quarter))
    for n in [1,2,3,4,8,16,64]:
        jc,hc=closed(n,C,half,quarter,F(0))
        jd,hd=closed(n,D,half,quarter,F(0))
        print(f'{n:2} {1-.5**n:13.9f} {1-.25**n:13.9f} {float(jd-jc):17.10f} {hc-hd:16.10f}')
    print('Limiting C lead in bits',2*gap/3)
    print('All eight deterministic repair rules. A set lists the sufficient readiness patterns.')
    print('Repair rule   success     mean attempts    extra bits above permanent work at infinity')
    for k in range(4):
        for accepted in combinations([1,2,3],k):
            q=waiting(accepted,half)
            rule=' '.join(format(a,'02b') for a in accepted) or 'defer'
            attempts=str(1/(1-q)) if q<1 else 'infinite'
            bonus=gap/float(1-q) if q<1 else float('inf')
            print(f'{rule:12} {str(1-q):>7} {attempts:>15} {bonus:17.10f}')
    for er,ew in [(half,quarter),(half,half),(quarter,half)]:
        us=[third/(1-(1-third)*waiting(rule,er)) for rule in [C,D]]
        lead=float(us[0]-us[1])*(entropy(law(er))-entropy(law(ew)))
        print('Shock 1/3. Repair/work e:',str(er),str(ew),'work fractions C,D:',str(1-us[0]),str(1-us[1]),'C rate lead:',round(lead,12))
    assert C<D
    print('All tests passed.')


if __name__=='__main__':
    main()
