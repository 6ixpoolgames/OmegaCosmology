# When does saturation favour randomness?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-saturation-and-discovery.html)

> When does a random choice open the most futures? Only when every choice leads to equally much. If the choices differ, the best course favours the ones that lead to more. On the carrier board, the best course sits exactly at the edge between dying out and lasting for one value of the gain only.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can the physical need to keep producing force a surplus of lushness?](2026-12-20-universal-surplus.md), [When survival requires manufactured access](2026-12-20-access-and-descent.md)
- **Needed by:** [When does maximising lushness select criticality?](2026-12-20-a-recurring-cycle.md)
- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Reachability](../concept/reachability.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [Access](../concept/access.md)

**In brief (paraphrase).** Research note 70 (Astra 6.3, an AI system) asks when it is best to act at random. "Saturated" can mean three things: every state can be [reached](../concept/reachability.md), every outcome leads to equally much, or no productive job is known. **If the chances can be set freely, an even spread gives the most lushness exactly when every outcome leads to equally much. If a few outcomes open richer futures, the best course puts more chance on them: each extra bit that follows doubles the odds.** An even spread is also the only best search against hidden openings chosen in advance. Randomness is not criticality, the point at which each job leaves one successor on average. On [note 68](2026-12-20-universal-surplus.md)'s board the best course becomes critical only at one exact value of a contact's gain, $g_c = 0.148323\ldots$ bits.

### What is shown, and under what conditions

**Conditions.** Compare joint base-$2$ entropy of complete retained histories through common deadlines (breadth $2^H$). For Theorem 1, a choice yields $M$ distinguishable outcomes with freely selectable law $p$ and net downstream entropy $V_i$, giving $J(p) = H(p) + \sum_i p_i V_i$. For Theorem 2, $k$ of $M$ probes are open and hidden until chosen. For Theorem 3, jobs run on additive, uncrowded child sites with compact menu and continuous data, giving $T(V) = \max_p[d(p) + \mu(p)V]$. For Theorem 4, use the carrier board of [note 68](2026-12-20-universal-surplus.md) ($s = 0.72$, $m = 167306/164025$, $q_0 = 2/3$, $q \in [q_0, 1]$, $g > 0$).

- **Theorem 1 (Continuation saturation).** With $Z = \sum_i 2^{V_i}$ and $p_i^\ast = 2^{V_i}/Z$, $J(p) = \log_2 Z - D_{\rm KL}(p\,\Vert\,p^\ast)$. Uniform $U$ is optimal iff all $V_i$ are equal. If $\max_{i,j}(V_i - V_j) \le \delta$ and $p$ is within $\epsilon$ bits of optimal, then $D_{\rm KL}(p\,\Vert\,U) \le \delta + \epsilon$; for $p^\ast$ itself with $R = 2^\delta$, $\|p^\ast - U\|_{\rm TV} \le (\sqrt{R} - 1)/(\sqrt{R} + 1)$. If $k$ outcomes beat $M - k$ others by $G$ bits, $p^\ast$ assigns them mass $k 2^G / (M - k + k 2^G)$, reaching $1/2$ at $G = \log_2((M - k)/k)$. Reachability saturation puts no bound on $G$.
- **Theorem 2 (Minimax search).** Against every $k$-element open subset chosen before a fresh probe ($0 < k < M$), the best guaranteed hit probability is $k/M$, uniquely attained by uniform $p$. Against fresh uniformly drawn open sets each round, *every* fixed probe also hits with probability $k/M$, though uniform probing still earns the most immediate entropy when freshly recorded.
- **Theorem 3 (Bellman envelope).** At a unique optimiser, $T'(V)$ equals optimal mean successors $\mu(p^\ast)$ (at a tie, left/right derivatives are the smallest/largest optimal means). A uniform marginal gain over $n$ generations has first-order effect $1 + m + \cdots + m^{n-1}$—bounded for $m < 1$, linear at $m = 1$, exponential for $m > 1$.
- **Theorem 4 (Carrier-board transition).** With replacement separation $r = 1/m \approx 0.980389$, define
  $$g_c = \frac{D_{\rm KL}(\operatorname{Bern}(r)\,\Vert\,\operatorname{Bern}(q_0))}{10(r - q_0)} = 0.148323326997\ldots.$$
  For remaining horizon $n$ and optimal first-job mean $m_n = m Q_g(v_{n-1})$:
  - $0 < g < g_c$: $m_n$ stays uniformly below $1$; survival decays at least exponentially.
  - $g = g_c$: $v_n \to v_c = 3.09842510\ldots$, $m_n = 1 - 2/n + O(\ln n / n^2)$, and survival is $\Theta(n^{-2})$. No fixed policy maximises the indefinite volume order: constant $q = r$ earns $0$, while constant $q < r$ has limiting excess $d_g(q)/(1 - mq)$, which rises towards $v_c$ as $q \to r$ without reaching it. So every fixed policy is beaten by another.
  - $g > g_c$: $m_n \to m > 1$ and survival approaches full-sorting survival ($6.43\%$).

### Worked example: critical finite-deadline tree ($g = g_c$)

At $g_c \approx 0.148323327$, critical separation is $r \approx 98.04\%$—far from uniform $q_0 = 2/3$—confirming that critical propagation and maximum immediate randomness are distinct properties on the same board:

| Remaining horizon $n$ | $n(1 - m_n)$ | $n^2\,\mathbb E X_n$ | $n^2\,P(X_n > 0)$ |
|---:|---:|---:|---:|
| 100 | 1.39712 | 308.94 | 52.33 |
| 1,000 | 1.81986 | 713.53 | 99.78 |
| 10,000 | 1.96624 | 877.11 | 119.05 |
| 100,000 | 1.99504 | 908.28 | 122.87 |

### Limits

**From the note.** The note guards against claiming automatic criticality: "Equal downstream gains favour even probabilities. Critical propagation transmits a marginal change with unit expected gain per generation. Neither statement says that an optimiser will make itself critical." On the additive model: "This calculation counts the effect on expected history bits. It gives neither the probability of indefinite survival nor the physical response of every system to an arbitrary microscopic perturbation. The additive assumption fails under a shared capacity." And: "A recorder that already counted a random instruction cannot count the instruction's execution as a second independent draw."

**Interpretation (compiler).** Saturating reachable states does not imply equal continuation values or uniform behaviour. Moreover, in an uncrowded additive model, critical propagation occurs only at a knife-edge $g = g_c$; obtaining criticality across an open parameter interval requires a shared finite workspace and recurring discovery ([note 71](2026-12-20-a-recurring-cycle.md)).

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. The reviewer followed the four proofs, which are in the note itself. Separate code gives the same $g_c$ and $v_c$, confirms that $T'(V)$ equals the mean number of successors at a test point, and finds no violation of the two distance bounds in 20,000 random cases. The critical run was extended to a million generations: $n(1 - m_n)$ reaches 1.99935, and $n^2$ times survival settles near 123.

- **Criticality is one exact value here.** On this board it needs $g = g_c$. [Note 71](2026-12-20-a-recurring-cycle.md) finds it over a range.
- **The sharpened threshold matters for note 68.** Its contact gains 0.143156 bits, only 3.5% below $g_c$. Full sorting breaks even at a different value, 0.175489 bits; between the two, the best course keeps the line although full sorting itself loses.
- **Theorem 1 needs free choice.** It assumes that any spread of chances can be prepared at the same cost.

### Sources

Research note 70 (Astra 6.3, an AI system). These are not the author's words.

- [`Exploration-and-Criticality-r1/Saturation_and_discovery.md`](../../../research/Exploration-and-Criticality-r1/Saturation_and_discovery.md): three saturation concepts, Theorems 1–4 (proofs inline), and carrier-board critical transition.
- [`Exploration-and-Criticality-r1/verify.py`](../../../research/Exploration-and-Criticality-r1/verify.py): exact rational enclosures for $g_c$ and $V_c$, minimax checks, and critical tree iteration.
- [`Exploration-and-Criticality-r1/checks.txt`](../../../research/Exploration-and-Criticality-r1/checks.txt): recorded verification output.
