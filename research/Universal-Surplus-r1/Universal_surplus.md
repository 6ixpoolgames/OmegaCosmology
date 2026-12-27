# Can the physical need to keep producing force a surplus of lushness?

*Omega Cosmology · Research note 68 · 20 December 2026 · Book I §§2, 8–11*

**The universal positive claim fails.** Every working contact in the example below opens a new physical exit, produces more history entropy than a blocked contact and supplies the material for making further producers. The machinery charges nothing extra for engagement. Yet every programme with a positive chance of indefinite descent eventually loses to ordinary operation. On the same apparatus every indefinite lushness maximiser loses the lineage with probability one.

The reason is measurable. Enough contacts have to be brought into working order to keep the lineage going. Concentrating production that far costs more launch alternatives than the working contacts generate. The first few improvements in access still pay.

[Derivations](Proofs.md) · [General criterion](Replacement_balance.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. Remove the separate price

[Note 67](../Access-and-Descent-r1/Narrowing_margin.md) left a question about the opportunity cost of the work. Perhaps a separate use worth two bits was doing all the work in the negative example. Remove that supply entirely. Keep the four sites, two carriers, ten fuel units, five rounds, six launch placements, charge conservation, product records and two delivered parts per kit of [note 66](../Access-and-Descent-r1/Proofs.md). Every active child inherits the same ability to make kits. A common installation provides all potential child sites. Unoccupied sites keep working. They cannot restart a lost template.

The chance of separating the carriers into different rows is q. Uniform launch gives $q_0=2/3$. A template can increase q up to one. When separated, all ten contacts can move a carrier and deposit a component. Otherwise every contact is blocked. Sorting costs only the alternatives it physically gives up in the placement.

| Contact | Neutral A | Neutral B | Delivery | History bits |
|---|---:|---:|---:|---:|
| Blocked | 1/2 | 1/2 | 0 | 1 |
| Working | 5/8 | 1/24 | 1/3 | 1.143156 |

All three products are retained. There is no extra ticket selecting them. An emission in the delivery mode moves a carrier and compensates its charge. The neutral modes are two distinct routes. Their effect can extend to which broken successor gets a spare in §4. The [physical construction](Proofs.md) uses a reversible rotation of the very same output modes at each contact.

If a working contact adds g bits, the additional joint history entropy of a job over uniform loading is
$$
d(q)=10g(q-q_0)-D_{\rm KL}(\operatorname{Bern}(q)\Vert\operatorname{Bern}(q_0)).
$$
The first term pays for access to the extra exits. The second is the exact launch entropy sacrificed. At full sorting the ten contacts gain 0.477186 bits over their ordinary use. The change from six placements to four gives up 0.584963 bits. The net is **−0.107776 bits**.

A milder tilt to $q=5/6$ gains over 0.13 bits. We therefore have genuine profitable manufactured access on this board. The question is whether enough of it remains profitable to replace the machinery that provides it.

## 2. Let every policy compete

First use constant kit reliability of 72%, independently recorded for every potential kit, including unused slots. There is no spare repair in this first comparison. The delivery law gives 1.416671 kits on average in each separated job. The mean number of working successors is $1.020003q$. Reaching replacement requires mean separation at least 0.980389, apart from the founding stock.

At replacement the best gain is already negative. Concavity and a single tangent to d give the following bound through **every** deadline, for every policy, including feedback from all preceding outcomes. Let $N_n$ count engaged jobs and $\Delta H_n$ be the gain in whole-installation history entropy over ordinary use.
$$
\Delta H_n\le 3.14909-0.016211\,\mathbb E N_n .
$$
Every policy with a positive chance of permanent descent runs an unbounded expected number of jobs. Its deficit therefore tends to infinity. An optimal programme at any deadline can at least match ordinary operation, so its expected number of jobs is below 194.26, independently of the deadline.

A second calculation bounds the optimal preparation at every remaining horizon by $q<0.957$. This gives the stronger numerical comparison below.

| Policy on this same hand | Probability a line remains at generation 1,000 | Probability of permanent descent |
|---|---:|---:|
| Sort fully on every job | Greater than 6.42965% | Between 6.429650% and 6.429651% |
| Maximise history entropy through generation 1,000 | Less than $4\times10^{-11}$ | The policy ends at its deadline |
| Maximise under the fixed-policy indefinite comparison | Less than $4\times10^{-11}$ | Zero |

This is a strict loss of an attainable chance of survival. Neither uncertainty about the optimiser nor a tie is involved. The original ring fixed expected reproduction at one for every action. Here agents can change it, and the best attainable mean is strictly above one. The unassisted alternatives remain productive after the last line disappears.

## 3. Is the sign tied to some detail of copying?

Change only the scattering of neutral products at working contacts so that A, B and delivery each occur with probability one third. Keep all resources, allowed controls and reliability fixed. The distribution of every delivery count at a given q remains unchanged. So do the physical chances of reproduction and the best attainable survival probability.

| Measured quantity | Uneven neutral outputs | Balanced neutral outputs |
|---|---:|---:|
| Additional bits per working contact | 0.143156 | 0.584963 |
| Additional bits at full sorting | −0.107776 | +1.364913 |
| Highest additional bits compatible with mean replacement | −0.016211 | +1.377368 |
| Probability of permanent descent under the best physical survival rule | 6.43% | 6.43% |
| Limiting chance of continuation under the finite-deadline lushness optima | 0% | 6.43% |

The sign is strict over open intervals of contact probabilities and reliability. Each column is a separate apparatus. The competitors within each column start from the same present. A controller able to retune the neutral scattering would have a larger policy set. The negative conclusion already follows within the first column alone.

## 4. Put the repairs back

Now use the declining repair opportunities and copying errors of note 67. The useful setting starts disabled. The spare comes from an unmatched delivery made by the job itself. With thirteen connected paths and copying disturbance parameter one half, permanent descent is possible. With twelve it is impossible. The surviving ancestries have to use the sorter repeatedly, and the number of actual repairs along even the least repaired surviving line grows without bound.

All these statements survive the change of neutral scattering. So does the proof that a continuing population earns on average one generation of passive lifetime per generation. The [whole-field calculation](Proofs.md) now gives, for every policy with diverging expected work,
$$
\lim_{n\to\infty}\frac{\Delta H_n}{\mathbb E N_n}
=\frac{10g}{3}-\log_2(3/2).
$$
The dividing line is **0.175489 bits per working contact**. Both machines open an extra route. Both use it to renew their own generative capacity. One clears that line and the other falls short. This is a direct test of the proposed implication from strong prototeleology, the persistence filter, robustness and recursive production to a positive net surplus.

## 5. What remains universal?

A lineage that lasts must replace what it uses to continue, allowing for its initial stock. Under the specified accounting, this puts a lower bound on its net production exactly when the physical jobs capable of doing that replacement satisfy a further inequality. [Note 69](Replacement_balance.md) gives a test for all combinations of jobs and several kinds of successor. It can certify a positive bound without solving for the optimiser.

The example concerns the loss of a productive capacity. A world that becomes entirely silent on losing its last capacity is a different comparison. Nor does this result establish the sign for life in our universe. Each finite instance has a finite circuit and a common supply. The asymptotic argument assumes continued supplies and retained distinct records. It settles a universal implication in this physical model class. Its application to a real system depends on which competing uses, interventions and records actually exist.
