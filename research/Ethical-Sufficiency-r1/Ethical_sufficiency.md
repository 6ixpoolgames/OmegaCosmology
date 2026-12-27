# Can the ability to act on a difference have value of its own?

*Omega Cosmology · research note 31 · 14 December 2026 · Discussion draft for Book I §§2.3, 13.2–13.5 and 14.2–14.3*

**A finite device can gain the ability to carry out every instruction in a class, lose none of its old responses, and use its new ability, while lushness stays exactly the same at every horizon.** This tests the equality clause. There is also an argument for the clause. Someone who assigns a strict premium to the new response faces a choice between accepting a reversal under a common addition and giving perfectly synchronised copies a premium that can pay for a steady supply of independent opportunities.

The argument takes the second foundation as a commitment. The question is what follows once we care that caring can continue.

## 1. Two readings and an instruction

Two stations register binary conditions $X$ and $Y$. Keep both records. The second station must act before a deadline. A four-entry table $T$ gives the action requested for each pair of readings. The instruction may arrive after the decision to enable the line.

Both arrangements have the same stations, wire, table memory, signal time and actuator. There is a gate in the wire. With it shut the remote input to the table reads zero. With it open the input reads $X$. No other path can deliver that reading in time. Both arrangements preserve the source records. A local mask can ignore the wire. The equations for the unmasked replies are

$$
a_{\rm shut}=T(0,Y),\qquad a_{\rm open}=T(X,Y).
$$

Use a finite circuit with prepared inputs and spare registers, fixed run time, deterministic propagation, and the same resource allowance on both sides. The output can be written into a blank register while retaining the inputs. The gate, signal and response are part of the histories. In this model their operation adds no independent draw. Any extra heat fluctuations, alternative uses of the line or later effects in a proposed physical implementation have to enter that comparison.

**What can still be done?** The station can implement four Boolean functions of the readings with the line shut. With it open it can implement all sixteen. The old four still work. For any binary action problem with payoffs depending on the two readings, the best attainable score cannot fall. An old rule remains executable. A request to report whether the readings disagree separates the two menus.

**What actually gets done?** Take independent fair readings. For any fixed table and local reading $y$, either both requested actions agree, or the two possibilities for $X$ demand opposite actions. In the latter case the best reply without the remote reading succeeds half the time. Randomisation cannot improve it. The displayed shut rule attains this optimum for every table.

| Best success with the line shut | Number of instructions | Success with the line open |
|---:|---:|---:|
| 1 | 4 | 1 |
| 3/4 | 8 | 1 |
| 1/2 | 4 | 1 |

Give the apparatus a physical instruction source that registers four fresh fair bits in both arrangements. All sixteen requests now actually occur with positive probability. Mean success rises from three quarters to certainty. The direction of the improvement holds under any distribution of requests independent of the readings. It is strict whenever a request requiring $X$ has positive probability. No distribution over the original gate policies is needed.

**What happens to the whole field?** Let $X$, $Y$ and the four instruction bits arrive in that order. Until the response, all random inputs and their laws coincide. Thereafter the inputs determine the complete history in each arrangement. Include every wire, the response and even a later deterministic check of correctness. The two profiles in bits at the successive stages are both

$$
0,\quad 1,\quad 2,\quad 6,\quad 6,\quad 6 .
$$

Each has 64 equally probable complete histories. The laws of the *labelled* histories and the available interventions differ. The new ability joins two physical conditions in a response that neither station could make alone before the deadline. It can serve a request whose content was undecided when the line was installed.

The comparison uses every possible binary instruction about these readings. That is a substantial class of ends. It does not exhaust grounds for valuing privacy, isolation, the nature of the task or the consequences of obedience. Even perfect implementation of a request need not be good. The result concerns the capacity to respond.

### If a correct response enables further work

Let the later check permit $b$ additional independent fair readings exactly on success. The check occurs too late to guide the answer. All other effects remain deterministic. With the uniform instruction source the final entropies become

$$
H_{\rm open}=6+b,\qquad H_{\rm shut}=6+\tfrac34 b.
$$

The extra breadth is $b/4$ bits. The new dependence is present even at $b=0$. The question for the stronger thesis is whether anything remains to its ethical credit at that value. [Note 29](../Finite-Pressure-r1/Finite_pressure.md) asked this question about duration. Here it arises for a strict inclusion of available responses.

## 2. A tie can decide a strict comparison

Suppose the open line is strictly better when $b=0$. Add the same separate binary register of bias $1/4$ to both alternatives. Assume a common independent addition preserves strict comparisons. Increase the bias of the register in the shut arrangement to $1/4+\delta$ for small positive $\delta$.

If strict preferences persist under small changes of probabilities on this fixed apparatus, the open arrangement still wins for some $\delta>0$. Yet the shut arrangement now leads in breadth by

$$
h_2(1/4+\delta)-h_2(1/4)>0,\qquad 0<\delta<1/4.
$$

All outcomes already had positive probability. Either option can be assigned the slightly richer register. Thus on a domain admitting these calibrated comparisons, defending the strict lushness ordering and allowing an independent ethical tiebreaker requires giving up continuity or another premise of the construction. This is a comparison of two available packages. It makes no claim that either beats every other package.

## 3. What is a second receiver worth?

Suppose the ability to bring the readings together somewhere has value of its own. Offer a small, independent extra opportunity with the shut line. Make it small enough that the open line still wins.

Now install a second receiver under **both** arrangements. It gets the same readings and the same instruction, has its own output, and can always use both readings. Neither receiver can help the other. There is no independent failure, extra information, saved cost or subsequent interaction. The second receiver is a real addition to the field.

If the first successful response earns a premium and an exact second performance earns none, both sides now have the benefit. The small independent opportunity decides the other way. A common addition has reversed the judgement.

A critic can consistently accept that reversal. The original decision used to determine whether the instruction could be carried out anywhere. Now it determines whether it can be carried out in a second place. The second foundation might care about precisely that difference. A preference for the first successful response need never select a favourite receiver.

Diminishing returns raise the same issue even when the second performance earns something. The next result removes the assumption that two copies suffice.

## 4. A finite replication argument

Fix a source process $S$. Let $A,B$ be two deterministic arrangements fed by $S$, carrying all their effects to a common deadline. They add no fresh random inputs. Write $SA^jB^k$ for $j+k$ separate units receiving **the same realisation** of $S$. They cannot affect one another or the source. Include allocated resources and outputs, and keep the number of slots the same within each comparison. In the example a unit can be the entire response circuit. Let juxtaposition with $G$ or $U$ instead denote a genuinely independent addition.

Use the following premises.

1. Comparisons are complete and transitive on these finite tests. Interchanging physically equivalent slots leaves them unchanged. Appending any common independent experiment preserves weak and strict comparisons.
2. There is one continuously adjustable, independent opportunity $E_t$ for $0\le t\le 1$. The dormant setting $E_0$ is neutral, and $E_1=U$ is strictly better than dormancy. For instance a device can run a fresh response trial with adjustable chance. Strict comparisons are open in the settings, including comparisons involving two separately varied devices. No formula for the value of a chance is assumed.
3. **Common addition test.** Appending the same further collection of units driven by $S$ to both sides cannot turn a strict preference into the opposite strict preference. It may turn it into a tie. This is the disputed condition of [note 8](../Value-Uncertainty-r1/Value_uncertainty.md) restricted to these deterministic additions. Shared input makes this stronger than cancellation of an independent background.

The domain must admit the stated finite products, adjustments and simultaneous receivers. No physical decision maker gets access to the other tests for free.

**Proposition.** If $SA\succ SB$, there exists a finite integer $m\ge1$ such that for every integer $r\ge1$,

$$
\boxed{SA^{mr}\ \succ\ SB^{mr}U^r .}
$$

A strict preference for A over B on one shared input can therefore pay for one independent opportunity per $m$ units, at arbitrarily large finite scales. The same statement holds with A and B exchanged.

**Proof.** First find an independent device $G$ strictly better than dormancy yet small enough that $SA\succ SBG$. To avoid assuming every positive setting is valuable, let $t_*$ be the last $t$ at which $E_t\preceq E_0$. The set is nonempty and closed, and $t_*<1$. At $t_*$ there is a tie by openness. Independent composition gives $SA\succ SBE_{t_*}$. Take a slightly larger $t$ within that strict comparison and put $G=E_t$.

Add any common $n-1$ receivers to $SA\succ SBG$. By premise 3 and completeness the original side still weakly wins. At step $k$ add $n-k-1$ copies of A and $k$ copies of B, then append $k$ common independent copies of $G$. For $0\le k<n$ this gives

$$
SA^{n-k}B^k G^k \succeq SA^{n-k-1}B^{k+1} G^{k+1}.
$$

Transitivity yields $SA^n\succeq SB^nG^n$.

Finally $GE_t\succ E_t$ at each setting. Openness on the compact diagonal of $[0,1]^2$ gives one sufficiently fine equal subdivision with $GE_{j/m}\succ E_{(j+1)/m}$ for all $0\le j<m$. Otherwise there would be failed steps of lengths tending to zero with endpoints converging along a subsequence to the same setting, contradicting openness there. Chaining with common independent products gives $G^m\succ U$. Set $n=mr$ and replace each block of $m$ independent devices by one $U$. This yields the strict result.

No addition of ethical scores, probability weighting or entropy identity occurs in the proof. Each comparison is finite. If a resource budget admits only $K$ units, the replacement chain goes only as far as $K$. The number $m$ need not be small.

### What this buys for ethical sufficiency

Consider a further judgement. For either direction of a comparison and each positive integer $m$, at some finite $r$ one would strictly prefer $mr$ units of the other type together with $r$ fresh independent opportunities over $mr$ perfectly synchronised first units alone. This rejects a persistent premium proportional to the number of synchronised performances. It allows bounded benefits and benefits growing more slowly than any positive rate in these tests.

**Under that judgement and premises 1–3, $SA\sim SB$.** Either strict preference would contradict the proposition. All the deterministic consequences of a common source can be removed from the ranking in this class even though they remain in the description.

There is a further conditional result. On a domain of finite bare lotteries followed by such deterministic arrangements, choose the same reference response for each lottery. If the bare lotteries satisfy the uniform-history, independent-product, placement and continuity conditions of [note 7](../Neutrality-r1/Neutrality.md), their ranking is the Shannon ordering. The indifference just proved then extends that ordering to the entire class of arrangements. The placement condition can use the stronger common-addition and exchange assumptions of note 8. It does not follow from premise 3 here, which treats deterministic additions only.

The reference lotteries must themselves be comparable on the stated terms. A controller that brings new stochastic transitions into existence, changes who can reach later controls, or alters the timing of unresolved choices cannot automatically be replaced by a tape of outcomes drawn at the start. Equal final entropies supply no licence for that substitution. Nor does the argument compare coherent quantum alternatives without an established record law.

## 5. Two ways to disagree

On the station apparatus let $k$ be the number of receivers able to implement all sixteen instructions. For illustration, set $\lambda=1/4$ and consider the following scores, additive across independent copies of the whole apparatus. Count every independent extra register in the joint entropy $H$.

| Score on one common source | What gets a further premium? | Which test fails? |
|---|---|---|
| $H+\lambda\mathbf 1_{k>0}$ | The ability to implement every instruction somewhere | Common addition |
| $H+\lambda k$ | Every site with the ability | The restriction on synchronised copies |

Both rules are indifferent to station names and instruction contents. Both give the physical organisation of responses a separate ethical role. The first counts the shared accomplishment once. The second requires a physical criterion for identifying a separate site. These are rivals on a specified device class, with fixed physical ports. Neither is offered as a universal ethics.

Give the shut arrangement one fresh binary register with probability $1/64$ of a one. It adds $0.116115$ bits. Under the first rule the open line wins by $0.133885$ before adding a common receiver and loses by $0.116115$ afterwards. Under the second it keeps its initial lead however many common receivers are added. Four extra sites per independent fair register would exactly offset those registers under the second rule. Five would strictly beat them.

The first rival is the more serious challenge. Whole-field concern can ask whether any bearer can still do something. That fact can change when a separate device receives the same signal, even though the original equipment never feels its presence. [Note 9](../Consequence-and-Closure-r1/Consequence_and_closure.md) gives the corresponding result for the last open possibility. An appeal to causal separation alone cannot exclude the rival.

## 6. A common instruction and independent instructions

The distinction between duplicated performances and independent control can be tested without increasing the number of stations, instructions or output registers between the policies.

Give each of $k$ stations one physically distinct binary command input and one binary actuator. A common selector is set before the commands are issued. All commands are registered and retained under either setting. The apparatus has time for either wiring pattern. With the selector locked all actuators follow the first command. With it released each follows its local command. Given the command vector $x$ the two response maps are

$$
a_{\rm locked}(x)=(x_1,\ldots,x_1),\qquad
a_{\rm local}(x)=(x_1,\ldots,x_k).
$$

Signals can be copied into prepared output registers while preserving their sources. Leave the command sources, gate times, slots and all other variable outputs fixed. For each finite $k$ one can allow enough time for the broadcast in both arrangements. The common present includes the selector and both circuits. The comparison concerns these two settings. It grants no further control of the selector after commitment.

First vary the commands through their physical input ports. The locked circuit can realise two actuator patterns. The local circuit can realise all $2^k$, including both uniform patterns. The latter require agreement between the commands. Coordinating the same action by changing just one command is a real power the locked arrangement has. Inclusion of attainable patterns alone does not preserve every cost or right of intervention.

Now let the actual commands be independent fair bits supplied by the same physical process on both sides. The locked arrangement fulfils every command simultaneously exactly when they all agree. This has probability $2^{1-k}$, against certainty for local control. The mean number of commands followed is $(k+1)/2$ against $k$. A controller forced to broadcast a single answer, even one allowed to inspect every command, still cannot fulfil disagreeing commands simultaneously.

| Eight stations | Locked | Local |
|---|---:|---:|
| Complete histories | 256 | 256 |
| Joint history entropy | 8 bits | 8 bits |
| Possible actuator patterns | 2 | 256 |
| Probability of following all eight commands | 1/128 | 1 |

Each actuator taken alone is fair under either policy. The joint output laws differ radically. The complete history laws preserve that difference, but their lushness profiles coincide. The actuator vector is determined by the retained inputs under either setting. If some input patterns are actually impossible, or if the rejected commands cease to be generated, calculate the comparison again.

**Can the broadcast ability be kept as well?** Give the two circuits one further physical input, a mode request, recorded in both. Fix at launch whether this input can enable local control. When the request says broadcast, both settings obey the first station. When it says local, only the enabled circuit follows the individual commands. Broadcast is still available on exactly the old actuator rule when requested. With an independent fair mode request, the probability of implementing the requested operation on the actual commands is $129/256$ against certainty for eight stations. Both histories now have nine bits of breadth. The request is a real later input. Neither policy can reset the launch decision.

This is a limited model of the loss of independent correction in Book I §14.4. A single central processor could also route all the local commands exactly. The physical question is whose variations can still change which results. The table confers no moral authority on whatever the commands happen to request.

The replication proof does not permit us to treat $k$ independently revisable instructions as $k$ copies of one instruction. It could compare repeated, synchronised copies of the **entire** eight-station arrangement, with the same eight commands sent to each copy. That distinction matters to any attempted defence of the common addition test.

## 7. The manuscript question

The second foundation gives us a reason to take continued responsiveness seriously. It leaves open whether **the first place at which a dependence can be exercised** deserves a premium once all its effects on further possibility are included. A strict yes has consequences even for unequal lushness. A no gains support from the replication argument only if we can defend the two judgements about common additions and repeated responses.

One formulation for the chapter is worth testing. *If a second station can now carry out the instruction, has that changed the value of enabling the first station, even though the stations can never assist one another?* A yes gives an intelligible reason for the reversal. A no, maintained through every replication and calibrated trade, has the price proved in §4 if the first response was strictly valuable in its own right.

[verify.py](verify.py) uses the Python 3.10+ standard library. It enumerates the two-station instructions, local strategies and source histories, checks the profiles, adds success-dependent work, varies independent commands for two through twelve stations, evaluates the rival scores, and checks the sequence of replacements for up to 100 units. [Results](checks.txt). The ordinal proposition rests on the proof above.
