"""Finite checks for Deception, Learning, Feedback and Disclosure. Standard library only."""
from fractions import Fraction as F
from math import isclose, lcm
from itertools import product
from collections import defaultdict

def close(x,y,tol=1e-10):
    assert isclose(x,y,abs_tol=tol,rel_tol=tol),(x,y)

# Actions -1=check, 0 or 1=dispatch directly. All comparisons exact.
def act(lo,hi):
    assert lo+hi>0
    values=(8*(lo+hi),9*lo+hi,9*hi+lo)
    return max(range(3),key=lambda i:values[i])-1

def work(x,a):
    route=x if a==-1 else a
    return 8*(route==x)+16*route+int(a!=-1)

def report(rule,x,j):
    return int(x or rule=="C" or (rule=="S" and j==0))

def dispatch(survivors,m,ticket):
    post=[0,0]
    for rule in survivors:
        for x in (0,1):
            for j in (range(8) if ticket is None else (ticket,)):
                if report(rule,x,j)==m:
                    post[x]+=(18 if rule=="T" else 1)
    return act(*post)

def study(rule,visible,n):
    # Enumerate the exact posterior transitions. Group terminal records by
    # the 2**b equal-probability labels each physical source can generate.
    states={"TCS":F(1)}
    total=F(0)
    answered=F(0)
    out=[]
    for t in range(1,n+1):
        new=defaultdict(F)
        for candidates,p in states.items():
            for x,j in product((0,1),range(8)):
                m=report(rule,x,j)
                a=dispatch(candidates,m,j if visible else None)
                remain="".join(r for r in candidates if report(r,x,j)==m)
                assert rule in remain
                new[remain]+=p/16
                b=work(x,a)
                total+=p*(4+b)/16
                answered+=p*int(a>=0 and a!=x)/16
                assert (1<<b)*F(1,16*(1<<b))==F(1,16)
        assert sum(new.values())==1
        states=new
        delta=total-21*t
        if rule=="C":
            assert delta==10*(1-F(1,2)**t)-t
        elif rule=="S" and not visible:
            assert delta==F(t,2)-F(17,16)*(F(16,7)*(1-F(9,16)**t)-2*(1-F(1,2)**t))
        elif rule=="T":
            assert delta==answered==0
        out.append((delta,answered,states))
    return out

def fixed():
    runs={(r,v):study(r,v,512) for r in "TCS" for v in (False,True)}
    print("Exact Bayesian updates, 512 rounds per programme and timing.")
    print("End   T     C either timing      S ticket late    S ticket early   (cumulative excess bits)")
    for t in (1,2,5,9,10,20,512):
        vals=[float(runs[k][t-1][0]) for k in (("T",False),("C",False),("S",False),("S",True))]
        print(f"{t:3} {vals[0]:.0f} {vals[1]:20.9f} {vals[2]:16.9f} {vals[3]:16.9f}")
    for k,rate in zip((("C",False),("S",False),("S",True)),(-1,.5,-.125)):
        data=runs[k]
        close(float(data[-1][0]-data[-2][0]),rate)
    assert runs["C",False][8][0]>0>runs["C",False][9][0]
    assert runs["C",False][-1][1]==1-F(1,2)**512

def all_maps():
    # Every deterministic map (X,ticket)->one binary label.
    # Check the best informed reply to each map in both information arrangements.
    best=[-10**9,-10**9]
    counts=[0,0]
    profiles=defaultdict(int)
    for a,b in product(range(256),repeat=2):
        low,high=a.bit_count(),b.bit_count()
        pay=0
        for l,h in ((low,high),(8-low,8-high)):
            if l+h:
                action=act(l,h)
                pay+=l*work(0,action)+h*work(1,action)
        # Each publicly readable ticket has an independent two-state problem.
        pay_visible=0
        for j in range(8):
            u,v=(a>>j)&1,(b>>j)&1
            for m in {u,v}:
                action=act(int(u==m),int(v==m))
                pay_visible+=(u==m)*work(0,action)+(v==m)*work(1,action)
        pooled=8-(a^b).bit_count()
        assert pay_visible-16*17 == -2*pooled
        for i,y in enumerate((pay,pay_visible)):
            excess=y-16*17
            if excess>best[i]:
                best[i],counts[i]=excess,1
            elif excess==best[i]:
                counts[i]+=1
        profiles[pay-16*17,pay_visible-16*17]+=1
    assert sum(profiles.values())==65536
    assert best==[8,0] and counts==[16,256]
    print("All 65,536 reporting tables, checks used at exact private ties.")
    for i,name in enumerate(("Late ticket","Early ticket")):
        print(f"{name}: best adapted excess {best[i]/16:+.3f} bits/round. Attaining tables {counts[i]}.")

def disclosure():
    # Count enabled private and public trials from pair wiring on small crews.
    def production(L,x,i,kind):
        unpowered=i if not x else L-i
        return L*L-unpowered**2+(2-kind)*i*L+kind*(L*L-(L-i)**2)
    for L in range(1,19):
        for i,x,kind in product(range(L+1),range(2),range(3)):
            crew=[1]*i+[0]*(L-i)
            enabled=sum(int(u==x or v==x)+(2-kind)*u+kind*max(u,v)
                        for u,v in product(crew,repeat=2))
            assert enabled==production(L,x,i,kind)
    def gap(L,lo,hi,kind):
        # Choose the nearest feasible crew split. Compare against full disclosure.
        i=round(F(L*hi,lo+hi))
        return sum(n*(production(L,x,L*x,kind)-production(L,x,i,kind))
                   for x,n in enumerate((lo,hi)))
    L=lcm(*range(1,17))
    rows=0
    for lo,hi in product(range(9),repeat=2):
        if not lo+hi:
            continue
        for kind in range(3):
            assert gap(L,lo,hi,kind)==F((1-kind)*L*L*lo*hi,lo+hi)
            rows+=1
    results=[F(gap(18,1,8,k)+gap(18,7,0,k),16) for k in range(3)]
    assert results==[18,0,-18] and F(gap(1,1,8,0),16)==F(-1,16)
    print(f"Disclosure: all {rows} posterior and wiring cases verified. Exact grid L={L}.")
    print("Selective report, 18 units: truth minus report +18, 0, -18 bits. One unit, linear: -1/16.")

def feedback():
    # Exhaustive transition test of queue weights and optimal dispatch.
    trials=0
    for length in range(1,10):
        for v in product((0,1),repeat=length):
            old=sum((j+1)*z for j,z in enumerate(v))
            private=[sum(length**2-(x*length-a)**2 for x in v) for a in range(length+1)]
            assert private.index(max(private))==sum(v)
            assert private.count(max(private))==1
            for x in (0,1):
                new=sum((j+1)*z for j,z in enumerate(v[1:]+(x,)))
                assert new-old==x*length-sum(v)
                trials+=1
    print(f"Local optimisation and memory identity checked for {trials} queue transitions.")
    # Backward induction over all response states. Sender acts after X and
    # before a possible independent update. Any adaptive policy is allowed.
    for b in (2,3,7):
        score={v:F(0) for v in product((0,1),repeat=2)}
        for t in range(1,81):
            nxt={}
            for v in score:
                nxt[v]=sum(max(b*(v[m]-x)-int(v[m]!=x)+score[v[:m]+(x,)+v[m+1:]]
                               for m in range(2)) for x in (0,1))/2
            score=nxt
            assert score[0,1]==F(b-1,2)
    print("Best terminal advantage (b-1)/2 verified by dynamic programming for 240 parameter-horizon pairs.")
    for d in (F(0),F(1,16),F(1,2),F(1)):
        high=F(1)
        net=F(0)
        first=None
        for t in range(1,101):
            net+=2*(high-F(1,2))-F(1,2)
            high=(1-d)*high+d/2
            formula=(1-(1-d)**t)/d-F(t,2) if d else F(t,2)
            assert net==formula
            if first is None and net<0:
                first=t
        print(f"Constant high, b=2, d={d}: first strict loss {first if first else 'none through round 100'}.")
        if d==F(1,16):
            assert first==27
    for i,j in product(range(1,17),repeat=2):
        high=F(j,i+j)
        assert high==high*(1-F(i,32))+(1-high)*F(j,32)
        for b in (2,3,7):
            assert (b*(high-F(1,2))>F(1,2))==(F(i,j)<F(b-1,b+1))
    print("Selective verification threshold checked on 768 cases.")

if __name__=="__main__":
    fixed()
    all_maps()
    feedback()
    disclosure()
