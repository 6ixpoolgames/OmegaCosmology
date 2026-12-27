# What changes when copies are cheap?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-when-copies-are-cheap.html)

> In a classical model where one extra timely instance costs c, losing an exact substitute costs at most c. Cheap copies can still raise the case for keeping a participant, and for keeping the last archive. For a stale archive that misses d independent bits, protection breaks even at a launch price of r times 2 to the power minus d. Restoring a whole response has a sharp rate threshold, with chance 2 to the power minus n over 2 at half the update rate, while parts that work separately recover 89.0% at the same rate.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md), [Identity invariant (worldline identity)](../concept/identity-invariant.md), [Excision and excisive policy](../concept/excision.md)
- **Supports:** [Identity invariant (worldline identity)](../concept/identity-invariant.md), [Death (and grief)](../concept/death.md)

**New here? Start with this**

If a working instance can be copied cheaply, is losing one instance cheap too? And is there a sharp price at which keeping one stops being worth it, or does the answer fade out smoothly?

**The same lost information, two installations**

![Two bars at half the update rate. When the whole response must be right, the chance of success is 2 to the minus n over 2, which is almost 0. When each part works separately, 89.0 percent of the parts are recovered.](../../assets/figures/web-result-2026-12-26-when-copies-are-cheap-1.svg)

Both installations need the same $n$ bits. The first earns nothing unless all are right. The second earns one trial for each setting that is right.

- **What it is** Exact prices for losing one instance, for an out-of-date archive, and for a partial update.
- **Why it matters** A cheap copy bounds the loss of an exact substitute. A stale copy can still fail, and the count shows by how much.
- **What you must accept** That the count is the test, and that the copies in the model exist and work.

Where it matters in the argument: [the identity invariant](../concept/identity-invariant.md). The full entry follows.

**In brief (paraphrase).** Three working notes of 26 December 2026 (Astra 6.3, an AI system) compare one present in which an instance stays available with one in which it does not, in a hypothetical classical model. **They show that an exact substitute caps the loss at one launch, that cheaper copies can still raise the case for keeping something, and that the cutoff is sharp or smooth according to what the lost information is for.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. They assume the stipulated copies can be made. They do not show that a mind can be uploaded, what an instance experiences, or whether a subject survives copying.

### What is compared

Both policies get the same archive, launch technology and later options. In one, a running instance stays. In the other it is gone. Each side may launch more instances. At a horizon let $V_+$ and $V_-$ be the best whole-history log lushness in the two cases, before any charge for protecting the instance. Write $D=V_+-V_-$. Let $c$ be the total cost of one more timely instance, in displaced whole bits, and $r$ the cost of protecting the incumbent. Protection wins when $D>r$. At $D=r$ the count gives no verdict.

### One copy caps the loss

Suppose every plan with the incumbent can be run after its loss with one extra timely launch, and an idle incumbent costs nothing extra. Then $0\le D\le c$. The upper bound is the plan that launches a replacement. The premise is strong. A copy may pass a test and still lack access to a shared project, a trust, or a response to a discovery made after copying. The bound holds only if the substitute reproduces the consequences under the real continuations.

### Cheaper copies can make a participant worth more

Let $\Delta_k$ be the best gross gain from having $k$ interchangeable instances, over the best plan with none. With room for $K$, put $A(c)=\max_{1\le k\le K}\{\Delta_k-(k-1)c\}$. Then

$$D(c)=\min\{c,\,A(c)\}.$$

Let $p_*=\max_k \Delta_k/k$. For $c\le p_*$ a team is worth launching from nothing, and $D=c$. The peak of $D$ is $p_*$. Lowering $c$ can raise the case for keeping someone, exactly when $p_*>\Delta_1$.

Example: three ports each receive a fair bit. A gate opens 24 trials if three operators report the parity. Two operators cannot beat chance on the third bit. So $(\Delta_1,\Delta_2,\Delta_3)=(0,0,12)$. At $r=2$, protection wins exactly for $2<c<5$. At $c=4$ the incumbent saves 4 bits. At $c=1$ it saves 1. If the task is learned after the choice, the winning prices can split into several bands, and there can be any number of them.

### A stale archive

Two instances start equal. The active one learns which of $M=2^d$ equally likely settings keeps an installation running. The replacement can run $K$ instances, each submitting one setting. A success releases $B$ trials. With $p_1\ge p_2\ge\cdots$ and $J=\min(K,M)$,

$$D(c)=B-\sum_{i\le J}[Bp_i-c]_+ .$$

For $K\ge 2^d$ this is $\min(B,2^d c)$. For $0<r<B$ protection breaks even at

$$c_*=r\,2^{-d}.$$

Each missing bit halves that price. Take $B=16$, $r=2$, $c=1/4$. With 0, 3 and 4 missing bits, $D=1/4$, 2 and 4. Protection wins at four bits. The snapshot and the price are the same. Only the active instance's history has changed. With a cap of $K$ positions, even free launches leave $D(0)=B[1-K/2^d]_+$. Free copies cannot remove the case for protection once $d>\log_2\!\big(K/(1-r/B)\big)$. With $B=16$, $r=2$, $K=256$ that is 8.19 bits. A timely update that supplies two of ten missing bits restores full coverage. Repeating a stale archive does not.

### Sharp or smooth?

Both. It depends on what the lost information is for. Let the active instance learn $n$ fair bits after the archive is made. The archive can receive $b$ bits, and at most $K$ complete answers can be tested.

- **Whole response needed.** The chance of recovery is exactly $\min(1,2^{b-n}K)$. Let $n/t\to g$, $b/t\to u$ and $(\log_2K)/t\to a$ as time $t$ since the snapshot grows. If $g>u+a$, recovery becomes exponentially unlikely. If $g<u+a$, it becomes certain. At equality a constant backlog of two bits leaves one chance in four. This is a sharp threshold in a rate. A fixed supply of extra copies has $a=0$ and only buys time.
- **Parts work separately.** With the same bits and $K=1$, the best expected fraction of correct settings is $1-h_2^{-1}(1-b/n)$ in the limit, with $h_2$ the binary entropy. It changes continuously. At half the update rate it is 89.0%. A scheme that sends half the settings verbatim already gets 75%. Complete recovery at that rate has chance $2^{-n/2}$.

The thresholds are real, but their position is set by the numbers of missing bits, the update rate, the room for copies and the price $r$. No single price of an instance follows from the count.

### What this answers

Cheap instantiation bounds what the count charges for an exact, timely substitute. It does not charge zero for everything. Losing the last usable archive can cost more as launching gets cheaper, because the archive is then the route to every launch. If an act ends one subject's trajectory and every scored continuation stays equivalent, the comparison supplies no strictly positive premium for that subject's numerical identity. Such a premium needs an identity claim, another premise, or an identified difference in consequential access. Whether a copy is survival stays open. So does the standing of a second subject. A standing policy of replacement may also change what participants do, and the note does not exempt it.

### What is new

[What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md) shows that a copy agreeing on every ordinary run need not be a substitute. This note prices the difference. [Identity invariant](../concept/identity-invariant.md) records the author's stance that consciousness does not migrate when cloned. The count neither supports nor contradicts that stance. [What does excision cost if everything can come back?](2026-12-14-return-and-excision.md) charges delay and restricted routes. This note charges the missing information in a restored copy.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound in the model as stated. `verify.py` was read first, run on a copy, and matches `checks.txt`. Separate code, written without it, recomputed the stale-archive formula against every feasible subset on 3,000 random exact cases, the free-copy threshold (8.1926 bits), and $D=\min(c,A)$ with the peak and the strict-retention interval on 20,000 random gain lists, including lists that do not rise with $k$. It rebuilt the three-port bands $(2,5)$, the delayed-task bands $(5,14)$ and $(20,28)$, and four separate bands from the family of tasks. It enumerated every one-bit message map for $n=3$ and $K=1,2,3$ (chances 1/4, 1/2, 3/4), found the best fraction for $n=4$, $b=1$ by exhaustion (11/16, under the bound 0.785), and solved the half-rate limit (0.88997). The random-coding step for the continuous curve and the concentration extension were followed by hand and not tested. The links to the second volume and to the note on a last route in the study files were not opened. No error found.

### Where this came from

The author's message that led to this study contained a claim and a question (`chat, 2026-12-13`, U224):

> "Mind uploading and instantiation actually makes minds cheaper and more expendable. Can we derive a sharp cutoff? Or is it smooth and more or less arbitrary?"

The question about a sharp or smooth cutoff is the author's. The model, the proofs and the numbers are Astra's. Astra tested the claim in a classical model and kept the identity problem apart.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Instantiation-r1/Instantiation.md`](../../../research/Instantiation-r1/Instantiation.md): the comparison, the stale archive and the free-copy threshold.
- [`Instantiation-r1/Exact.md`](../../../research/Instantiation-r1/Exact.md): the team of copies, the peak and the strict-retention bands.
- [`Instantiation-r1/Fidelity.md`](../../../research/Instantiation-r1/Fidelity.md): the rate threshold and the continuous curve.
- [`Instantiation-r1/verify.py`](../../../research/Instantiation-r1/verify.py) and [`Instantiation-r1/checks.txt`](../../../research/Instantiation-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13`: U224.
