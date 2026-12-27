# Which order does a machine that makes new machinery select?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-the-order-a-machine-selects.html)

> If splitting traffic over separate routes gains a stable share at low traffic, the gain fixes a Hill order, and the proof is exact. In a socket model the order is min(rho, K+1): about 1 for equal clocks and a large reserve, 2 for a small reserve and one socket. Two policies can reverse their ranking between order 1 and order 2 on whole histories: 1.4655 is the crossover. This is an order for production, not for scoring whole histories.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Lushness](../concept/lushness.md), [Geometry of access](../concept/geometry-of-access.md), [Access](../concept/access.md), [What breaks the advantage of concentration?](2026-12-15-concentration-and-radiation.md)
- **Needed by:** [What does fluid mechanics say about the order of a count?](2026-12-26-possibility-as-a-flow.md)
- **Supports:** [Geometry of access](../concept/geometry-of-access.md)

**New here? Start with this**

A router sends starters to sites. A starter that finds a free socket powers a machine. If you split one route in two and then halve the traffic, how fast does the gain from splitting fall? The answer is a number, and it is the order.

**The measured order in three set-ups**

![A scale from 0 to 3. Equal clocks with a large reserve and one socket measure order 1.00. Equal clocks with a reserve of 50 and one socket measure order 2.00. A reserve of 50 with two sockets measures order 3.00.](../../assets/figures/web-result-2026-12-26-the-order-a-machine-selects-1.svg)

Each order is the base-2 logarithm of how much the gain from splitting falls when the connection chance halves. Values are 0.998, 1.9999 and 2.998 in the recorded runs.

- **What it is** A proof that a measured scaling law for new machinery fixes a Hill order, and a machine in which the order is computed.
- **Why it matters** The order is not a free choice here. The apparatus fixes it, so a larger reserve or a second socket changes it.
- **What you must accept** That yields add over sites, that one response applies at each site, and that the number measures production only.

Where it matters in the argument: [the geometry of access](../concept/geometry-of-access.md). The full entry follows.

**In brief (paraphrase).** Study 20 (Astra 6.3, an AI system) **proves that if the gain from splitting traffic settles into a stable pattern at low traffic, one Hill order describes the whole production response, and it finds that order in a socket machine.** The order measures how much new machinery a spread of traffic starts. It does not score whole histories, and the note says so. Like most notes of this group, it belongs to *Gradient Ethics*, a later volume.

### The theorem

Let $f(sp_i)$ be the yield of route $i$ when a starter connects with chance $s$ and picks route $i$ with chance $p_i$. Assume yields add over routes, $f$ is concave, $f(0)=0$, and the same $f$ applies at every route. Define the gain from one even split, $b(s)=2f(s/2)-f(s)>0$, and the normalised gain $A_s(p)=[\sum_i f(sp_i)-f(s)]/b(s)$.

If $A_s$ has a limit $A$ as $s\to0$, continuous on each simplex, then $b(su)/b(s)\to u^q$ for one $q>0$, and

$$A(p)=\frac{\sum_i p_i^q-1}{2^{1-q}-1}\quad(q\ne1),\qquad A(p)=-\sum_i p_i\log_2 p_i\quad(q=1).$$

The proof is short. Splitting a share $u$ costs a factor $b(su)/b(s)$, and that factor is multiplicative, continuous and zero at zero. So it is a power. Grouping then gives the Hill form, as in the standard characterisations of entropy. Matching the gain to equal sites gives the Hill number $D_q$ exactly. A tie at leading order need not persist at finite traffic, and no uniform bound over all pairs is claimed.

### One apparatus, one order

Each of $n$ starters connects with chance $s$ and picks a site. A site has $K$ sockets. With $n=K+1$ attempts the only loss is all of them landing at one site:

$$\mathbb E\,Y=(K+1)s-s^{K+1}P_{K+1},\qquad P_j=\sum_ip_i^j.$$

So the first order that matters is $K+1$. With three attempts and one socket, output is $3-3P_2+P_3$. No Hill order ranks it on all laws: the output depends on $P_2$ and $P_3$ separately.

Now let the number of starters grow by births at rate $g$ and stop at a clock of rate $\lambda$. Put $\rho=\lambda/g$. The batch size has a Yule–Simon tail, and for a large reserve and rare connection the order is

$$q=\min(\rho,\,K+1).$$

Equal clocks give order 1 and Shannon's form. A reserve of 50 gives $K+1$ instead. Recorded runs match: $\rho=1.5,K=2$ gives 1.4989 against 1.5 predicted, and reserve 50 gives 2.9984 against 3.

### The same choice, ranked two ways

Two allocations of three starters over three sites, one socket each, $s=1$:

| Allocation | New bits, 2 attempts | New bits, 3 attempts | Whole-history gain at order 2 |
|---|---:|---:|---:|
| A: .49, .49, .02 | **1.5194** | 1.7935 | **1.7121** |
| B: .66, .17, .17 | 1.5066 | **1.8171** | 1.6895 |

With three attempts the mean favours B and order 2 on whole histories favours A. The crossover is at order $1.4655$. With two attempts there is no conflict: A leads on whole histories at every finite order from zero up. With three attempts the order decides which allocation leads.

### What this does not say

The order here describes production. The note keeps three things apart: the order that fits a physical process, the order that scores whole histories, and the order that fits a limited record. This result is about the first. Whether a whole record should use the same order needs a separate argument; [Book I's grouping tests](2026-12-22-one-shared-test.md) address the second. Where a response has several powers, the machine uses several orders at once.

The yield assumption can fail. A shared bottleneck that links the sites breaks it. A design in which two starters must arrive together can reverse the sign of the gain.

### Where this came from

On 26 December 2026 the author wrote to Astra (`chat, 2026-12-13`, U231): "Order of entropy is a dynamic variable on how lushness is computed. Does this make it considerably harder to pin down? Attempt a derivation of what factors enter into computing hill number as variable of omega." This was a question and a request. Earlier the author had said, "I'm not married to Shannon" (U229). The method, which was to measure how the production of access responds to traffic, was Astra's proposal in its reply above U231. The proof, the machine and the checks are Astra's. The author's later messages, U232 to U234, gave the image of flow through branches; they led to [the fluid study](2026-12-26-possibility-as-a-flow.md).

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. The main theorem was followed by hand, step by step. The finite tables, the three-attempt crossover (1.465509545) and eight low-traffic rows (order, normalised gain) were rebuilt with separate code and agree. The caveats are the hypotheses of the theorem. The limit and its continuity are assumed, and the Yule–Simon asymptotics were checked numerically, not proved again.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Generative-Orders-r1/Orders.md`](../../../research/Generative-Orders-r1/Orders.md): the theorem and the Hill count.
- [`Generative-Orders-r1/Machines.md`](../../../research/Generative-Orders-r1/Machines.md): the socket apparatus and the whole-history crossover.
- [`Generative-Orders-r1/Growth.md`](../../../research/Generative-Orders-r1/Growth.md): births, expiry and the order $\min(\rho,K+1)$.
- [`Generative-Orders-r1/Split.html`](../../../research/Generative-Orders-r1/Split.html), `verify.js` and `checks.txt`: the interactive experiment and recorded checks.
- `chat, 2026-12-13`: U229 and U231.
