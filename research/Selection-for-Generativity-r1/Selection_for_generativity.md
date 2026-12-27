# Can selection favour generative generativity?

*Omega Cosmology · Research note 54 · 18 December 2026 · Book I §§2.2, 8.3, 9 and 12.4 · Book II §4*

**Yes. In a finite population, a rule that lets successors build further successors can spread from a single founder, raise the rate of whole-field lushness and keep doing so after every original workshop has disappeared.** No participant measures lushness. A receiver either has enough energy to operate a copying switch or it does not.

The same switch can select in the opposite direction. The difference is whether a dispersed pulse can still start a receiver on its own. The model also gives a case in which the ability to build passes one generation further than the optimum for lushness.

[Interactive calculation](Explore.html) · [Proofs and checks](Proofs.md) · [Verification code](verify.py) · [Recorded results](checks.txt)

## 1. The question

Chapter 9 shows that giving a maker the ability to make further makers can increase the effective number of histories accessible from a present. Its controller would do just as well if it had no descendants. What would make that ability spread?

An easy way to get a positive answer is to pay an organisation for each bit it produces. That would teach us little about how such a tendency could arise before anything had an interest in it.

Instead, give every organisation the same number of sites, the same number of operations per site, the same energy per output and the same number of possible successors. Let every original organisation retire. Only the rule carried forward can change in frequency.

There are two generations in this argument. **Within a season** a workshop can commission another workshop. **Between seasons** a whole line of workshops can pass its construction rule to the next line. A station that increases its line's history entropy has no automatic right to found another line.

## 2. The apparatus

Use the line of [note 30](../Local-Generativity-r1/Local_line.md). There are T rounds and M = T + 1 stations. One workshop starts at the left. All other stations already work. Each rightward link receives one recorded command in each round, including links that cannot act. In the inherited rules all commands are independent fair bits.

The boundary workshop converts its right neighbour on a positive command while the inherited depth limit permits. The new workshop can build starting next round. A limit of one allows the founder to build. A limit of two allows its child to build too. The same counter and contacts are present on every line. No rule needs to know how much time remains.

Every station sends two equal pulses per round. Each pulse is equally likely to go left or right. The chance that they go to different ports depends on the current operation.

| Station during the round | Chance of different ports | Bits in the ordered pair |
|---|---:|---:|
| Ordinary | 1/16 | 1.337290 |
| Operating workshop | 1/2 | 2 |
| Either station during conversion | 1/64 | 1.116115 |

The first direction and whether the directions differ are fresh conditional on the operating mode. All four ordered pairs occur in every mode. The two arrival slots remain distinguishable even at a common port. A conversion uses the same two stations and reduces their joint production for that round.

### Which line supplies a successor?

After the pulses are routed, a physical selector picks one station, one round and one of its two ports uniformly on each line. Occupancies have been stored in identical receivers. The selection is independent of production. No builder has advance access to the address.

It takes two units to start the selected switch. Each arriving pulse supplies one. A unit already in reserve is still available with probability θ. All ports, sources, reserve losses, unused arrivals and selector records are accounted for. A receiver can store the two arrivals until the common decision time.

If the pulses split, the selected port gets one. It works exactly when the reserve survives. If they stay together, the selected port gets both half the time and neither half the time. It works half the time for any reserve. Thus for a pair that splits with probability x,

$$
s(x)=\tfrac12+(\theta-\tfrac12)x.
$$

**A better chance of separating the pulses helps when the reserve usually survives. It hurts when the reserve usually fails.** The threshold follows from the two-unit requirement. More generally, if zero, one and two arrivals start a receiver with probabilities $r_0,r_1,r_2$, the slope is $r_1-(r_0+r_2)/2$. Diminishing returns favour spreading. Complementarity favours concentration.

Put N lines on a ring, N at least two. At the end of each season a uniformly chosen neighbouring pair competes for the two new positions. If just one switch starts, its line supplies both rules. Otherwise each supplies one. All other lines supply one each. Both positions have been provisioned in either case. All the old lines are retired.

In the **blind comparison** the two activation signals are assigned to the competitors in random order. In the direct comparison each signal goes to its own line. The same fair routing bit is physically produced and retained under both settings. There is no change in the total number of children or tickets. This control isolates the effect of returning a contribution to its source. In both settings we can also allow the same errors during copying.

## 3. The first result

Let H be the joint history entropy of a line during production. Let Q be its expected number of split pairs. The probability of activating the switch is

$$
s=\tfrac12+(\theta-\tfrac12)\frac{Q}{MT}.
$$

Compare two heritable depth limits. With a reliable reserve, **whenever the deeper rule generates greater H, it is more likely to supply the next generation**. This implication holds for all T in this family. It uses the concavity of binary entropy and the conversion costs. The [proof](Proofs.md) shows where it stops applying.

There is a stronger contest. For any given limit d, supply T = 4d + 8 rounds to both competitors. Give the limited rival access to the entire previous record, adaptive scheduling and even control of the probabilities of its link commands. The deeper line builds whenever a fair command permits. It beats every such rival on H. With a reliable reserve it also beats every one on the chance of supplying a successor.

The deeper line also meets Chapter 9's test for compounding. Compare it with a line that keeps its founder working and never builds. At the start of round t, the deeper line has on average $(t-1)/2$ extra workshops. Each adds $g=1-h(1/16)$ bits per working round, where h is binary entropy. In every round a conversion costs $c=1+h(1/16)-2h(1/64)$ bits with probability one half. The extra bits produced in round t are therefore $[g(t-1)-c]/2$. The first round incurs a loss. The gain per round then rises by **0.33135 bits each round** through the deadline. The line has room to expand throughout this comparison.

At d = 2 the deeper line has at least **9.715 bits** more production breadth and at least **1/68** more probability of activation when the reserve always survives. These are improvements over upper bounds on the rivals. A larger proposed limit can require a larger apparatus.

## 4. The difference between selection and maximisation

Here are the actual inherited rules on the seventeen-station line with sixteen rounds. The reserve is present. Every new builder acts on fair commands until the limit is reached.

| Depth allowed | Joint production bits | Activation probability |
|---:|---:|---:|
| 1 | 638.51917 | 55.44003% |
| 2 | 645.36728 | 56.30752% |
| 7 | 660.95147 | 58.36699% |
| 8 | 661.33158 | 58.43492% |
| **9** | **661.39613** | 58.45740% |
| **10** | 661.35239 | **58.46038%** |
| 11 | 661.30443 | 58.45838% |
| 16 | 661.26837 | 58.45588% |

Depth ten can spread against depth nine while earning 0.04374 fewer bits per line. The last opportunity to build can pay for the receiver after it has ceased to pay for the field. With perfect copying a population containing only these two rules moves in expectation towards the lower-breadth rule.

There is also a uniform bound in the other direction. **In this apparatus the best inherited depth for activation is always within 0.774 bits of the best production policy with fair commands**, even when that policy knows the deadline and can turn building off at the ideal time. The bound holds for every season length T. It compares the best rule for activation with the best scheduler. A population can take a long time to discover that rule and can lose it by chance.

## 5. What changes in a population?

If neighbouring types i and j meet, the first supplies on average $1+s_i-s_j$ copies of its rule before copying errors. The expected change in the total production capacity of the next population, measured in bits per season, is

$$
(H_i-H_j)(s_i-s_j).
$$

This is a local version of the selection term in the [Price equation](https://arxiv.org/abs/1204.1515). We can calculate both factors independently. The new content lies in deriving their signs from the same apparatus.

Compare complete histories from a common population. All selections, copying trials and command records enter once. Future inherited rules depend on the entire record already counted. Consequently a higher expected sum of H across the next lines is exactly a higher contribution to the next increment of joint history entropy. The [proof](Proofs.md) establishes this accounting before taking any limit.

### Can it arise one step at a time?

Start with every limit at one. At each copying, let a small symmetric error raise or lower the limit by one, staying at the endpoint on an outward error. Allow depths one through D.

For any D, give each line at least 2D + 2 rounds. With the probabilities above both measures strictly increase through D when the reserve is reliable. In the stationary population **each deeper type is more frequent on average than the type immediately below it**. Blind assignment gives equal mean frequencies. A depleted reserve reverses the ordering.

The same proof works if the initial limit is zero and the founder can only produce. A copying error can enable the first build. A later error can enable the child to build. Each additional step can spread before the next exists. This assumes the necessary contacts and machinery are already present. The result concerns mean frequencies in a finite population. An individual history can lose a useful invention.

### What happens if we admit every depth, including the mistakes?

Let a copy instead be overwritten with a uniformly chosen depth from one to sixteen with probability 1%. This is a separate variation mechanism. The distribution is identical under both assignments. It includes every depth with a physical effect on this line.

With the reserve always present, direct assignment earns **more than 0.115 additional bits per season in the long run for the entire population**, for every finite N at least two, with one contest per season. The proof includes the pairwise reversals in the table. Starting from a single common type, the gain is already strictly positive by the third season. With an empty reserve the loss exceeds 0.115 bits per season.

There is a general version. At any fixed positive redraw probability below one, the sign holds for all sufficiently long seasons with all depths one through T. The population can reach the rare costly depths. Their disadvantages cannot cancel the gains over the entire range. See [the large-season bound](Proofs.md).

### Change the time available

Suppose a unit in reserve survives each wait with probability three quarters, independently. After two waits the chance of retaining it is 9/16. After three it is 27/64. One extra wait reverses selection. The table gives numerical stationary differences against blind transmission in bits per season for two lines and sixteen rounds. The one-step case uses a 10% chance in each direction. Both sides of each comparison have the same reserve law.

| Reserve available | One-step changes, depths 1–7 | 1% redraw, depths 1–16 |
|---|---:|---:|
| Certain | +0.56889 bits | +0.44940 bits |
| After two waits | +0.07056 bits | +0.05659 bits |
| Half the time | 0 | 0 |
| After three waits | −0.08849 bits | −0.07135 bits |
| Never | −0.58186 bits | −0.47796 bits |

## 6. A control that removes the entire gain

Reproduce each pair by drawing one fair direction and a separate uniform ticket from 64 numbers. Flip the second direction on one, four or thirty-two ticket values according to the mode. Keep the complete ticket for every pair. Every direction, switch success and succession probability has the previous law.

The history now supplies exactly seven fresh bits per pair in every mode. All subsequent choices of direction follow deterministically from these records. With the fair link commands and the same auxiliary records, the whole-field difference between assignments is zero at every season.

The inherited tendency can look exactly as strong in this second apparatus. A conclusion about selection for whole-field breadth requires a physical account of the source of the alternatives. This repeats the warning of Chapter 8 inside an evolving population.

## 7. Interpretation

The model establishes an existence result for the persistence filter. An organisation can spread by transmitting the ability to make further generators. The resulting population can produce more joint history entropy per season without any participant measuring it. The critical physical questions concern the return on an additional route, which programme receives the benefit, and how the underlying distinctions are produced.

All arrays, pulse sources, clocks, storage and replacement sites are supplied on the same terms. They are finite for each finite run. The continuing rate assumes replenishment. A cumulative advantage can repay a fixed overhead while it lasts. The model gives no autonomous origin of its circuitry, victory over all thermal competitors, universal increase in generativity, derivation of wanting or ethical obligation.

The result supplies a direction that can emerge before purpose. The next physical test is to measure how the probability of a successful handover changes when the stored reserve decays, keeping the production laws fixed. A failure of the predicted reversal would challenge the proposed mechanism directly.
