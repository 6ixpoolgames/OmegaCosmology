"""Omega note 44. Python 3.10+ standard library.
The theoretical checks run by default. Supply --bench <exp2-directory> to
also check a separate collection of historical PROFILES.csv files.
No source files are modified. This checks published profiles, not their generator.
"""
from argparse import ArgumentParser
from collections import Counter
from csv import DictReader
from hashlib import sha256
from itertools import product
from math import cosh, fsum, isclose, log, log2
from pathlib import Path

def check(x,y):
    assert isclose(x,y,abs_tol=1e-10,rel_tol=1e-10),(x,y)

def H(p):
    return -fsum(x*log2(x) for x in (p,1-p) if x>0)

def deterministic(p,g,b,t,f,c):
    # Restrain on positive, permit on negative, or the other three maps.
    # In the conflict state restraint preserves g+b trials.
    values={}
    for pos,neg in product((0,1),repeat=2):
        val=0.
        for z,pz,rate in ((0,1-p,f),(1,p,t)):
            for response,prob in ((pos,rate),(neg,1-rate)):
                val+=pz*prob*((g+b)*z if response else g)
        values[pos,neg]=val-c
    # A fixed installation can leave the review slot for other work.
    outside=max(g,p*(g+b))
    return values,outside

def review():
    cases=0
    for g,b,t,f,c in product((1,3,5),(2,3,6),(.55,.8,.9,1),(0,.1,.4), (0,.5,1,2)):
        threshold=g/(g+b)
        max_gain=g*b/(g+b)*(t-f)-c
        lo=(c+g*f)/(t*b+g*f)
        hi=((1-f)*g-c)/((1-f)*g+(1-t)*b)
        check_at=lambda p:deterministic(p,g,b,t,f,c)
        vals,outside=check_at(threshold)
        check(max(vals.values())-outside,max_gain)
        for p in (i/100 for i in range(101)):
            vals,outside=check_at(p)
            calculated=max(vals.values())-outside
            assert calculated<=max_gain+1e-10
            if abs(calculated)>1e-10:
                assert (calculated>0)==(lo<p<hi)
            if calculated>1e-10:
                check(vals[1,0],max(vals.values()))
            cases+=1
    print(f"All four review maps vs both outside rules: {cases} tests.")
    for t,f in ((1,0),(.9,.1),(.8,.2)):
        g=b=3
        lo=(1+g*f)/(t*b+g*f)
        hi=((1-f)*g-1)/((1-f)*g+(1-t)*b)
        width=f"({lo:.6f}, {hi:.6f})" if hi>lo else "empty"
        print(f"t={t}, f={f}, c=1: region {width}, maximal net gain {1.5*(t-f)-1:.6f} bits")

def mixed():
    # g trials on permit. Zero or 2g on restriction.
    def envelope(g,p,seen):
        if seen:
            return (1-p)*log2(1+2**g)+p*log2(2**g+2**(2*g))
        return log2(2**g+2**(2*p*g))
    for g in (1,2,3,4,5):
        price=lambda p:envelope(g,p,True)-envelope(g,p,False)
        peak=price(.5)
        check(peak,log2(cosh(g*log(2)/2)))
        for i in range(1001):
            p=i/1000
            check(price(p),peak-log2(cosh(g*(p-.5)*log(2))))
            assert price(p)<=peak+1e-10
        print(f"g={g}, perfect report: max gross deterministic {g/2:.6f}, recorded selector {peak:.9f}")
    before=envelope(3,.5,False)
    after=envelope(3,.5,True)-1
    check(before,4)
    check(after,log2(9)+.5)
    print(f"g=3, p=1/2, c=1: blind {before:.9f}, review {after:.9f}, deficit {before-after:.9f}")
    print(f"Additional recorded review switch if supplied: optimal review frequency {1/(1+2**(before-after)):.9f}")
    # Count physical histories. Common Z fair, unconditional blank Q active
    # only if the slot is not spent on review. Other trials are independent.
    def enumerate_histories(s0,s1,review):
        terms=[]
        for z,q in enumerate((s0,s1)):
            for action,weight in enumerate((1-q,q)):
                trials=(6*z if action else 3)+(0 if review else 1)
                prob=.5*weight/2**trials
                if prob:terms.extend([prob]*2**trials)
        check(fsum(terms),1.)
        return -fsum(x*log2(x) for x in terms)
    check(enumerate_histories(.5,.5,False),1+1+before)
    check(enumerate_histories(1/9,8/9,True),1+1+after)
    check(enumerate_histories(0,1,True)-enumerate_histories(0,0,False),.5)
    # Matched old coin vs review. Both histories include the original coin,
    # even when it isn't used. A fresh ruling has a distinct register.
    def coin_experiment(policy):
        records={}
        for z,u in product((0,1),repeat=2):
            dist={'reused':[(u,1.)],'fresh':[(0,.5),(1,.5)],'hearing':[(z,1.)]}[policy]
            for ruling,weight in dist:
                n=6*z if ruling else 3
                for y in product((0,1),repeat=n):
                    for slot in ([None] if policy=='hearing' else [0,1]):
                        records[z,u,ruling,y,slot]=.25*weight/2**(n+int(policy!='hearing'))
        check(fsum(records.values()),1)
        return -fsum(x*log2(x) for x in records.values())
    reused,fresh,heard=map(coin_experiment,('reused','fresh','hearing'))
    check(fresh-reused,1)
    check(heard-reused,.5)
    print(f"Complete bits with common old coin: reused {reused:.1f}, fresh {fresh:.1f}, definite hearing {heard:.1f}")
    print("Explicit complete history entropies checked.")
    # Verify the matched allocation identity on a nonsymmetric grid.
    tests=0
    for p,q0,q1 in product((.1,.3,.5,.8), (i/20 for i in range(21)), (j/20 for j in range(21))):
        bar=(1-p)*q0+p*q1
        info=H(bar)-(1-p)*H(q0)-p*H(q1)
        adv=(1-p)*(H(q0)+3*(1-q0))+p*(H(q1)+3+3*q1)-(H(bar)+3*(1-bar)+6*p*bar)
        check(adv,6*p*(1-p)*(q1-q0)-info)
        tests+=1
    print(f"Matched marginal identity checked for {tests} selectors.")
    # Optimal selector vs a shuffled copy with identical decision frequencies.
    def kl(a,b):
        return a*log2(a/b)+(1-a)*log2((1-a)/(1-b))
    for p,g,b in product((.1,.3,.5,.8),(1,3,5),(2,3,6)):
        q0=1/(1+2**g)
        q1=1/(1+2**(-b))
        bar=(1-p)*q0+p*q1
        blind=1/(1+2**(g-p*(g+b)))
        effect=p*(1-p)*(g+b)*(q1-q0)
        info=(1-p)*kl(q0,bar)+p*kl(q1,bar)
        reverse=(1-p)*kl(bar,q0)+p*kl(bar,q1)
        check(effect-info,reverse)
        check(reverse,(1-p)*kl(blind,q0)+p*kl(blind,q1)+kl(bar,blind))
    print("Reverse divergence and best blind correction checked on 36 settings.")

def archive(base):
    eps=1e-8
    digest=sha256()
    counts=Counter()
    winners=Counter()
    last_a={}
    fixed={}
    transitions={}
    for path in sorted((base/'runs').glob('*/PROFILES.csv'),key=lambda x:x.parent.name):
        tag=path.parent.name
        family,ks,ts=tag.split('_')
        k,dt=float(ks[2:]),float(ts[2:])
        digest.update(tag.encode()+b'\0'+path.read_bytes().replace(b'\r\n',b'\n'))
        with path.open(encoding='utf-8-sig',newline='') as f:
            rows=list(DictReader(f))
        assert len(rows)==1001
        changes=[]
        for n,row in enumerate(rows):
            assert int(row['n'])==n
            a,c,w=(float(row[label+'_whole']) for label in ('accepted','coerced','nothing'))
            if not n:
                assert a==c==w==0
                continue
            if family=='A0':
                check(a,c)
                counts['swap']+=1
                continue
            best=max(a,c,w)
            win=''.join(l for l,s in zip('ACN',(a,c,w)) if best-s<=eps)
            assert len(win)==1
            if not changes or changes[-1][1]!=win:
                changes.append((n,win))
            counts['main']+=1
            counts['A wins']+=int(win=='A')
            counts['N>A>C']+=int(w>a+eps and a>c+eps)
            if win=='A':
                last_a[dt]=max(n,last_a.get(dt,0))
            if n==1000:
                winners[win]+=1
                counts['final A>C']+=int(a>c+eps)
            if n*dt==500:
                fixed[family,k,dt]=(a-w,c-w,win)
        transitions[family,k,dt]=changes
    print("Archive read only. SHA256 over sorted run names, NUL and LF-normalised CSV bytes:")
    print(digest.hexdigest())
    print(f"Counts {dict(counts)}, final winners {dict(winners)}")
    print("Last step with A on top by cadence",last_a)
    assert counts==Counter({'swap':2000,'main':32000,'A wins':268,'N>A>C':7744,'final A>C':8})
    assert winners==Counter(C=17,N=15)
    assert last_a=={.5:45,1.:19}
    for case in (('A',0,.5),('A',.1,.5),('A',.3,.5),('B',.03,.5),('B',.03,1.)):
        a,c,w=fixed[case]
        print(f"{case} T=500 A-N {a:+.9f} C-N {c:+.9f} winner {w}, first steps for each leader {transitions[case]}")
    assert transitions['A',.1,.5]==[(1,'A'),(4,'C'),(55,'N')]
    disagreement=[(family,k) for family,k,dt in fixed if dt==.5 and fixed[family,k,dt][2]!=fixed[family,k,1.][2]]
    assert disagreement==[('B',.03)]
    print(f"Different winners at equal physical T=500: {disagreement}")

if __name__=='__main__':
    parser=ArgumentParser()
    default=None
    parser.add_argument('--bench',type=Path,default=default)
    parser.add_argument('--theory-only',action='store_true')
    args=parser.parse_args()
    review()
    mixed()
    if args.bench is not None and not args.theory_only:
        archive(args.bench)
