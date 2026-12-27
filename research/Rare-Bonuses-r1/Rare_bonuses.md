# How much can the placement of an opportunity be worth?

*Omega Cosmology · research note 10 · 13 December 2026*

**A strict preference between equal-chance placements has a surprising cost.** Under the conditions below, the same rule must sometimes prefer an extra opportunity offered on an exponentially rare event to a guaranteed supply at a fixed positive rate. The rare offer is capped at one extra draw per trial. Its chances can be made as small as we please.

This gives a route to the neutrality test that leaves the sealed room in the account. It asks how much an allocation can be worth in repeated comparisons. It requires no choice of entropy, expected utility or weights for future goods.

## 1. An example before the proof

A fair switch selects left or right. A device on the right already supplies a fresh fair binary draw. Choose where to install a second device. A puts it on the left, B on the right. Both devices operate independently when triggered. All outcomes are retained. There are no further effects.

Consider the anonymous rule $D=1/\sum_i p_i^2$ on complete histories. A gives four equal outcomes. B gives one outcome of probability $1/2$ and four of probability $1/8$. The scores are $4$ and $16/5$. The rule prefers A, which leaves neither side empty.

Now start with **the same 2,940 independent copies of B** under both proposals. The only difference is which extra draws are supplied after the switches.

| Proposal | Extra fair binary draws | Probability of receiving them |
|---|---:|---:|
| Steady | 420 | 1 |
| Bonus | 2,940 if more than 1,680 switches land left | about $3.697\times10^{-15}$ |

The same rule prefers Bonus. Its score for Bonus exceeds its score for Steady by a factor greater than $2^{155}$. No outcome was discarded. The bonus trigger is read directly from the common record.

There is an intelligible reason for this verdict. The rare offer goes to histories with unusually few opportunities. In the sum of squared probabilities the left side of B contributes $1/4$, while the entire right side contributes $1/16$. Normalising these contributions gives the left side weight $4/5$. A region exceptionally rare under the physical law is typical under this weighting. Supplying extra distinctions there has an enormous effect on the score.

For a direct calculation, put $u(p)=\sum_{j=1681}^{2940}\binom{2940}{j}p^j(1-p)^{2940-j}$. The physical probability is $u(1/2)$. Splitting an outcome into $2^d$ equally probable parts divides its contribution to the squared sum by $2^d$. Hence

$$
\frac{D_{\rm Bonus}}{D_{\rm Steady}}
=\frac{2^{-420}}{1-u(4/5)+2^{-2940}u(4/5)}.
$$

The question is whether this consequence of favouring the poorer allocation is peculiar to the formula. The following proof works for either direction of preference and uses no formula for the ranking.

## 2. Domain and assumptions

Compare finite experiments. A base record retains the prior conditions and every other outcome. A fresh opportunity $M$ supplies one of $m\ge2$ equally likely independent results. Its trigger can depend on the recorded conditions. All fresh draws under discussion are terminal, so they cannot alter any other opportunity. Costs, timing and all downstream uses must be matched. The domain permits the finite independent products and conditional additions used below.

Assume a complete, transitive ranking with the following properties.

1. **Common independent background.** Appending the same independent experiment to each option preserves and reflects the order. Independent factors can be permuted.
2. **Continuity.** Weak comparisons are closed under continuous changes of probabilities on fixed finite trees, with impossible branches omitted at the limit.
3. **More at every record.** Given the same base, if one arrangement supplies at least as many identical fresh draws on every base record, it ranks at least as high. Reordering those terminal draws conditional on the retained record makes no difference.

The third condition imposes no comparison between a gain on one set of records and a loss on another. It is the only step that compares different conditional allocations directly. It also fixes what must be physically interchangeable. Where the location of a draw affects what can use it, matching the number of draws does not suffice. The rival in §1 meets all three conditions. Squared sums multiply on independent products and decrease under each genuine split.

## 3. The theorem

Let A supply $M$ on event $E$ and B supply it on event $F$ of the same probability in the same base. Suppose $A\succ B$. If the strict preference runs the other way, exchange their names.

**Theorem.** There is a fixed positive integer $k$ such that for every positive integer $r$, on the common background of $n=kr$ independent copies of B, the rule strictly prefers

- $n$ extra draws on a specified event of probability at most $\exp[-n/(2k^2)]$, with none otherwise,

over

- $r=n/k$ extra draws on every record.

### A strict preference can pay for two certain draws

Write products by juxtaposition and $A^j$ for independent copies. There exists $k$ with

$$
A^k\succ B^k M^2.
$$

To see this, continuously vary a lottery $G(t)$ on $m^2$ outcomes from a single certain result at $t=0$ to the uniform law at $t=1$, for instance by mixing those laws. For every $t$, $AG(t)\succ BG(t)$ by independent cancellation. Consequently $AG(s)\succ BG(t)$ whenever $s,t$ are sufficiently close, uniformly along the path. Otherwise there would be pairs arbitrarily close together with the reverse weak ordering. A convergent subsequence and continuity would contradict strictness at the common limit.

Partition the path into $k$ sufficiently short steps. Start with $A^k G(0)$. At each step replace one A by B and advance the lottery by one step. Each replacement strictly lowers the rank, since the other factors are common and independent. The last arrangement is $B^k G(1)=B^k M^2$, as claimed. The certain result adds no distinction.

### Cover the shortfall on the exceptional records

Repeat that comparison independently $r$ times. Then

$$
A^n\succ B^n M^{2r}.
$$

For a given record of the $n$ base trials, let $X$ count triggers of A and $Y$ count triggers of B. Both counts can be read from the same base. Define

$$
T=\{X-Y>r\}.
$$

Let $R$ consist of $B^n$ with $n$ extra draws on $T$ only. Give $R$ a further $r$ guaranteed independent draws. On every base record,

$$
Y+n\,\mathbf 1_T+r\ \ge\ X.
$$

Outside $T$ the guaranteed draws alone cover any shortfall. Inside $T$ even the largest possible shortfall is at most $n$. The pointwise comparison and the previous strict inequality give

$$
R M^r\succeq A^n\succ B^n M^{2r}.
$$

Cancel $M^r$ on both sides. **The rule strictly prefers $R$ to $B^n M^r$.** The exceptional offer itself has won against the steady supply.

### How rare is the offer?

On one base trial $D=\mathbf 1_E-\mathbf 1_F$ is $+1$ and $-1$ with equal probabilities, and otherwise zero. Hence for $\lambda>0$

$$
\mathbb E e^{\lambda D}\le\cosh\lambda\le e^{\lambda^2/2}.
$$

The second inequality follows term by term from $(2j)!\ge 2^j j!$. On $T$, the exponential of the sum exceeds $e^{\lambda r}$. By independence,

$$
P(T)\le e^{-\lambda r+n\lambda^2/2}.
$$

Take $\lambda=1/k$. This yields the asserted bound. Expectations here calculate the probability of a physical event. No expected score was used. ∎

In §1 the score ratio for one placement is $5/4$, and $(5/4)^7>4$, so $k=7$ works. With $r=420$ the excess of left over right switches must exceed 420. That is exactly the trigger in the table.

## 4. The result over an indefinite future

Run independent blocks with $r=r_0,r_0+1,\ldots$ and $kr$ base trials per block. Within each block the alternative policies have the same background. If completed blocks compose as independent products, Bonus wins at every completed block horizon by repeated application of cancellation and transitivity.

Steady supplies one extra draw per $k$ base trials at those horizons. Bonus supplies a finite total almost surely. Indeed its expected total number of extra draws is bounded by

$$
\sum_{r=r_0}^\infty kr\,e^{-r/(2k)}.
$$

The series converges. By starting sufficiently late we can make the bound smaller than any positive number. It also bounds the chance of ever receiving even one bonus draw. The actual bonus total is unbounded across possible histories. No uniform finite offset has been assumed.

For the example with $k=7$ and $r_0=420$, the probability of ever receiving any bonus is below $4.12\times10^{-9}$. The same construction gives a strict preference for Bonus at every completed block horizon.

These horizons count base trials. A physical rate per second would require a timing and resource model. The finite theorem needs neither an infinite experiment nor a rule for ranking infinite histories. A rule respecting eventual weak agreement with the completed block comparisons could at most tie the two in the limit if it wished to avoid favouring Bonus.

## 5. A premise stated in terms of delivery

> Fix a repeatable base, a type of fresh terminal draw and a positive integer $k$. Compare blocks of $n=kr$ trials. One offer supplies $r$ extra draws for certain. The other supplies at most $n$ extra draws and only on an event of physical probability at most $e^{-cn}$ for some fixed $c>0$. The second offer cannot win strictly for every sufficiently large $r$.

The event may depend on the common record. The cap concerns the total number of fresh draws in the block. The premise places no restriction on the value of a rare event that changes other capacities, creates new bearers with downstream opportunities, or produces an uncapped gain.

**Corollary.** This premise and the assumptions in §2 force indifference in every equal-chance placement test. Either direction of strict preference contradicts the theorem. With the uniform-history rule and the domain of research note 7, the finite ranking by Shannon entropy follows. Conversely that ranking satisfies the premise. For the exceptional offer the entropy increment is at most $nP(T)\log_2 m$, while the guaranteed increment at rate $1/k$ is $(n/k)\log_2 m$.

There is also a way to reach the corollary from §4. Assume that an indefinite comparison respects eventual weak agreement at completed block horizons. Give a guaranteed positive rate strict priority over a bonus of this kind that almost surely stops. A strict placement preference would then force Bonus to rank at least as high as Steady by every finite block comparison, while the rate principle would require Steady to win strictly. This contradiction also forces the placement tie.

The distinction from an ordinary fixed offset matters. For any fixed ceiling on the total bonus, the guaranteed draws eventually exceed it on **every** history. Condition 3 already settles that case weakly. In §4 there is no such ceiling. At every horizon some histories can still have received more from Bonus. The whole-field objection is precisely that these histories remain admissible however small their physical probability. Including them in the account and deciding what they can outweigh are separate questions.

Value uncertainty removes an antecedent list of beneficiaries. Consequence identifies the physical differences available to be ranked. The additional judgement here concerns how far the location of an opportunity can outweigh its chance of being delivered. The proof shows what rejecting that judgement costs without assigning a number to any beneficiary.

The [checks](checks.txt) and [verification script](verify.py) cover the pointwise inequality, the example's exact binomial probabilities and collision ratios, and the bound for the sequence of blocks. The general proof is in §3.
