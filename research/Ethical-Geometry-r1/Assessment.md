# Which part of the geometry selects lushness?

*Assessment of [Study 17](Geometry.md) · [Common fair bit](../Common-Surface-r1/One_bit.md) · [The joint workshop](Joint.md)*

**Two measures can agree on every case of universal dominance and favour opposite institutions on the actual task.** The decisive issue in this example is whether additional work performed elsewhere, on a common recorded condition, should change which agreement the workers make.

## 1. How much of the universal result is specific to Shannon?

Keep the finite menus, fully readable complete prefixes, fixed feasibility and unrestricted finite conditional production of [the continuation theorem](Continuations.md). Compare a rival ranking of complete laws by

$$
H_\alpha(P)=\frac{1}{1-\alpha}\log_2\sum_x P_x^\alpha,
\quad 0<\alpha<\infty,\quad \alpha\ne1.
$$

For **each** such order, B weakly dominates A on all common physical continuations in this class exactly when B contains every attainable complete law of A. The Shannon case was proved earlier. Fix the order before comparing the menus.

Inclusion suffices by choosing the same law. Conversely take any A law $P$ missing from B. After prefix $x$ open a bank of $n_x=\max(1,\lceil NP_x\rceil)$ equiprobable outcomes. The same bank serves all plans. Write $M=\sum_x n_x$ and $r_x=n_x/M$. Then $r$ tends to $P$. The score of any incoming law $Q$ after the bank is

$$
\log_2 M + \frac{1}{1-\alpha}\log_2\sum_x Q_x^\alpha r_x^{1-\alpha}.
$$

For $Q=P$ the second term tends to zero. For another law supported within the support of $P$, apply strict concavity for $\alpha<1$ or strict convexity for $\alpha>1$ to $(Q_x/P_x)^\alpha$ under $P$. The second term has a strictly negative limit. If $Q$ puts mass outside that support, the sum diverges for $\alpha>1$. For $\alpha<1$ its limit is at most $Q(\operatorname{supp}P)^\alpha<1$ by concavity. Either way the competing law loses for all sufficiently large $N$. The B menu is finite, so a single finite bank separates the target from every B law.

The construction evens out the probabilities of the target's terminal histories. It requires a real conditional source with equal outcomes and a large enough budget. The theorem concerns all such tests. It gives no assurance about a particular continuation or restricted stock of devices. **The breadth rankings agree on which menus dominate universally, even though the tests and individual verdicts can differ.**

## 2. The actual workshop can distinguish them

Keep [the earlier workshop](Joint.md) and take check cost $c=10$ instead of eight, with backup cost $r=4$. Use the same independent uniform finite tapes for both institutions. The tape for the check is drawn after commitment and hidden from the relay. Participants have the same information, private incentives and treatment of ties as before. The institution can choose any of the earlier rules in each comparison. Its free final choice of the more productive project is optimal for both measures.

Write $w$ for fresh fair trials after subtracting displaced trials. The baseline reserve contains at least fourteen trials, so a negative $w$ is a net change against that reserve. Separate work gives nine. On uniform retained input tapes each row of the complete record has the same initial probability and then splits into equally likely trial sequences. Consequently the Shannon difference is the difference of mean $w$. The order-two score instead prefers a smaller

$$
J=\mathbb E\,2^{9-w}.
$$

This follows by summing squared probabilities over the equally likely terminal records on each row and cancelling the common factor. Separate work gives $J=1$.

**Shannon.** Entry wins by $17/4-30/32-1=37/16$ bits. The optimal plan binds the ordinary half of runs, protects and binds one quarter, and leaves one quarter free. On binding runs it checks one quarter of reports of zero.

**Order two.** Every plan securing entry needs at least $3/4$ informed truthful control. Each such run needs checking with probability at least $1/8$ on average. On a checked run even the highest gross production gives $w\le14-10=4$. Hence every entry plan has

$$
J\ge (3/32)\,2^{9-4}=3>1.
$$

Separate work wins against **every** entry mechanism in the stated class. The proof only needs the incentive bound, without identifying the best rival mechanism.

## 3. Change only what happens elsewhere

Let $E$ be the check tape falling in its first quarter. The draw exists even when the team works separately. In both arrangements let an isolated apparatus release seven additional fresh fair trials on $E$, using its own committed stock. It has no other cost, influence or use. It acts on the tape regardless of whether anyone actually checks. The private participants have no interest in this output.

Shannon adds $7/4$ to every plan. The entry advantage remains $37/16$. For order two the part of $J$ on $E$ is now divided by 128. In the exhibited plan write $C$ for the more productive project and $L$ for the endorsed one. The following entries already include the probabilities of the modes.

| Mode | Probability | Net $w$ before checking | Contribution to $J$ outside $E$ | Contribution on $E$ before the extra trials |
|---|---:|---:|---:|---:|
| Ordinary binding | 1/2 | $12+2\,1[L=C]$ | $15/512$ | $5+5/1024$ |
| Protected binding | 1/4 | $8+2\,1[L=C]$ | $15/64$ | $40+5/128$ |
| Free | 1/4 | 14 | $3/512$ | $1/512$ |

On binding runs with $L=0$ and the draw in $E$, deduct ten for checking. Summing the columns gives

$$
J_{\rm joint}=\frac{69}{256}+\frac{45+47/1024}{128}
\simeq0.62145
<J_{\rm separate}=\tfrac34+\tfrac1{512}\simeq0.75195 .
$$

One feasible entry plan now beats separation. Optimising again can only improve the joint result. The order-two institution switches from separate to joint work. Seven suffices. No claim of minimality is needed.

## 4. What this tests

The added trials share a cause with the audit, so they are conditionally isolated while being statistically associated with the expensive histories. Someone who values a more even distribution across complete histories has a reason to care about that association. Someone who holds that the marginal case for cooperation must survive this addition has a concrete reason to reject the rival. The [earlier one-bit theorem](../Common-Surface-r1/One_bit.md) states the extra premises under which requiring cancellation fixes the strict finite order.

The example identifies a choice of principle. It neither establishes that premise empirically nor derives a duty to rank every kind of consequential distinction equally. It also shows why success at deriving institutional mechanisms and success at identifying the ethical measure must be assessed separately.

[Exact check](assessment_check.py)
