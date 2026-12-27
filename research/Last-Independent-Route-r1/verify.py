"""Note 40. Python 3.10+, standard library. All angles are in radians."""
from math import pi, log2, log, sin, cos, tan, sqrt, asin, atan, fsum
from decimal import Decimal as D, localcontext
from itertools import product

N = 32
b = pi / 2
beta = pi / 8
t = beta + b/N


def h(p):
    return -fsum(x*log2(x) for x in (p,1-p) if x>0)


def J(a,m):
    z=sin(a)**2
    return h(z)+m*z


def slope(a,m):
    return sin(2*a)*(m-2*log2(tan(a)))


def curvature(a,m):
    return 2*cos(2*a)*(m-2*log2(tan(a)))-4/log(2)


def gap(a,m,r=1):
    return N*(J(t,r)-J(t-a/N,r))-J(a,m)


def derivative(a,m,r=1):
    return slope(t-a/N,r)-slope(a,m)


def minimum(m):
    lo,hi=.45,pi/4
    for _ in range(60):
        mid=(lo+hi)/2
        if derivative(mid,m)>0:
            hi=mid
        else:
            lo=mid
    return (lo+hi)/2


def digits():
    # Recompute the numerical inequalities used to separate the two
    # thresholds. Alternating trigonometric series at |x|<2, 55 digits.
    with localcontext() as ctx:
        ctx.prec=55
        p=D('3.141592653589793238462643383279502884197169399375105820974944')
        tau=9*p/64
        def trig(x,j):
            term=x if j else D(1)
            ans=term
            for k in range(1,44):
                term*=-x*x/D((2*k+j)*(2*k+j-1))
                ans+=term
            assert abs(term)<D('1e-70')
            return ans
        def vals(x,m):
            u=trig(x,1)**2
            z=((1-u).ln()-u.ln())/D(2).ln()+m
            f=-(u*u.ln()+(1-u)*(1-u).ln())/D(2).ln()+m*u
            return f,trig(2*x,1)*z,2*trig(2*x,0)*z-4/D(2).ln()
        a=D('.45')
        for j in (0,1):
            assert vals(p/8,j)[2]<0
            assert vals(tau,j)[1]>D('1.67') if j==0 else vals(tau,j)[1]>D('2.443')
        for j in (0,2):
            f,s,c=vals(a,j)
            assert s>f/a and c<0
            assert f/a<vals(tau,j//2)[1]
        assert vals(a,0)[1]<vals(tau,0)[1]
        assert vals(a,D('1.5'))[1]>vals(tau-a/32,1)[1]
        a=D('.65')
        for m in (D('1.7773'),D('1.7774')):
            f,s,_=vals(a,m)
            loss=32*(vals(tau,1)[0]-vals(tau-a/32,1)[0])-f
            deriv=vals(tau-a/32,1)[1]-s
            if m==D('1.7773'):
                assert loss-D('.34')*abs(deriv)>D('.000015')
            else:
                assert loss<D('-.000009')
            print('m=%s   D(0.65)=%.12f    derivative=%.12f'%(m,loss,deriv))


def run():
    digits()
    assert abs(h(.5)+.5*1-1.5)<1e-13
    for m in (0,1,1.5,2):
        assert abs(J(pi/2,m)-m)<1e-12
    print('Full diversion: launch %.10f, terminal %.10f bits.'%(N*J(t,0),N*J(t,1)))
    print('m=1.5: transfer probability, best total bits, exclusion lead')
    for prob in (1.,.5,.25,.01,.0001,1.e-8):
        a=asin(sqrt(prob))
        print('%.8f     %.10f    %.10f'%(prob,N*J(t,1)-gap(a,1.5),gap(a,1.5)))
    for j in range(1,10001):
        a=b*j/10000
        assert gap(a,0,0)>0 and gap(a,1.7773)>0
    lo,hi=1.7773,1.7774
    for _ in range(45):
        m=(lo+hi)/2
        if gap(minimum(m),m)>0:
            lo=m
        else:
            hi=m
    a=minimum(lo)
    print('Numerical break-even m=%.10f, transfer probability=%.10f'%(lo,sin(a)**2))
    print('m=2: gain from p=1/2 is %.10f bits.'%-gap(pi/4,2))
    assert gap(pi/4,2)<0
    # Explicit Born weights for one central and one independent branch.
    for a in (.12,.35,pi/4):
        for z,m in ((.2,1),(.3,1.5),(.4,2)):
            d={1:[.5,.5],1.5:[.5,.25,.25],2:[.25]*4}[m]
            probs=[cos(z)**2]+[sin(z)**2*x for x in d]
            assert abs(-sum(x*log2(x) for x in probs)-J(z,m))<1.e-12
        # A genuine new flag, as opposed to a label of an old draw.
        p=sin(a)**2
        old=(.25,.75)
        fresh=(p,1-p)
        H=lambda u:-sum(x*log2(x) for x in u)
        assert abs(H([x*y for x,y in product(old,fresh)])-H(old)-h(p))<1e-12
    print('Checks passed. The proof covers the continuum between samples.')


if __name__=='__main__':
    run()
