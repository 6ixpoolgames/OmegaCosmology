# The present frame on an Everettian block: order, forgotten records and late cuts

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-present-frame-and-forgotten-records.html)

> In a finite network model, moving the present cut past spacelike events changes nothing, dropping an earlier record can change a comparison by at most the information left unresolved about it, and comparisons between unmatched late cuts can reverse.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Needed by:** [What breaks the advantage of concentration?](2026-12-15-concentration-and-radiation.md), [Does the present surface choose the order of the count?](2026-12-26-the-present-surface-and-the-count.md), [Which distinctions can observers agree on?](2026-12-26-which-distinctions-observers-share.md)
- **Supports:** [Frame](../concept/frame.md), [The quantum turn and QFT pivot](../concept/quantum-turn.md)

**In brief (paraphrase).** Part IV of research note 20 asks what has to cross a spacelike hypersurface for a comparison of futures to be made from it. It proves three things in a finite network model. The path between cuts does not matter when the events passed are spacelike. Starting the comparison without an earlier record misstates the verdict by at most the information left unresolved about that record, a bound attained in some cases. And the verdict between two continuations can reverse when the late cuts are not matched. The number to remember is 0.881096: the overlap at which a worked verdict flips.

### The question

The note keeps the October 2026 meaning of *frame*: an admissible present section together with its physical state, with valuers on it allowed and none required. It works on a finite directed acyclic network of interactions with a complete cut $\Sigma$ and states that the formalism needs no commitment to Everett, but assumes Born weights and gives no proof of phenomenal habitation or a uniquely experienced present.

Two tasks need different things. Predicting all downstream experiments needs the full state on the crossing wires. Comparing histories whose root precedes the cut also needs how the earlier histories reach the cut: the operator array $R_\Sigma(h,k)=C_h\rho_{\rm root}C_k^\dagger$, transported by $R_{\Sigma'}(hx,ky)=P_xUR_\Sigma(h,k)U^\dagger P_y$.

### Independence of the path

**Proposition (as stated).** If spacelike separated vertices act on disjoint factors, or their full local operations commute in the required causal order, the transported array, the complete paired law and the probabilities of terminal records are independent of the order in which the cut passes them. The proof moves events by adjacent swaps of incomparable vertices. It is a network proof: a field theory needs a causal assignment of local observables, and a formally available projector on an extended region need not be an implementable instantaneous measurement. It concerns different accountings of the same region and not moves through different actual events. The proposition concerns totals, which are the same at every Hill order. The credit assigned to each event by subtraction is path independent only at order one ([a 26 Dec 2026 note](2026-12-26-the-present-surface-and-the-count.md)).

### The price of beginning the comparison too late

Let $Z$ be an earlier classical record and $Y$ a later one. Dropping $Z$ changes the difference between options A and B by $I_A(Y:Z)-I_B(Y:Z)$, so a common spectator can leave the marginal term and still change the verdict. With a quantum memory $M$ of $Z$ such that, given $Z$, $Y$ and $M$ are independent, define $\Delta_M=S_A(Y|M)-S_B(Y|M)$ and the unresolved part $R=S(Z|M)=H(Z)-\chi(Z:M)$.

**Theorem (as stated).**

$$|\Delta_M-\Delta|\le R,\qquad 2^{-R}\le 2^{\Delta_M}/2^{\Delta}\le2^{R}.$$

Each option's error is $I(Y:Z|M)=S(Z|M)-S(Z|YM)$, which lies in $[0,R]$ by strong subadditivity and the classicality of $Z$. The bound is attained if one continuation copies $Z$ and the other outputs a constant. Exact agreement for every possible continuation holds exactly when the memory resolves all of $Z$. A verdict with $|\Delta_M|>R$ is certified. The theorem does not cover a coherent prefix with no joint probabilities or a memory whose manipulation changes the dynamics. The bound is a statement at order one.

### Worked reversal

Prepare $\sqrt{0.45}|1,1\rangle+\sqrt{0.45}|2,2\rangle+\sqrt{0.10}|3,3\rangle$. The left station keeps its mode $Z$. The right applies a balanced two-mode gate and keeps $Y$: mix modes 1 and 3 (option A) or 1 and 2 (option B).

| Quantity in bits | A | B | A minus B |
|---|---:|---:|---:|
| $H(Y)$ | 1.542774 | 1.368996 | +0.173779 |
| $H(Y\mid Z)$ | 0.550000 | 0.900000 | −0.350000 |
| $H(Z,Y)$ | 1.918996 | 2.268996 | −0.350000 |

A has the more uniform output, while B delivers a fair new bit on 90% of the incoming weight and A on 55%. The two spacelike operations commute and their order never reverses the verdict, while discarding the earlier relation does. With memory states $|m_z\rangle=\sqrt c|e\rangle+\sqrt{1-c}|z\rangle$ the compressed difference is $\Delta_M=H_A(Y)-H_B(Y)+0.55f(9/11,c)-0.90f(1/2,c)$, which crosses zero near $c=0.881096$. **Check by the compiler:** the compiler evaluated this formula directly. It gives $-0.0753$ at $c=0.8$, $+0.0205$ at $c=0.9$, the crossing $0.881096$, the endpoints $+0.173779$ at $c=1$ and $-0.350000$ at $c=0$, and the table rows follow from the 0.45/0.45/0.10 weights. At $c=0.8$ the verdict favours B and at $c=0.9$ it favours A. The process stayed fixed, and only the surviving fraction of the earlier distinction changed.

### Late cuts need matching

Two stations leave an event at velocities $\pm v$. In A only the right generates fresh records, one bit per unit proper time; in B only the left does. On cuts $t'=T$ in a frame moving at $u$,

$$\tau_\pm=\frac{T}{\gamma_u\gamma_v(1\mp uv/c^2)}.$$

The compiler rederived this from the Lorentz transformation. **Illustration (compiler):** at $v=0.6c$ and $u=0.5c$, $\tau_+\approx0.990T$ and $\tau_-\approx0.533T$, so A leads by about $0.46T$ bits; the opposite boost reverses the sign and $u=0$ ties. The note offers two defensible questions: for an agreed physical endpoint use the same spacetime region for both options, or for an unrestricted asymptotic claim require a cut $\Sigma_0$ beyond which $\Delta(\Sigma)>K$ for every admissible later cut. The stations fail the second. The Milne surfaces $c^2t^2-r^2=c^2\tau^2$ meet every inertial worldline from the root at equal proper time and the stations tie on them. They miss the light front and the exterior, and curved spacetime gives no smooth foliation in general. Light cones alone leave scale undetermined. The note adds that keeping $N$ comoving modes as a ring grows leaves the number of independent answers at $N$.

### Interpretation

The note says the theorem is a quantitative version of the proposal to adjudicate from above the branching, and that an encompassing standpoint can be specified by compatibility across frames instead of one distinguished hypersurface. It leaves open whether an ultimate scalar ordering exists. A 26 Dec 2026 note supplies a receiver-independent set of shared questions and a recovery curve, but no scalar for the block ([result](2026-12-26-which-distinctions-observers-share.md)).

**Interpretation (compiler):** the bound says what a later frame must carry to recover a comparison. The [frame entry](../concept/frame.md) records the author's dated ruling on adjudicating above the branching. This entry does not say that the note's theorem is that ruling made precise, nor that it settles the ultimate frame.

### What it bears on

- [Frame](../concept/frame.md): a precise sense in which a comparison made after dropping an earlier relation can fail, and a bound on by how much.
- [The quantum turn](../concept/quantum-turn.md): the memory-resolution bound uses the carried-information count of [Part I](2026-12-14-quantum-resolution-and-carried-bits.md) for a quantum memory.

### Limits

From the note: a finite network proof, not a field-theory one. Born weights are assumed. No proof of phenomenal habitation or of a uniquely experienced present is offered. The station example assumes a continuing source with symmetric supplies. The result of [Part III](2026-12-14-lasting-records.md) is proved in lattice time only and has not been carried to all late cuts. Expanding geometry does not by itself generate distinguishable alternatives.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound. The theorem $|\Delta_M-\Delta|\le R$ (via $I(Y:Z|M)\in[0,R]$) was re-derived and the three-state table ($H(Y)$ 1.542774 and 1.368996; $H(Y|Z)$ 0.55 and 0.90; whole record 1.918996 and 2.268996) checks by hand. Little bearing on the furnace question. The assumption of Born weights and the absence of any proof of phenomenal habitation, stated above, stand.

### Waiting on the author

1. **Which endpoint question.** The same region for both options, or cofinal late cuts with a directed comparison family: which does Omega mean?
2. **The ultimate frame.** Whether compatibility across frames at a fixed root is an acceptable formalisation of the encompassing standpoint.

### Check

`checks.txt` lists: frames with ordering agreeing, full gap $-0.350000$, omitted $0.173779$, crossing $0.881096178$; 48 noncommuting memory examples with the loss bound and both saturation cases passing; 101 spacelike tilts with null intersections and opposite proper-time rankings. The proposition and theorem rest on the proofs. The compiler confirmed every number in the reversal table and the crossing. The script was read as text, not run.

### Sources

Research by Astra 6.3 (an AI system). These are not the author's words.

- [`Quantum-Omega-r2/Frame.md`](../../../research/Quantum-Omega-r2/Frame.md) — the transport rule, the order proposition, the bound and the examples.
- [`Quantum-Omega-r2/checks.txt`](../../../research/Quantum-Omega-r2/checks.txt) — the numeric checks; `verify.py` was read, not run.
