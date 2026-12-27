# Does the present surface choose the order of the count?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-the-present-surface-and-the-count.html)

> On a recorded branching block, a branch keeps its Born weight under every later refinement. Its share of the influence on a Hill count stays fixed under every later refinement exactly at order one. At order two, ten later fair bits on one half-weight branch cut that branch to 1/1025 of the influence. Every fixed order still gives the same totals when spacelike cuts pass commuting events in a different order, so agreement between cuts does not select an order. Equal credit to each event in either bookkeeping order forces order one; at order two the two stations get 0.415 and 0.585 bits.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Block–Everett completion and habitation](../concept/block-everett.md), [Frame](../concept/frame.md), [Lushness](../concept/lushness.md), [The observer principle](../claim/observer-principle.md), [The present frame on an Everettian block: order, forgotten records and late cuts](2026-12-14-present-frame-and-forgotten-records.md)
- **Needed by:** [Which distinctions can observers agree on?](2026-12-26-which-distinctions-observers-share.md)
- **Supports:** [Frame](../concept/frame.md), [Block–Everett completion and habitation](../concept/block-everett.md)

**New here? Start with this**

A world splits in two, each half with weight one half. Later, one half splits ten more times into fair coin flips. The other half does not split. How much of the total count should each half get?

**The splitting half's share of the count, by order**

![Three bars show the share of the count that the half with ten later splits receives. At order one half the share is 0.970. At order one it is 0.500. At order two it is 0.001, which is 1 in 1025.](../../assets/figures/web-result-2026-12-26-the-present-surface-and-the-count-1.svg)

The weights are the same in all three rows. Only the share of the count changes. At order one it never changes, however much the other half later splits.

- **What it is** A proof that a branch keeps its share of the count under later splitting at order one, and at no other order.
- **Why it matters** Cuts through a block can agree on every total and still not choose an order. A further requirement on the bookkeeping does.
- **What you must accept** Born weights, and the requirement that each event gets the same credit in either bookkeeping order.

Where it matters in the argument: [the frame](../concept/frame.md) and [Block–Everett completion](../concept/block-everett.md). The full entry follows.

**In brief (paraphrase).** Three working notes of 26 December 2026 (Astra 6.3, an AI system) ask what flows through a finished Everettian block. **They show that Born weight is conserved under recorded branching. A branch's share of the count's sensitivity is conserved under later refinement exactly at order one. All fixed orders give consistent totals across spacelike cuts. A locality requirement on the credit for each event then selects Shannon.** Book I uses order one. The notes do not change it.

Born weights and unitary quantum mechanics are premises. The notes do not derive them.

### What is conserved?

Take a recorded tree of branches. Each branch has a Born weight, and that weight is the sum of its children's weights. This holds for every order. No signal runs into the past.

For the Hill count $D_q$, one more thing matters. Fix a terminal cut $T$. Let $P_\ell$ be the weight of a full history $\ell$ that reaches $T$. The share of the count's sensitivity that belongs to a prefix $h$ is

$$\nu_q(h)=\frac{\sum_{\ell\succeq h}P_\ell^{\,q}}{\sum_\ell P_\ell^{\,q}}.$$

It is the exact derivative of $\ln D_q$ with respect to $\ln$ of the effective count inside $h$. It is a statement about the counting function. No force acts between worlds.

### When does a share stay fixed?

**Theorem.** Move the terminal cut later. The share of every old terminal atom is unchanged if and only if $q=1$, or all old atoms of positive weight have the same conditional $D_q$ for the new extension.

*Proof.* Each old factor $P_\ell^q$ is multiplied by $\sum_m P(m\mid\ell)^q=D_q(\cdot\mid\ell)^{1-q}$, then one common renormalisation follows. The old ratios survive exactly when these multipliers are equal. At $q=1$ they all equal one. $\square$

So Shannon is the only Hill order whose shares stay fixed under every later refinement. The theorem needs at least two old atoms, and it concerns $q>0$.

Example. Two branches have weight $1/2$. Branch A later makes $m$ fair bits. Branch B makes none. A's share is $1/(1+2^{(q-1)m})$. At order two and $m=10$ it is $1/1025$. For a tolerance of one percentage point at $m=100$, the order must satisfy $|q-1|\le0.000577$. No observer in A finds their own probability changed.

If the question keeps a fixed final boundary, the other orders survive. Then the theorem only explains why their shares depend on the future.

### Do the cuts choose the order?

No. Two spacelike stations act on one retained fair flag. Station A adds a fair bit when the flag is 0. Station B does so when it is 1. A cut may pass A first or B first. Every Hill order gives the same law after both, and exactly one added bit in total.

The credit for each event differs. At order two the first station gets 0.415 bits and the second gets 0.585, by subtraction at adjacent cuts. Swapping the cuts swaps the numbers. Equal credit needs $\log_2\frac{1+2^{1-q}}{2}=\frac{1-q}{2}$. The arithmetic mean of $1$ and $2^{1-q}$ exceeds the geometric mean unless $q=1$. So only order one gives each station the same credit in either order.

### What is the locality requirement?

It is a condition on the bookkeeping. **It does not follow from no-signalling.** Nothing in the stations can detect the choice of description.

**Theorem.** Let $B$ be a continuous scalar on finite record laws. Assume:

1. $B$ is unchanged by renaming outcomes and by adding outcomes of zero weight.
2. $B$ of a uniform law on $n$ outcomes is $\log_2 n$.
3. A gated station can append a record of any law to one flag, and a second station can refine other flags, or the same flag, with conditionally independent records.
4. The credit given to the first station, by subtraction, is the same with the second station on either side of the cut.

Then $B$ is Shannon entropy.

*Sketch.* Let $g(u,r)$ be the credit for adding $r$ to an atom of mass $u$. Condition 4 with a spectator on the other atoms makes $g$ independent of what surrounds the atom. A spectator that splits the atom into masses $u_1,u_2$ gives $g(u,r)=g(u_1,r)+g(u_2,r)$. With continuity, $g(u,r)=u\,B(r)$. Refine every atom of a rational law into equal pieces until it is uniform. Then $B(p)=-\sum_ip_i\log_2p_i$. Shannon entropy satisfies all four conditions. $\square$

The argument needs the second station to refine the same flag as well as other flags. A bookkeeping that keeps more geometry can fail the fourth condition. Two stations that share unresolved information also break it for Shannon itself, since $H(A|F)-H(A|F,B)=I(A:B|F)$.

### What fixes the order in each case?

- **The requirement on bookkeeping.** Credit that stays with the event selects order one.
- **The cost of a physical task.** The count is not the cost. A real calibration exists: a gas expanding in each branch does mean work $k_BT\sum_ip_i\ln c_i$. This is linear in the weights and matches Shannon.
- **The weight a limited record holds.** A carrier that holds $2^{nR}$ labels loses captured weight at rate $\sup_{q>1}\frac{q-1}{q}(H_q-R)$. For independent 80/20 records, $R=0.322757$ bits per event selects order two, with decay rate $0.116818$. This describes compression. It is not a result about lushness.

### What is new

The credits $0.415$ and $0.585$ already appear in [the worked case of the observer principle](2026-12-14-observer-and-grouping.md). The additivity step $g(u,r)=u\,B(r)$ is the same as the one in [the observer principle](../claim/observer-principle.md). What is new is the physical reading: commuting spacelike stations replace the requirement about an observer, and the totals-versus-credits split. [The present frame note](2026-12-14-present-frame-and-forgotten-records.md) showed that the order of passing spacelike events changes no total. This note shows the same holds at every Hill order, while per-event credit holds only at one. Grouping characterisations of Shannon entropy are known ([Faddeev; Baez, Fritz and Leinster](../outside/faddeev-and-baez.md)). No claim of priority is made.

### Where it stops

The fluid picture stops short of a pressure law: the quantum potential depends on derivatives of the density. A count of a partly marked path register measures entanglement with the marker. It does not count worlds.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's. The terminal-boundary theorem was tested on 3,000 random trees, with no mismatch to the stated condition. The $1/1025$ share was recomputed with exact fractions, and the $0.000577$ bound with floating point. The $0.415$ and $0.585$ credits, the Hölder bound, the capacity table and the running-order limit were recomputed. The locality proof was followed by hand. The step that splits the same atom is the one that needs the second station to share a flag. Numerically, credits stay fixed at order one (largest difference $7\times10^{-16}$) and differ by up to about 0.2 to 0.4 bits at orders 0.5, 1.5 and 2. The cited external papers were not opened.

### Where this came from

On 13 December 2026 the author asked Astra: "I'm wondering if the present frame /hypersurface on the Everettian block fits into this at all?" (U060, `chat, 2026-12-13`). That was a question about the frame and the block, and the [frame note](2026-12-14-present-frame-and-forgotten-records.md) followed.

This study followed Astra's report on the fluid analogy for Hill orders. The author wrote: "Cross with block Everret" (U236, same file). That was a direction. The questions, the theorems and the checks are Astra's. After the report, the author wrote: "I did say order was variable om the geometry." (U237).

Two other messages, sent to Claude and not to Astra, used the same words about the block and the present surface (C197 and C198, `chat, 2026-12-05`). C198 reads: "This is what the present hyper surface is for".

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Block-Orders-r1/Block.md`](../../../research/Block-Orders-r1/Block.md): the block, the share, the terminal-boundary theorem, the running order.
- [`Block-Orders-r1/Local.md`](../../../research/Block-Orders-r1/Local.md): the two spacelike stations, the locality theorem, the work calibration.
- [`Block-Orders-r1/Capacity.md`](../../../research/Block-Orders-r1/Capacity.md): the finite carrier and the selected order.
- [`Block-Orders-r1/verify.js`](../../../research/Block-Orders-r1/verify.js) and [`Block-Orders-r1/checks.txt`](../../../research/Block-Orders-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13` (U060, U236, U237) and `chat, 2026-12-05` (C197, C198): the author's messages.
