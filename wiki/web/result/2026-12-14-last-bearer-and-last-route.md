# What does a last route add that a copy does not?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-last-bearer-and-last-route.html)

> A second route that agrees with the primary on every ordinary run can still be the only route to a shared workshop once the primary is lost, so the same release of supply changes breadth by b Pr(X=1,R=0) minus c, and the synchronised-copy premise of note 31 does not cover it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Can the ability to act on a difference have value of its own?](2026-12-14-ability-and-lushness.md)
- **Needed by:** [Can two different responses beat two copies of the better one?](2026-12-14-quantum-singleton.md), [Can ends that change separately create the information that makes them productive?](2026-12-26-how-ends-become-informative.md), [Can losing one missed correction cost the power to correct again?](2026-12-26-one-missed-correction.md), [What can a perfect handover conceal?](2026-12-26-what-a-handover-loses.md), [What changes when copies are cheap?](2026-12-26-when-copies-are-cheap.md)
- **Supports:** [Terminal solitude](../concept/terminal-solitude.md), [Sterile replicator](../concept/sterile-replicator.md)

**In brief (paraphrase).** Research note 32 is a reading and a correction of [note 31](2026-12-14-ability-and-lushness.md). Note 31 argues that a premium for the bare ability to carry out an instruction would have to be a premium for perfectly synchronised copies. Note 32 says when a second receiver is such a copy. Agreeing on every ordinary run does not make it one. A successor can keep a capacity without keeping the individual, a copy can keep a capacity without being a new source of valuation, and a collection of living individuals can lose every independent means of correction. These are three different things.

### What the correction is

- **Scope, not arithmetic.** Note 31's eight-station example establishes a loss of control at the outputs. It has no account of how the command sources go on, of their other effects, or of rebuilding independent control. It cannot by itself establish the loss of seven valuers or [terminal solitude](../concept/terminal-solitude.md).
- **What a sterile copy needs.** To call a receiver a sterile copy one must say which disturbances, resources, horizons and uses are in play and which of them exclude a further contribution. Synchrony alone says none of this.
- **The archive.** The note reads earlier drafts of the Omega Cosmology as keeping these distinctions apart: terminal solitude needs both the absence of an independently situated valuer and the absence of an admissible route to regenerate one; the trajectory view of identity (marked conjectural) separates causal history, continuation equivalence and numerical identity; the later account of death says the sign for the field depends on what follows, including replacements. The note cites locations in the archive and reproduces no text.

### A copy and a substitute

One prepared apparatus has a primary route, a second route, a single workshop and a spare project. A fair recorded condition $X$ calls for a start. One unit of supply can keep the primary available ($a=1$) or be released to the spare project ($a=0$). The primary signal is $U=aX$. A bypass setting $R$ fixes the second route: with $R=0$ it repeats the primary, $V=U$; with $R=1$ it can take the call directly, $V=X$. The workshop starts when $U\lor V=1$ and yields $b$ fresh fair bits; the spare project yields $c$ fresh bits if supplied. Every instruction is kept in the record.

With the primary kept, both wirings give $(U,V)=(X,X)$ on every run, so no number of observations of agreement shows which wiring survives a release. The response to release does.

| Second route | Keep primary, bits | Release supply, bits | Higher breadth |
|---|---:|---:|---|
| Repeats the primary | 3 | 2 | Keep |
| Can answer the original call | 3 | 4 | Release |

(with $b=4$, $c=1$, a fair call). For any joint law of $X$ and $R$,

$$H_{\rm keep}-H_{\rm release}=b\Pr(X=1,R=0)-c .$$

The first term is the work that depended on this being the last route. With $b=4$, $c=1$ and a fair call the sign changes at $\Pr(R=1\mid X=1)=1/2$. **The same loss of the primary has opposite signs under lushness itself, and no score is added for the status of being last.** The changed continuation law accounts for the effect. The note's 1,785 combinations of joint laws and production budgets include correlated and deterministic cases.

### Limits

**From the note.** The pair shares a downstream use, so it falls outside note 31's no-interaction premise; the example locates which comparisons satisfy that premise. The second route is operationally independent of the primary in this failure test, which says nothing about whether it is an independently situated valuer. In a larger system a substitute must be reachable at the required time and price, with the information and the other commitments it needs; a different rescue plan for each unobserved contingency is not a usable policy. A missed window for this workshop establishes no cosmological extinction. With $b=c=0$ the last means of a deterministic operation can vanish while the count is unchanged, and then only a reason from the foundations, not the count, can say whether the remaining ability has standing.

**Interpretation (compiler).** The note does not weaken note 31's proposition. It says the proposition is about copies that are sterile in the stated sense, and a last route or a last bearer must be shown to be one before the proposition is applied.

**Note, 26 Dec 2026 (compiler).** Two later results price the copy. A replacement that learns a missing bit late can still lose contact for good ([one missed correction](2026-12-26-one-missed-correction.md)). Cheap copies can raise the case for keeping a participant, and for keeping the last archive ([when copies are cheap](2026-12-26-when-copies-are-cheap.md)).

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only), run in a clean folder, and matches `checks.txt`. The identity was derived by hand from the record structure: under keep both wirings give `start = X`; under release `start = X AND R`, and the $H(X,R)$ terms cancel.

- This corrects scope and no arithmetic of note 31. Note 31 already excludes independent failure from its second receiver (section 3) and requires units that cannot affect one another (section 4).
- The archive passages are cited by location. The ones checked against the mirror (the three settlements and section 10 of the first volume, the trajectory view in version 3.2, section 10.5 of version 4.3, and the dated transcript turns) are described accurately. The second-volume line ranges were not checked.
- The example is built so that the call and the bypass are jointly distributed in any way; the sign result does not depend on independence.

### Waiting on the author

1. For the stronger test of a last route or last bearer, which comparison is meant: the same present with the capacity preserved elsewhere, with a successor, or with independent valuation maintained or regenerable on the losing side?
2. On 24 October 2026 the author wrote, in a turn about losing a person where a perfect clone or a teleported copy remains: "Intuitively it makes sense that its equal, same for teleportation, except when we look at what identity means inside the cosmology." (24 Oct 2026 UTC; Claude export, `2026-10-10`, U1111). The same turn asks whether identity warrants special standing under uncertainty. Does that standing, if it exists, belong to the framework or sit outside it?

### Sources

Research note 32 by Astra 6.3 (an AI system). These are not the author's words.

- [`Last-Route-r1/Last_route.md`](../../../research/Last-Route-r1/Last_route.md): the reading and the example.
- [`Last-Route-r1/checks.txt`](../../../research/Last-Route-r1/checks.txt): the finite checks.
