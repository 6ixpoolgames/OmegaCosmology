# When does a rate beat every finite head start?

*Omega Cosmology · research note 2 · 13 December 2026*

## The minimal proof

Measure the same joint history through the same physical horizon under both options. Let $H_A(n)$ and $H_B(n)$ be its entropies in bits. Write $D(n)=H_A(n)-H_B(n)$. For any additional fixed head start $C$ given to B,

$$
\frac{D(n)-C}{n}=\frac{D(n)}{n}-\frac{C}{n}.
$$

If the long-run average gap tends to $\delta>0$, the right side tends to $\delta$. Eventually $D(n)-C>n\delta/2$, which tends to positive infinity. The same conclusion follows from a strictly positive lower limit of $D(n)/n$.

This proves the unequal-rate part of Book I, Appendix A.5 without assuming that either profile admits a fixed offset. It permits arbitrarily many losing steps. The horizon must be able to grow without bound. Include any risk of termination in the joint histories before calculating the rate.

## The exact criterion

Suppose A starts $C$ bits behind. Let $d_t$ be the difference in conditional entropy contributed at tick $t$, each option conditioning on its own past. The rule for stages gives

$$
D(n)=-C+\sum_{t=1}^n d_t .
$$

A single sequence of gains eventually stays ahead for **every** finite $C$ exactly when its partial sums tend to $+\infty$. In one direction apply the definition of divergence with threshold $C$. In the other, choose $C$ above any proposed threshold. If the gains can have either sign, arbitrarily high peaks alone do not suffice.

For constant $d_t=\delta>0$, the first winning integer tick is $\lfloor C/\delta\rfloor+1$. For $d_t=1/t$ the average gap vanishes, yet each block from $2^{k-1}+1$ through $2^k$ adds at least half a bit. For $d_t=2^{-t}$ the total gain is only one bit. All three advantages are positive at every tick.

## The same eight states give all three regimes

Use the [first research note](../Manufactured-Access-r1/Manufactured_access.md), §3.1. Both options start at 000. The thermal launch randomises all three bits. The other launch sets the gate open and either fixes the other two bits ($C=3$) or randomises them ($C=1$). Both launches leave a difference of $1/2$ in the probability of an open gate.

After launch, both options use the same schedule. At tick $t$ stay put with probability $1/2$. Given a move, flip the gate with probability $r_t$. Otherwise choose between the two other flips in proportions 1 to 99 when closed and 1 to 1 when open. Each transition matrix is symmetric and preserves the uniform distribution. All three flips remain possible in both directions at every finite tick in the examples below.

Define $s_0=1$, $s_t=\prod_{j=1}^t(1-r_j)$ and $c=[1-H_2(0.01)]/4 \simeq 0.229802$ bits, with $H_2$ the binary entropy. The gate flips with unconditional probability $r_t/2$, so the difference in open probabilities is multiplied by $1-r_t$. Entering tick $t$ that difference is $s_{t-1}/2$. The difference between open and closed row entropies is $(1-r_t)[1-H_2(0.01)]/2$. Multiplication gives the exact result

$$
d_t=c\,s_t,\qquad D(n)=-C+c\sum_{t=1}^n s_t.
$$

All three schedules begin at $r_1=0.02$. The products can be checked by taking $1-s_t/s_{t-1}$.

| Gate choice on a move, $r_t$ | Fraction of initial gate bias left, $s_t$ | Gross cumulative gain before $C$ |
|---|---|---|
| $1/50$ | $(49/50)^t$ | Tends to $49c=11.260284\ldots$ bits |
| $1/(t+49)$ | $49/(t+49)$ | Diverges logarithmically, zero average rate gap |
| $24/[(t+24)(t+47)]$ | $(t+48)/[2(t+24)]$ | Grows with average gap $c/2=0.114901\ldots$ bits per tick |

The first row recovers the original net lead of 8.260284 bits at $C=3$. In the middle row both gate probabilities tend to one half, yet the accumulated difference beats every finite head start. In the last row half the initial bias survives indefinitely. The chance to flip remains positive at every finite tick, but the sum of the flip probabilities is finite. This is a physical assumption about persistence.

## Can the middle result survive a fixed law?

Yes, in a countable model. Draw a common material parameter $K$ at launch with probability $2^{-k}$ for $k=1,2,\ldots$, independently of the launch bits. Record it in both arms. It contributes two bits in each. Keep $r_k=2^{-k}/25$ fixed forever in material $k$. Each particular material forgets its initial gate bias geometrically and has a finite gain. The joint record has gross gain

$$
G(n)=c\sum_{k\ge1}2^{-k}\sum_{t=1}^{n}(1-r_k)^t .
$$

Every finite horizon has $G(n)\le cn$. For any $m$, the first $m$ terms alone tend to $c\sum_{k=1}^m(25-2^{-k})$. These lower bounds grow without limit. Meanwhile the gain per tick tends to zero. Each finite prefix decays to zero and the remaining tail is at most $c\,2^{-m}$. Its time average therefore vanishes as well.

This is a result for the joint probability law. No fixed material beats every head start on its own. A finite cutoff on $K$ restores a finite ceiling. The construction trades a changing schedule for an unbounded range of possible relaxation times. The parameter is drawn after the common starting point. A known, fixed parameter in the initial state would select just one material.

## Physical scope

The calculation is exact for the recorded path. The last two schedules stipulate how the kinetics change with time. They do not derive a clock, a barrier or a source of work. A physical comparison must count the apparatus under the same law for both options. If $X$ is the visible history and $Z$ the other distinctions, the relevant difference is

$$
D_{\rm all}(n)=D_X(n)+H_A(Z\mid X)-H_B(Z\mid X).
$$

A visible rate gap $\delta>0$ survives any adverse correction growing sublinearly in time. A logarithmic gain can be erased by a logarithmic correction. In either case the proof concerns one declared thermal competitor and one record rule. It does not establish a ranking against every thermal design.

[Numerical check](verify.py) independently propagates the eight-state distributions and checks both launch costs against all three formulas. Only the proofs establish the limits.
