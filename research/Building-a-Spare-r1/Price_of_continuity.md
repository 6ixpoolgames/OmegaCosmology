# What does it cost to keep the last line alive?

*Omega Cosmology · Research note 65 · 20 December 2026 · Book I §§8–12*

**A builder can increase lushness every time it works and still go extinct under the optimal policy. For a class of machines that make further builders, the deciding quantity is how much of that increase the machine must give up to replace itself on average. When the gain exceeds this cost, the chance of extinction falls to zero as the deadline recedes. At or below the threshold the chance of extinction tends to one.**

The apparatus can set the probabilities of its possible production histories. Each new builder can do the same work. All sites have an alternative use. We count the entropy of the entire retained record in bits, including failed attempts and the output of every unused site. The starting stock and deadline are common to the policies being compared. Each deadline gets its own optimum.

[Small board calculation](price.py) · [Output](price.txt) · [The larger machine](../Carriers-and-Copies-r1/Future_builders.md) · [Restricted controls](Building_a_spare.md)

## 1. Two prices

Start one builder. In each generation a builder retires after it has had its opportunity to make successors. Once all lines have ended, the other equipment can continue working, but it has lost the ability to make builders. Continuity means at least one successor is present at the end of the last generation. The identity and number of the surviving lines are unrestricted.

There are two separate questions.

1. **What does replacement cost in a single job?** Find the largest local history entropy. Then require at least one child *on average* and maximise again. The difference I is the least local entropy given up to reach replacement. A population with this mean can still disappear.
2. **What does certainty cost across the whole installation?** Find the largest joint history entropy. Then require a successor somewhere at the deadline on *every* history of positive probability and maximise again. The difference is the price of guaranteed continuity through that deadline.

Here the first quantity decides whether the second grows without bound or tends to zero. No separate reward is assigned to survival.

## 2. A small physical example

Use the [carrier board of notes 60–61](../Carriers-and-Copies-r1/Proofs.md) for four horizontal rounds. Two carriers occupy two of four sites. A working contact has three possible discharges, one of which moves the carrier and delivers an assembly component. On a full or empty pair there are two neutral discharges. The signed product and the final occupation retain the distinction. Every job receives eight fuel units. A kit takes three components. A job can start at most two children. Surplus components remain in the record and cannot be carried into the next job.

Of the six placements, two put the carriers in the same row. These have $2^8$ histories each and make no deliveries. The other four have $3^8$ each. The number with m deliveries on a separated placement is $\binom8m 2^{8-m}$. Grouping by complete kits gives

| Children j | Complete local histories $N_j$ |
|---:|---:|
| 0 | 12,800 |
| 1 | 13,440 |
| 2 | 516 |

A uniform choice among the 26,756 histories gives the largest local entropy. It produces **0.540888 children per builder**. Repeating this choice brings the expected population to zero. The probability of any survival is bounded by that expectation.

An inactive board has at most a two-thirds chance of separating its carriers at launch. It has the same exits thereafter. Uniform placement followed by uniform discharges maximises its entropy. Indeed the unconstrained optimum would put more than two thirds on separated launches and entropy is concave in that probability. Its maximum in bits is
$$
F=\log_2 6+\tfrac43\log_2 4+\tfrac83\log_2 9=13.7047625\ldots
$$
It also has a binary discharge worth b bits. Engaging the template spends that supply. The best single job earns $A=\log_2(26756)-F-b$ extra bits. Replacement costs $I=0.526115$ bits by §4. The critical value of b is
$$
b_*=\log_2(N_1+2\sqrt{N_0N_2})-F=0.476697\ldots
$$

Consider two installations in which the alternative binary discharge has probability $1/16$ or $1/8$ of using its second outlet. Each installation is compared with its own fully operating alternative. They have the same production histories and differ in the value of the work displaced.

| Best whole-tree policy | $b=0.337290$ bits | $b=0.543564$ bits |
|---|---:|---:|
| Gain A in one job | 0.665522 bits | 0.459248 bits |
| Continuity at one generation | 52.16% | 52.16% |
| Continuity at ten generations | 12.40% | 3.45% |
| Continuity at twenty generations | 49.19% | 0.505% |
| Continuity at twenty-four generations | 99.86% | 0.246% |
| Limit as the deadline recedes | 100% | 0% |

Here a policy is chosen separately for each deadline. In the first installation the chance falls and then rises. A later deadline changes the optimal earlier preparation. No extinct line revives. At twenty-four generations the additional requirement of certainty costs about 0.002 bits on the first installation and 8.67 bits on the second. The full comparison includes the alternative work of every unused descendant site.

## 3. What full control buys

Give every policy all the sites of a complete tree through n generations. Each active job admits N distinguishable histories h, giving $j(h)$ children in specified places. The maximum is $D\ge2$. There are histories with no children and histories with D. All children here start in the same condition. A job's inactive alternative earns R bits. Write
$$
p_j=N_j/N,\qquad f(z)=\sum_j p_j z^j,\qquad A=\log_2 N-R>0.
$$
The positive A restriction matters. A template can retire before engaging, with no additional decision lottery. It can always improve on retirement by earning A now and leaving all new children unused. If a policy guaranteed continuity despite retirement, this change can preserve that guarantee. Thus an optimum for either objective engages every available builder.

At an active site allow any distribution on its complete histories, including zero probabilities. Conditional controls can use the retained earlier record. They have enough routing time to serialise decisions across sites, including siblings. All idle sites can run at their optimum on every prefix, and their outputs cannot restart a lost line. This is the conditional control of [note 61](../Carriers-and-Copies-r1/Proofs.md), with sufficient communication for the constrained comparison. It can be a demanding physical resource. The pulse menu in [note 64](Proofs.md) does not supply it.

Let T denote a complete tree of **active** histories through the deadline and $c(T)$ its number of occupied jobs. For a law Q on these trees, the largest excess over the all-idle installation is
$$
H(Q)-R\,\mathbb E_Q c(T).
$$
To see the upper bound, observe that the active record T determines which slots are idle. Even if the controller uses idle output, the sum of conditional entropies of the active decisions in chronological order cannot exceed $H(Q)$, since dropping earlier idle data can only increase those entropies. This uses the ordered list of active records, padded after it ends. The next active site is determined by the earlier active records. Every idle decision earns at most R conditional bits. For attainment, sample the active conditionals of Q in order and run the idle sites independently at their optimum.

Set
$$
Z_n=\sum_T 2^{-R c(T)},\qquad P_n^*(T)=2^{-R c(T)}/Z_n .
$$
Expanding relative entropy gives the exact score $\log_2 Z_n-D_{\rm KL}(Q\|P_n^*)$. The maximum is unique on the active records. Restricting the sum to trees with a descendant gives the optimum under certainty, by the same calculation. Hence for $s_n=P_n^*(\text{at least one successor})$,
$$
\boxed{\text{cost of guaranteed continuity in bits}=-\log_2 s_n .}
$$
Equivalently the best guaranteed effective breadth is exactly the fraction $s_n$ of the unrestricted best. The required control is obtained by taking successive conditionals of the restricted distribution before the experiment. No failed histories are discarded from an experiment already run.

Let $Y_n$ sum the weights of trees ending with no successor. At zero generations the original builder is still present. Splitting by the first job gives the two initial conditions for the same map,
$$
Z_0=1,\qquad Y_0=0,\qquad
Z_{n+1}=2^A f(Z_n),\quad Y_{n+1}=2^A f(Y_n),\qquad
s_n=1-Y_n/Z_n .
$$
The factor for each child appears because it has its own complete future. This is where making a builder differs from making a terminal product.

## 4. Derive the replacement cost

Use logarithms to base two. Under the uniform local law the child count has probabilities p. With a prescribed child law $\nu$, entropy is largest when all records within each child count are equally likely. The loss from the local maximum is then $D_{\rm KL}(\nu\|p)$. Thus
$$
I=\min_{\nu:\sum j\nu_j\ge1}D_{\rm KL}(\nu\|p)
=\max_{z\ge1}\log_2\frac{z}{f(z)} .
$$

To verify the second equality, tilt the count probabilities to $p_j z^j/f(z)$. Nonnegativity of relative entropy from this tilted law gives
$$
D_{\rm KL}(\nu\|p)\ge(\mathbb E_\nu j)\log_2 z-\log_2 f(z).
$$
If the uniform law already reaches replacement, choose $z=1$. Otherwise the tilted mean $zf'(z)/f(z)$ rises continuously and strictly from below one to D. Its derivative with respect to $\ln z$ is the variance. At the unique mean-one tilt both bounds are attained. In §2 the tilt is $\sqrt{N_0/N_2}$. This derives the critical price without fitting the horizon data.

**A test for an inherited rule.** The strict inequality $A>I$ holds exactly when some fixed local rule can earn positive excess entropy and produce strictly more than one child on average. If the least costly replacement rule has mean one, shift some probability toward the largest child count. By continuity a sufficiently small shift leaves a positive surplus. Conversely, any rule with mean above one gives up at least I. Repeating it independently has positive probability of indefinite descent with continued supply. Its offspring generating function has derivative greater than one at one, so it lies below the diagonal immediately to the left of one. Its iterates from zero, the probabilities of loss by successive deadlines, stay bounded below one.

**A bound on every adaptive programme.** Let $z_*$ maximise the expression for I and $a=\log_2 z_*$. A job with conditional mean offspring $\mu$ can earn at most
$$
A-I+a(1-\mu)
$$
extra bits. This follows from the same relative entropy inequality without a restriction on the mean. Sum over engaged jobs, including every conditional prefix. Each successor used in the next generation cancels one unit of the preceding production. From one initial builder, for C engaged jobs and X final successors,
$$
\boxed{\Delta H_n\le(A-I)\,\mathbb E C+a(1-\mathbb E X).}
$$
An earlier retirement can only lower the right side of the more precise account, since it consumes a successor without engaging it. This bound explains why exceptional bursts cannot buy unbounded excess below the threshold. The initial line can be spent once.

## 5. The long-horizon verdict

Let $g(z)=2^A f(z)$. The criterion $A\le I$ says exactly that $g(z)\le z$ somewhere on $[1,\infty)$. Both recursions increase from their starting points since $g(1)>1$, $g(0)>0$ and g is increasing.

* **If $0<A\le I$**, the uniform mean must be below one. Hence $f(z)>z$ on $[0,1)$ by the tangent at one. Both sequences tend to the same first fixed point above one. Thus $s_n\to0$ and the cost of guaranteeing continuity diverges.
* **If $A>I$**, there is no fixed point at or above one. Then $Z_n\to\infty$. If $Y_n$ stays bounded, $Y_n/Z_n\to0$. If it also diverges, the derivative of $\log g(z)$ with respect to $\log z$ tends to $D>1$. The positive log separation between the two sequences therefore expands by a factor bounded above one at each sufficiently late iteration. Again $Y_n/Z_n\to0$. The cost of certainty tends to zero.

There is a sharper distinction at equality. Below the threshold the first fixed point L has $0<g'(L)<1$ by strict convexity. Taking the difference of the two recursions shows $s_{n+1}/s_n\to g'(L)$, so the cost grows asymptotically linearly. At $A=I$ the two curves are tangent and $g'(L)=1$. For either distance $d_n=L-Z_n$ or $L-Y_n$,
$$
d_{n+1}=d_n-cd_n^2+O(d_n^3),\qquad c=g''(L)/2>0.
$$
Taking reciprocals gives increments $c+O(d_n)$, first implying $d_n=O(1/n)$ and then $d_n=1/(cn)+O(\log n/n^2)$. The multiplier of $Z_n-Y_n$ is consequently $1-2/n+O(\log n/n^2)$ by the mean value theorem. Summing its logarithms yields $s_n=\Theta(n^{-2})$. The price at equality grows as $2\log_2 n+O(1)$ bits.

Above the threshold, $-\log_2(1-s_n)=\Theta(D^n)$. In fact $\log_2 Z_n$ has this order by iterating $D\log_2 Z_n+O(1)$ from a sufficiently large value. If Y diverges too, the multiplier of the log separation is between $D-O(1/Y_n)$ and D. The relative errors are summable because Y eventually grows at least geometrically. Their product after normalising by D is bounded away from zero. This proves the stated order in both cases. Failure remains possible at every finite deadline.

## 6. The original 960-component machine

The larger machine of [note 61, §§6–8](../Carriers-and-Copies-r1/Proofs.md) carries unfinished assemblies to a child. The one-type test of §4 does not apply directly. The calculation of the price by restricting complete active histories still applies, since every carry state follows from the active records. Use the original price $b=32$ and deterministic engagement. All available sites have strictly positive gain from engaging. Allow the communication specified in §3 for imposing certainty.

Let $q_n(r)$ be the probability of no line at the deadline under the unrestricted n-season optimum starting with r spare components. The earlier result showed near-certain full production on any **fixed initial segment** as the deadline recedes. That alone leaves open a subsequent collapse. For the deadline itself the result is
$$
\boxed{-\log_2 q_n(0)=\Theta(\lambda^n),\qquad
3.00818554<\lambda<3.00818555.}
$$
The guarantee therefore costs $-\log_2(1-q_n(0))=2^{-\Theta(\lambda^n)}$ bits of joint history entropy. At each finite deadline the unrestricted optimum still assigns positive probability to an immediate failure.

### Proof

Use $V_n(r), v_n=V_n(0)$ and the successor value $W_n$ of note 61. Fully controlled local records are weighted by $2^{W_n}$ with n seasons remaining after this job. Conditional on the current record, the optimal child laws factor. This follows either from the product of the tree weights in §3 or from the unique conditional maximisation in note 61.

**First bound failure away from one, uniformly in the carry.** The uniform probability $\varepsilon$ of delivering fewer than 960 components is below 0.008. Every history delivering at least that many has continuation weight at least $2^{v_n}$. A history leaving no child has weight one. Hence the probability of no child immediately is at most $\varepsilon\,2^{-v_n}/(1-\varepsilon)$. If any child is present, loss of all the children is at most as likely as loss of the first. The one-job law gives $\max_r q_1(r)\le\varepsilon$. Note 61 gives $v_n\ge563n$ at the stated price. Thus for all $n\ge1$,
$$
\max_r q_n(r)\le\varepsilon+
\frac{\varepsilon}{1-\varepsilon}\sum_{m\ge1}2^{-563m}<0.009 .
$$

**Next bound the chance of missing even one delivery at an early job.** Write $u=192$, $k=960$. A full job supplies $16u$ units. Its five reachable carry states are $iu$ for $0\le i\le4$. From the bounds in note 61,
$$
2v_n-V_n(k-1)\ge v_n-v_{n-1}-0.012,\qquad
v_n\ge3v_{n-1}+1-F-b,\qquad v_n=\Theta(\lambda^n).
$$
The first gap is therefore at least a positive constant times $\lambda^n$ for large n. As shown there, the adjacent gaps $V_n(iu)-V_n(iu-1)$ inherit the whole-kit gap after at most four steps, losing at most a fixed $\log_2 N$ per step. This proves the same order of lower bound for each gap. Here N is the number of complete histories of the large board. By monotonicity of $W_n$, the value loss from any shortfall is at least the gap at the last unit of that full job. Summing over at most N alternatives, the conditional probability of a shortfall at any of the five states is bounded by $2^{-c\lambda^n}$ for some $c>0$ and all sufficiently large n.

**Finally propagate loss through all the children.** Put $L_{n,i}=-\log_2 q_n(iu)$. Full production gives two fresh children and one advancing the carry, or four fresh children at $i=4$. Let
$$
(Bz)_i=2z_0+z_{i+1}\ (i<4),\qquad (Bz)_4=4z_0.
$$
On a full history extinction requires all of these children to lose their lines. On every short history allow even certain extinction as an upper bound. Hence
$$
L_{n+1,i}\ge \min\{c\lambda^n,(B L_n)_i\}-1 .
$$
The positive vector from note 61 with $Bz=\lambda z$ and $z_0=1$ satisfies $1\le z_i\le4/\lambda$. For $a_n=\min_i L_{n,i}/z_i$ the uniform failure bound gives $a_n>5$. For some $c'>0$,
$$
a_{n+1}\ge\min\{c'\lambda^n,\lambda a_n\}-1 .
$$
Choose a sufficiently late start h with $c'\lambda^h\ge5\lambda$. After dividing by $\lambda^{n+1}$, each step loses at most $\lambda^{-(n+1)}$ below the smaller of the previous ratio and $c'/\lambda$. The total possible reduction is at most $\lambda^{-h}/(\lambda-1)<5\lambda^{-h}$. This proves a positive lower bound on $a_n/\lambda^n$. Conversely a single immediate zero-delivery history has probability $2^{-F-b-v_n}$ from zero carry. Thus $L_{n,0}\le F+b+v_n$. Together these bounds give the claimed order.

## 7. Scope

[Note 63](../Extinction-and-Production-r1/Extinction_and_production.md) gives an installation where the optimising policy puts almost all the probability on extinction. [Note 64](Building_a_spare.md) shows how a spare slot can change that result, and why the time available matters. The cost formula here depends on how finely a machine can control production. In the restricted ring, even a survival probability above a half can coexist with an arbitrarily large cost of guaranteeing survival. In the fully controlled tree that probability puts the cost below one bit.

This identifies a property of the work done by a recursive structure. It must earn enough from the additional histories it opens to pay for directing some of that work toward successors if it is to combine a local surplus with sustained growth. Whether a system can actually direct its production that way is a further physical question. These are finite supplied circuits with retained records and a common stock at each deadline. Their asymptotics compare a sequence of installations. They establish no universal pressure to preserve a specified species, value or observer.

[price.py](price.py) independently counts the small board by enumeration and combinatorics, verifies the two strict price comparisons with integers and checks the numerical recursions against a conditional child calculation. [price.txt](price.txt) contains its output. The large-board proof uses the [earlier integer enclosures](../Carriers-and-Copies-r1/checks.txt).
