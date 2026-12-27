# What would it take to do the other workshop's job?

*Omega Cosmology · research note 52 · 15 December 2026 · Book I §§3.5, 8.5, 9.1–9.5 and 13.1–13.2*

**The largest shortfall in a lushness profile is the least outside supply of binary choices needed to reproduce a rival's entire sequence of signals on time, per copy in large batches. If a reserve can be advanced and repaid, the best net balance is the difference in final log lushness.** Both statements have exact finite versions for workshops producing fixed numbers of independent fair choices each shift. For general finite laws the output law is exact at every batch size. The optimal cost per copy has a limit.

There is a reason to care about the entire sequence. The customer may decide what to do with the first message before the second arrives. The supplier can undertake to meet every such use of its signals without knowing which use will matter. This is a positive result about the case for breadth under value uncertainty.

The contract concerns signals whose uses pass through the specified interface. Producing a message with the law of a harvest does not grow wheat. Whether all the value still at stake admits this kind of substitution is the remaining ethical question.

Manuscript passage · [Proof checks](verify.py) · [Recorded output](checks.txt)

## 1. An exact case already in the manuscript

In Chapter 9 the old workshop resolves two independent fair binary decisions per shift. The replacement is out of service for four shifts and resolves three each shift thereafter. Give a customer the right to receive the old workshop's entire sequence of instructions at the original times. Suppose the equipment, staff, communications and storage required to route instructions are already provided on equal terms.

| Last shift | Replacement supplies | Customer requires | Advance needed | Left after delivery | Balance after deducting advance |
|---:|---:|---:|---:|---:|---:|
| 4 | 0 | 8 | 8 | 0 | −8 |
| 10 | 18 | 20 | 8 | 6 | −2 |
| 12 | 24 | 24 | 8 | 8 | 0 |
| 24 | 60 | 48 | 8 | 20 | +12 |

Eight independent answers are indispensable by the end of the fourth shift. After that, send the customer two of each shift's three new answers and put the third aside. At shift twelve the reserve can be restored in full. At shift twenty-four there are twelve more independent answers than the installation borrowed. The returned answers are independent of the entire shipment. They need not be the original answers.

For arbitrary fixed schedules, write $a_t,b_t$ for cumulative fair binary supplies and deliveries. Include $a_0=b_0=0$. An advance $r$ works precisely when $r+a_t\ge b_t$ at every date. Necessity follows by counting the $2^{b_t}$ strings owed. Sufficiency follows by storing unused answers and issuing each once. Thus

$$
r_{\min}=\max_t(b_t-a_t),\qquad
(\text{stock left at }T)-r=a_T-b_T .
$$

Here every number is exact for one workshop. No appeal to average returns is needed. A period without the reserve can still cost the entire contract.

## 2. A test that does not mention entropy

Fix a finite calendar $1,\dots,T$. At each date the supplier $X$ releases a finite record. A rival $Y$ offers a different sequence, possibly with arbitrary dependencies across dates. The laws of each process are fixed under the respective policies, from the common preparation. Use a blank symbol for no delivery. Neither process receives feedback from customers. The required output of a replacement is the **joint law** of the rival's sequence, released in order.

A converter has access to the supplier's record so far, its own previous decisions and outputs, a deterministic memory and a supply of binary switches. Each use of a switch delivers a new binary answer at a prearranged probability conditional on what is then available. Charge **one operation** even for a heavily biased switch. The converter may route, store and copy what it knows. It cannot inspect a future input or use an uncharged private random tape. It has no pre-existing signal correlated with the source. The calculations assume enough time, storage and circuitry between dates and known laws. A later section prices what this convention leaves out.

Use $n$ independent copies of the supplier in parallel and require $n$ independent copies of the rival's entire law. Cross-copy processing is allowed. The converter may depend on the laws and batch size. It must supply the same service to every customer.

The customer may use any available sequence of signals to control later actions, may change the intended use between dates and may have private randomness independent of the supply. Once the joint law is right, induction over actions gives the same law of the customer's entire subsequent exchange. No distribution over purposes is needed. Conversely, a customer who stores every message as it arrives can check the whole delivery law. Matching only the one-date marginals would let a single repeated answer stand in for two independent ones.

One can require the records jointly with a common public condition supplied at the start. Keep its realised value and match the conditional law given it. This matters whenever the customer can check the answer against something else. See §7.

Define $C_n(X\to Y)$ as the infimum of the expected number of outside binary operations used for the whole batch, over finite causal converters satisfying the exact contract. This is an operational question. We have assigned no ethical prices to individual histories, no ratio to a probability split and no number to an unused policy.

## 3. The replacement theorem

Write $X^t$ for the prefix through date $t$, $H_X(t)=H(X^t)$ for its entropy in bits and $H_X(0)=0$. Define

$$
D(X\to Y)=\max_{0\le t\le T}\big[H_Y(t)-H_X(t)\big].
$$

Let $V_X(t)$ be the variance of $-\log_2 P(X^t)$ under its own law on the positive support. Define $V_Y(t)$ in the same way and put $K=\sqrt{\sum_t V_X(t)}+\sqrt{\sum_t V_Y(t)}$.

**Theorem.** For every positive integer $n$,

$$
nD\ \le\ C_n(X\to Y)\ \le\ nD+\sqrt n\,K+2T .
\tag{1}
$$

Consequently $C_n/n\to D$. This is a limit in the number of independent trials of a fixed finite problem. It presumes no infinite physical future. Even the upper bound produces the exact requested law on every finite trial, including rare histories.

Two conclusions follow before granting any loan.

* The supplier can replace the rival at every deadline with vanishing additional operations **per copy** precisely when its profile is everywhere at least as high. The same criterion covers every contract the rival can in turn meet, by transitivity of the prefix inequalities.
* Mutual replacement on those terms is equivalent to equality of the complete profiles. In particular $H_X(t)$ is the greatest rate of independent fair binary instructions the supplier can deliver by date $t$ with no positive rate of outside help. To see this, specify a single delivery of $\lfloor nr\rfloor$ fair bits at $t$ for the whole batch. The proof below applies to this target directly, with zero variance of the log probabilities of its prefixes.

This gives the whole profile an operational interpretation using the same family of tasks for every proposed supplier.

## 4. Proof

### The lower bound

By date $t$ the converter has the $n$ source prefixes. Every additional binary operation contributes at most one bit conditional on the prefixes and previous answers. Whether a step is taken and when it stops are determined by available information. Padding a stopped decision tree with deterministic steps and applying the chain rule gives

$$
nH_Y(t)\le nH_X(t)+\mathbb E[N_t],
$$

where $N_t$ is the number of outside operations through $t$. This counts the uncertainty of the length of a variable transcript too. Take the largest deficit.

### The construction

For now absorb the batch size into the names of the source and target. They may be any two finite laws on this calendar. Construct a joint law by moving forward through the dates.

At date $t$, group cases by the target prefix $b^-$ already delivered. Within a group use a line of length $P_Y(b^-)$. Partition that same line twice.

1. The input intervals have lengths $P(X^t=a,Y^{t-1}=b^-)$. Compute these from the preceding joint law and the source's own next-step probabilities given its past. No draw beyond date $t$ is used.
2. The output intervals have lengths $P_Y(Y^t=b)$, one for each extension $b$ of $b^-$.

Both partitions fill the line. Fix any deterministic ordering of each. An overlap of length $w>0$ between an input interval of length $u$ and an output interval of length $v$ receives joint mass $w$. On the actual input row, issue the corresponding extension with probability $w/u$. If the row lies inside a single output interval no new decision is needed.

The intervals are an arithmetic construction. No random real number is drawn. The switch probabilities depend on the observed row and previous deliveries only. Summing lengths across each row preserves the law of the inputs and the already issued messages. Summing down each column gives exactly the specified next target prefix. This proves causality and correctness at every date.

### What a cut costs

On the realised path let

$$
a_t=-\log_2 P_X(X^t),\qquad b_t=-\log_2 P_Y(Y^t),\qquad
d_t=-\log_2 P(Y^t\mid X^t).
$$

The last expression is evaluated under the constructed joint law, with $d_0=0$. The input interval has length $u=2^{-a_t-d_{t-1}}$. This uses causality. Given its own past, the next source symbol is independent of the converter's earlier deliveries. The output interval has length $v=2^{-b_t}$. Set $g_t=\log_2(\min(u,v)/w)$. The joint mass of the two prefixes is $w$, so

$$
d_t=\max\{d_{t-1}, b_t-a_t\}+g_t . \tag{2}
$$

The expected extra term costs at most one bit per date **for the entire batch**. For each overlap, charge $\min(u,v)$ to the interval that ends first. At a shared endpoint select either one. Each interval is charged at most once and by at most its own length. Over all groups the two partitions have total length two. Hence

$$
\mathbb E\,2^{g_t}=\sum_{\text{overlaps}}\min(u,v)\le2,\qquad \mathbb E g_t\le1 .
$$

The second inequality follows by concavity of the logarithm. Iterating (2) gives

$$
\mathbb E d_T\le \mathbb E\max_{0\le t\le T}(b_t-a_t)+T. \tag{3}
$$

### Paying in actual binary operations

In a row with extension probabilities $p_j=w_j/u$, give extension $j$ a binary word of length $\ell_j=\lceil-\log_2 p_j\rceil$. A certain extension needs no word. The words can be chosen with none a prefix of another. Indeed $\sum_j 2^{-\ell_j}\le1$, so place intervals of those dyadic lengths in descending size order starting at zero. Each starts at a multiple of its length and specifies such a word.

At a fork choose a child according to the total probabilities of all words below it divided by the total below its parent. This executes the exact row with at most $\ell_j$ binary operations on outcome $j$. It requires adjustable binary probabilities. A rare event has no claim to a free switch.

Along a realised path $-\log_2(w/u)=d_t-d_{t-1}$. Thus the entire implementation uses at most $d_T+T$ additional binary operations on that path. Together with (3) this gives at most $\mathbb E\max_t(b_t-a_t)+2T$ in expectation.

### From one batch to the rate

For $n$ independent copies, $a_t$ has mean $nH_X(t)$ and variance $nV_X(t)$. The respective expressions for $b_t$ use $Y$. The construction need not make the two sides independent of one another. Bound the expectation of the maximum absolute deviation of each sequence by the square root of the sum of its variances, using the Euclidean norm and then concavity of the square root. This gives

$$
\mathbb E\max_t(b_t-a_t)\le nD+\sqrt n\,K.
$$

This proves (1). $\square$

## 5. What final volume buys

Let a supplier receive $\lfloor nr\rfloor$ independent fair binary answers before the first delivery. At the end require $\lfloor ns\rfloor$ fair binary answers independent of one another and of the entire target delivery. The reserve is for use once. The new answers may depend on the source or even include unused reserve answers. They must be available to the next user without duplicating any part of the delivery.

Apply (1) with the advance added to the first source record and the final stock added to the last target record. These uniform records shift surprises by constants, so the same finite estimate applies with at most two operations of rounding. Write $\Delta=H_X(T)-H_Y(T)$. The limiting rate of outside operations **in addition to the advance** is

$$
\max\{0,\ D(X\to Y)-r,\ s-r-\Delta\}. \tag{4}
$$

The last two terms impose the requirements at the intermediate dates and at final settlement. In particular the maximum net return $s-r$ with no positive rate of further operations is exactly $\Delta$. Choose $r=D$ and $s=D+\Delta$, which is nonnegative by definition of $D$. The lower bound at the last date forbids a larger return.

**Replacement with repayment is possible precisely when the supplier has at least the rival's final log lushness.** A strict advantage is exactly the rate of independent fair answers the supplier can deliver on top of the whole contract while restoring the borrowed stock. If the sign is negative the deficit must be paid. This compares the resources required by two services without giving either policy a free reserve in the original decision.

The profile and the volume now answer separate questions in the same experiment.

| Terms of comparison | Necessary and sufficient condition in the limit |
|---|---|
| Replace without a positive rate of outside help at any date | $H_X(t)\ge H_Y(t)$ at every date |
| Replace with an advance of rate $r$ that can be spent | $r\ge D$ |
| Replace, repay and leave $b\ge0$ extra fair answers per copy | $r\ge D$ and $\Delta\ge b$ |
| Replace in both directions with no advance and vanishing cost per copy | Identical profiles |
| Replace in both directions with a sufficient repayable advance and vanishing further cost per copy | Equal final volume |

A real loan can tie up another workshop, consume fuel or be unavailable. The opportunity cost and the means of moving the reserve belong in the original comparison. Applying (4) to a contract with interest-free repayment asserts the stipulated terms of that contract. No credit market has been supplied to the universe.

### Can a fixed stock be enough?

For an exact finite law a store of fair binary answers alone may never suffice. For instance a finite number of fair draws cannot give a probability of one third by a deterministic rule. There is a second, independent reading of the threshold $D$ that avoids adjustable switches if we permit a small **explicit** error in the delivered law.

Give the converter a fixed stock of $\lfloor nr\rfloor$ fair binary answers and no other random input. Measure error by the maximum difference in probability of any event in the complete target transcript. For $r>D$ the best error tends to zero. For $r<D$ it tends to one. No assertion about the boundary is required.

**Proof for $r>D$.** Include the stock in the input and use the preceding exact construction as a comparison. Choose $\epsilon>0$ with $r>D+2\epsilon$. At a given date, except on events whose probabilities tend to zero, an input prefix has probability at most $2^{-n(H_X(t)-\epsilon)-\lfloor nr\rfloor}$ and an output prefix has probability at least $2^{-n(H_Y(t)+\epsilon)}$. This follows from the variance bound for sums of independent log probabilities. There are at most $2^{n(H_Y(t)+\epsilon)}$ such output intervals over all groups.

In the exact construction, an input row requiring a choice and intersecting such an output interval must meet one of its two endpoints. At most two split rows per output interval have positive overlap with it. Each typical row is no larger than its unconditional input prefix mass, including the advance. Thus the probability of a split at this date is bounded by the two exceptional probabilities plus

$$
2\cdot 2^{n(H_Y(t)-H_X(t)+2\epsilon)-\lfloor nr\rfloor}.
$$

Sum over the fixed number of dates. Replace each split by a fixed permissible continuation. Couple the two converters until their first split. Their laws differ on any event by at most the probability of ever encountering a split, which tends to zero.

**Proof for $r<D$.** Choose a date with $H_Y(t)>H_X(t)+r+2\epsilon$. A set of probability tending to one of the source prefixes together with the reserve has at most $2^{n(H_X(t)+\epsilon)+\lfloor nr\rfloor}$ possibilities. Their deterministic image has no more. In the target law each typical prefix has probability at most $2^{-n(H_Y(t)-\epsilon)}$, with exceptional total mass tending to zero. The image therefore has target probability tending to zero. It has probability tending to one under the proposed supplier. $\square$

The exact result (1) has no discarded events. This fixed-stock version is useful when preinstalled capacity matters more than average use. It is a separate contract.

## 6. A tie for which the finite cost is known exactly

At a single deadline compare four equiprobable signals $X$ with five signals $Y$ of probabilities $(1/2,1/8,1/8,1/8,1/8)$. Each law has entropy two. A single copy of either source nevertheless needs **half an outside binary operation on average** to reproduce the other exactly.

For $n$ copies let $J$ count how often a low-probability $Y$ signal occurs. Then $J$ has the binomial law with parameters $n,1/2$. The surprise of the $Y$ string is $n+2J$ and that of every $X$ string is $2n$. In either direction the exact minimum mean number of calls is

$$
C_n=\mathbb E[(2J-n)_+]=\tfrac12\mathbb E\,|2J-n|\le \tfrac12\sqrt n.
$$

For the lower bound, for every joint law the joint atom is no larger than either marginal atom. Thus the conditional surprise of an output given an input is at least the positive part of the output surprise minus the input surprise. Its expectation is a lower bound on binary calls by the chain rule. The two directions give equal bounds by symmetry. For attainment, order the intervals by descending size. All lengths are inverse powers of two, and both partitions are aligned dyadic intervals. Each positive intersection is the smaller interval. When an input interval requires a split the relative output masses are inverse powers of two. A fair binary tree realises the exact conditional surprise as the word length. No rounding is needed.

| Copies | Minimum calls per batch | Calls per copy |
|---:|---:|---:|
| 1 | 0.5000 | 0.5000 |
| 4 | 0.7500 | 0.1875 |
| 100 | 3.9795 | 0.0398 |
| 1,000 | 12.6125 | 0.0126 |

A tie therefore has a substantive interpretation for this contract. Neither side has a positive sustained rate of independent choices to spare after replacing the other. The single exchange may still cost something. The batch argument does not turn a unique life, a single seed or a solitary universe into repeated trials.

## 7. What the customer can rely on

**A condition shared with the customer.** Suppose $Z$ is revealed at the start of each trial under the same law and must be preserved. Group all the initial lines by that value and execute the proof within each group. The interval lengths are joint prefix probabilities including $Z$. The common factor $P(Z)$ cancels from the difference of surprises. For independent copies of the joint experiment the result uses $H(X^t\mid Z)$ and $H(Y^t\mid Z)$, with the variance bound calculated from conditional surprises. Equivalently take $Z$ as a common first delivery with the identity coupling at that date.

A predicted flood signal with the right marginal frequency is of little use to somebody testing it against an actual river. If the state of the river is the common input and the true signal depends on it, the conditional law must be reproduced as well. The theorem allows only the inputs available on time. A future fact inaccessible to the converter cannot be inserted as an initial condition. If the customer can experiment on the source, influence its next output or draw on a correlated exterior omitted here, one passive transcript law does not specify the service.

**The price of the converter.** The count charges all outside binary decisions. It assumes deterministic processing, wiring, storage, timing and routing capacity are supplied under the service contract. A table implementing the proof can be extremely large. It establishes neither an efficient algorithm nor an apparatus with negligible thermodynamic cost. The originals and internal decisions can all remain recorded. A fair answer delivered to a customer and a copy held inside the device count once in the whole history. Nothing here turns deterministic processing into an additional entropy source.

**Which time limit?** The calendar is finite, the batch size varies and the probability laws are known. Any fixed finite horizon of a larger process may be tested this way. Exchanging a limit in the horizon with the batch limit requires further conditions. An indefinite comparison with an unbounded temporary deficit need never admit a fixed advance.

## 8. A positive argument for Chapter 13

The second foundation gives a reason to keep open means that future participants can use, including uses their predecessors never conceived. The substrate argument asks which differences those uses might require. The present result connects the finite count to the volume comparison by a test in which **one and the same arrangement** works for every downstream use of a specified service. It never chooses a probability distribution over the things people might want.

Here is the additional ethical judgement in a form a reader can assess before seeing the calculation.

> Where everything at stake in two supplies passes through the service they deliver, give at least equal standing to a supply that can honour every undertaking of the other on the agreed terms. Prefer it strictly if it can also support an additional independently usable line of work at a positive rate without displacing any undertaking.

For this statement, the agreed terms are exact joint delivery on the calendar, a common provision for conversion, repayment of the advance in independent answers and comparison of the sustained cost per copy. There must actually be a use open to the independent surplus. There is no particular beneficiary or content prescribed for it. These terms make explicit where Chapter 13's concern for continuing a consequential relation enters the argument. The strict part of the judgement is stronger than a weak preference for inclusion.

**Corollary.** On this service domain, any transitive preference accepting the quoted judgement orders supplies exactly by final log lushness, including every equality. For $\Delta>0$, (4) allows the supplier to honour the old contract and to furnish any fixed positive rate less than $\Delta$ of independent fair answers beyond repayment. For $\Delta=0$ it gives weak preference in both directions. For $\Delta<0$ interchange the suppliers. Without a repayable advance the weak conclusion applies under dominance at every deadline, and mutual substitution characterises equality of profiles. No numerical trade between ethical goods is an input to the argument.

This gives §13.2 a larger class of positive cases than literal containment. The two original histories need have no natural identification and can have unequal numbers of alternatives. A calendar full of competing demands can still admit a single replacement serving all of them. [Note 7](../Neutrality-r1/Neutrality.md) asked whether relocating equal opportunities changes the ranking. This argument starts from what a supplier can actually deliver when the purposes are left open.

The remaining inference in Book I is precise. An occurrence can matter through what can be done with its record, through its role in causing the outcome or through what it was for the participant to undergo it. A supplier of answers can replace the first service. A claim about either of the others has to establish that the relevant physical role was carried too. Reading a transcript of a saved harvest is insufficient. This argument gives a reason to defend the thesis and states the reach of that reason. It leaves the universal claim in §13.1 as the book's thesis.

## Verification

[Standard-library code](verify.py) · [Recorded checks](checks.txt). The checks verify rational interval masses, the exact binary switch trees, preservation of both laws, the pathwise recursion (2), the bound on the sum of overlap charges and the finite bounds. They cover 3,136 ordered two-date law pairs, 441 experiments with explicit advances and returns, 6,561 pairs of fixed schedules, the manuscript workshop and the equal-entropy example. Bounds involving logarithms use floating point. Probability arithmetic in the converters is rational. The general theorem and its limits follow from the proof above.
