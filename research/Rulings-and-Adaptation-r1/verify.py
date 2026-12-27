"""Research note 45, Python 3.10+. No dependencies or project data needed."""
from itertools import product
from math import fsum, isclose, log2, sqrt

def close(x,y):
    assert isclose(x,y,rel_tol=1e-11,abs_tol=1e-11), (x,y)

def h(p):
    return -fsum(x*log2(x) for x in (p,1-p) if x>0)

def sigma(x):
    return 1/(1+2**(-x))

def G(q):
    return h(q)+3+1.5*q

def J(a,b):
    return 2+(h(a)+3*a+h(b))/2

qstar = sigma(1.5)
astar,bstar = 8/9,.5
g,j = G(qstar),J(astar,bstar)
old_j=.5*log2(9*72)-1

def law(rate,q,a,b):
    # z=0,1; form=full,shared. Verified off-path forms refused.
    return rate,q,((a,0.),(0.,b))

def gross_terms(policy,z,form):
    rate,q,p = policy
    for inspect,prob,grant in ((0,1-rate,q),(1,rate,p[z][form])):
        if not prob:
            continue
        for allow,r in ((1,grant),(0,1-grant)):
            if not r:
                continue
            own=(3-form)*allow
            other=0 if not z else (6 if not allow else 4*form)
            yield inspect,allow,prob*r,own,other

def best_response(policy,delta=0,loss=0):
    result=[]
    gaps=[]
    for z in (0,1):
        scores=[]
        for f in (0,1):
            now=fsum(prob*own for _,_,prob,own,_ in gross_terms(policy,z,f))
            scores.append(now-delta*loss*(z==1 and f==0))
        result.append(int(scores[1]>scores[0]))
        gaps.append(scores[1]-scores[0])
    return tuple(result),gaps

def own_score(policy,forms):
    return .5*fsum(prob*own for z in (0,1)
                   for _,_,prob,own,_ in gross_terms(policy,z,forms[z]))

def cases(policy,forms):
    d={}
    for z in (0,1):
        f=forms[z]
        for inspect,allow,prob,own,other in gross_terms(policy,z,f):
            blanks=1-inspect
            power=own+other+blanks
            for result in range(1<<power):
                k=(z,f,inspect,allow,own,other,result)
                assert k not in d
                d[k]=.5*prob/2**power
    close(fsum(d.values()),1)
    return d

def H(probs):
    return -fsum(p*log2(p) for p in probs if p)

def score(policy,forms,fresh=False):
    # Remove one common bit of case, one unit slot allowance. Only a
    # fresh recorded sampling decision contributes h(rate) above that.
    return H(cases(policy,forms).values())-2-(0 if fresh else h(policy[0]))

def first_tests():
    print(f"Fixed petitions: fair {4:.9f}, review {old_j:.9f}")
    print(f"Shared filing: critical output {log2(448/9):.9f}, at 5 = {.5*log2(9*96)-1:.9f}, at 6 = {j:.9f}")
    direct=(0,0)
    share=(0,1)
    blind=law(0,.5,0,0)
    review=law(1,0,astar,bstar)
    hidden=law(.5,qstar,astar,bstar)
    assert best_response(blind)[0]==direct
    assert best_response(review)[0]==share
    assert best_response(hidden)[0]==share
    close(score(blind,direct),4)
    close(score(review,share),j)
    close(score(hidden,share),(g+j)/2)
    print(f"Blind q for cooperative filings {qstar:.9f}, G={g:.9f}, J={j:.9f}")
    print(f"50% inspections: announced in advance {(4+j)/2:.9f}, after filing {(g+j)/2:.9f}, gain {(g-4)/2:.9f}")
    print(f"Private conflict advantage at hidden 50% = {best_response(hidden)[1][1]:.9f}")
    print(f"Cheaper compulsory short format if available: {3+log2(3):.9f}")
    for w in (0,.2,.3,.5,.9):
        def utility(policy,z,f):
            return fsum(p*(own+w*other) for _,_,p,own,other in gross_terms(policy,z,f))
        assert utility(blind,0,0)>utility(blind,0,1)
        assert (utility(blind,1,1)>utility(blind,1,0))==(w>.25)
        assert utility(review,1,1)>utility(review,1,0)
        assert utility(review,0,0)>utility(review,0,1)
    threshold=log2(2**(j-3)-1)/1.5
    close(3+log2(1+2**(1.5*threshold)),j)
    print(f"Voluntary sharing threshold: fair {(j-4)/.75:.10f}, optimised blind {threshold:.10f}")

def dual(fresh):
    # Analytical upper bound on the entire compliant region.
    lo,hi=0.,2.
    for _ in range(75):
        mu=(lo+hi)/2
        q,b=sigma(1.5-mu),sigma(4*mu)
        left=3+log2(1+2**(1.5-mu))
        right=2+.5*log2(9*(1+2**(4*mu)))
        decreasing=(left+log2(q)>right+log2(2*b)) if fresh else left>right
        if decreasing:
            lo=mu
        else:
            hi=mu
    rate=q/(q+2*b)
    if fresh:
        bound=log2(2**left+2**right)
        close(rate,sigma(right-left))
    else:
        bound=max(left,right)
        close(left,right)
    close(2*rate*b,(1-rate)*q)
    at_edge=law(rate,q,astar,b)
    close(score(at_edge,(0,1),fresh),bound)
    direct_bound=log2(2**4+2**old_j) if fresh else 4.
    assert direct_bound<bound
    # Perturb away from indifference; this is the actual strict-response example.
    strict=law(rate+1e-5,q,astar,b)
    assert best_response(strict)[0]==(0,1)
    s=score(strict,(0,1),fresh)
    assert bound-2e-5<s<bound
    print(f"Fresh mode flag {fresh}: mu={mu:.10f} q={q:.10f} b={b:.10f} rate={rate:.10f}")
    print(f"One-stage supremum {bound:.10f}, strict witness {s:.10f}, other region <= {direct_bound:.10f}")
    return bound,strict

def grid():
    # Separate branch and bound checks over all four verified probabilities
    # and the two choices of each subject type, including ties.
    caps=[dual(False)[0],dual(True)[0]]
    n=0
    leaders=[0,0]
    for rate,q,v00,v01,v10,v11 in product([i/5 for i in range(6)],repeat=6):
        v=((v00,v01),(v10,v11))
        choices=[]
        for z in (0,1):
            pay=[(3-f)*((1-rate)*q+rate*v[z][f]) for f in (0,1)]
            choices.append([f for f in (0,1) if pay[f]>=max(pay)-1e-12])
        for f0,f1 in product(*choices):
            def each(u,z,f):
                return h(u)+u*(3-f+4*f*z)+(1-u)*6*z
            raw=0
            for z,f in enumerate((f0,f1)):
                raw+=.5*((1-rate)*each(q,z,f)+rate*(each(v[z][f],z,f)-1))
            for case in (0,1):
                val=raw+case*h(rate)
                assert val<=caps[case]+1e-10
                leaders[case]=max(leaders[case],val)
            n+=1
    print(f"{n} pure best responses to 46656 policies on 1/5 grid, upper bounds respected. Maxima {leaders}")

def repeated():
    blind=law(0,.5,0,0)
    review=law(1,0,astar,bstar)
    # Every final form map is available after each first history. The
    # best continuation in standing and after suspension suffices by induction.
    maps=list(product((0,1),repeat=2))
    last=max(own_score(blind,m) for m in maps)
    close(last,1.5)
    for delta in (.2,.34,.5,1):
        outcomes=[own_score(blind,m)+delta*last*(1-.5*(m[1]==0)) for m in maps]
        assert maps[outcomes.index(max(outcomes))]==((0,1) if delta>1/3 else (0,0))
    assert best_response(blind,.5,last)[0]==(0,1)
    fair=cases(blind,(0,0))
    with_rule=cases(blind,(0,1))
    checked=cases(review,(0,1))
    for name,x,y,target in (("independent",fair,fair,8),("standing",with_rule,fair,8.75),
                            ("always hearing",checked,checked,2*j)):
        # Joint enumeration is valid as no penalty is incurred on these paths.
        probs=[px*py for px in x.values() for py in y.values()]
        close(fsum(probs),1)
        close(H(probs)-4,target)
        freqs=[fsum(px*py for k,px in x.items() for l,py in y.items()
                    if (k[3],l[3])==a) for a in maps]
        if name!='always hearing':
            for p in freqs:
                close(p,.25)
        print(f"Two rounds {name}: {H(probs)-4:.10f} bits after common terms. Grant sequence {[round(x,6) for x in freqs]}")
    print(f"Best current-blind two rounds {g+4:.10f}, delta threshold {qstar/1.5:.10f}")
    # Long-run ceilings and strict one-stage terminal approximations.
    for fresh in (False,True):
        cap,strict=dual(fresh)
        rate=sigma(j-g) if fresh else 0.
        stationary=law(rate,qstar,astar,bstar)
        flow=score(stationary,(0,1),fresh)
        close(flow,log2(2**g+2**j) if fresh else g)
        for next_policy in (stationary,strict):
            demand=own_score(next_policy,(0,1))
            assert best_response(stationary,.5,demand)[0]==(0,1)
        print(f"Two-round supremum (fresh flag {fresh}): {flow+cap:.10f}, before last {flow:.10f}, review rate {rate:.10f}")
    for T in (2,3,4,5,10,100):
        # Immediate loss of standing for one round, followed by reinstatement.
        for dq in (.5,qstar):
            normal=law(0,dq,0,0)
            Vgood,Vout=1.5,0.
            total=4
            for _ in range(T-1):
                action,gaps=best_response(normal,.5,Vgood-Vout)
                assert action==(0,1) and gaps[0]<0<gaps[1]
                Vgood,Vout=own_score(normal,action)+.5*Vgood, .5*Vgood
                total+=score(normal,action)
            close(total,(T-1)*G(dq)+4)
    print("One-round suspension and reinstatement checked through 100 periods at discount .5.")

def forecast():
    for m in (0,1,2,3,4,5,10,20):
        x=2**m
        blind=3+log2(1+x)
        constant=.5*log2((1+8*x)*(64+8*x))-1
        assert constant<blind
        def use(s):
            return .5+log2(8*2**(m*s)+2**(m*(1-s)))
        if m:
            threshold=log2((1+x+sqrt(1+x+x*x))/(2*sqrt(2)))/m
            close(use(threshold),blind)
        print(f"Preparation m={m}, 90% net {max(use(.9),constant)-blind:.9f}, exact net {use(1)-blind:.9f}")
        for i in range(50,101):
            s=i/100
            vals=[]
            for d0,d1 in product((0,1),repeat=2):
                # Predict 0 for permission and 1 for restraint.
                p0=(1-s)*d1+s*d0
                p1=(1-s)*d0+s*d1
                vals.append(.5*(log2(2**(3+m*(1-p0))+2**(m*p0))+
                                log2(2**(3+m*(1-p1))+2**(6+m*p1)))-1)
            close(max(vals),max(use(s),constant))
            if m and abs(s-threshold)>1e-10:
                assert (max(vals)>blind)==(s>threshold)

if __name__=="__main__":
    first_tests()
    grid()
    repeated()
    forecast()
