# How much physical adjustability is needed?

*Omega Cosmology · Working note · 21 December 2026*

**Local priority and transitivity force a strict comparison exactly when the available local improvements connect the worse policy to the better one in the right direction.** The earlier open-neighbourhood assumption is sufficient and can be much stronger than necessary. Even independent control of every branch can be insufficient when the available settings are too coarse.

[Earlier sufficient condition](../Universal-Law-r1/Overlap.md) · [Balance law](../Universal-Law-r1/Balance.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. What needs a physical justification?

The balance equation compares two complete laws directly. It needs no interpolating policy. The extra issue arises when we try to derive the ethical authority of the whole comparison from ethical judgments about smaller continuations.

Fix a present, end, physical comparison and specified set of local strict tests. Draw one vertex for each feasible course. Draw $X\to Y$ when an accepted test establishes that $Y$ strictly improves a subfuture at fixed reach probability with all outside consequences unchanged. By the chain rule every arrow increases the whole log count. Include all costs of configuring a device. A setting chosen only once a branch is reached can leave the other branches unchanged. A stored controller modified before the fork may not.

A path is a sequence of comparisons between alternatives from that same present. Each alternative must be physically admissible. No one has to implement the alternatives in sequence, go backward in time, or actually calculate the chain. A historical accident need not be reversible.

**Exact criterion.** Among strict transitive relations respecting these arrows, $Y$ must outrank $X$ iff there is a directed path from $X$ to $Y$. A path suffices by transitivity. With no path one may add the arrow $Y\to X$ without creating a cycle. Its transitive closure is a valid strict relation. This statement concerns just these premises. Additional ethical axioms can rule out a reversal.

On a finite menu all strict verdicts follow iff every pair on adjacent distinct entropy levels already has a direct arrow from the lower to the higher. There can be no strictly intermediate step between those levels. Conversely, select one vertex at each intervening level and apply transitivity. No inference uses ties. A connected graph of branch groups and a connected graph of feasible undirected changes can both miss the required directed path.

## 2. Three switches and one missing comparison

A common device first records one of three equally likely arms. Once an arm is reached, its local controller can leave its source idle or enable a fixed run of fresh fair binary results. The three lengths are 2, 2 and 3 respectively. Take all eight combinations as available contingent policies. Assume matching clock, deterministic padding and no other differences outside the selected arms. The enable decision is deterministic conditional on the arm and policy. No extra draw selects a policy. This is a finite stochastic control model, with a restricted menu by construction.

Grant every two-arm comparison, even if the two arms do not share their own intermediate decision point. Write $(x,y,z)$ for the conditional entropies in bits. The complete entropy is $\log_2 3+(x+y+z)/3$.

| Course | Conditional bits | Bits above the common fork | Complete histories |
|---|---|---:|---:|
| B | $(0,0,3)$ | 1 | 10 |
| A | $(2,2,0)$ | 4/3 | 9 |

A wins by one third of a bit. Every arm changes. The conditional sums 3 and 4 are adjacent levels, so there is no chain of strict improvements on proper subsets.

The raw support count $2^x+2^y+2^z$ honours every strict local comparison on this menu. With two 2-bit devices the count increases with the number enabled. With a 2-bit and a 3-bit device, the sums $0,2,3,5$ have counts $2,5,9,12$ in the same order. Yet the count prefers B overall. This is a witness to an implication failure. It supplies no reason to replace Shannon as the measurement of lushness.

Exactly one of 26 strict whole-field comparisons escapes the local tests. The problem survives complete overlap among pairs and independent settings on each branch.

### One extra setting

If the third arm can also produce one fair bit and a second only on heads, the three conditional probabilities are $1/2,1/4,1/4$, giving 1.5 bits. Then

$$
(0,0,3)\longrightarrow (2,0,1.5)\longrightarrow (2,2,0).
$$

Each step changes two arms and gains one sixth of a bit overall. The two local judgments now force A over B. A third setting anywhere strictly between one and two bits works. The result applies if that intermediate policy is available from the same present. Equipping the restricted device with new hardware would change the problem. Transferring the verdict back would require a separate principle about whether unused alternatives can change a comparison.

## 3. A single adjustable branch can suffice

This sufficient condition was developed with Sol. Fix reach probabilities and use $z_i=p_iH_i$ in root bits. Assume one branch can be compared together with each of the other changing branches. Every required combination of settings must be available with the remainder unchanged. The other branches need only their initial and final settings.

Let $k>0$ other branches change, each by $d_i$ in $z_i$. Let the adjustable branch start at $x$ and finish at $y$. The total lead is $S=y-x+\sum_i d_i>0$. Set $c_i=S/k-d_i$. Change branch $i$ once, accompanied by a change $c_i$ in the adjustable branch. These changes sum to $y-x$. Every step gains $S/k$.

**Range.** If the adjustable interval contains $x,y$ and its width is at least $\max_i d_i-\min_i d_i$, the changes can be ordered to stay inside it. If both a positive and a negative change remain, failure of both to fit would imply that their magnitudes sum to more than the width. But this sum is their difference, at most the stated span. If only one sign remains, the endpoint guarantees room. Repeat until finished.

**Resolution.** The adjustable settings can even form a finite grid containing the endpoints. Apply the range condition to its span. Let $\gamma$ be its largest adjacent spacing in root bits. Round each intermediate target down to the nearest available level. Each error belongs to $(-\gamma,0]$, so each actual step gains strictly more than $S/k-\gamma$. Thus $S\ge k\gamma$ suffices. A smaller lead may still admit a chain. When $k=1$ the direct substitution suffices.

This is a comparison-specific requirement, independent of the number of unused branches. As an illustration, on equally likely arms let each ordinary branch supply zero or one bit, and let one branch supply two fresh independent binary results with a shared adjustable bias. In the ideal continuously adjustable model its conditional entropy spans zero to two bits, enough to accommodate all ordinary changes. A finite dial instead certifies leads satisfying the spacing test. The actual dial, timing, common resources and unaffected histories are physical assumptions.

## 4. What observation can establish

An observer can regroup records to identify a candidate conditional comparison. Regrouping does not equip the apparatus with an absent setting. Dense parameters need not give dense reachable consequences if feasible interventions are coupled. Equally, coarse discrete equipment can be sufficient for a particular comparison.

Two distinct claims are available. One can assert that whole-field lushness has ethical authority directly, and test its implications on whatever policies exist. Alternatively one can seek to derive that authority from local strict judgments alone. The latter requires the comparison path, an additional ethical extension principle or a different premise. No such premise is required to calculate the whole-field sign.
