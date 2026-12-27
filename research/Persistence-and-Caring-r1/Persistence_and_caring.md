# When does lushness measure how long caring can continue?

*Omega Cosmology · research note 13 · 14 December 2026*

**A persistence filter can give one bit a physical meaning.** When pressure doubles every unit of time, a continuation reached through two equally likely, separately vulnerable routes can gain one extra unit of mean life. For an arbitrary distribution of routes, the guaranteed gain against the most effective fixed allocation of pressure is exactly the Shannon entropy of the distribution.

If histories share a vulnerability, the entropy that matters to this test can be smaller. A different law of growth can select a different count. These qualifications give the result its use as a test of the ethical argument.

## 1. What the second foundation supplies

Book I §1.4 adopts concern for the conditions under which caring can continue, including the appearance of interests that nobody presently has. In the book's minimal sense, a bearer has a stake where its course can depend on a condition. A deterministic relay whose output can depend on an input illustrates the distinction between continued responsiveness and fresh randomness. A succession of random outputs can persist after that particular dependence has been lost.

Consider an option that can sustain every continuing relation of another, with the same conditions, costs, probabilities and consequences, and can also sustain a further one without displacing anything. Taking this as grounds for weak preference is a minimal reading of the second foundation. It leaves trade-offs open. Most serious comparisons involve the loss of some relations and the creation of others.

The following test asks a narrower question. For how long can a further difference still matter somewhere, under a specified family of pressures? The identity of the eventual bearer and the content of its concern can depend on the route actually taken. A route can pass through a succession of organisations. The survival of the original organisation is unnecessary.

Three decisions make the test precise.

1. Specify what physical difference would demonstrate the continuation of a responsive relation. For example, at least one output of a successor can still respond to a change in a condition through a working channel. Include every qualifying successor, including a replacement.
2. Compare the expected time for which such a relation remains available. Every additional interval of the same length has the same standing in this test. At each time the relevant probability is that *at least one* such relation is available. There is no sum over copies of that relation.
3. Ask what duration can be guaranteed against a precommitted allocation of pressure. This is a robustness judgement. The pressure could instead be governed by a known law, or adapt to information gained later.

These choices have independent interpretations. None follows in full from the word “caring”. If some common process always remains responsive, this existential test alone cannot distinguish the options. A local channel has to be identified as such. Calling it the last channel in the universe would require an additional physical argument.

## 2. The direct derivation

Let $I$ be a physical route to continued responsiveness, with probabilities $p_i>0$ summing to one. Start with one separate vulnerability per route. Before the realised route is known, distribute a unit of pressure in shares $q_i\ge0$ summing to one. The pressure on route $i$ at time $t$ is $q_i 2^{rt}$, where $r>0$ is measured in doublings per unit time. Its responsive capacity fails at threshold $D_i\ge1$.

Only one route need be realised. The allocations describe one prior physical arrangement, such as the distribution of a growing source of wear across different locations. A route that receives no pressure never fails through this mechanism. Other failure and recovery mechanisms are absent from this test.

On the realised route the failure time is

$$
T_i=\frac{\log_2 D_i-\log_2 q_i}{r}.
$$

If every route shared a single vulnerability receiving the full pressure, the time would be $T_i^0=\log_2 D_i/r$. The difference is independent of the threshold. With finite mean baseline duration,

$$
r\,\mathbb E[T-T^0]=\sum_i p_i\log_2(1/q_i)
=H(p)+D_{\rm KL}(p\Vert q).
$$

The probability weights here calculate duration. Integrate the physical chance of still being responsive over time. Each route contributes the length of its live interval times its chance of occurring. We have assigned no weight in advance to a bit of breadth. Relative entropy is nonnegative since $\sum_i p_i\log(q_i/p_i)\le\log\sum_i q_i=0$ by concavity. Equality holds for $q=p$.

**Persistence theorem.**

$$
\boxed{\inf_q \mathbb E[T]=\mathbb E[T^0]+\frac{H(p)}{r}.}
$$

Equivalently, the effective count $2^{H(p)}$ is the factor by which compounding pressure grows during the guaranteed *mean extension*. The quantity is measured in time after division by $r$. It is neither a minimum lifetime on each history nor the logarithm of the mean amount of pressure.

The mechanism has a simple interpretation. Concentrating pressure on the likeliest route buys earlier failure there at the cost of longer survival elsewhere. Matching the physical probabilities minimises the mean. No list of privileged bearers was supplied. If pressure is known to be mismatched, the divergence term is real and can reverse a comparison.

For a concrete case, two equally frequent routes receive half the pressure each. Both last an extra doubling. At probabilities $3/4$ and $1/4$ the shortest mean extension is $0.811278$ doublings. The rarer route lasts two extra doublings, the common one about $0.415$.

### Why exponential pressure?

Suppose the amount of time bought by a fixed attenuation depends only on the attenuation factor, at every starting load. Attenuating by $a$ and then $b$, with $0<a,b\le1$, must then buy $L(ab)=L(a)+L(b)$. If a weaker load never shortens the reprieve, $L(2^{-x})$ is additive and monotone on nonnegative $x$. Its values on the rationals and hence everywhere are $xL(1/2)$. This gives the logarithm. A strictly increasing load with this translation property grows exponentially.

This is a physical scaling hypothesis. Self-amplifying processes can approximate it over a range. A resource-limited process can leave that regime. The second foundation supplies no universal law for the growth of pressure.

## 3. Which distinctions survive the test?

Let $X$ be the complete recorded history up to the beginning of the test. Suppose histories that depend on the same vulnerable channel receive the same pressure. Write $C=f(X)$ for the channel. The calculation now gives

$$
r\inf_q \mathbb E[T-T^0]=H(C)=H(X)-H(X\mid C).
$$

This is an exact condition for the full historical count to give the guaranteed extension in this partition model. It must be possible to recover the history from the vulnerability class, apart from zero probability cases. Two options can also have the same omitted term, in which case it cancels in their comparison. If other independent distinctions matter to future caring through another mechanism, that mechanism must be included before drawing an ethical conclusion.

**Reversal.** A has two equally probable histories whose only remaining channel passes through the same relay. B has two histories of probabilities $3/4$ and $1/4$ with separate relays. Hold baseline durations fixed. A leads in historical breadth by $0.188722$ bits. B leads in guaranteed mean life by $0.811278$ doubling times. All failure times can be deterministic given the route and pressure policy. Even if the whole subsequent record is included through a common end, those times add no further entropy. The ability to sustain the specified relation is a different fact. Whether that fact has independent ethical force is the question.

**Overlapping failures.** Let mode $j$ deliver a fraction $a_{ij}\in[0,1]$ of its load to route $i$. For pressure shares $q_j$ set $w_i=\sum_j a_{ij}q_j$. Suppose each route can be fully reached by at least one mode and $\sum_i a_{ij}\le b$ for every mode. Then

$$
\boxed{H(p)-\log_2 b\ \le\ \inf_q\sum_i p_i\log_2(1/w_i)\ \le\ H(p).}
$$

For the lower bound normalise $w$ by its sum, which cannot exceed $b$, and apply the divergence inequality. For the upper bound send each $p_i$ to a mode that fully reaches $i$. Then $w_i\ge p_i$. The lower bound can be replaced by zero when negative.

Thus the maximum number of routes one failure can cover matters. For a family of tests on growing histories, if $\log_2 b_n=o(n)$, the correction cannot change a positive asymptotic rate gap at matched $r$ and common baseline. A single mode covering exponentially many histories can. This compares prospective tests at successive horizons. Adding their durations across horizons would double count.

**Information.** If pressure can observe a signal $Z$ about the route before allocating, repeat the minimisation under each conditional law. The guaranteed extension in doubling times falls to $H(I\mid Z)$. Perfect foreknowledge erases it. An ability to redirect pressure continuously is a different dynamic problem.

**Actual loss of responsiveness.** If only a fraction $s$ of histories reaches any working channel, let $\pi$ be the conditional route law there. Failed histories contribute zero time. The extra term is $sH(\pi)/r$. The baseline contribution is $s$ times the conditional baseline duration. The entropy of the success flag need not prolong anything. All probabilities, including that of failure, enter this calculation.

## 4. A familiar gate

### What would zero lushness mean?

Book I, formal core §A.1, counts histories. Every normalised discrete law has $L=2^H\ge1$. Equality holds exactly when one history has all the probability. For cumulative histories $L(t)$ is nondecreasing. Its asymptote cannot be zero. Its rate in bits per tick can be zero even with unbounded breadth. One fair bit at each power of two gives $H(t)=1+\lfloor\log_2 t\rfloor$ for positive integer $t$.

An empty family of continuations admits no probability law. There is a unique finite value for it **if** we extend the count to this case and require multiplication for independent products even at the boundary. Let $E$ be the empty family and $B$ a fair binary experiment. Since $E\times B=E$,

$$
L(E)=L(E\times B)=L(E)L(B)=2L(E).
$$

Hence $L(E)=0$. This is an extension by composition. The singleton is the multiplicative identity and the empty family is absorbing. One empty record, the unique prefix before any observations, is a singleton. It differs from an empty family of records.

A history that ends is still a history. At the tip of a finite path there may be zero outgoing edges and exactly one completed path. Recording termination as a certain outcome and padding it consistently contributes zero further bits. Substituting an empty family for that outcome would violate the prefix rule if the terminating prefix had positive probability. Its extensions would have mass zero. The zero of the extended count therefore cannot be used to remove an unwanted branch from a lottery.

In the terminology of Alpha, Asym concerns the directed bearing of a distinction. A signal can propagate from an earlier input to a later output along a unique deterministic history. With a given input the output is certain. Changing the input in a separate permitted experiment can change that output. The forward dependence survives at $L=1$. A deterministic system which ignores the signal can also have $L=1$ under every fixed input. Retaining which output follows which input separates the two. An independent random input physically drawn inside the history must of course be counted.

This fixes the interpretation of the persistence formula. At $L=1$ the *extra* duration from alternative routes is zero. The baseline duration can be as long as the physics allows. Even a test that establishes the exact contribution of breadth cannot discard the baseline when comparing different capacities for continuing to care.

### A finite gate

Book I §12.1 compares an always open gate with one that can close involuntarily. When open, suppose $n$ binary distinctions give $2^n$ equiprobable routes. Let $g$ be the probability of opening.

| Physical interpretation | Quantity in bits or doubling times | Optimum |
|---|---|---|
| Count every history, including closure | $h_2(g)+gn$ | $g=2^n/(1+2^n)$ |
| Every history, including closure, sustains its own separately vulnerable route | $h_2(g)+gn$ extra doubling times | Same |
| Closure removes the last working route under test | $gn$ extra doubling times | $g=1$ for $n>0$ |

For $n=6$ the first rule chooses $64/65$ and earns $6.022368$ bits. If closure ends the tested relation, that policy delivers $5.907692$ extra doubling times against six with reliable opening. Counting the closed history correctly is compatible with this disagreement. A closed gate that changes another participant's prospects can still sustain other forms of caring. Treating it as the end of *all* caring would require a complete model.

The last row gives a stronger test than a difference in means. Couple both policies to exactly the same conditional continuation on opening, and give the closed outcome no surviving relation after the gate. For any fixed subsequent pressure law common to the open cases, let $S(t)$ be survival under reliable opening. Survival under the other policy is $gS(t)$. **Reliable opening wins at every deadline with positive survival.** The conclusion holds without a preferred deadline, a growth law or a worst-case calculation. With no new stochastic distinctions after the routes are drawn, the opposite breadth advantage of $64/65$ persists at every later horizon.

This gives a decision for the theory. If the second foundation requires preference whenever the chance that any caring can continue is greater at every relevant deadline with identical open continuations, bare historical breadth fails this test. If the added distinction of closure carries a compensating value in its own right, that is a further ethical commitment. The unresolved physical issue is whether the strong premise about the closed branch can hold for the whole field, including the apparatus and any successors. This is a conditional obstruction, not an observation of the whole universe.

### Exactly when the asymptote repairs the gate

Allow both conditional histories to keep evolving. Keep their laws fixed across policies, include the apparatus and assume the histories distinguish opening from closure. Let $D(t)=H_{\rm open}(t)-H_{\rm closed}(t)$ be the conditional breadth gap in bits. With a fixed probability $e$ of closure, the gain of reliable opening over the risky option is exactly

$$
H_{\rm reliable}(t)-H_{\rm risky}(t)=eD(t)-h_2(e).
$$

**Reliable opening eventually strictly beats every fixed positive risk in $(0,1)$ if and only if $D(t)\to+\infty$.** The horizon can depend on the risk. Sufficiency follows from the formula. For necessity, if $D(t)$ fails to tend to positive infinity, some finite $M$ bounds it above at arbitrarily late dates. Choose one fixed $e$ with $\log_2(1/e)>M$. Then $h_2(e)/e\ge\log_2(1/e)>M$ and the risky option wins at those dates.

The same condition makes *every* fixed pair of different opening probabilities eventually rank in order of reliability. The difference is the probability gap times $D(t)$ plus a fixed difference of binary entropies. There is no common finite deadline for all arbitrarily small risks when $D(t)$ stays finite at each date.

When closure leaves one deterministic continuation, $H_{\rm closed}=0$. An open branch that adds just one fair bit at each power of two suffices. An open branch that sustains responsive relations deterministically forever after a finite launch need not suffice. A common independent background, however rich, cancels out of $D(t)$. This pins down the missing physical premise for this family of ethical comparisons. How much *further distinguishability* does keeping caring possible generate over the alternative?

## 5. The profile should retain the law

Book I §6.1 stores one number $H(X_{\le n})$ per horizon. All probabilities enter. The numbers are insufficient to reconstruct them.

At launch a fair switch selects a permanent mode. In A either mode supplies two fresh fair bits per tick. In B one mode supplies one bit and the other three. In C the rates are one and five. The switch is recorded in all three. Every mode continues to branch.

| Process | Breadth after $n$ ticks | Extra lifetime under the minimising allocation, in doublings |
|---|---:|---|
| A | $1+2n$ | $1+2n$ with certainty |
| B | $1+2n$ | $1+n$ or $1+3n$, equally likely |
| C | $1+3n$ | $1+n$ or $1+5n$, equally likely |

A and B tie at every horizon. Yet at pressure time $1+1.5n$ the chance of still operating is one in A and one half in B. At $1+2.5n$ the order reverses. Even C's strictly larger mean does not give higher survival at every deadline. These differences persist at arbitrarily large $n$.

There is a useful positive result. Write $J_n=-\log_2 P(X_{\le n})$ for the surprise of the realised history. In the separate-route model at the mean-minimising allocation, the additional lifetime in doublings is exactly $J_n$. If $J_n/n$ concentrates in probability at $h$, survival after $nR$ extra doublings tends to one for $R<h$ and zero for $R>h$. If the entropy rate also converges to $h$, it has the meaning of a threshold for typical survival. B and C show why concentration must be checked.

**Proposed distinction for Book I.** Keep the probability and parent of each physical history, its conditional continuation law and, where choices matter, its responses to permitted interventions. Display the distribution of remaining capacities when the question concerns survival or recovery. The familiar curve of counts is a summary of these data. Marginal histograms of probabilities at each date without parent links cannot in general recover the tree. Keeping the full law restores the missing information. It still takes a rule to rank crossing survival curves.

## 6. The filter can also select a rival

Set all thresholds to one. Suppose pressure grows as $1+t$. A route receiving share $q_i$ lasts $1/q_i-1$ time units. By Cauchy–Schwarz,

$$
\inf_q \mathbb E[T]=\left(\sum_i\sqrt{p_i}\right)^2-1,\qquad
q_i^*=\frac{\sqrt{p_i}}{\sum_j\sqrt{p_j}}.
$$

This is the square-root count from research note 7, less one. A uniform four-way law beats $(0.55,0.1125,0.1125,0.1125,0.1125)$ under compounding pressure, $2$ to $1.892774$. Under linear pressure the second wins, $3.339975$ to $3$.

For an accelerating idealisation $(1-t/2)^{-2}$ before $t=2$, the failure time is $2(1-\sqrt{q_i})$. Maximising $\sum p_i\sqrt{q_i}$ gives $q_i^*=p_i^2/\sum p_j^2$ and a minimum mean time of $2(1-\sqrt{\sum p_i^2})$. This orders by the inverse collision count. The divergence at a finite date is a mathematical control, with no claim of physical universality.

The same end and the same treatment of identities are compatible with several rankings when the dynamics change. The observer theorem in note 12 still singles out Shannon as a measure of unresolved breadth. An ethical commitment to continued responsiveness by itself does not require the measure of duration under every possible pressure to obey that theorem's observer condition.

The entropy identities use established mathematics. See [Watrous, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) for relative entropy and [Kumar and colleagues](https://arxiv.org/abs/1907.06889) for related optimisation problems giving different entropy orders. The proposed application here concerns a specified family of persistence filters.

## 7. What the filter does for Hume's question

Imagine equal, constant rates of entry of two kinds of responsive organisation, with no feedback on entry or competition between cohorts. The expected number of each kind still active at a census after duration $T$ is its entry rate times the integral of its survival probability from zero to $T$. This follows by adding the expected survivors of each age. In the long run, for finite means, representation is proportional to mean life. A continuation advantage can therefore become a representation advantage without any organism first choosing persistence as an end.

This explains a direction in what persists. A process can prolong its own representation by foreclosing the conditions under which other processes could arise. The physically decisive question is **what the filter retains**. Choosing the future capacity for caring generally as the subject of concern is the second foundation. Once that choice has been made, deriving its implications requires no second passage from fact to obligation.

The strongest conclusion here is conditional. If every consequential history supplies a separately vulnerable live route, the relevant baseline durations and growth rates match, pressure is precommitted and compounds homogeneously, and the ethical comparison is guaranteed mean continuation, lushness is sufficient for that comparison. Shared failures, unequal survival, feedback and competing deadlines are tests of those premises. Treating every distinguishable history as an independent means of continuing to care would assume the most important one.

[Verification code](verify.py) and [results](checks.txt) check the examples and inequalities. The actual law of pressure, the vulnerability map for a physical system, and the general ethical priority of this particular robustness criterion remain open.
