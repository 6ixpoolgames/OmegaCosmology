# What does a lie cost after nobody believes it?

*Gradient Ethics · Working study 2 · Developed with Sol*

**A false report can produce more whole histories on the first use and fewer thereafter, even if nobody ever acts on a mistaken belief again.** In the finite apparatus below, the recipient learns to check the facts. Every subsequent dispatch is correct. The cost is the work the checking equipment could have done elsewhere.

The same apparatus also admits a persistent gain from selective false reporting. The recipient eventually learns the exact reporting rule and still acts on a false report occasionally. Which result survives depends on a signal that already exists. Moving its arrival time changes the best attainable rate.

[General disclosure test](Disclosure.md) · [General learning bound and optimal reporting](Learning.md) · [Independent feedback test](Feedback.md) · [Checks](checks.txt) · [Code](verify.py) · [Research programme](../Withdrawal-r1/Programme.md)

**Follow-up.** [What could the verifier have built?](Generativity.md) lets the work at stake produce further builders. [Private records](PrivateRecords.md) lets the sender use the resulting output in the next encounter. [One chance to start a machine](Commissioning.md) tests whether one mistake can permanently change the rate.

## 1. Three different objects

A station reports whether route 1 is open for a particular job. Separate three questions.

* **Factual accuracy.** Did the report describe the actual circumstance?
* **The recipient's model.** Does the recipient understand how the report was generated and what can be inferred from it?
* **Continuing access.** After using every available correction, can the recipient still distinguish the circumstances in time and at the same cost?

An invertible change of code can reverse every literal label and eventually lose no access. A perfectly understood channel can leave a recipient uncertain on particular occasions. A deliberate misrepresentation and an equipment fault can produce the same table of reports. To attribute intent, identify how the mechanism was chosen.

The earlier working definition locates a false signal in a report of an opening or closing. It also records the objection to defining deception by a verdict about its consequences. Here both directions of the whole-field verdict are allowed.

## 2. One present, two routes

A station dispatches one crew per round. A fresh fair input $X$ selects which of two sites has power for the crew's private work. The dispatcher sees a binary report $M$ from the sender. By convention $M=1$ says site 1 has power for the private job. The sender sees $X$.

* Reaching the powered site permits eight independent private binary trials. The other site permits none.
* Route 1 also services a second installation along the way. It can run sixteen independent public binary trials whenever the crew takes that route, regardless of which site has power. This installation gives a sender interested in its work a concrete reason to want traffic on route 1.
* A spare instrument normally produces one further private binary trial. It can instead check which site has power before dispatch. Using it to check sacrifices that trial and delivers $X$ in time. An accurate end-of-round record of $X$ arrives either way.

The dispatcher maximises expected private trial production. The whole-field comparison includes **all** trials. The instrument can inspect the physical site even when the sender is silent. It does not detect dishonesty or impose a sanction. Private and public trial capacities are model parameters, varied in [the general calculation](Learning.md).

One fresh scheduling ticket $J$, uniform on eight values and independent of $X$, is generated and retained every round. The sender can see it before reporting. Initially, the dispatcher sees it only after acting. Later we change just its arrival time. The sender has no other private random source. The entire past is available in the learning experiment.

All settings share the terrain, apparatus, time, message alphabet and operating budget. Disabled trials stay blank. Enabled trials generate genuinely fresh independent fair results. The message, check, action, policy updates and spare-instrument setting are determined by inputs already counted. Revealing $X$ twice does not supply a second bit. Fixed programmes are compared separately. A recipient's prior over them is a state of the recipient, not a physical lottery over policies.

If $A$ is the selected route and $V$ indicates use of the check, added output entropy in bits is the expected sum of

$$
8\,1[A=X]+16A+1-V.
$$

The full input entropy is another four bits per round. Under truthful reporting, an initially credible report lets the dispatcher take the correct route and retain the spare trial. The complete entropy is $4+8+8+1=21$ bits per round. There is no term for agreement of the **message** with the site.

## 3. Derive the response

Let $q$ be the dispatcher's posterior probability that $X=1$ after receiving a report. The private alternatives are

| Response | Expected private trials |
|---|---:|
| Take route 0 | $8(1-q)+1$ |
| Check, then take the powered route | $8$ |
| Take route 1 | $8q+1$ |

The dispatcher takes route 0 for $q<1/8$, checks for $1/8<q<7/8$, and takes route 1 for $q>7/8$. The three programmes below avoid threshold ties. The dispatcher does not surrender all reliance on a sender after a single error. It updates the set of possible reporting rules. Because the same external evidence arrives at the end of every round and these three programmes ignore previous actions, the current best response also maximises expected cumulative private output.

The recipient initially gives probabilities $9/10,1/20,1/20$ to the following persistent programmes.

| Programme | On $X=1$ | On $X=0$ |
|---|---|---|
| T, truthful | Report 1 | Report 0 |
| C, constant | Report 1 | Report 1 |
| S, selective | Report 1 | Report 1 only on ticket zero, otherwise 0 |

Each round the recipient removes every programme contradicted by the verified triple $(X,J,M)$ and renormalises. All surviving programmes give the same likelihood to the observed inputs. With the ticket hidden, write $f$ for the current posterior mean chance of a high report on a low input. A high report gives $q=1/(1+f)$. At the start $f=9/160$, hence $q=160/169>7/8$. A low report always identifies site 0.

An early false high sends the crew to route 1. Eight private trials are lost and sixteen public trials run. The field gains eight bits on this event. These production numbers were chosen to give the false report a genuine initial advantage.

## 4. Constant high reporting

Let $\tau$ be the first round with $X=0$. Until then every dispatch agrees with truth. On round $\tau$ the recipient is misled and the field gains eight bits. If the ticket was ordinary the receiver now knows the programme is C. If it was zero, C and S remain equally likely and a high report gives $q=16/25$. In either case the receiver checks the next high report. Every report on this path is high. Later evidence can only confirm C or keep those two candidates.

From then on all dispatches are correct. The smaller instrument is occupied every round. The continuing difference from truth is minus one bit per round. Since $P(\tau\le n)=1-2^{-n}$ and $E[(n-\tau)_+]=n-2(1-2^{-n})$, the exact cumulative difference is

$$
\boxed{H_C(n)-H_T(n)=10(1-2^{-n})-n.}
$$

| Through round | Constant minus truthful, bits |
|---:|---:|
| 1 | +4 |
| 5 | +4.6875 |
| 9 | +0.980469 |
| 10 | −0.009766 |
| 20 | −10.000010 |

With frozen literal trust the same sender gains four bits per round. Adaptation changes the sign. The long-run cost under C is **one bit per round**, even though there is at most one wrong dispatch in the entire run. For a sender seeking traffic alone, that wrong dispatch has a lasting positive effect on its own cumulative output.

The rate assumes repeated operation with fresh resources. Each finite comparison stands on its own. If the check can be performed without displacing any production or consuming any other resource, its use supplies no continuing deficit of this kind.

## 5. Selective false reporting

When the recipient knows S exactly, a high report gives $q=8/9$. Direct dispatch produces $8(8/9)+1>8$ expected private trials. Checking would waste more private opportunity on average than occasionally going to the wrong site. Low reports are certain.

The sender therefore sends the crew to the wrong site with probability $1/16$ per round, even against a fully informed recipient. On these events the field gains eight bits. The asymptotic gain over truth is **one half bit per round**. The dispatcher loses half a private trial per round on average. The second installation gains one.

Here is the exact learning correction. The recipient checks high reports under S only while at least one low input with ticket zero has occurred and no low input with an ordinary ticket has occurred. After $t$ completed rounds that has probability $(9/16)^t-(1/2)^t$. During such a round the expected difference from truth is $-9/16$ because all high reports are checked. Otherwise the difference is $1/2$. Thus

$$
H_S(n)-H_T(n)=
\frac n2-\frac{17}{16}
\left[\frac{16}{7}(1-(9/16)^n)-2(1-2^{-n})\right].
$$

The cumulative cost of learning relative to knowing S from the outset tends to $17/56$ bit. The remaining advantage grows linearly. [The general bound](Learning.md) shows that no learnable programme on this apparatus can sustain a higher rate advantage, even if it revises its reports in response to the public history.

**A false statement and a false belief about the channel have separated.** The sender deliberately produces a factually false message. Once the law is understood, the recipient knows the odds and sometimes loses a calculated gamble. A disclosed coarse signal with exactly this physical partition can have the same effects. The calculation gives no independent benefit to causing a false belief.

## 6. Let the dispatcher see the ticket before committing

The route and the underlying power supply are unchanged. In the stationary S programme the ordinary tickets now make the message exact. On ticket zero the message is uninformative, so the dispatcher checks. The asymptotic S-minus-truth difference becomes $-1/8$ bit per round. Under C all reports eventually require a check. The difference there is still $-1$.

| Signal timing | T | C | S |
|---|---:|---:|---:|
| Ticket arrives after dispatch | 21 | 20 | 21.5 |
| Ticket arrives before dispatch | 21 | 20 | 20.875 |

Entries are limiting complete-history bits per round after learning. Bringing that one existing record forward improves the recipient's attainable private production under S. It lowers the total at the behaviour the recipient now chooses. It also removes every positive asymptotic advantage a reporting programme can earn against truth in the stated public-input model.

We have therefore derived a condition under which truth wins, a condition under which selective false reporting wins, and an intervention that separates them. None is a frequency estimate for ordinary human deception. If the dispatcher could cultivate additional evidence, bargain for a share of the second installation's work, alter its private end, or change the deployment budget, the comparison would have to be made again.

## 7. What matters for the framework

[The disclosure theorem](Disclosure.md) isolates the general comparison. At each remaining uncertainty, compare the whole production under the chosen response with the production under the separate informed responses. When the crew can divide its work in proportion to the odds and outside production scales linearly with traffic, truth earns an exact advantage proportional to the remaining uncertainty. The same report can beat truth if the other installations gain enough from splitting the crew.

The productive connection is between a physical condition and an action that must respond to it. The cost of breaking that connection can show up as a missed opportunity, scarce equipment diverted to verification, or dependence on a signal that another party alone can interpret. The whole-field sign also depends on what else the induced action makes possible.

The finite experiment distinguishes the cost of learning a reporting rule from the cost of living with it. Full disclosure of the *rule* removes the former. Full disclosure of the *underlying condition in time* removes the need to reconstruct it. These are different interventions. In this model the enduring benefit to truth comes from being able to reuse the link without continual reconstruction.

There is no universal inference from honest language to greater lushness. An idle record may have no downstream use. A known reversal of a code can preserve all relevant access. And two parties can pursue ends that pull the whole in different directions. The companion [feedback calculation](Feedback.md) tests a different route to the result where the sender's ability to secure extra traffic is limited by the recipient's own experience.

### Connection to earlier work

[The geometry of ethical relations](../Withdrawal-r1/Programme.md) asks which relationships can be recovered from the structure of responses. [The previous gate experiment](../Withdrawal-r1/Withdrawal.md) changed what participants could see before entry. Here the sender actively chooses the report, the recipient learns, and the ruling emerges from the opportunity cost of checking. [The comparison of readings](../Relation-and-Observer-r1/Relation_and_observer.md) explains why the use of a report must be distinguished from the value of the world containing it. [The revision theorem](../Ties-and-Continuations-r1/Ties_and_continuations.md) explains why an accurate record delivered after a decision has different consequences from the same record delivered earlier.
