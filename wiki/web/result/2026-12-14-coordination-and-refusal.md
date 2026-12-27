# Is a perfectly coordinated plurality a singleton?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-coordination-and-refusal.html)

> Two organisations can run the same coordinated plan identically in ordinary operation and differ in whether a local part can replace the plan; in a toy quantum switch under one shared drive budget, keeping the local route open or locking it costs a one-off offset of either sign, 0.919 bits at a 1% error allowance, which vanishes with a joint generator or a spare drive.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Who can change what counts as success?](2026-12-14-revision-of-ends.md)
- **Needed by:** [Can excision beat the best nonexcisive policy?](2026-12-14-last-independent-route.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md), [Sterile replicator](../concept/sterile-replicator.md)

**In brief (paraphrase).** Research note 39 asks whether a plurality that coordinates perfectly is the same thing as a singleton. The note's answer is that outputs and optimal scores on ordinary operation can coincide while an intervention distinguishes the two: whether a local part can effectively refuse and replace the plan. Matching ordinary behaviour therefore does not make the two descriptions equivalent. Equivalence has to preserve the available interventions. **The quantitative part is a one-off price in a finite apparatus, and the note makes no case for or against excision.**

### What is shown, and under what conditions

Two projects use the same planner, communications, pooling, error correction and production equipment. For the second project let $C$ be the planner's proposed priority and $L$ the local one. A switch $V$ settles which governs later corrections: $G=L$ if $V=0$, $G=C$ if $V=1$. On agreement ($L=C$) both arrangements do the same work.

- **Conflict separates them.** Use the same intervention to set $C=0,L=1$. If independent revision is effective with probability at least $1-\eta$ and central direction prevails in the other system with probability at least $1-\epsilon$, the response laws differ in total variation by at least $\max(0,1-\eta-\epsilon)$. In ordinary operation the action distance is bounded above by the probability of conflict. A site-count test also separates the two: with $V=1$ the centre suffices, with $V=0$ both sites are needed.
- **A price from a speed limit.** A drive budget $b=gT$ is shared between moving the switch (initial angle $\theta$) and producing a fresh register $B$. Guaranteed extra bits are $F(b-\theta)$ for the local-open arrangement and $F(b-\pi/2+\theta)$ for the centre-locked one, with $F(x)=h_2(\sin^2\min(\pi/4,x))$. At $b=\pi/2$ and $\theta=30^\circ$ the values are 1 and 0.811278. At $0^\circ$ they are 1 and 0, at $60^\circ$ 0.811278 and 1, and at $90^\circ$ 0 and 1. For $b\ge3\pi/4$ both get a full bit from every $\theta$.
- **With an error allowance $\epsilon$.** Starting open at $b=\pi/2$, $H_{\rm local}=1+h_2(\epsilon)$ and $H_{\rm centre}=2h_2(\epsilon)$, a gap of $1-h_2(\epsilon)$. At $\epsilon=0.01$ the gap is 0.919207 bits. Perfect local control against 1% central failure gives 0.838414.
- **The price is a one-off offset.** The sign reverses if the inherited arrangement is exchanged. A joint generator (a single rotation taking $|0,0\rangle$ to $|1,+\rangle$ at angle $\pi/2$) or a separate spare drive removes it. With $N$ fresh constrained opportunities the gaps add, but a permanent switch left untouched cannot be charged $N$ times.
- **No strict case for excision.** If the best feasible imitation that keeps the independent route ties the proposed winner, there is no strict lushness case for removing it. If a winner gets its lead by creating participants able to replace its own protected ends against its objections, those participants have the independence under discussion. A perfectly coordinated plurality and a distributed superagent can be descriptions of one physical system, and no equivalence that preserves the contrary interventions can identify them.

**Conditions.** A finite two-level switch, a pure-state rotation model, one shared bounded drive, a score that counts the switch's own randomness, no thermal or recurring cost, and no energy conversion. Nothing in the score rewards obedience or independence as such.

### Worked example: a switch and a fresh bit

Give a switch $V$ and a blank register $B$ one drive budget $b=\pi/2$. Start with the switch at angle $\theta=60^\circ$ from open. Ending open costs $60^\circ$ of the budget and leaves too little to give $B$ a full bit, so the open arrangement gets 0.811278 extra bits, while the locked arrangement needs only $30^\circ$ and gets a full bit. Start instead at $\theta=0$, already open: the open arrangement gets a full bit and the locked one gets 0, because the whole budget goes to moving the switch. Add a joint generator and both reach one bit. The sign follows the starting arrangement, and none of it measures the worth of obedience or dissent.

### Limits

**From the note.** The physical content is the competition between available operations before a deadline. The model is neither an experiment on actual institutions nor a lower bound on the energy of any suppression, and it assumes no irreducible energy cost for dissent. A genuinely new countermand cannot alter an event outside its future light cone, while a standing local override can work without a message. Locality limits a new act of suppression. It does not show that a standing policy must be expensive.

**Interpretation (compiler).** On the title question the note does not conclude that a perfectly coordinated plurality is or is not a singleton. It shows that the answer depends on whether the equivalence has to preserve interventions, which is a definitional choice for the thesis.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, subprocess or writes), run in a clean folder and matches `checks.txt` exactly. The extra-bit formulas, the table values, the allowance gaps (0.919207 and 0.838414) and the joint-generator rotation were recomputed by hand.

- The headline says the two organisations "attain equal lushness". That holds for the ordinary executed plan. The scored values in sections 3 and 4 differ (for example 1 against 0 at $0^\circ$), because the extra bits come from $B$.
- The score includes $H(V,B)$, so the optimum makes the final authority a fair coin and rewards uncertainty about authority. This sits against the abstract's "nothing in the score rewards obedience, independence or the success of the common plan". The note admits "the switch itself counts".
- The lower bounds rest on a cited speed limit applied to product Hamiltonians. The script checks only achievability by explicit rotations (181 angles, three budgets). The converse is argued, not computed.
- "Preprogramming cooperation cannot prevent the specified local intervention while the channel is open" is an assumption about the access schedule, not a theorem.
- The "price" is the cost of moving from the inherited arrangement. "Positive in either direction" is a one-off offset, as section 5 says.

### Waiting on the author

1. Should an isomorphism between a coordinated plurality and a superagent have to preserve the available interventions, so that effective refusal separates them even when outputs match?
2. **Settled (15 December 2026).** *If the best coordinated imitation that keeps independent revision ties the exclusive controller, is that no case for excision, or silence?* Silence: an exact tie gets "No verdict" (the author, `chat, 2026-12-15`, J1; it replaces the remarks of 12 December, D4). So at a tie the count gives no reason to remove the independent route, and none to keep it (compiler).
3. Are participants a centre has commissioned to replace its own protected ends, against its objections, the independent source of correction the thesis cares about, whatever their origin?

### Sources

Research note 39 by Astra 6.3 (an AI system). These are not the author's words.

- [`Coordination-and-Refusal-r1/Coordination_and_refusal.md`](../../../research/Coordination-and-Refusal-r1/Coordination_and_refusal.md): the switch model, the conflict test, the speed-limit price, the allowance, the joint escape and the scope.
- [`Coordination-and-Refusal-r1/checks.txt`](../../../research/Coordination-and-Refusal-r1/checks.txt): the finite checks.
