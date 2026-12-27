"""Source test in Note 59. Exact enumeration of all retained fair transcripts."""
from fractions import Fraction as F
from itertools import product

def words(n,r):
    # One free first direction. A zero stops the sequence of tests.
    for head in range(2):
        for hits in range(n+1):
            split = int(hits==n)
            tests=(1,)*hits + (() if split else (0,))
            for payload in product((0,1), repeat=r*(1+split)):
                transcript=(head,)+tests+payload
                yield transcript, split, F(1,2**len(transcript))


def inspect(n,r):
    rows=list(words(n,r))
    codes={w for w,_,_ in rows}
    assert len(rows)==len(codes)
    assert all(w[:i] not in codes for w in codes for i in range(len(w)))
    assert sum(q for w,s,q in rows)==1
    x=F(1,2**n)
    for h in (0,1):
        for s in (0,1):
            assert sum(q for w,y,q in rows if w[0]==h and s==y)==(x if s else 1-x)/2
    information=sum(len(w)*q for w,s,q in rows)
    assert information==3+r+(r-2)*x
    return information


print('r | ordinary | working | converting | working extra | pair loss')
for r in range(6):
    o,w,c=[inspect(n,r) for n in (4,1,6)]
    assert w-o==(r-2)*F(7,16)
    assert w+o-2*c==(r-2)*F(17,32)
    print('%d   %.6f   %.6f   %.6f      %+.6f       %+.6f' %
          (r,o,w,c,w-o,w+o-2*c))
    for test_idle,port_idle in product((F(0),F(1,4),F(1,2),F(1)),repeat=2):
        def earnings(n):
            x=F(1,2**n)
            return (3+r+(r-2)*x + (6-2*(1-x))*test_idle +
                    r*(1-x)*port_idle)
        factor=r*(1-port_idle)-2*(1-test_idle)
        assert earnings(1)-earnings(4)==factor*F(7,16)
        assert earnings(1)+earnings(4)-2*earnings(6)==factor*F(17,32)
# Rounded outwards from the analytical enclosures in Note 58.
qlo,zlo,wlo=F('.26266'),F('.06895'),F('.26252')
qhi,zhi,whi=F('.26268'),F('.06896'),F('.26253')
loss=F('7e-10')
J=615*F(7,16)-29*F(17,32)
JA0=31*F(7,16)
Jhidden=(J+JA0)/2
assert J==F('253.65625') and Jhidden==F('133.609375')
live=(J-loss)*(zlo-F('7e-13'))*(1+wlo)/4
hidden=Jhidden*F('.030654')*F('1.24')/4
print('Coefficient of the activation term: live > %.10f, hidden < %.10f' % (live,hidden))
print('Certified separation factor > %.8f' % (live/hidden))
assert live/hidden>F('4.34')
assert J/qlo*F('.30')/F('1.30') < F('.83')*272
assert F('2.474e-15')/(F('.2635')-whi)<F('2.56e-12')
assert F('6.784e-13')/(F('.2635')-whi)<loss
floor=F('.17')*272*F('8.1669e-15')*qlo/(whi*J)
ceiling=loss/J+F('7e-13')/zlo
print('Live activation loss fraction bounds %.10g, %.10g' % (floor,ceiling))
assert floor>F('1e-15') and ceiling<F('1.3e-11')
print('All checks passed.')
