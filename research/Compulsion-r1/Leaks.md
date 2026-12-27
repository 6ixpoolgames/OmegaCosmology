# When a real override can fire by mistake

*Companion to [compulsion](Compulsion.md) and [scaling the channel](Scaling.md).*

A rig is set to pursue a local end $L$. The counterpart $T$ fits that setting with probability $1-p$. Otherwise only the opposite setting fits. A fit permits $B$ fresh independent fair trials. A mismatch permits $D$ such trials, with $0\le D<B$. Either orientation works equally well when matched.

Fix the local end and everything else the receiver already knows. Take $0<p<1$. The centre knows both $L$ and $T$. It sends one command $m$ through a finite channel with output law $W(y\mid m)$. The receiver sees $y$ and can keep or reverse $L$. Any silence, timing or other usable signal belongs in $y$. There is no further observation of the counterpart before the setting becomes irreversible.

The input records, sources of channel noise and any lottery tapes are retained with the same law in every comparison, including the protected rig. The receiver cannot separately read the channel noise before acting. Selections and signal copies add no entropy given these records. If operating the link changes the rest of the entropy account, add that change separately.

## What the best commands can do

Write $\alpha$ for the probability of reversing when keeping would fit, and $\beta$ for the probability of reversing when reversing would fit. Relative to keeping $L$ throughout, the gain in whole bits is

$$
\Delta=(B-D)[p\beta-(1-p)\alpha].
$$

For a decoder that reverses with probability $d_y$ on receiving $y$, the centre chooses a row $P$ of the channel minimising $\sum_yP_y d_y$ when keeping fits and a row $Q$ maximising it otherwise. Randomising the command cannot improve either extreme. Optimising over both commands and all decoders gives

$$
\boxed{\max\Delta=(B-D)\max_{P,Q}\sum_y[pQ_y-(1-p)P_y]_+.}
$$

For fixed rows the optimal decoder accepts a reversal exactly where $pQ_y>(1-p)P_y$, with either decision at equality. This is a likelihood ratio threshold of $(1-p)/p$. A signal that can occur only under $Q$ always passes. If no signal passes, ignoring every command is optimal. Allowing the institution to disconnect the override therefore cannot make its optimum worse.

## The price of keeping the power

Require that the centre can cause a reversal with probability at least $r$ when needed. The actual controller already chooses its strongest command in that case. For a deterministic decoder the exact constrained optimum is

$$
\max\Delta_r=(B-D)\max_{P,Q,A:\ Q(A)\ge r}
\{pQ(A)-(1-p)P(A)\},
$$

where $A$ is the set of accepted signals. For a decoder with a fresh independent lottery hidden from the sender until after transmission, replace the indicator of $A$ by $0\le d_y\le1$. Start with the profitable signals above. If necessary, add signals in decreasing order of $Q_y/P_y$ until $\beta=r$, using a fraction of the last one. This minimises extra false reversals because each unit of $Q$ costs $P_y/Q_y$ units of $P$. Whole signals alone can require a different subset. If a lottery over entire arrangements is public before sending and the constraint is only on average, take mixtures of the attainable $(\alpha,\beta)$ pairs.

Define the overlap

$$
\lambda=\min_{P,Q,y:\ Q_y>0}\frac{P_y}{Q_y}.
$$

Every rule satisfies $\alpha\ge\lambda\beta$, including mixtures independent of the fitting condition. If $\lambda>p/(1-p)$, even the best retained power costs at least

$$
\boxed{(B-D)\,r\,[(1-p)\lambda-p]}
$$

whole bits relative to protection. An override that the centre voluntarily leaves unused can still fire on the ordinary command. A controller free to disable it entirely can tie protection by doing so.

Merely demanding a probability $r$ of reversal admits a device that always reverses. To test actual command influence, hold the fitting condition fixed and require switching commands to increase the chance of reversal by at least $\delta>0$. The strongest and weakest commands differ by $\beta-\alpha\le(1-\lambda)\beta$. Thus the same loss bound applies with $r=\delta/(1-\lambda)$ whenever this influence is feasible.

## One noisy bit

Let $p=1/20$ and let a command bit cross over with probability $1/10$. The best likelihood ratio is 9. The required odds are 19. With $B=8$ and $D=0$, keeping the setting earns $7.6$ bits. Sending the desired reversal bit and acting on its received value gives $\alpha=0.1$, $\beta=0.9$ and **7.2 bits**. This is the best deterministic decoder with any requirement $0<r\le0.9$. The only other deterministic possibility with positive power, up to relabelling, is always reversing.

With a decoder lottery the exact loss for $0\le r\le0.9$ is $8r/18$ bits. Accept the reversal signal with probability $r/0.9$. Above $0.9$, accept it always and accept the other signal with probability $(r-0.9)/0.1$. Then $\alpha=9r-8$. At $r=1$ both signals must reverse, leaving just $0.4$ bits.

## Which direction is reliable?

An infallible command to reverse requires accepting the whole support of some $Q$. The smallest possible false reversal probability at $r=1$ is therefore $\min_{P,Q}P(\operatorname{supp}Q)$. A button that always fires when pressed and fires accidentally with probability $\epsilon$ when left alone has a perfect veto. Retaining it costs $(B-D)[(1-p)\epsilon-p]$ when this is positive.

In the other direction, a signal impossible on the ordinary command but possible on the override can enable useful reversals with zero false activations. With two disjoint command supports the centre always fits the counterpart and gains $(B-D)p$ over protection. Knowledge of the correct choice was complete throughout. The difference lies in what the actuator can distinguish.
