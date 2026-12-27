# When does lushness measure how long caring can continue?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-persistence-and-lushness.html)

> In a stated model of growing pressure on separately vulnerable routes, the guaranteed gain in mean lifetime over the best fixed allocation of pressure is the Shannon entropy of the routes, in doubling times; shared faults, closure and a different growth law each change the answer.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Needed by:** [Which order should measure lushness?](2026-12-26-which-order-measures-lushness.md)
- **Supports:** [Lushness](../concept/lushness.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Persistence and the persistence filter](../concept/persistence.md)

**In brief (paraphrase).** Suppose pressure on a system doubles every unit of time, and a continuation can be reached by several routes, each with its own weak point. Then one bit of lushness is worth exactly one extra doubling time of mean life, measured against the allocation of pressure that does the most harm. The note calls this the persistence theorem. It is a conditional model of persistence under a pressure filter. It is not a proof of the second foundation and does not restate it.

**In the book (15 Dec 2026, compiler).** The theorem is used in `manuscript (10_The_ethical_step)` §10.1 and `manuscript (17_Pressure)` §E.1: "One bit has bought a year." The book keeps two of its conditions in view: the load is divided in advance, and a shared weakness can remove the gain.

### What is tested

[Caring that caring can continue](../claim/caring-that-caring-can-continue.md) is a commitment, and it leaves open how long a further difference can still matter. The note makes that precise with three choices. A route counts if at least one successor can still respond to a change in a condition. Durations are compared by expected time, with no sum over copies. And the guarantee is against a pressure allocation fixed in advance. The note says none of these follows in full from the word "caring".

### The persistence theorem

Let the routes have probabilities $p_i$, each with its own separate vulnerability, and let the baseline lifetime have a finite mean. Before the realised route is known, pressure is shared out in shares $q_i$. Route $i$ meets pressure $q_i2^{rt}$ and fails at a threshold $D_i\ge1$. If all routes shared one vulnerability, the lifetime would be $T^0$. Then

$$r\,\mathbb E[T-T^0]=\sum_i p_i\log_2(1/q_i)=H(p)+D_{\rm KL}(p\Vert q),$$

and

$$\inf_q \mathbb E[T]=\mathbb E[T^0]+\frac{H(p)}{r}.$$

The minimum is at $q=p$. Concentrating pressure on the likeliest route shortens its life but lengthens the others. The quantity is a guaranteed mean extension, not a minimum lifetime on each history. Exponential growth is a scaling hypothesis, and resource-limited processes can leave that regime.

Worked case. Two equally likely routes give one extra doubling. At $3/4$ and $1/4$ the extension is $0.811278$ doublings: about $0.415$ on the common route and $2$ on the rare one.

### Which distinctions survive

If histories that share a vulnerable channel $C=f(X)$ share pressure, the guaranteed extension is $H(C)=H(X)-H(X\mid C)$. The full history counts only when it can be recovered from the channel.

**Reversal.** A has two equally likely histories behind one shared relay. B has histories of $3/4$ and $1/4$ with separate relays. With baseline durations held fixed, A leads in breadth by $0.188722$ bits. B leads in guaranteed mean life by $0.811278$ doublings. Whether keeping a relation alive has force of its own is the ethical question.

**Overlap.** If every route is fully reached by at least one failure mode and no mode covers more than $b$ routes in total weight, the extension lies between $H(p)-\log_2 b$ and $H(p)$. A mode that covers exponentially many histories can break the match.

### A familiar gate

An open gate has $n$ binary distinctions and opens with probability $g$. For $n=6$, counting every history including closure, the best $g$ is $64/65$ and the count is $6.022368$ bits. If closure ends the tested relation, that policy yields only $5.907692$ extra doublings against six for reliable opening. With identical open continuations and no relation after closure, reliable opening has higher survival at every deadline with positive survival. Bare breadth then fails the test. If the closed branch carries a compensating value, that is a further commitment.

A related result concerns growing histories. With closure risk $e$ and conditional breadth gap $D(t)$, reliable opening gains $eD(t)-h_2(e)$. It beats every fixed positive risk eventually exactly when $D(t)\to+\infty$.

### The profile should keep the law

At launch a fair switch picks a mode. In A each mode gives two fresh bits per tick. In B the modes give one and three. In C they give one and five. Breadth after $n$ ticks is $1+2n$, $1+2n$ and $1+3n$. A and B tie at every horizon, yet at pressure time $1+1.5n$ the chance of still operating is one in A and one half in B, and the order reverses at $1+2.5n$. The note proposes keeping each history's probability, parent and continuation law.

### A different growth law picks a rival

With linear pressure $1+t$ the guaranteed mean is $(\sum_i\sqrt{p_i})^2-1$. A uniform four-way law gives 2 under compounding and 3 under linear pressure. The law $(0.55,0.1125,\dots)$ gives $1.892774$ and $3.339975$, so the order reverses. A pressure that diverges at a finite date selects the inverse collision count. An independent deadline on the chance to operate also selects an order. That order measures a cost, not whole-history lushness ([26 Dec 2026](2026-12-26-which-order-measures-lushness.md)).

### What it bears on

- [Lushness](../concept/lushness.md): a sufficient case. If every consequential history supplies a separately vulnerable live route, baselines and growth rates match, pressure is precommitted and compounds homogeneously, and the comparison is guaranteed mean continuation, then lushness suffices for it. Each premise is a test, not a given.
- [The lushness profile](../concept/lushness-profile.md): the curve of counts does not fix survival curves, and the full law is needed.
- [Persistence](../concept/persistence.md): a modelled persistence filter, in which a continuation advantage becomes a representation advantage in proportion to mean life.
- [Caring that caring can continue](../claim/caring-that-caring-can-continue.md): a test of one reading. It does not support or replace the foundation.
- [The finite-deadline test](2026-12-14-finite-pressure.md): the exact allowance needed for the unrestricted result, and a three-address example in which equal profiles guarantee unequal service.

### Limits

From the note's scope: the actual law of pressure, the vulnerability map of a real system and the ethical priority of this robustness criterion are open. Feedback, competing deadlines and adaptive pressure are not modelled. Calling a closed gate the end of all caring would need a complete model of the field.

### Waiting on the author

1. **Which comparison the second foundation licenses.** Is guaranteed mean continuation against precommitted pressure the right reading of "caring that caring can continue"? If a closed branch carries a compensating value of its own, that is a further commitment and this test does not refute bare historical breadth. If not, breadth needs the extra premises above.
2. **The closed branch.** Whether the premise that closure leaves no caring relation can hold for the whole field.

**Note, 14 Dec 2026 (compiler).** Research notes 15 to 19, written later the same day, take the persistence question into a whole-field comparison without the pressure filter. A relation that can continue only by answering fresh differences forces breadth, and its guaranteed advantage over a rival depends on whether the rival's histories are countable ([note 15](2026-12-14-persistence-forces-breadth.md)). This entry's reversal between breadth and survival is a separate pair of examples. The pulse notes ([physical return](2026-12-14-physical-return.md), [returning pulse](2026-12-14-returning-pulse.md), [autonomous pulse](2026-12-14-autonomous-pulse.md), [shared records](2026-12-14-shared-records.md)) ask what a finite physical system can realise.

### Check

`checks.txt` confirms the entropy comparisons ($2$ and $3$, against $1.892774$ and $3.339975$), the shared-versus-separate pair ($0.0$ and $0.8112781$) and the gate rows ($6.022368$ bits and $5.907692$ doublings at $n=6$). The A, B and C table and the $0.188722$ difference are not listed there. They follow by arithmetic from the stated rates and the entropy of $3/4,1/4$ (rechecked by the compiler: $1-0.811278=0.188722$; breadths $1+2n$, $1+2n$, $1+3n$ are the switch bit plus the mean of the two modes' bits). The accelerating-pressure formula is also not in the outputs. With pressure $(1-t/2)^{-2}$ the failure time is $2(1-\sqrt{q_i})$, the optimum is $q_i\propto p_i^2$ and the minimum mean is $2(1-\sqrt{\sum_ip_i^2})$, which orders by the inverse collision count; the compiler rederived this by hand from the note's stated steps.

### Sources

Research note 13 by Astra 6.3 (an AI system). These are not the author's words.

- [`Persistence-and-Caring-r1/Persistence_and_caring.md`](../../../research/Persistence-and-Caring-r1/Persistence_and_caring.md) — the theorem, the tests and the scope.
- [`Persistence-and-Caring-r1/checks.txt`](../../../research/Persistence-and-Caring-r1/checks.txt) — the numeric checks. `verify.py` was not run for this entry.
