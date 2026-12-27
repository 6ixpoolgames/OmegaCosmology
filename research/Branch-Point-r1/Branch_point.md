# Can a general agent replace another source of futures?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [Asymmetric empowerment](../Asymmetry-r1/Asymmetry.md)*

**Two agents can eventually build all the same equipment and still be worth more together.** The cost of losing the second agent can grow even after a perfect copy is working in its place. What matters is how much activity depended on the original being ready when and where it was.

There is a converse. If the substitute can reproduce the complete process with a fixed delay and production has a finite long-run rate, a lasting deficit in that rate is impossible. This gives a test for the original claim in Gradient Ethics §§9–10.

## 1. The threshold in the agency argument

Section 10.2 describes an agent that can reliably affect the processes that determine what future agents can do. That includes building a tool which lets its successors build a wider class of tools. It does not require the agent to have general intelligence.

There are three distinct capabilities here.

1. **Branch-point agency.** The agent can reliably change the future means of acting. A narrow device that can establish or terminate an entire line of builders can pass this test.
2. **General construction.** One architecture can realise any specified effective policy on a given interface, with enough preparation and resources. A [workshop construction](Universality.md) makes this precise. A general computer without a physical route to the necessary switches fails this test of agency.
3. **Functional replacement.** From the present at issue the agent can obtain the instructions, inputs, equipment, cooperation and time needed to reproduce another process and its consequences, after accounting for the work displaced elsewhere.

The first can be a route into the second. The second is insufficient for the third. Conversely, a simple spare can replace a particular broken switch without being a general constructor. None of these abilities fixes which ends the agent will pursue.

### A precise sense of reaching everything eventually

Fix a family of physical tasks, a supply rule and a test for finishing each task. Include the ability to construct the next tool among the tasks. Write $A\leadsto B$ if starting with A one can establish a working B with its required interface and continuing supply conditions in finite time. For this result take certain success, tasks that permit a finite setup delay and programmes that can be composed. In particular the first construction must leave the inputs required by the second available. Count consumed stock and elapsed time. For probabilistic guarantees or fixed deadlines the entire composition must still pass the stated test. Two independent 99% successes yield only 98.01% joint success.

Suppose a builder U can carry out every task in the family and one of those tasks is establishing U itself. Then

$$
\boxed{A\text{ can carry out every task in the family}\quad\Longleftrightarrow\quad A\leadsto U.}
$$

Necessity follows by selecting the task of establishing U. For sufficiency, establish U and then run its programme for the requested task. More generally, if A and B can establish one another on those terms, their sets of eventual tasks coincide. In a finite construction graph the mutually accessible classes can be found by grouping states that can reach each other. Any class reaching every other class is unique.

This elementary fact puts the threshold in a useful place. A comparatively simple precursor can already have the *eventual* range of a universal builder as soon as it has a workable route to constructing one. The step can be acquiring a single capability. The result assumes the existence of a universal builder for the chosen domain. It promises neither a procedure for finding a useful programme from an arbitrary wish nor success under a fixed resource ceiling.

The quantifiers are important. For each task there can be a different feasible policy. One policy need not realise all incompatible tasks, and a reached state cannot recreate a different history of arriving there. In stochastic systems, a nonzero chance of reaching each target is weaker still. What changes at a branch point can be the **probability, cost and time of access** to targets already in the support.

For instance, a fair uncontrolled source already has all $2^n$ binary words of length $n$ in its support. The chance of any specified word is $2^{-n}$. A programmable source with enough input capacity can produce each requested word with certainty, but a fixed request and a deterministic response supply zero fresh entropy. If a request itself is drawn at random, count it once. A large repertoire of policies can therefore change future production without adding any immediate log lushness. This is why a test of general agency must ask what can be selected in response to a specified task.

## 2. A general obstruction to permanent replacement costs

Compare two policy families from one present. One keeps a source available. The other replaces it. Let $P(T)$ and $R(T)$ be the suprema of whole-history log lushness in bits through time $T$ over the respective feasible policies. Use the same input laws, resource budgets and accounting for the wider field. We compare envelopes here. When the same schedules attain each horizon, as below, the comparison is also between those two ongoing schedules.

Suppose replacement can reproduce any kept history law through $T$ by time $T+d$, losing at most $k$ bits, with $d,k$ fixed independently of $T$. One sufficient condition is that the kept records can be recovered from the substitute's records with at most $k$ bits of conditional entropy in a coupling. Then $P(T)\le R(T+d)+k$ by the entropy chain rule, including for suprema approached only in a limit. Merely displaying the same final object does not give this condition.

For $T\ge d$ the possible advantage of keeping the source satisfies

$$
\boxed{P(T)-R(T)\le P(T)-P(T-d)+k.}
$$

**Finite rate.** If $P(T)/T\to r<\infty$, divide by $T$. The right side divided by $T$ tends to zero. Replacement cannot suffer a positive asymptotic deficit per unit time. If the keeper can also use every replacement strategy, the two rates are equal. A finite offset can still decide the ranking. With a bound of $b$ bits of new history per tick under every plan, and with each plan's earlier segment feasible at the earlier horizon, the advantage is at most $bd+k$.

**How much growth would a persistent loss require?** Suppose instead that $P(T)-R(T)\ge cT$ for all sufficiently large $T$, with $c>0$ and $d>0$. Then $P(T)-P(T-d)\ge cT-k$. Sum this inequality down the progression $T,T-d,T-2d,\ldots$ to obtain

$$
\boxed{P(T)\ge\frac{c}{2d}T^2-O(T).}
$$

Quadratic growth is necessary for a fixed delay alone to sustain a linear cumulative loss. It is attainable. Faster growth by itself does not establish a loss. The replacement could catch up sooner or exploit a different route entirely.

## 3. One late copy in an expanding field

Consider a nearest-neighbour cubic lattice in $s$ spatial dimensions. Every site has a blank controller, a finite local supply for commissioning, links to immediate neighbours and one fresh trial. A working controller can commission its neighbours one step later. New controllers have precisely the same ability. A site can run its trial once on activation. The result is an independent fair bit. Communication, relay construction and the clock are deterministic here. Inactive sites keep their supplies. No clock tick awards value on its own.

Start with a ready source at the origin and a second site one step to its right. In one policy the second site can launch at time zero. Under replacement it has to wait one step. **Give the substitute the complete recipe, perfect copying, unlimited local computation and the freedom to build every possible successor as soon as physically reachable.** No other site can launch independently. Both alternatives have the same underlying plant and blanks. Section 4 derives the difference at the second site from the decision of a contributing operator.

Let $B_s(T)$ be the sites within $T$ lattice steps of the origin. By induction no controller can influence a site sooner than its graph distance from a launch. Simultaneous propagation on all edges attains that limit at every horizon. Replacement reaches $B_s(T)$. Keeping the second start reaches $B_s(T)\cup(e_1+B_s(T))$. Every single site is eventually activated either way. A working duplicate is already present after one step.

Fix all coordinates except the first. If their absolute values sum to at most $T$, the second ball extends the first interval by exactly one site on that line. All other slices are empty. Thus the **exact** advantage over the fastest substitute is

$$
\boxed{\Delta H(T)=|B_{s-1}(T)|.}
$$

| Spatial dimensions | Replacement's trials through $T$ | Extra trials from the second start |
|---:|---:|---:|
| 1 | $2T+1$ | $1$ |
| 2 | $2T^2+2T+1$ | $2T+1$ |
| 3 | $(4T^3+6T^2+8T+3)/3$ | $2T^2+2T+1$ |

In two dimensions a single step costs **two additional bits per subsequent tick** in the difference between the profiles. The lost sites change every tick. No fixed location remains beyond reach. No independent veto, recurring mistake, late penalty or permanent loss of the recipe is required.

The distinction between absolute and relative measures matters. In two dimensions the extra bits divided by all bits tend to zero, while the difference in bits grows without bound. The ratio of effective numbers of histories is $2^{2T+1}$. No positive fraction of total production has been shown necessary.

The relay can be very simple. Both sides can also carry an identical general interpreter and working tape, with the same preparation costs and local actuator limits. Extra computation cannot activate an uncommissioned site outside the causal reach of the starting sites. The branch-point effect survives giving both parties general computation and does not require it.

The growth assumption is explicit. The infinite calculation uses an unbounded prepared medium with finite resources per site. For every finite horizon a finite box containing the relevant balls suffices. On any one fixed finite connected board, both policies eventually activate the whole board. The trial advantage then vanishes. A deadline, a new supply or continuing production matters to any stronger conclusion about a finite universe.

## 4. Make the second start an economic decision

Why should independence buy a one-step lead? Use the [one-encounter stewardship apparatus](../Asymmetry-r1/Stewardship.md) with the following explicit coupling. The second site must be calibrated during the initial preparation window to launch at time zero. Only an operator already there can finish that preparation in time. The centre can send a perfect replacement from the adjacent origin in one step. It may skip all early preparation and keep its twenty trial positions in ordinary operation. A binding choice of operating terms at the second site is available before preparation. There is no earlier route for another builder or a compulsory order to do the work.

The operator gives up 3.5 expected separate trials to calibrate. Its later private project is one of eight equally likely possibilities. A fixed assignment matches with probability $1/8$. A freely directed switch provides one matching position and, with probability $1/4$, a harmful opportunity to take one additional position at a cost of two other trials. The operator takes it. Each switch occupies a four-position module. These jobs use the original twenty slots. The new lattice trials do not accrue to the operator or alter the preparation cost.

With $q$ fixed assignments and $x$ switches, participation requires $q+10x\ge28$, while $q+4x\le20$. **No offer retaining every final choice can secure early launch.** The worker can decline and cannot retaliate. The centre can determine every later relay's ordinary operating programme. It need only relinquish the indicated local choices during the first preparation.

For a deterministic offer at least two switches are needed. Two switches and nine fixed assignments give strict participation and yield nineteen early trials in expectation, against $20+3.5=23.5$ if the centre waits. The whole cost is 4.5 bits. In two dimensions the resulting lead is

$$
2T+1-4.5 .
$$

It is negative at tick one and positive at tick two. Even optimising over hidden allocation lotteries, the least possible cost of securing certain participation is $25/6$ bits, attained at indifference as in the previous study. The first winning integer horizon is still two. Randomly making a publicly rejected offer mixes in the waiting outcome and cannot reverse an unfavourable sign.

**Give the centre its own reason.** Assign each additional lattice trial to the centre's work without changing the number of trials. The centre's best deterministic offer is three switches and no fixed assignments. It keeps 14.75 of its twenty early positions. The 5.25 private cost is beaten at tick three. With the previously available lottery over two and three switches, the private cost falls to 4.9, beaten at tick two. A small increase in the chance of three switches secures strict participation and still costs less than five. If instead the centre values none of the extra lattice work, its private reason disappears while the whole comparison remains the same. No preference for independent agency is used in either ranking.

This example derives a price for delaying one particular contribution. If the centre can launch its own relay at the second site on time, its controller can reproduce the entire expansion for zero loss. If the centre can obtain the same cooperation through a protected alternative, charge that alternative. The experiment does not show that every useful controller must have independent ends, or that descendants must remain free of a common charter.

## 5. The three distinct problems of substitution

* [A missing recipe](Universality.md) can defeat a constructor capable of realising every policy in the relevant family. Giving it the actual settings removes that problem.
* A missing starting position can have a growing cost even with the entire recipe. This note gives the sharp dimension dependence for one apparatus.
* [A moving opportunity](Moving_front.md) can produce a rate difference with a bounded number of trials per tick. There the complete process itself cannot be replayed at a fixed delay, although every finite output word remains possible.

For the original [asymmetry question](../Asymmetry-r1/Asymmetry.md), this replaces a claim of inherent indispensability with a test. Can the proposed substitute establish the relevant process, including its inputs, relationships and timing, at a cost that stays below the benefit of replacing it? General construction answers only part of that question.

[Verification](verify.py) · [Results](checks.txt)
