"""Research note 39. Standard library, Python 3.10+. No external inputs."""
from itertools import product
from math import acos, cos, sin, sqrt, log2, pi, isclose, fsum


def ent(ps):
    assert isclose(fsum(ps),1,abs_tol=1e-12)
    return fsum(-p*log2(p) for p in ps if p>1e-15)


def h(p):
    return ent([p,1-p])


def gate(v,c,l,y):
    # v = 0 permits local revision, v = 1 locks the order to the centre.
    return (v,c,l,y ^ (c if v else l))


def gates():
    words=list(product((0,1),repeat=4))
    assert {gate(*w) for w in words}==set(words)
    for w in words:
        assert gate(*gate(*w))==w
    for c,l in product((0,1),repeat=2):
        assert (gate(0,c,l,0)[-1] == gate(1,c,l,0)[-1]) == (c==l)
    for c1,c2,l in product((0,1),repeat=3):
        assert (c1,gate(0,c2,l,0)[-1])==(c1,l)
        assert (c1,gate(1,c2,l,0)[-1])==(c1,c2)
    print('Reversible selector. All 16 inputs, agreement, disagreement and two-project tests passed.')


def extra(r):
    if r < -1.e-12:
        return None
    return h(sin(max(0,min(pi/4,r)))**2)


def scores(theta,b):
    return extra(b-theta),extra(b-(pi/2-theta))


def rotate(theta,angle):
    # Real rotation of a unit state. Return probabilities only.
    a=cos(theta)*cos(angle)-sin(theta)*sin(angle)
    c=sin(theta)*cos(angle)+cos(theta)*sin(angle)
    return a*a,c*c


def explicit(theta,b,p):
    target=acos(sqrt(p))
    cost=abs(target-theta)
    assert cost<=b+1.e-12
    v=rotate(theta,target-theta)
    r=rotate(0,min(pi/4,max(0,b-cost)))
    assert abs(v[0]-p)<1.e-12
    law=[a*z for a,z in product(v,r)]
    return ent(law)


def sweep():
    print('Budget pi/2. Initial angle in degrees, guaranteed local, guaranteed central, free optimum.')
    for deg in (0,15,30,45,60,75,90):
        theta=deg*pi/180
        a,c=scores(theta,pi/2)
        print('%2d  %.10f  %.10f  %.10f'%(deg,a,c,explicit(theta,pi/2,.5)))
    for i in range(181):
        theta=i*pi/360
        for b in (pi/2, 5*pi/8, 3*pi/4):
            a,c=scores(theta,b)
            assert abs(a-explicit(theta,b,1))<1.e-11
            assert abs(c-explicit(theta,b,0))<1.e-11
            assert abs(2-explicit(theta,b,.5))<1.e-11
            if b==3*pi/4:
                assert min(a,c)>1-1.e-12
    print('181 starting angles, three budgets. Explicit rotations attain the three claimed scores.')
    print('Start open. Budget pi/2. Error, best local, best central, difference in bits.')
    for e in (0,.001,.01,.05,.1,.25,.5):
        local=1+h(e)
        centre=2*h(e)
        assert abs(explicit(0,pi/2,1-e)-local)<1.e-11
        assert abs(explicit(0,pi/2,e)-centre)<1.e-11
        for j in range(501):
            p=e*j/500
            assert explicit(0,pi/2,p)<=centre+1.e-11
            assert explicit(0,pi/2,1-p)<=local+1.e-11
        print('%.3f   %.10f   %.10f   %.10f'%(e,local,centre,local-centre))
    print('Perfect local against central with 1%% error: %.10f bits.'%(1-2*h(.01)))
    # Opening requires no post-separation coherence. In contrast a joint
    # rotation can take |open,0> directly to |closed,+> at distance pi/2.
    source=(1,0,0,0)
    target=(0,0,1/sqrt(2),1/sqrt(2))
    assert isclose(acos(sum(a*b for a,b in zip(source,target))),pi/2)
    joint=[cos(pi/2)*a+sin(pi/2)*b for a,b in zip(source,target)]
    assert abs(ent([x*x for x in joint])-1)<1.e-12
    print('Joint-rotation bypass gives a full bit at exact central control.')


def strength():
    # Saturate the control difference bound on a contested priority.
    for e,a in ((0,0),(.01,.02),(.1,.1),(.01,0)):
        local=1-a
        central=e
        def tv(p,q):
            return (abs(p-q)+abs((1-p)-(1-q)))/2
        assert abs(tv(local,central)-(1-e-a))<1.e-12
        for freq in (0,.001,.01,1):
            assert abs(tv(freq*local,freq*central)-freq*(1-a-e))<1.e-12
    print('Ordinary-policy and intervention differences verified.')


if __name__=='__main__':
    gates()
    strength()
    sweep()
    print('All checks passed.')
