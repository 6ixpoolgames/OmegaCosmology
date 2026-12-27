# A correct forecast and a wrong decision

*Worked example · 15 December 2026*

A controller can forecast the complete record available to it, under every policy it can implement, and still get the sign of the whole-field comparison wrong. Even an audit of the apparent source of every downstream result can miss the decisive physical distinction.

This is an analytical example and a numerical check. It establishes possibility. It does not establish how common such mistakes are. The historical target is v4.2B §19.11, Prediction 19.1. That prediction asks about the frequency of suppression under thinner models. Here the test is whether a correct forecast at a given boundary identifies the better intervention.

## 1. Two uses of a workshop

Start before any draws. A controller can keep three jobs for itself or use the same equipment to meet an outside order and commission a network of workshops. The comparison runs through completion of the network's work.

The incoming order $D$ consists of three recorded fair bits, present under both policies. If the line is closed, the local workshop makes three fresh independent binary routing decisions $L$. If it accepts the order, those same three actuators must follow $D$, so $L=D$. This charges three bits of ordinary production. Both routes consume the same three slots.

Beyond the gate are four generations of prepared sites, with $1,2,4,8$ sites in successive generations. Every site gets an independent fair instruction $W_i$ recorded upstream. Every site does one job and returns one binary receipt $Y_i$. A receipt records the actual route taken by the product. There are fifteen jobs on either policy.

* Closing the line leaves all sites following their instructions.
* Opening commissions the root. Each commissioned site fits its left child for independent work. It also fits its right child if its own product took route 1. A terminal site makes its product and has no children.
* A common physical flag $Z$, drawn fairly and recorded before the choice, determines the equipment delivered to the sites. On $Z=0$ a commissioned site still follows its instruction. On $Z=1$ a commissioned site can settle a fresh question. The other sites always follow their instructions.

The first implementation supplies a fresh fair bit **only at a site that uses it**. A site using the bit routes by $Y_i=W_i\oplus E_i$, where $E_i$ is the new bit. Otherwise $Y_i=W_i$. A finite circuit can implement this with a blank register conditionally rotated into an equal superposition and recorded on orthogonal paths. A controlled permutation routes the product. The record of a used $E_i$ is already determined by $W_i,Y_i$. Installation flags are determined by placement in the tree, the gate and earlier receipts.

Every site, work slot, blank, coupling and opportunity to take a route is in the common hand. The selectors, diagnostics and their costs are specified below. All other steps are determined by the recorded inputs. This is a finite ideal circuit. Further emissions, memories or alternative uses of the supplies in a physical realisation would have to enter its account.

### What the controller sees

It receives $D$, its own actions and results, and **every** receipt $Y_i$. The receipts arrive too late to change the initial choice. It does not receive the upstream instruction log $W$. There is no independent entry allowing a message to be written on that log. Each next $Y_i$ is fair conditional on all earlier receipts, the gate and $Z$. This holds for a fresh draw and for copying the next unseen, independent fair instruction. Induction gives the identical uniform law on all 32,768 receipt sequences. Even the exact law of which sites were commissioned follows from these observations.

For fixed open versus fixed closed, the controller therefore sees a loss of three bits. Its forecast is right. Its inference about the whole is wrong.

### What the whole record contains

The mean number of commissioned sites in generation $j$, starting at $j=0$, is $(3/2)^j$ after opening. Each commissioned parent supplies one certain connection and a second with chance one half. For $d$ generations the mean is

$$
G_d=\sum_{j=0}^{d-1}(3/2)^j=2[(3/2)^d-1].
$$

Given $W$, $Z$ and all prior work, each commissioned site on $Z=1$ adds one bit. All other receipts are determined. The additional whole breadth from opening is therefore

$$
\Delta_{\rm whole}=-3+\tfrac12G_d.
$$

At three generations this is $-0.625$ bits. At four it is **$+1.0625$ bits**. The controller's answer stays at $-3$ throughout. The first three generations would have given it the right decision for an inadequate reason.

The apparent paradox is just conditional entropy. The omitted instruction log has the same marginal distribution throughout. What changes is how much of it the receipts repeat. The number of jobs and the joint law of the receipts cannot tell us that. This joins [note 20 on the present](../Quantum-Omega-r2/Frame.md) to [note 30 on the production of production](../Local-Generativity-r1/Local_line.md).

## 2. Let a participant buy information

A register $S$ ordinarily earns one fresh bit. The participant can use that same register before acting to read $Z$ instead. Then $S=Z$, with no additional bit in the joint record. The cost is one bit relative to ordinary use. The flag was already physically recorded on both courses.

Take the decision to buy the reading as a choice of apparatus setting, without another free selector. Under a deterministic gate, reading and opening just when $Z=1$ gains $-1+(8.125-3)/2=1.5625$ bits against keeping the line closed without reading. It beats the best fixed gate by half a bit. The best policy on the controller's projected record still closes. A full model can value a reading even though the result was already present elsewhere.

Now also allow a physical gate selector to make a fresh recorded choice with any probability $q$. Its complete gain when the conditional advantage of opening is $x$ equals $h_2(q)+qx$. As in [note 43](../Geometry-of-Revision-r1/Geometry_of_revision.md), its maximum is $f(x)=\log_2(1+2^x)$ at $q=1/(1+2^{-x})$. The comparison grants every conditional law given the order and register. Extra conditioning on the order cannot improve the answer since the conditional gains are constant in it.

| Setting | Best probability of opening | Best gain in bits over fixed closure without a reading |
|---|---:|---:|
| No reading | 0.676223 | $f(1.0625)=1.626929$ |
| Read first | 0.111111 on zero, 0.972142 on one | $-1+[f(-3)+f(5.125)]/2=1.667843$ |

The reading still pays, by **0.040915 bits**. A controller that assumes the best uninformed rival must make a deterministic choice overstates the return on knowledge by more than a factor of twelve.

## 3. The adverse control

Build a second apparatus with a bank producing and recording all fifteen $E_i$ regardless of the gate. Use exactly the first routing rule, including which of those bits get used. This is a different physical implementation. Both policies in this comparison start with this bank.

Every observable law above remains unchanged for the same programme. Even an auditor seeing the joint record $D,Z,S,A,L,W,Y$, where $A$ is the gate action, sees the same distribution in the two machines. The unused bank records are the difference.

Given all the bank draws and upstream instructions, every receipt is determined. Opening earns no additional downstream bits. The full deterministic advantage falls to **$-3$**. The paid reading now costs one bit with no compensating benefit, even with the adjustable gate. This is the source-accounting problem in [note 1 §7](../Manufactured-Access-r1/Manufactured_access.md) with a choice of action and a choice of whether to learn.

The table compares opening with closing within each hand. It makes no comparison of the total worth of building one machine from the initial conditions of the other.

| Observation or verdict | Draws produced on use | Draws always produced |
|---|---:|---:|
| Jobs outside the gate | 15 | 15 |
| Receipt entropy under either fixed action | 15 bits | 15 bits |
| Projected advantage of opening | −3 bits | −3 bits |
| Complete advantage of opening | +1.0625 bits | −3 bits |
| Return on reading, with the best selector | +0.040915 bits | −1 bit |

## 4. A price for what cannot be learned inside the boundary

An agent receives no information about which machine it inhabits from any allowed observation, including the reading. The reading reports the local mode $Z$. It cannot tell whether the source works while idle. These are two different unknowns. Do not award fresh physical entropy for the modeller's uncertainty between implementations.

Suppose the agent must use one rule on both machines. Measure its shortfall in each against that machine's best informed **programme**. This benchmark knows the implementation but must pay the same price to learn $Z$. Let

$$
F=-1+[f(-3)+f(5.125)]/2,\qquad B=f(-3)
$$

be their best respective gains. Without buying the reading, the two shortfalls at probability $q$ are

$$
F-h_2(q)-1.0625q,\qquad B-h_2(q)+3q.
$$

Equalising them gives

$$
q_c=(F-B)/4.0625=0.3687183\ldots,\qquad
R=0.3263970\ldots\ {\rm bits}.
$$

This is the best worst-case shortfall even allowing a decision to read based on existing common information. To see it, take a mathematical weight

$$
w=\frac{\log_2(q_c/(1-q_c))+3}{4.0625}=0.5475040\ldots .
$$

Give the first shortfall weight $w$ and the second $1-w$. The greatest weighted gain without reading is $f(4.0625w-3)=0.663644\ldots$ attained at $q_c$. The greatest weighted gain with a reading is $-1+[f(-3)+f(8.125w-3)]/2=0.034393\ldots$. The same bounds hold conditional on each common order. Every worst-case shortfall is at least the weighted one, and $q_c$ attains equality. This weight proves a lower bound. It assigns no physical probabilities to models. A separate physical lottery about whether to buy a reading would change the menu and its benchmark.

Thus no improvement in forecasting the existing interface can remove all regret. The relevant new experiment would trace the source **on the unused path**, including any records or disturbances created by the tracing itself.

## 5. How much of the rest of the world is relevant?

Here is a general consequence for finite, classically recorded interactions. At a common deadline, split the record into the participant's private history $L$, the complete boundary transcript $T$ and the exterior's private history $R$. Include both directions, timing and any shared past needed to screen off the two sides. This last requirement concerns physical accounting. The participant may be ignorant of part of the required transcript.

Suppose for each implementable policy $i$ the law factors as

$$
P_i(l,t,r)=a_i(l,t)b(r,t).
$$

For example, in a finite adaptive exchange, multiply the conditional probabilities of all events on one side into $a_i$ and the other side into $b$. This works when each side sees only its own history and the transcript and the initial private sources are independent conditional on the accounted common past. The exterior can react, learn and change its own policy in response. Its response law at a given transcript must remain the same. Unscreened common causes, omitted signals or interfering quantum alternatives can defeat this factorisation.

By normalisation $P_i(r\mid l,t)=b(r,t)/\sum_{r'}b(r',t)$ on the support. Define the conditional external breadth $c(t)$ of this distribution, the transcript law $p_i$ and $\ell_i=H_i(L,T)$. The chain rule yields

$$
H_i-H_j=\ell_i-\ell_j+(p_i-p_j)\cdot c.
$$

This extends the local-versus-rest accounting of v4.2B §19.11 to a shared response table across policies. It gives three useful tests.

1. **Same boundary law.** If $p_i=p_j$, the local comparison is exact under these assumptions, however much activity the exterior contains. Matching only one outgoing marginal is insufficient.
2. **Bounded return.** If the range of $c$ on relevant transcripts is at most $C$, the missing difference has absolute value at most $C\,\mathrm{TV}(p_i,p_j)$. Split the signed difference into its positive and negative parts. Each has mass equal to total variation. The estimate is tight with unrestricted response tables. A larger known local margin certifies the sign. A small message by itself gives no bound on the amount of future work it can enable.
3. **The exact information required for all numerical gaps.** With the same local laws, two exterior tables $c,c'$ are interchangeable for all policy differences precisely when $c-c'$ is orthogonal to the span of the $p_i-p_j$. For a finite menu the dimension of this span is at most one less than the number of policies. This counts real-valued contrasts. It promises neither a cheap message nor a feasible measurement. Preserving signs alone can require less.

A controller can therefore miss almost everything about the exterior and still know the correct comparison. It can also forecast every available reading and miss the comparison completely. Which omissions matter depends on what that controller can actually change. Installing a diagnostic changes that question and must be evaluated as an intervention.

The finite identity assumes a usable boundary. Extending it to quantum records requires showing which evidence survives the cut. For indefinite profiles, bounds must hold on the relevant common horizons and survive the limiting comparison.

## Checks and limits

[Verification code](verify.py) · [Recorded output](checks.txt). The standard-library script enumerates both implementations through three generations, checks the 32,768 receipt histories at four, evaluates the chain rule including the read register, compares gate formulae with a probability grid and verifies the numerical lower bound.

This example deliberately isolates a missing source. All records and interactions have been specified by construction. No laboratory data are claimed. An additional physical input enabling an audit of the idle bank defeats the indistinguishability result. Whether real controllers can construct such an audit cheaply enough is the next experiment.
