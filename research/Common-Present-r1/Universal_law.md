# The price of moving probability

*Omega Cosmology · Working derivation · 21 December 2026*

**Odds multiply. The effect of moving probability adds. If the marginal comparison travels with the odds, a logarithm is forced.** The question is why the comparison should travel. There is a precise answer for the use of one record to act on another. Extending that answer to every reason to value a relationship is the ethical step.

[Earlier exchange argument](../Direction-and-Exchange-r1/Exchange.md) · [Value uncertainty](../Value-Uncertainty-r1/Value_uncertainty.md) · [Shared consequences](../Consequence-and-Closure-r1/Consequence_and_closure.md) · [Observer argument](../Observer-Relativity-r1/Observer_relativity.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. One present, one comparison

Fix a physical present $s$, its laws, available interventions, costs, elapsed time and a common end. Each course induces a law on complete distinguishable histories. Record a difference once, including a real selector, any changed waste, and any effect on who can do what later. Keep the actual chances. No lottery over policies is implicit. Two alternative settings of one device can have different consequences under the very same laws.

Write $p$ for such a law. The changes considered first are small feasible deformations on fixed positive support. Moving a small absolute probability from $i$ to $j$ has direction $e_j-e_i$. This describes the change in a law under a control. Nothing travels between realised histories.

Suppose a smooth comparison has a first variation $D_p$, a linear test of the direction of change. Only its sign matters. A positive change of scale at each $p$ has no effect. Write $a_{ij}=D_p(e_j-e_i)$. For three histories,

$$
a_{ik}=a_{ij}+a_{jk},\qquad
\frac{p_i}{p_k}=\frac{p_i}{p_j}\frac{p_j}{p_k}.
$$

The probability deposited in the middle history is withdrawn in full. This is one and the same deformation. The identities by themselves say nothing about how $a$ varies with the odds.

## 2. What can any goal get out of a new relation?

Begin with independent records $X,Y$ of laws $p,q$. Hold each marginal fixed. Add a small $t$ to two diagonally opposite cells of a rectangle and subtract it from the other two. Reversing $t$ chooses the other pairing.

$$
P_t=pq^\top+t(e_i-e_j)(e_k-e_l)^\top .
$$

An observer sees $Y$ and selects an action from a fixed finite menu to obtain payoff $u(a,X)$. All actions are available at every signal. No goal or distribution of goals is selected. Let $M$ be the actions that maximise expected payoff without the signal, and put $d_a=u(a,i)-u(a,j)$. The optimal payoff with the signal is

$$
B_u(t)=\sum_y\max_a\sum_x P_t(x,y)u(a,x).
$$

**For every fixed menu, for sufficiently small $|t|$,**

$$
\boxed{B_u(t)-B_u(0)=|t|\left(\max_{a\in M}d_a-\min_{a\in M}d_a\right).}
$$

At zero the same actions in $M$ win at every signal, since every $q_y>0$. Each losing action has a fixed gap and stays out near zero. At signal $k$ the payoffs of the winners shift by $td_a$. At $l$ they shift by $-td_a$. Pick the best in each column. Reversing the sign trades their roles. This proves the formula. Transposition gives the other direction.

A unique best action gives zero local gain. With tied actions both directions can have strictly positive value of order $|t|$. **Any fixed use of one answer as a guide to the other is indifferent between the two signs near independence.** It can care greatly about the existence of a relation.

### Future purposes may change

On any fixed finite catalogue of such tasks the result holds simultaneously near zero. Even different policy-dependent mixtures on the two sides give the same first-order *gain from the signal* if the mixtures approach the same weights. Each weight difference tends to zero and multiplies a gain of order $|t|$. No weights need be chosen for the proof.

For an arbitrary catalogue of measurable finite tasks with $|u|\le 1$, the gain divided by $|t|$ is bounded by 4, from the four changed cells. For any fixed probability measure on tasks, bounded convergence gives the same limiting gain on both sides. The conclusion persists if both task measures tend in total variation to that common measure. This is a robustness result for any such mixture. It supplies no canonical measure of value.

The quantifiers matter. For $p=(1/2,1/2)$, $q=(3/4,1/4)$, choose either zero or a bet paying $(1/2-2t,-1/2-2t)$, for positive $t$. At coupling $+t$ the best payoff is zero. At $-t$ it is $t/2$. The menu is the same for the two policies at each $t$, but the bet approaches a decision boundary as the comparison shrinks. Each fixed menu has its own neighbourhood. Also, a payoff directly for the pair $(i,k)$ detects the direction immediately. The observer theorem does not cover such a goal, changing action sets, or valuers with different causal opportunities. Count those consequences when they occur.


## 3. The ethical bridge and a finite derivation

Here is a sufficient set of assumptions. They are tests of a proposed smooth rule. They can also be asked of a physical apparatus in which the tests are feasible.

- **Domain.** One apparatus at $s$ can vary a four-outcome record and a three-outcome record independently through positive odds, and perform small joint changes around independence. All comparison costs are matched. The same argument covers a first record with more than four outcomes. There are twelve joint outcomes in the smallest apparatus used in this proof. This is a bound on outcomes, with continuously tunable laws.
- **Regularity and anonymity.** Use continuous first variations, with the sign convention above. Moving probability between equally probable complete histories has zero first-order effect. This follows from smooth invariance under interchanging those histories. Applying it to histories with distinct causal roles is a commitment.
- **Independent background.** Varying one record alone while keeping the other independent preserves every first-order sign, including zero. Use the same marginal comparison across settings of the other record. Both records always count. The marginal comparisons can be defined by fixing reference settings on the same apparatus.
- **Direction.** In one available setting, moving a little probability from a history twice as likely to the less likely one has positive first-order effect. Any one fixed ratio greater than one would work with a change of unit.
- **Relation.** At independence, once all further consequences are included, a pure rectangle has no first-order preference for either pairing. Section 2 derives the required symmetry for every fixed instrumental use in its class. Applying it to the whole ethical judgment requires that there be no further directional premium for the pairing itself.

The last condition permits a loss or gain at second order. It does not assume independence is globally best. In particular, reversing a rectangle need not be an exact ethical tie. If a smooth comparison has a nonzero derivative in the rectangle direction, its two signs straddle independence to first order. Section 2 rules out explaining that preference by any one fixed use of either signal to act on the other.

### Crossed cells make the odds comparable

At $p q^\top$, write $W$ for the joint first variation. For any matrix change $w$ of total zero with row sums $u$ and column sums $v$,

$$
w=u q^\top+p v^\top+R.
$$

$R$ has zero row and column sums. It is a sum of rectangles, using the last row and column as the opposite corner for each of its other entries. Thus $W(R)=0$. The independent background condition says that the first two restrictions have the same signs as $D_p$ and $D_q$ respectively. Two linear tests with all the same signs have the same kernel and orientation, so each is a positive multiple of the corresponding test. If both are zero take any positive multiple. Hence

$$
W(w)=\alpha D_p(u)+\beta D_q(v),\quad \alpha,\beta>0.
$$

The scales can depend on both settings. Put $b_{kl}=D_q(e_l-e_k)$. Whenever $p_i/p_j=q_k/q_l$, the two crossed histories $(i,l)$ and $(j,k)$ are equally probable. A move from the first to the second shifts the row one way and the column the other way. Anonymity gives

$$
\boxed{\alpha a_{ij}=\beta b_{kl}.}
$$

This is the hinge. Equality of **joint probabilities** calibrates the ethical effect of equal **odds**. Neither a cardinal price for a bit nor an exchange rate between separate universes has been assumed.

### Why the answer is logarithmic

Use the first record for the positive 2-to-1 sign. Matching it to a second record with the same odds transports that sign to the second record, then to every occurrence of 2-to-1 odds on the first. For $r>0$ take $q$ proportional to $(2r,2,1)$ and define

$$
F(r)=\frac{b_{12}}{b_{23}}.
$$

Its denominator is positive. It is continuous and $F(2)=1$. Whenever the first record contains a pair of odds $r$ and another of odds 2, matching both pairs to this one setting of the second record makes their marginal ratio exactly $F(r)$. The two unknown scales cancel.

Take $p$ proportional to $(2rs,2s,2,1)$ for arbitrary positive $r,s$. If more outcomes are required, include extra positive weights before normalising. Use the same reference pair $3,4$ for each comparison. Then

$$
F(rs)=\frac{a_{13}}{a_{34}}=
\frac{a_{12}+a_{23}}{a_{34}}=F(r)+F(s).
$$

It follows that $F(2^{m/n})=m/n$ for integer $m$ and positive integer $n$. By continuity $F(r)=\log_2 r$ for all $r>0$.

For an arbitrary three-outcome record with consecutive odds $r,s$, compare it to the four weights just used. Its two marginal effects are proportional to $\log_2 r,\log_2 s$ by the same positive factor. For any first record, match any two of its odds to the consecutive odds of a three-outcome record. Holding one unequal pair fixed gives one positive factor $c(p)$ for every pair. At uniformity anonymity gives zero throughout. Therefore

$$
\boxed{D_p(e_j-e_i)=c(p)\log_2(p_i/p_j),\qquad
D_p(u)=-c(p)\sum_i u_i\log_2 p_i=c(p)\,dH_p(u).}
$$

Here $\sum_i u_i=0$. The logarithm is derived before the entropy. Integration uses $d(p\log_2 p)=(\log_2 p+1/\ln 2)\,dp$. Conversely the derivative of Shannon entropy satisfies every test by expanding $\log(p_iq_j)$. The proof fixes an orientation, with no transferable moral unit. A binary record can also be calibrated against this apparatus if the indicated product comparisons exist.

This result concerns the marginal laws tested by the apparatus. To apply it to an arbitrary joint law as one complete record, that record must itself admit the tests, or the rule must extend consistently to such tests. The proof has no need for independent repetitions of the entire world. It does require the stated control or extension.


## 4. Getting from a direction to a verdict

Assume a transitive strict comparison which respects relabelling and ranks the endpoint of every continuously strictly ascending path above its start. It suffices that the path be continuous, piecewise smooth inside, and have strictly positive first variation on the open pieces. For example a smooth numerical representation, continuous at the endpoints, has this property by the mean value theorem. The path condition asks for no verdict along a level set.

On a full finite simplex with these tests, if $H(A)>H(B)$, there is such a path from $B$ to $A$ up to a relabelling. This last step matters. A local direction in a constrained family need not compare two disconnected policies.

Place a largest coordinate of each endpoint first. Let $e$ put all mass there, $U$ be uniform and $m$ lie strictly between the endpoint entropies. From either endpoint $x$ take $z(t)=(1-t)x+te$ for $0\le t\le1$. Its entropy decreases strictly for $t>0$ if $x$ is not pure, since mass moves from smaller coordinates to a largest one. Mix $z(t)$ toward $U$ just enough to hit the target

$$
h_B(t)=(1-t)H(B)+tm,\qquad
h_A(t)=m+(1-m/H(A))H(z_A(t)).
$$

Each target lies between $H(z(t))$ and $H(U)$. Mixing toward $U$ raises entropy continuously and strictly until uniformity, so the mixture is unique except for a redundant parameter at uniformity. On the open pieces the mixture is interior and smooth, since the derivative toward $U$ is positive. At $t=1$ both mixtures are the same point on the line from $e$ to $U$ of entropy $m$. Traverse the $B$ path forward and the $A$ path backward. Entropy increases strictly on both pieces. The derived local rule and path condition give $A\succ B$.

No verdict on equal entropy is needed. The construction also supplies the answer on a constrained domain with the required paths or an order-preserving extension. An imagined path is no additional control for an actual agent.


### Why an ordinary connected set of controls is insufficient

There is a sharp failure even on one connected dial. Let $-1\le x\le1$, $H(x)=h-\delta^2 x^2$, and let a proposed ethical score be $V(x)=H(x)+\epsilon\delta^2 x^3$ with $0<\epsilon<2/3$. Then

$
dV=(1-3\epsilon x/2)\,dH.
$

Every feasible local sign agrees. Yet $V(a)>V(-a)$ for $0<a<1$. For a small positive $\eta$ the same strict inequality holds with $a+\eta$ on the left, where $H(a+\eta)<H(-a)$.

To realise this as probability laws take $h=H(.6,.3,.1)$ and first probability $.6+\delta x$. Choose the second near $.3$ to satisfy the desired entropy, with the third the remainder. The derivative with respect to the second probability at the centre is $\log_2(.1/.3)\ne0$, so for sufficiently small $\delta$ such a smooth choice exists on the entire dial. The largest probability identifies $x$ without using labels. The dial connects both sides only by first going uphill and then downhill. This example isolates the global issue even if every available local test already agrees. The full simplex construction above avoids it. The dial example is due to Sol.

### Whole courses and duration

At a fixed end $T$, the comparison is

$$
\Delta_{s,T}(A,B)=H(P^A_{s,T})-H(P^B_{s,T})
=\log_2\frac{L(P^A_{s,T})}{L(P^B_{s,T})},\qquad L(p)=2^{H(p)}.
$$

Only the sign within a common comparison is used. A common additive baseline and any common positive choice of unit cancel. The number 2 in the exponent makes equally probable alternatives count one each.

For a prefix with law $p$ and conditional continuations $r_i$, expanding the joint log gives the field direction directly. Write $h_i=H(r_i)$ and $L_i=2^{h_i}$. At fixed continuations moving a unit of probability from $i$ to $j$ has marginal effect on total log lushness

$$
\log_2(p_i/p_j)+h_j-h_i
=\log_2\frac{L_j/p_j}{L_i/p_i}.
$$

When the continuations change, include $\sum_i p_i\,dh_i$ as well. There is a simple interpretation. **At fixed continuations, the comparison favours moving probability toward the branch with more effective continuation per unit of present probability.** A branch can already be more likely and still gain. At an unrestricted interior optimum over these weights alone, $p_i$ is proportional to $L_i$. A real policy need not have this freedom.

Apply the finite statement separately at each common end on which its tests hold. If a decision rule respects a strict enduring disadvantage, it cannot prefer a course whose full profile remains strictly lower under that criterion. For example a strictly positive limit inferior of the signed difference gives a robust eventual sign. Choosing the rule for infinite duration is an extra step. No rate, convergence, tie verdict, universal quantum record or available maximiser follows here.

### The compression at every scale

On the positive branches set $C=\sum_i L_i$ and $w_i=L_i/C$. Direct expansion gives

$
\boxed{\log_2 L_{\rm whole}=\log_2 C-D_{\rm KL}(p\Vert w),\qquad
D_{\rm KL}(p\Vert w)=\sum_i p_i\log_2(p_i/w_i).}
$

Indeed the right side equals $H(p)+\sum_i p_i\log_2 L_i$. The divergence is nonnegative by $\ln x\le x-1$ applied to $w_i/p_i$, with equality precisely when $p=w$. Each conditional count can be expanded the same way. The formula distinguishes the sum of effective continuations from the loss due to how the actual probabilities reach them. When an intervention changes both, the finite verdict is the change in $\log_2 C$ less the change in divergence. The terms separately depend on how one partitions the record. Their difference does not. Absent branches have no conditional record to estimate and can be left out of this expression.

There is a second form which uses the common present directly. At a common end let $N$ count the union of complete distinguishable histories in the comparison, assumed finite. Take any nested partition of those histories into a tree ending in single histories. At each internal node $v$ let $N_v$ count its leaves. Put $b_{vi}=N_{vi}/N_v$ for the leaf fractions of its children, and $p_v$ for their actual conditional probabilities under the course being assessed. Then

$
\boxed{\log_2 L=\log_2 N-\sum_{v:P(v)>0}P(v)D_{\rm KL}(p_v\Vert b_v).}
$

Along each leaf the $b$ factors telescope to $1/N$, while the conditional probabilities multiply to that leaf's actual probability. Taking their expected log ratio proves the identity. A forbidden route has zero actual probability. The leaf fractions are an accounting reference, never a suggestion that the routes can be selected. Enlarging the reference by unused histories shifts both total deficits equally. No uniform prior over policies enters.

Thus a single comparison has two readings. From a common finite field of possible records, the lusher law has the smaller total departure from equal access to the complete histories. Viewed at an intermediate fork, its direction depends on the effective continuations the policy actually supplies. The raw fractions apply to the full sum over the tree. The effective fractions already include the losses downstream. Using raw leaf counts alone to steer an early fork can get the direction wrong.

## 5. A precise failure of the unconditional claim

One controllable four-way source has two settings

$$
A=(.70,.10,.10,.10),\qquad B=(.49,.49,.01,.01).
$$

This is a fixed finite stochastic model. The control sets the output law directly, at equal cost. Both records have the same four possible outcomes. No hidden ticket is discarded. If the reference device is present, hold it independent at the same setting. Continue both records with the same independent tail. The differences below persist at every later end.

| Criterion | A | B | Higher |
|---|---:|---:|---|
| $H$ in bits | 1.356780 | 1.141441 | A |
| $-\log_2\sum_i p_i^2$ | 0.943416 | 1.057692 | B |

The second rule can accept Shannon as the measurement of breadth and ethically prefer a lower concentration of probability. It names no person, outcome or good. It respects relabelling, the single positive sign and the independent background test. For a rectangle at independence its derivative is

$$
-\frac{2(p_i-p_j)(q_k-q_l)}{\ln(2)\,(\sum_xp_x^2)(\sum_yq_y^2)}.
$$

So the rule cares about pairing frequent events with frequent events even before a particular observer can make better use of one sign. Section 2 identifies what this premium cannot be explained by. For a real example of a joint stake, two local failure events can matter because either station alone can keep a service running. Then the chance of both failing matters. Count every effect of the service in the complete record before asking whether an additional premium survives.

**The exact residual question is whether an arrangement of consequences can carry a separate ethical premium after the full effects of the arrangement are included.** A common origin fixes which comparisons exist. It still permits such a premium. Under the smoothness, domain, direction, anonymity, background and path assumptions above, any reversal of a strict lushness verdict requires a directional preference on some infinitesimal rectangle at independence. That is a necessary diagnostic, not a claim that the two original policies differ by one rectangle.

The result is finite and conditional. The checks exercise the decision formula in both directions, its nonuniform boundary, the crossed probabilities, strict paths, both recursive identities and the counter-ranking. The proofs establish the general statements within their stated domains.
