# Appendix C: What can a replacement guarantee?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument-v52/c-delivery.html)

> Walkthrough of Book I v5.2 Appendix C (Delivery): exact calendar reserve, bulk shortfall theorem, interval-overlap converter, repayment with an interest-free advance, and adaptive follow-up questions.

This page walks through [Book I v5.2, Appendix C §C.1](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c1-a-calendar-of-fair-draws) to C.5 (Book I v5.2, drafted by Astra 6.3, an AI system, 15 December 2026). Appendix C supplies the formal proofs for [Chapter 7: What greater lushness can buy](07-replacement.md). The results in C.1 to C.4 and the specimen test in C.5 are **proved in a model**. The general rule for follow-up requests in C.5 is only stated here; its proof is in research note 53. Notes 52 and 53 are unpublished and by Astra 6.3, an AI system. An independent review of v5.2 (Claude, 15 December 2026) points out that the appendix rests on standard work on [random number generation](../web/outside/random-number-generation.md): Knuth and Yao (1976) on binary-tree sampling, and Han and Hoshi (1997) on the interval algorithm. Reference [12] of v5.2 does not cite it.

## C.1 A calendar of fair draws

**In words.** When both supply and promised service are independent fair binary answers on a finite calendar, a fixed upfront reserve of independent fair bits meets every deadline if and only if reserve plus cumulative arrivals never falls below cumulative obligations. The minimum reserve is the peak shortfall, and net stock left at the end (after returning the advance) is total arrivals minus total obligations ([Book I v5.2, Appendix C §C.1](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c1-a-calendar-of-fair-draws)).

**Formally.** With $a(t)$ fair bits arrived and $b(t)$ owed by date $t \in \{0, \dots, T\}$ ($a(0) = b(0) = 0$), a reserve $r$ suffices iff $r + a(t) \ge b(t)$ for all $t$:

$$\text{Least reserve} = \max_{0 \le t \le T}[b(t) - a(t)], \qquad \text{Final balance} = a(T) - b(T).$$

**Proof idea.** Necessity is counting: delivering $b(t)$ independent fair bits requires $2^{b(t)}$ distinguishable inputs by date $t$, forcing $r + a(t) \ge b(t)$. Sufficiency stores arriving bits and issues each once ([Book I v5.2, Appendix C §C.1](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c1-a-calendar-of-fair-draws)).

**Conditions.** Independent fair draws; finite calendar; free lossless storage; zero conversion time.

**Used in.** [Chapter 7](07-replacement.md) ([Book I v5.2, ch. 7 §7.2](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#72-how-much-to-borrow)) and [Two laboratories](../examples/two-laboratories.md) ($a(t) = 3\max(0, t - 4)$, $b(t) = 2t$, peak shortfall $8$ at $t = 4$, balance $12$ at $t = 24$).

## C.2 A contract for arbitrary finite signals

**In words.** For arbitrary correlated finite processes $X$ (supply) and $Y$ (promised service) on $T$ dates, serving $n$ independent copies together with a causal converter requires expected extra binary draws $C(n)$ trapped between $nD$ and $nD + K\sqrt{n} + 2T$, where $D$ is the peak prefix-entropy deficit. Per copy, $C(n)/n \to D$ ([Book I v5.2, Appendix C §C.2](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c2-a-contract-for-arbitrary-finite-signals)).

**Formally.** Let $D = \max_{0 \le t \le T}[H(Y, t) - H(X, t)]$, let $V(\cdot, t)$ be prefix-surprise variance on positive support, and set $K = \sqrt{\sum_t V(X, t)} + \sqrt{\sum_t V(Y, t)}$. Then

$$nD \le C(n) \le nD + K\sqrt{n} + 2T.$$

**Proof idea (lower bound).** Through date $t$, $n$ independent supply prefixes give $nH(X, t)$ bits, and each binary draw adds at most $1$ conditional bit. Because stopping is determined by prior answers, padding unused decision-tree branches with deterministic steps accounts for stopping entropy. Meeting $nH(Y, t)$ at every $t$ forces $C(n) \ge nD$ ([Book I v5.2, Appendix C §C.2](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c2-a-contract-for-arbitrary-finite-signals)). The upper bound follows in C.3.

**Conditions.** Finite alphabets and calendar $T$; known joint laws; $n$ independent batched copies; exact joint law at every deadline; free memory, computation, and time; extra binary draws whose odds can be set exactly, each costing $1$ operation regardless of bias; passive customer. A single copy is different: two supplies with equal entropy can still need outside draws to imitate each other ([Replacement and reserve](../web/result/2026-12-15-replacement-and-reserve.md)). Asked whether a supply that can do all of another's job in bulk is at least as good for a single choice that never repeats, the author answered: "Depends on the rules of that universe no?" (`chat, 2026-12-15`, H2).

**Used in.** [Chapter 7](07-replacement.md) ([Book I v5.2, ch. 7 §7.3](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#73-a-use-we-have-yet-to-invent)) and [Chapter 10](10-the-ethical-step.md) ([Book I v5.2, ch. 10 §10.5](https://omegacosmology.fyi/book-one-v52/10-is-greater-lushness-enough.html#105-the-step-the-book-defends)).

## C.3 A construction meeting every deadline

**In words.** Coupling the batched supply and target prefixes by overlapping subintervals at each date, then sampling each transition row with a prefix-free binary tree, delivers the exact joint law while keeping expected draws within $K\sqrt{n} + 2T$ of $nD$ ([Book I v5.2, Appendix C §C.3](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c3-a-construction-meeting-every-deadline)).

**Formally.** At each date, group histories by delivered prefix and partition that prefix's probability interval twice: into input pieces of length $u$ (joint probability of current supply prefix and prior delivery) and target output pieces of length $v$. Emit an output extension overlapping $u$ over length $w &gt; 0$ with probability $w/u$. With prefix surprises $a, b$ and conditional surprise $d$ (previous value $d'$, starting at $0$),

$$d = \max(d', b - a) + g, \qquad g = \log_2\!\left(\frac{\min(u, v)}{w}\right).$$

**Proof idea.** Conditional independence of future supply makes $u$ causal with surprise $a + d'$, and $w/u$ recovers exact target masses $v$. Charging each overlap's $\min(u, v)$ to whichever interval ends first charges every interval at most once; total length across both partitions is $2$, so $\mathbb{E}[2^g] \le 2$ and $\mathbb{E}[g] \le 1$ per date by Jensen's inequality, bounding $\mathbb{E}[d_T] \le \mathbb{E}[\max_t(b_t - a_t)] + T$. Sampling each row via dyadic intervals of length $2^{-\lceil \log_2(1/p)\rceil}$ takes at most $1$ draw past the row surprise $d - d'$, adding at most $T$ more. For $n$ independent copies, prefix-surprise variances scale by $n$, bounding $\mathbb{E}[\max_t(b_t - a_t)] \le nD + K\sqrt{n}$ ([Book I v5.2, Appendix C §C.3](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c3-a-construction-meeting-every-deadline)).

**Conditions.** Same as C.2; close to Han–Hoshi (1997) and Knuth–Yao (1976), uncited in v5.2.

**Used in.** Proves the upper bound of [Book I v5.2, Appendix C §C.2](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c2-a-contract-for-arbitrary-finite-signals) for [Chapter 7](07-replacement.md).

## C.4 Repayment

**In words.** Advancing $r$ fair bits per copy before date $1$ and returning $s$ independent fair bits per copy at date $T$ yields a limiting extra outside draw rate of $\max(0, D - r, s - r - \Delta)$. Choosing $r = D$ and $s = D + \Delta$ needs zero extra rate and nets $\Delta$ bits per copy ([Book I v5.2, Appendix C §C.4](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c4-repayment)).

**Formally.** With $\Delta = H(X, T) - H(Y, T)$, advancing $\lfloor nr \rfloor$ fair bits and repaying $\lfloor ns \rfloor$ fair bits, independent of the entire delivery, gives

$$\lim_{n\to\infty}\frac{C_{\text{extra}}(n)}{n} = \max(0,\, D - r,\, s - r - \Delta).$$

**Proof idea.** The advance shifts supply surprise up by $nr$ (cutting peak deficit to $D - r$), and final repayment raises final demand by $ns$ (final deficit $s - r - \Delta$). Applying the C.2 bound and dividing by $n$ sends $(K\sqrt{n} + 2T)/n \to 0$. No net return above $\Delta$ is possible at zero outside rate ([Book I v5.2, Appendix C §C.4](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c4-repayment)).

**Conditions.** Same as C.2, plus an **interest-free** advance. As v5.2 warns: "A real physical comparison must include the implementation of these switches, their time and their storage. The operation count alone cannot certify a net gain for the entire installation" ([Book I v5.2, Appendix C §C.4](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c4-repayment)).

**Used in.** [Chapter 7](07-replacement.md) ([Book I v5.2, ch. 7 §7.3](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#73-a-use-we-have-yet-to-invent)), [Two laboratories](../examples/two-laboratories.md), and the shift to physical costs in [Chapter 8](08-preparation.md).

## C.5 When the next request depends on the answer

**In words.** Allowing a customer to choose the second request after reading the first answer changes the contract, and the passive bound no longer covers it. In the specimen test, pre-booked second-morning tests have a vanishing mean shortfall per specimen (a mean of at most $\sqrt{n}/2$ for the whole batch), whereas adaptive selection forces a $1$-bit-per-specimen deficit at every $n$. General interactive contracts require backward induction over permitted requests ([Book I v5.2, Appendix C §C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer)).

**Formally.** For $n$ pre-booked tests, matches $J \sim \mathrm{Binomial}(n, 1/2)$ give pooled shortfall $\max(0, 2J - n)$ with

$$\mathbb{E}\bigl[\max(0, 2J - n)\bigr] \le \frac{\sqrt{n}}{2}, \qquad \frac{1}{n}\mathbb{E}\bigl[\max(0, 2J - n)\bigr] \to 0,$$

whereas adaptive matching sets $J = n$ and forces exact shortfall $n$ ($1$ bit per specimen).

**Proof idea.** By symmetry and $\mathrm{Var}(2J - n) = n$, $\mathbb{E}[\max(0, 2J - n)] = \frac{1}{2}\mathbb{E}|2J - n| \le \sqrt{n}/2$. Under adaptive selection every specimen demands $2$ fresh fair bits from $1$, proving necessity of $n$ extra bits. Generally, backward induction from each deadline maximizes (reply entropy $-$ fresh private supply entropy $+$ expected remaining requirement) over permitted requests, deducts available independent supply, and takes the peak positive shortfall; the uniform interactive construction is deferred to note 53 ([Book I v5.2, Appendix C §C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer)).

**Conditions.** Finite independent supply conditions; contract scope is physical: "A field measurement, a delivery of water and a message describing the delivery can have the same distribution and answer three quite different contracts" ([Book I v5.2, Appendix C §C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer)). Asked whether two courses with equal [lushness](../web/concept/lushness.md) are always equal in value, even if only one has an ability nobody will use, the author replied: "If a universe never allows a choice to be utilized, was it really a choice?" (`chat, 2026-12-15`, H3).

**Used in.** [Chapter 7](07-replacement.md) ([Book I v5.2, ch. 7 §7.4](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#74-the-second-question)) and [The second question](../examples/the-second-question.md).

## Read more

- [Chapter 7: What greater lushness can buy](07-replacement.md) · [Two laboratories](../examples/two-laboratories.md) · [The second question](../examples/the-second-question.md) · [Appendix D: Production](d-production.md)
