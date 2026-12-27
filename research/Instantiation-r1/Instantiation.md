# When does a cheap copy change the case for continuity?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [The cost of replacement](../Grown-Access-r1/Grown_access.md) · [The last bearer and the last route](../Last-Route-r1/Last_route.md)*

**Cheap instantiation can drive the cost of restoring a function to zero. It can also make the last working archive more consequential. Neither result establishes a price at which a particular subject becomes expendable.** The sharp thresholds concern what can be restored, by when, and what the same resources could otherwise do.

This is a hypothetical classical model. It assumes the stipulated copies can be made. Nothing here establishes the feasibility of uploading a human mind, the experience of an instance, or the survival of a subject through copying.

## 1. Fix the comparison before asking for a cutoff

From one present, give both policies access to the same archive, launch technology, resources and subsequent contingencies. In the first comparison a particular running instance remains available. In the second it becomes unavailable. Each side can make whatever additional instances it can afford. Include the possibility that the first side keeps the original and launches a copy too.

At a specified horizon let $V_+$ and $V_-$ be the best attainable whole-history log lushness in the two cases **before** a separate charge for securing the incumbent's availability. Write $D=V_+-V_-$. This compares capabilities at that horizon. It does not assign units of value to persons. If protecting the incumbent displaces $r$ whole bits elsewhere and changes no other term, its net advantage is $D-r$. A positive sign favours protection on this comparison. Equality is a tie on this measure.

Here $c$ denotes the total marginal cost of one additional timely, operational instance, also measured in displaced whole bits. Count the host, activation time, ongoing resources within the horizon and access to the needed environment. The simple subtraction is exact if those resources come from an independent reserve that could have produced those bits instead. Money prices alone do not give $c$. If there is no separable reserve, optimise both physical histories directly. Different horizons can give different signs.

## 2. The strongest form of the cheap-copy argument

Suppose that after loss, every plan available with the incumbent can still be run with one extra timely launch. It reproduces all the consequences included in the comparison apart from the cost $c$. There is room for this launch even alongside the other copies the plan needs. Suppose also that an available incumbent can be left idle at no extra cost before the separate charge.

Then

$$
\boxed{0\le D\le c.}
$$

The lower bound follows by ignoring the incumbent. For the upper bound, take a best plan using the incumbent and run its replacement. The second policy can attain at least $V_+-c$. The same proof works with suprema. If the substitute falls short by at most $\varepsilon$ additional bits for the plan in question, the upper bound becomes $c+\varepsilon$.

The assumption is strong. A copy can pass a behavioural examination yet lack timely access to a shared project, a relationship of trust, an ability to refuse, or a response to a discovery that occurs after copying. The bound requires the substitute to reproduce the relevant consequences under the actual continuations. It cannot establish that premise.

For exact, interchangeable participants, when the plan without the incumbent would already pay to launch a substitute, [the team calculation](Exact.md) gives **$D=c$** under its stated timing. One existing participant saves exactly one launch. The decision changes at $r=c$. Both quantities can fall together. For example, if retaining a participant always costs half as much as restoring the function after an interruption, the comparison keeps favouring retention at every positive price in this regime.

The cheap-copy limit also exposes a genuine question for ethical sufficiency. If an intervention ends one subject's trajectory while leaving every scored continuation equivalent, the log-lushness comparison alone supplies no strictly positive premium for that subject's numerical identity. An identity claim, an additional ethical premise, or an identified difference in consequential access would be needed to make that case. Book II chapters 9 and 12 distinguish those questions.

## 3. An archive can be exact and out of date

Start two instances from the same state. One remains in storage. The active one learns which of $M$ incompatible settings will keep an installation working. At the next deadline it can make the right setting. Condition on everything the replacement can recover from the archive, other people and the environment in time. Let $p_1\ge\cdots\ge p_M$ be the remaining probabilities of the settings.

Give the replacement a generous interface. It may coordinate up to $K$ instances, each of which can submit one distinct candidate before the deadline. The installation accepts a correct one automatically if present. Any success releases $B$ independent fair trials, counted once. There is no second job here. With the incumbent available, the best use is to cover the installation directly. Additional launches cannot improve that score. The archive, uncertainty and other records are common. Choices are deterministic given them.

The best $k$ candidates cover $\sum_{i=1}^k p_i$. Each further candidate is worth $Bp_i$ before its cost. Thus with $J=\min(K,M)$ the exact gross continuity advantage is

$$
\boxed{D(c)=B-\sum_{i=1}^{J}[Bp_i-c]_+
=B\sum_{i>J}p_i+\sum_{i=1}^{J}\min(c,Bp_i).}
$$

Here $[x]_+=\max(0,x)$. This curve is continuous and piecewise linear. The optimal number of launches changes at the individual prices $Bp_i$. At zero launch cost the probability mass beyond the simultaneous capacity still matters. In a system with only one opportunity to act and no way to select the correct answer among proposals, making more identical guesses supplies no new evidence.

### One more learned bit

For $d$ independent fair distinctions that must all be right, $M=2^d$ and $p_i=1/M$. With enough parallel positions,

$$
D(c)=\min(B,2^d c).
$$

If $0<r<B$, the sharp price at which the two policies tie is

$$
\boxed{c_* = r\,2^{-d}.}
$$

Each additional missing bit halves the launch price required to offset one more degree of uncertainty by brute parallelism. This is a property of the jointly required decisions. The amount of data in a brain image does not measure $d$.

Take $B=16$, $r=2$ and $c=1/4$. With no missing distinction the gross advantage is $1/4$. After three missing bits it is two and the comparison ties. After four it is four and protection wins. The same snapshot and the same cost per copy have crossed a decision boundary solely through the active participant's intervening history.

With a fixed cap, even free launches leave

$$
D(0)=B[1-K/2^d]_+.
$$

For ten missing bits and 256 simultaneous positions, $D(0)=12$ in this example. A timely update that supplies two of the ten bits restores complete coverage. Repeating a stale archive and updating it are physically different operations.

### When even free copies cannot change the decision

For $K\ge 1$, put $J=\min(K,2^d)$. With $0<r<B$, the condition $B-J[B/2^d-c]_+>r$ reduces exactly to

$$
c>\frac{B}{2^d}-\frac{B-r}{J}.
$$

If the right side is negative, protection wins even at zero launch cost. Equivalently,

$$
\boxed{d>\log_2\!\left(\frac{K}{1-r/B}\right).}
$$

With $B=16$, $r=2$ and $K=256$, that threshold is about $8.19$ bits. At eight missing bits free copies remove the advantage of protection. At nine they can restore half the output, leaving eight bits at stake for two spent. Doubling the number of available positions moves the threshold by exactly one bit. This is a strict decision boundary for the specified installation. The criterion for *perfect recovery* is stricter than the criterion for recovery good enough to forgo protection.

The [comparison of exact and partial recovery](Fidelity.md) derives a sharp rate boundary for restoring a complete response and a continuous loss curve for restoring its separately useful parts. The [team calculation](Exact.md) also shows when cheaper copies can increase the demand for a participant who is already present.

## 4. Which loss is at issue?

* **An additional running instance.** A current, consequentially equivalent substitute limits the loss to the cost of the extra launch. If the substitute arrives late, apply the actual deadline.
* **The last usable archive.** Losing it may remove every future launch. The advantage of keeping the archive can rise as launching becomes cheaper.
* **The history since the last copy.** Price it through the actions that history still makes possible, allowing other sources of information and genuine substitutes. In [Study 13](../Recursive-Access-r1/Recursive_access.md) even learning the missing fact one tick late can fail to restore access.
* **This particular subject.** On a non-fungible view of identity, a second trajectory can carry forward the project while the first ends. A cheap instantiation does not settle whether transfer is survival. The standing of the second subject is a separate question too.

One must also include the consequences of a standing replacement policy. If participants adapt by withholding investment or losing the ability to challenge a common controller, the two plans may already differ before any replacement is attempted. [Study 10](../Plurality-r1/Plurality.md) supplies one calculation. No general exemption from those consequences follows from technical copy fidelity.

[Finite checks](checks.txt) · [Reproduce](verify.py)
