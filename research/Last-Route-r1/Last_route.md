# The last bearer and the last route

*Omega Cosmology · research note 32 · 14 December 2026 · Reading and correction to [note 31](../Ethical-Sufficiency-r1/Ethical_sufficiency.md)*

**A successor can preserve a capacity without preserving the individual. A copy can preserve a capacity without becoming a new source of valuation. A collection of living individuals can lose every independent means of correction.** These distinctions were already present in the early drafts. They change how the replication argument should be used.

## 1. Scope

When one participant disappears, distinguish the loss of that individual from the loss of the last route to a capacity.

## 2. The correction

Note 31 establishes a gap between the ability to execute a family of instructions and the entropy of complete histories. Its eight-station example keeps all commands in the record and changes which of them can affect the outputs.

The example establishes a loss of control at those outputs. It has no account of the continuing organisation of the command sources, their other effects, or the ability to reconstitute independent control. It cannot by itself establish the loss of seven valuers or terminal solitude.

There is a second distinction in the replication argument. Two receivers may have the same input and issue the same answer on every ordinary run. One may still be able to do something when the other is gone. To identify a sterile copy we must specify the disturbances, resources, horizons and possible uses under which that further contribution is excluded. Mere synchrony supplies none of this.

## 3. A copy and a substitute

One prepared apparatus contains a primary route, a second route, a single workshop and a spare project. One unit of supply can keep the primary available through the last launch window, or be released to the spare project. The spare project produces one independent fair result if supplied. The workshop produces four independent fair results if started. It can start only once. All instructions, including unsuccessful ones, are retained. Other consequences are deterministic in this finite model. After the window no further start or repair is available.

A fair recorded condition $X$ calls for a start. Write $a=1$ for keeping the primary, $a=0$ for releasing the supply. The primary signal is $U=aX$. A bypass setting $R$ determines how the second route is fed.

- With $R=0$ the second route repeats the primary signal, $V=U$.
- With $R=1$ the second route can take the call directly, $V=X$.

The workshop starts when $U\lor V=1$. The wiring, timing and required gates are provided by the same apparatus. Fix the bypass setting in each comparison. The supply decision cannot alter it. There is no random draw over the two policies.

With the primary kept, both wirings give $(U,V)=(X,X)$ on every run. Observing agreement for any number of such runs cannot resolve which wiring keeps the workshop available after release. The response to release does.

| Second route | Keep primary, bits | Release supply, bits | Higher breadth |
|---|---:|---:|---|
| Repeats the primary | 3 | 2 | Keep |
| Can answer the original call | 3 | 4 | Release |

The common call contributes one bit. A workshop able to answer the call earns four more bits half the time. The spare project earns one if supplied. With a follower, release removes the last route to the workshop. With a bypass, release preserves the whole production opportunity and makes the spare project possible.

**The same loss of the primary has opposite signs under lushness itself.** Nothing is added to the score for the status of being last. The changed continuation law accounts for the effect. The second route is operationally independent of the primary in this failure test. The example says nothing about whether the second route is an independently situated valuer.

### General calculation

Allow any common joint law of the recorded call $X$ and bypass readiness $R$. There is no need for statistical independence. Let the workshop provide $b$ fresh bits when it runs, and the alternative provide $c$ fresh bits when supplied, independent of the workshop results conditional on the starting record. The complete histories give

$$
H_{\rm keep}=H(X,R)+b\Pr(X=1),
$$

$$
H_{\rm release}=H(X,R)+b\Pr(X=1,R=1)+c.
$$

Thus

$$
\boxed{H_{\rm keep}-H_{\rm release}
=b\Pr(X=1,R=0)-c.}
$$

The first term is the work that actually depended on this being the last route. If $b=4$, $c=1$ and the call is fair, the sign changes at $\Pr(R=1\mid X=1)=1/2$. That is a threshold for this choice. Whether any recovery path exists at all is a separate question.

In a larger system, a substitute must be reachable at the required time and price, with the necessary information and jointly with the other commitments. A different rescue plan for each unobserved contingency does not supply a usable policy. A missed window for this workshop establishes no cosmological extinction.

## 4. What remains of the ethical question

This example has a shared downstream use. It falls outside the no-interaction premise of the ordinal replication argument in note 31. The two routes need never send information to one another to share that use. The point of the example is to identify which comparisons actually satisfy the premise.

Set $b=c=0$ and let a successful start still carry out a deterministic physical operation. The last means of performing it can disappear in the follower arrangement while the complete history entropy remains unchanged. That case asks whether the remaining ability has independent ethical standing. There is no inference from the loss of one operation to the end of all independent valuation.

For the stronger test, establish the original and successor trajectories, what can still vary independently after the intervention, and whether independent valuation can be maintained or regenerated within the physical opportunities of the losing side. Then compare complete histories from the same present. A challenge to ethical sufficiency still needs a reason grounded in the foundations for preferring the equal or smaller field. A preference for satisfying more of the particular instructions has already selected an end.

[Verification](verify.py) enumerates the complete records and checks 1,785 combinations of joint laws and production budgets, including correlated and deterministic cases. [Results](checks.txt).
