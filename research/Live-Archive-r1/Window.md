# How much protection does a working memory need?

*Companion to [Can a general agent outrun its own backup?](Live_archive.md)*

**Exact replacement has a threshold even for a bounded mind.** It depends on how many independently variable facts can still change a required response, how quickly they can reach an archive and how much of the current state can survive locally. Under the following conditions the largest shortfall over any relevant interval is both necessary and sufficient.

## 1. Which distinctions still matter?

At tick $j$ a controller obtains $g_j$ new binary facts. Every combination is possible given the previous ones. At tick $t$ the last $W$ ticks of facts are still relevant. Older facts are no longer needed. Fix the programme and all common information. The surviving task may be selected **after** an interruption at the end of any tick.

Assume that for any two different relevant records there is at least one permitted task, the same for both records, that requires different responses. Asking for the orientation of one chosen fitting suffices. No task need demand the entire record. Conversely, the relevant facts and the common programme suffice to answer every permitted task, with adequate time to compute the response. These hypotheses concern the variety of *required* responses. The programme may offer many more useless ways to act. If one response works for both histories on every possible job, the counting argument cannot separate them.

The exterior may receive up to $b_j$ binary digits at tick $j$, after the new facts arrive. Count timing and every other signal in that allowance. Earlier transmissions remain readable. There are also $S$ bits of local protected memory that can be freely rewritten each tick. Only its final contents survive a loss. The exterior cannot read successive versions of this memory except through the charged transmissions. Ordinary live memory can hold the relevant facts. The preparation, data paths and time to update these stores are available. There is one interruption and no later diagnostic revealing the answer.

## 2. An exact boundary for any time of loss

For a finite run of $T$ ticks the minimum local protection needed to guarantee every response is

$$
\boxed{S_{\min}=\max_{\substack{1\le u\le t\le T\\ t-u+1\le W}}
\left[\sum_{j=u}^{t}(g_j-b_j)\right]_+.}
$$

Here $[x]_+=\max(0,x)$. For an indefinite guarantee take the supremum over finite runs.

**Necessity.** Fix everything before $u$. The facts from $u$ through $t$ have $2^{\sum g_j}$ possible values, all still relevant at $t$. The earlier archive is fixed. The new transmissions together with the surviving local state have at most $2^{S+\sum b_j}$ outcomes. Any collision makes some permitted later task impossible to answer correctly on both histories. This applies to arbitrary joint encoding, including rewriting the protected store to take advantage of the existing archive.

**Sufficiency.** Always transmit the newest unsent facts first, with a fixed order within each tick. Keep a protected copy of every relevant unsent fact. Record positions are known from the schedule, which is fixed in advance. For a fixed $t$, start at $a=\max(1,t-W+1)$. None of the facts generated from $a$ through $t$ expires before $t$. While any of those facts await transmission, none of the available capacity goes to older ones. Their count after tick $j$ therefore obeys

$$
Q_{a-1}=0,\qquad Q_j=[Q_{j-1}+g_j-b_j]_+,\quad a\le j\le t.
$$

Expanding the recursion at $t$ gives precisely the largest positive suffix sum in the box for this $t$. These are all the unsent facts that still matter. The same rule works at every possible interruption. The successor recovers the entire relevant record from the two stores.

This is a guarantee of correct response under the stated access conditions. It is stronger than a high probability of success or a high rate of log lushness. The [production comparison](Live_archive.md) prices the work actually lost when the guarantee fails.

## 3. What the formula changes

At constant rates $g,b$ over at least $W$ ticks, $S_{\min}=W[g-b]_+$. Equivalently, for $g>b$ the longest guaranteed window is $\lfloor S/(g-b)\rfloor$ ticks. With ten fresh bits and eight transmitted per tick, a protected store of 200 bits covers a 100-tick working history forever. If a fact from 101 ticks of observations can still be queried, that guarantee fails. A running backlog can be bounded even while the cumulative amount generated exceeds the cumulative amount transmitted without limit.

At variable rates, spare capacity cannot report a discovery before it happens. With ten new bits on every other tick and none between, a link of five bits every tick keeps up on average. It still needs five locally protected bits for an immediate guarantee. If the only possible interruption comes after the quiet tick, the same schedule needs none.

Counting all previous observations indefinitely corresponds to taking $W=T$. Only with sufficiently persistent requirements does a steady surplus of new facts force an ever-growing protected store. A local replica that retains every relevant fact already supplies that store. The number of copies created afterwards has no bearing on the count unless it changes which evidence or alternative actions survive.
