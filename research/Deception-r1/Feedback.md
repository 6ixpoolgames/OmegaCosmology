# How long can a false signal keep redirecting work?

*Independent feedback model · With Sol · [Main study](Deception.md)*

**There is a finite learning mechanism in which every fixed reporting programme that ever misleads the recipient eventually loses to truth.** The sender can see the recipient's memory, change tactics and use every previously retained public draw. The recipient needs no catalogue of possible adversaries. The result holds with arbitrarily infrequent independent checks, provided their probability stays positive.

The order of the quantifiers matters. For every specified finite end there can still be a better programme that waits until the last round to lie.

## 1. One unit and one memory per label

Each round a sender sees a fresh fair condition $X\in\{0,1\}$ and emits one of two labels. One crew can take either route. The powered route $X$ enables one private fair trial. Route 1 also enables $b>1$ further fair trials for the sender whatever the condition. All trials are independent conditional on being enabled. Include the condition, checks, actions, messages and all outcomes in the history. Reports are deterministic given the current condition and the past, with any other sender inputs generated and retained equally under both rules. No uncounted private lottery is supplied.

Behind each label the recipient stores the last independently verified condition seen with it. The two memories initially contain their advertised meanings, zero and one. The recipient takes the stored route for the label it receives. After dispatch a flag of probability $d$ supplies the actual condition for updating that memory. The flag is independent of everything through dispatch and is counted in both policies. No alternative route to the evidence is available to this learner. In particular, production records do not feed the memory unless checked.

Let $a_t$ be the selected route, $K_t$ the number of memories saying one after round $t$ and $M_n$ the number of mismatches through round $n$. With full checks,

$$
K_t-K_{t-1}=X_t-a_t,\qquad K_0=1.
$$

An extra trip to route 1 when the condition is zero consumes a stored one. Replacing that one requires a trip to route 0 when the condition is one. The sender can choose which memory gets written. It cannot change the amount written.

For $d>0$ take expectations of the update using the independent flag. The exact excess in whole-history bits over truthful routing is

$$
\boxed{\Delta H_n=\frac b d(1-EK_n)-E M_n.}
$$

The first term is the extra production earned by the sender's route. It is bounded above by $b/d$ for the entire run. The second counts real trials that could not run. There is no entry for false statements. A report sent under a changed convention with corresponding initial memories can be just as effective as the original convention.

## 2. Every fixed misleading strategy eventually loses

If $E M_n$ grows without bound the conclusion follows immediately. If it stays bounded, the total number of errors is almost surely finite. Both conditions recur indefinitely. After the final error the two memories must represent both conditions. Otherwise the missing one would eventually require another error. Thus $K_n\to1$ almost surely and in mean. The limit is

$$
\lim_n\Delta H_n=-E M_\infty.
$$

Any positive probability of ever inducing a mistake gives a strict eventual loss. Under the stipulated initial convention the first false label necessarily causes a mistake. A positive long-run frequency of errors entails a strictly negative rate. A finite loss can instead leave the two limiting rates equal.

The proof does not require a sender who settles on a stationary code. It does require the same ongoing strategy across the evaluated horizons, two available labels, this memory update, recurrent conditions and an independent route to verification. Issuing unlimited new trusted labels would supply new initial memory and change the bound.

### Exact finite-horizon exception

With $d=1$, if the last condition is one then $K_n\ge1$, so the pathwise excess in trial count is nonpositive. If the last condition is zero the excess is at most $b-1$. Achieving $K_n=0$ requires at least one mistake. The maximum expected excess through **any** prescribed end $n\ge1$ is therefore

$$
(b-1)/2.
$$

It is attained by reporting truth until the last round and then claiming one regardless of the condition. The next occasion for correcting the signal falls beyond the stipulated end. The existence of a profitable final lie at each deadline is consistent with eventual defeat of each fixed misleading policy.

### What if checks are rare?

For the sender always saying one, errors occur with probability $1/2$ on every round because the current condition is independent of the stored value. The memory behind one retains its initial value until the first successful check. Thereafter it has mean $1/2$. Therefore

$$
\Delta H_n=\frac{b}{2d}\,[1-(1-d)^n]-\frac n2 .
$$

With $b=2,d=1/16$ the sender first falls behind at round 27. With $d=0$ the recipient never updates and the same claim earns $(b-1)n/2$ extra bits. A positive chance of an uncensored check and no such chance have qualitatively different consequences. This does not predict a timely crossover in a world of short duration.

## 3. A family of locally optimising recipients

The preceding receiver uses only one observation per label. Here is a family of finite systems that optimise their own actual output on a retained sample of length $L\ge1$.

Place $L$ units on the two routes, a fraction $a$ on route 1. Each of the $L^2$ ordered pairs of units, including self-pairs, powers one private trial if either member is on the powered route. This specifies a bank of separate trial devices sharing enabling inputs. The number enabled is exactly

$$
L^2[1-(X-a)^2].
$$

Indeed all pairs fail for which both members are on the other route. Each unit on route 1 separately enables $bL$ further trials. Divide production by $L^2$ to compare it to §1.

For each label keep its last $L$ verified conditions, initially $L$ copies of its advertised meaning. The allocation that maximises average private throughput on that sample minimises mean squared error. Its unique choice is the sample mean, available exactly on the grid of $L$ units. This is empirical optimisation with a specified memory limit. It does not assume the sample is an accurate forecast under every adversary.

For one queue $v_1,\ldots,v_L$ in oldest-first order, give its contents the weight $\sum_{j=1}^L jv_j/L$. Sum those weights over both queues to obtain $C$. On a verified update, discarding the oldest entry and appending $X$ changes $C$ by exactly $X-a$. Its initial value is $(L+1)/2$. Consequently

$$
\frac{\Delta H_n}{L^2}
=\frac b d\left(\frac{L+1}{2}-EC_n\right)
-E\sum_{t=1}^n(a_t-X_t)^2.
$$

The same dichotomy applies. Every nonzero squared error is at least $1/L^2$. If their expected sum is bounded there are almost surely only finitely many, after which one queue must be all zeroes and the other all ones for both conditions to be handled without error. The result survives every finite memory length in this family.

## 4. How the sign can fail

The bounded term comes from an actual conservation identity for the learner, not from honesty. It does not hold for an arbitrary response rule. For example, suppose that a dispatch on condition zero is verified with probability $d_0$ and on condition one with probability $d_1$, both positive. The one-observation learner still records the most recently checked input. Under constant high reporting the probability of a remembered one tends to $d_1/(d_0+d_1)$, by the two-state transition probabilities $d_1/2$ and $d_0/2$.

The asymptotic excess is now

$$
b\left(\frac{d_1}{d_0+d_1}-\frac12\right)-\frac12.
$$

It is positive exactly when $d_0/d_1<(b-1)/(b+1)$. Both types of event can be verified indefinitely. Their differential visibility matters if the learner does not correct for it. Check flags have the same conditional law given the actual condition under both sender policies. They have no contribution to the **difference** in entropy.

This and the [Bayesian experiment](Learning.md) rely on different mechanisms. The Bayesian recipient can buy an accurate reading and recognises the reporting rule. Here the response adapts through memory alone. In both, identify the evidence that can reach the next decision, and whether the consequences of sending work to the wrong place can keep earning a return after that evidence arrives.
