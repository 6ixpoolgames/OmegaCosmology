# Can new branch points outrun their integration?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [Branch-point agency](../Branch-Point-r1/Branch_point.md)*

**Yes, when integration means making fresh choices jointly usable.** Two receding workshops can make consequential decisions at a sustained rate higher than any one location can absorb them. An additional limit applies when the decisions must still be able to change each other's execution. Neither limit requires a slower rival, a narrow communication channel or an externally imposed closing date.

**There is no general speed advantage over a second distributed agent.** A common programme can be installed at both workshops. It can act on local information as soon as the original does if it retains the same physical connections and authority. The important question for [asymmetric empowerment](../Asymmetry-r1/Asymmetry.md) is which decisions must still be able to change one another.

## 1. What is being counted?

Consider an agent able to establish two workshops. Both can build instruments that change the jobs a later workshop can undertake. During a run, at regular intervals, each receives a fresh local input that can be changed independently of the other and of the shared preparation. It can use the input to commit an available kit to one of two incompatible successor tools. Both tools work. They provide different later capabilities. The material cannot be committed twice.

We count a local branch point only if changing the local choice with the other inputs fixed changes the later available actions. A disconnected random source earns no such count. The choice can encode a revised plan, a new local requirement or a response to a discovery. The rate proof uses the possibility of varying the input. The probability calculation in §4 makes the stronger assumption of fresh independent fair inputs.

One round creates two local choices. Keep four questions distinct.

| Test | What must be possible? |
|---|---|
| Local action | Each workshop can use its own choice. |
| Joint use | At some event a device can use both new choices together, even just to decide whether they agree. |
| Mutual revision | Each choice can still change what is installed at the other workshop. |
| Distributed replacement | Another organisation can implement the same responses to every admitted intervention. |

The second test permits a different meeting point for every round. The third allows direct links and no headquarters. The fourth can pass even when the other two fail.

## 2. The physical premise

Work in the inertial frame in which the two workshops recede symmetrically. In the flat-spacetime model a fresh intervention can affect an event only within its future light cone. See [Einstein Online on causal structure](https://www.einstein-online.info/en/explandict/causal/) and the [review of quantum no-signalling](https://arxiv.org/pdf/1303.2849). A local choice of measurement cannot by itself alter a remote marginal outside that cone. [NIST's spacelike-separated experiment](https://www.nist.gov/publications/strong-loophole-free-test-local-realism) illustrates the physical ability to make late local settings beyond one another's immediate causal reach. It is not a test of the agency model below.

The workshops have finite local stocks, clocks, recording devices, actuators and transmitters for the intended duration. They may coast after launch. No signal carries a material workshop at light speed. We let the rival use arbitrarily good links, prior computation, prearranged tables, parallel relays and mobile receivers. For the upper bound we even allow instantaneous processing of a received input. Equalities for signal times are ideal causal limits. Finite local processing and startup costs can be allowed separately.

The comparison uses the same frame, fresh inputs and trajectories in both directions. A change of coordinates alters rates per coordinate second. Whether one event can influence another is a causal fact. Neither a generally intelligent mind nor a quantum implementation is required to make the examples work.

## 3. Exact rates

At time $t$ let the sites be at $-vt$ and $+vt$, where $0<v<c$. Write $\beta=v/c$. The first paired decision occurs at time $\tau$ and subsequent pairs at times $2\tau,3\tau,\ldots$ in the chosen frame. Timers can be set in advance. Let $T$ be any time at which we inspect progress. No job expires at $T$.

**Local decisions.** The workshops have generated

$$
N(T)=\lfloor T/\tau\rfloor
$$

pairs. The local decisions may be carried out immediately. The rival is given the same local processing ability.

**Joint use anywhere.** A device acting at location $z$ by time $T$ must be in the future of both inputs at $\pm vt$. The larger of the two distances is at least $vt$, including if $z$ is off the line. Consequently $c(T-t)\ge vt$. The origin attains the minimum. The largest possible number of pairs available for joint use is

$$
\boxed{J(T)=\left\lfloor\frac{T}{(1+\beta)\tau}\right\rfloor .}
$$

No choice of moving headquarters improves this. Splitting the pairs among many meeting points cannot improve it either. Even a single correct answer to the question of agreement must be able to change under a flip of either input, so reliable compression into one answer cannot beat the time bound.

**Mutual revision.** To influence the right workshop by $T$, a fresh input from the left at $t$ must traverse distance $v(t+T)$. The same condition holds in reverse. Thus $c(T-t)\ge v(T+t)$. Direct transmission attains the limit in both directions simultaneously. The maximum count is

$$
\boxed{M(T)=\left\lfloor\frac{1-\beta}{1+\beta}\frac{T}{\tau}\right\rfloor .}
$$

This is also the earliest schedule for a birth at each workshop to await a joint ruling at the origin and receive the answer back. Every finite pair is eventually integrated. The incomplete set keeps growing because it takes successively longer to integrate the later pairs.

| Speed of each workshop in this frame | Generated per 110 rounds | Usable together | Able to influence both sites |
|---|---:|---:|---:|
| $0$ | 110 | 110 | 110 |
| $0.1c$ | 110 | 100 | 90 |
| $0.5c$ | 110 | 73 | 36 |

For example, at $0.1c$ the 110th pair can first be used together at time $121\tau$. It can first affect both endpoints at $134\frac49\tau$. Signals from adjacent rounds can be in flight together. The calculation already permits full pipelining. The rate loss arises because the transit times **increase** with the round number.

This is an existence result for any nonzero receding speed over a sufficiently long operating interval. The high speeds make the fractions easy to see. Using [the SI value of $c$](https://physics.nist.gov/cgi-bin/cuu/Value?c%7Csearch_for=c), an ideal one-day run with one pair per coordinate second and sites coasting apart at 30 km/s each has 86,400 generated, 86,391 jointly usable and 86,382 mutually actionable pairs. The figures describe flat-spacetime trajectories, not a mission forecast.

## 4. How much information is genuinely missing?

The rate bound does not require independent random decisions. Exact counterfactual responsiveness is enough. To price prediction, suppose instead that each input is a fresh independent fair bit even given all prepositioned side information. An observer who knows the choices in advance is solving a different problem.

For any one event at time $T$, consider the last left and right input times $t_L,t_R$ it could have received. A path from one origin to the receiver and back along the other signal path must span their separation. Hence

$$
v(t_L+t_R)\le c(2T-t_L-t_R).
$$

The number of individual inputs in its past is at most $\lfloor 2T/[(1+\beta)\tau]\rfloor$. The same bound holds if it can hear only one side, since $\beta<1$. For the 110-round, $0.1c$ example, at least twenty of the 220 bits are missing from **every** candidate meeting event. At the origin exactly twenty are missing. Given independent freshness, the best probability of guessing the entire outstanding record there is $2^{-20}$. This treats the receiver as a single operational readout, with no postselection based on inaccessible answers.

Prearranged randomness cannot predict these fresh settings under the stated independence. Generating another statistically identical sequence elsewhere does not reproduce its correlations with the local machinery. Conversely, if the relevant future response ignores the outstanding bits, their absence need cost nothing. [The delegation calculation](Delegation.md) gives the exact size of the classical message required by a specified response.

## 5. Remove the assumption of constant speeds

Let the symmetric radii now be $r(t)$, continuous, nondecreasing, starting at zero and growing at speed strictly below $c$. The latest paired input times for joint use and mutual influence at $T$ are the respective solutions

$$
u+r(u)/c=T,\qquad w+r(w)/c=T-r(T)/c.
$$

These formulae follow from the same light paths. For a generation schedule with cumulative count $N(t)$ the two ideal counts are $N(u)$ and $N(w)$. There is no assumption about the generation rate in these identities.

For an asymptotically steady positive input rate $N(t)/t\to\lambda$ and $r(t)/(ct)\to\beta<1$, the possible long-run rates are

$$
\boxed{\lambda,\qquad\frac{\lambda}{1+\beta},\qquad
\frac{\lambda(1-\beta)}{1+\beta}.}
$$

Take the limit in the two delay equations and then use the input rate. If the radius is fixed or grows sublinearly, the three rates coincide. The backlog can still grow without bound for unbounded sublinear separation. With a fixed distance and an otherwise regular stream the backlog is bounded. A constant delay alone cannot prove a rate deficit, as in the [earlier replacement theorem](../Branch-Point-r1/Branch_point.md).

For $N(t)\sim A t^d$ with $A,d>0$, the two integrated fractions tend instead to $(1+\beta)^{-d}$ and $[(1-\beta)/(1+\beta)]^d$. This is a geometric upper bound for any such input schedule. It does not supply the growing materials, processors or bandwidth needed to realise a superlinear schedule.

## 6. Which requirement has a cost in lushness?

The counts so far establish a limit on causal use. An input in transit still exists in the whole field. Its absence at an observer is **not** a subtraction from whole-history entropy.

Consider one finite implementation. For each round each site has one irreversible socket and a kit for one of two incompatible instruments. Installing a head releases its associated bank of $b$ fresh independent fair trials. While waiting the kit and bank remain available. No earlier output or alternative head can be installed in that socket without settling which future operations it supports. The input records and any scheduling draws are retained on both policies. Choices, signal copies and controller operations are deterministic conditional on those records. The banks are the only differing sources of conditional entropy.

* Local authority permits each installation to use the local choice. Both can finish immediately.
* A rule retaining fresh mutual influence requires each installation to remain responsive to the new choice at the other site as well as its own. For example, a change of either of two independently adjustable settings can reverse the required orientation. Both may finish as soon as they have the settings.

With ideal links, the best difference at $T$ in this apparatus is

$$
\boxed{H_{\rm local}(T)-H_{\rm mutual}(T)=2b[N(T)-M(T)].}
$$

Every settled pair enables exactly $2b$ bits. The light paths bound the number settled, and sending every input immediately attains the bound. Common inputs cancel. At $0.1c$ and $T=110\tau$, twenty pairs are waiting. With four trials per installation the difference is 160 bits. After a finite supply ends, the waiting installations can finish and this difference disappears. In an ongoing supplied stream the ideal difference per unit time tends to $4b\lambda\beta/(1+\beta)$.

The rule requiring mutual influence is an **additional power being priced**. It is not a physical obligation on every singleton. A standing charter may delegate final local control and match local production. If the joint decisions improve each installed bank, the sign can reverse. With $b_L,b_M$ bits per local and jointly governed installation respectively and equal other costs, the mutual rule earns a higher asymptotic rate precisely when

$$
\frac{b_M}{b_L}>\frac{1+\beta}{1-\beta}\qquad (b_L>0).
$$

At $0.1c$ the required premium is $2/9$ of the local yield. If waiting kits can be put to other productive use, if speculative construction can be repurposed, or if the parties change their behaviour, include those continuations before using the comparison.

The [adaptive allocation proof](Authority.md) lets the institution choose how many kits to govern jointly, with no fixed quota. At the same speed and equal yields, sustaining 95% of maximum production requires at least 72.5% of installations to proceed without fresh cross-site control. The comparison changes when the end date is known.

## 7. What survived the test?

The propagation limit follows from relativity. The receding paths, fresh consequential commitments and continuing supply describe a possible operating arrangement. The rate inequality was derived from those inputs. It was not imposed by giving one party slower processors. No assumption of permanent cosmic expansion is required for any finite run. Extrapolating a positive rate indefinitely requires continuing resources and suitable spacetime. A finite launch with a finite battery does not establish that extrapolation.

Both agents face the same geometry. A generally capable builder can distribute production over places whose latest work it cannot itself use jointly. A second builder can inherit or duplicate the local responses if it can secure the same inputs, timing and authority. Thus **the cost belongs to a required causal relationship, not to the number of minds**. A persistent cost of eliminating independent ends still requires showing which productive relationships disappear when their holders lose the power to change them.

[Distributed replacement](Delegation.md) · [Earlier causal-reach result](../Causal-Reach-r1/Causal_reach.md) · [Verification](verify.py) · [Results](checks.txt)
