# Can a more recoverable future be less lush?

*Omega Cosmology · research note 22 · 14 December 2026*

**Yes, for a specified capability, even if the comparison counts every physical outcome in the model.** Two sites can restore a service after a disruption. In one arrangement the first site must be ready. In the other either site suffices. The second has strictly more ways back. With recurrent disruptions it provides service in 60% of rounds against 50%. The first earns more history entropy. The lead can grow without bound.

The reason is that operating the service makes two outputs depend on one another. Each output separately is as variable as before. The joint history acquires fewer fresh bits during work than during the search for a repair. A second calculation changes this one feature and reverses the order. There is no premium for service in the count.

This breaks the general inference from a preference for independent means of recovery to a preference for greater lushness. It establishes no ethical priority for the particular service. The distinction matters for a theory in which the gas is a valuer too.

## 1. One present, two responses

Start with the same disabled service, two sites, a clock and a selector. Set the selector once, before any site outputs arrive. Include the selector, the site outputs, the condition of the service, every attempt, every disruption and the downstream work. Give the policies the same resources. In the examples the selector and deterministic responses incur no difference of conditional history entropy. Section 6 realises them reversibly.

- **C, designated site.** The first site's readiness suffices and is required.
- **D, either site.** Either site's readiness suffices.

These are response rules. D can recover through a channel denied to C. The comparison is about the sufficient sets of inputs to a repair. It assigns no value to the power of either site to control others.

Each round starts in repair or work mode. The two sites emit a physical pair of bits. At a repair encounter the bits express readiness. A successful repair enables work from the next round. At a work encounter an operation occurs, and the bits record a pair of outputs of that operation. The service stays available until disrupted. The same optional disruption law is applied after the round, even if repair failed. Every disruption is recorded.

| Ready at first, second | C restores | D restores |
|---|---|---|
| 00 | No | No |
| 01 | No | Yes |
| 10 | Yes | Yes |
| 11 | Yes | Yes |

For the main example the two readiness bits are fair and independent. In work mode each output is still fair, but the two agree three quarters of the time.

| Mode | 00 | 01 | 10 | 11 | Fresh bits |
|---|---:|---:|---:|---:|---:|
| Repair | 1/4 | 1/4 | 1/4 | 1/4 | 2 |
| Work | 3/8 | 1/8 | 1/8 | 3/8 | 1.811278 |

There are four possible pair records every round in either mode. Every pair has positive probability. The number of outputs, their individual distributions and the repertoire of joint records are fixed. The uncontrolled loss of joint breadth upon restoration is exactly the mutual information between the working outputs. We may equally make a working pair favour opposition instead of agreement. Only the conditional entropy matters for the sum.

## 2. The sign of the comparison

Write $h_R$ and $h_W$ for the conditional breadths of the pair given the complete past in the two modes. Assume these are constant within each mode. Let $J_a(n)$ be the number of work rounds among the first $n$ under policy $a$. Let $B(n)$ count a common independent disruption record. The mode at the start of a round is known from the preceding record and the selector. Grouping gives

$$
H_a(n)=B(n)+n h_R+(h_W-h_R)\,\mathbb E[J_a(n)].
$$

Consequently

$$
\boxed{H_C(n)-H_D(n)=(h_R-h_W)\,\mathbb E[J_D(n)-J_C(n)].}
$$

For the availability comparison we can couple the two processes using the same disruption at each round and identical readiness results whenever both are under repair. Whenever C works, D works. If only D is working, it stays in service until the next disruption, which also disables C. Whenever both are under repair, every successful C pattern also restores D. Induction gives inclusion of the work rounds for every trajectory of this coupling. There is a positive chance of strict inclusion at the first opportunity. No extra physical random tape has been added to either experiment by this mathematical coupling.

For any deadline after the first possible restoration, D can deliver at least as many service rounds under this coupling. Every increasing payoff of the work schedule weakly prefers D. Some strictly prefer it. Under the numerical law in §1, every horizon of two or more rounds has greater historical breadth under C.

The calculation includes all future uses specified by this model. Adding a common independent background leaves the result exactly intact. A different continuation that uses work to generate additional independent consequences belongs in $h_W$ or in a separately calculated residual. A permanent increase in the chance of a new productive regime can change the verdict. The test cannot stipulate that every repair necessarily supplies one.

## 3. One disruption and indefinitely productive recovery

Let $q_a$ be the chance of a failed repair attempt. Here $q_C=1/2$ and $q_D=1/4$. With no subsequent disruption the probability of having recovered by round $n$ is $1-q_a^n$. The expected total number of repair rounds through $n$ is $(1-q_a^n)/(1-q_a)$.

Both arrangements almost surely gain access to an indefinitely productive mode. D gets there sooner. The expected head start approaches two thirds of a round. That lead stays finite because C eventually gets there too. With $h_2$ denoting binary entropy the limiting difference is

$$
\lim_{n\to\infty}(H_C-H_D)=\frac23[1-h_2(1/4)]=0.125814584\ \text{bits}.
$$

Both profiles then have the same limiting rate. The gain from the extra attempts in C survives on the volume rule of Book I §9.5. Long-run assessment does not discard the repair history.

## 4. Repeated disruption

Introduce a fresh recorded shock with probability $\delta$ at the end of each round. A shock requires repair at the next encounter. Write $u_a(t)$ for the chance of beginning round $t$ under repair.

$$
u_a(1)=1,\qquad u_a(t+1)=\delta+(1-\delta)q_a u_a(t),\qquad
u_a(\infty)=\frac{\delta}{1-(1-\delta)q_a}.
$$

At $\delta=1/3$, the limiting work fractions are $1/2$ for C and $3/5$ for D. The entropy rate of C exceeds the rate of D by

$$
\frac{1-h_2(1/4)}{10}=0.018872188\ \text{bits per round}.
$$

The shock can be recorded as a binary result, or as a uniform trit with one shock face. In the second case we retain all three faces, including which of two quiet outcomes occurred. This adds the same amount in both arms. The pulse below uses the trit.

For a finite regular clock the example can be run with one initially blank pair and one initially blank shock register per round, with all past registers retained. Each preparation of a pure vector extends to a unitary by completing the basis. Each update of the condition can be written into a fresh bit controlled on the old condition and the records. A claim for infinite time needs another argument.

## 5. Controls and an optimiser

Set the disagreement probability to $e$ within a mode, with both outputs fair. Its conditional breadth is $1+h_2(e)$. Under C the first bit is sufficient, so $q_C=1/2$. Under D both must be zero for failure, hence $q_D=(1-e_R)/2$.

| Repair disagreement | Work disagreement | Limiting work C | Limiting work D | C less D in bits per round |
|---|---|---:|---:|---:|
| 1/2 | 1/4 | 1/2 | 3/5 | +0.018872 |
| 1/2 | 1/2 | 1/2 | 3/5 | 0 |
| 1/4 | 1/2 | 1/2 | 5/9 | −0.010485 |

The same inclusion of sufficient repair conditions holds in every row. The second row is a control for a different implementation in which the pair source delivers two independent bits regardless of mode. A physical source with additional retained records must be counted in full. A hidden ticket that fixes all the apparent variation can turn a strict result into a tie.

Consider all fixed deterministic acceptance rules restricted to the three nonempty readiness patterns. At the first setting of the table an optimiser of history entropy that is free to decline repair maximises the score by perpetually declining. Even if eventual restoration after a single disruption is required with probability one, the best rules in this finite class accept only one of the three nonempty patterns. A rule requiring both signatures is among them. With both signatures required the mean repair time is four rounds. Under either signature it is four thirds.

The latter conclusion concerns the response policies in the regular-clock model. The pulse calculation implements C and D. It makes no claim about the existence of one finite-particle implementation of every possible acceptance rule.

## 6. A reversible returning pulse

We can remove the supply of fresh blank registers. Use the three-particle geometry of [note 17](../Returning-Pulse-r1/Returning_pulse.md) with a larger, fixed alphabet. The origin holds the relay, programme bit and a work contact. The reflector travels right. The pulse travels between them. Only the pulse needs a changing position to encode the outcome history. The model has an unbounded initially empty line, bounded speed, a fixed finite number of internal modes and a common discrete update. No outside decisions or random numbers are supplied during the run.

### A reversible controller

At each encounter the incoming pulse has a label from 0 to 119. Interpret it as one of ten groups $b$ with twelve sublabels each. The starting label in both arms is zero. In C, groups 0 to 4 await repair. In D, groups 0 to 3 await repair. The other groups enable the work contact. Each encounter in work mode toggles this contact, a reversible physical operation. Its record is determined by the history. Both programmes use the same total of 120 labels. Both can be included in one unitary controlled by the selector at the origin.

Within group $b$ apply a twelve-dimensional unitary. The output digit $j=4z+2A+B$ comprises the shock trit $z$ and the two site outputs. The trit transform is a three-dimensional Fourier matrix, giving a uniform trit for any input column. The two-bit transform applies a Hadamard to the first bit and a real rotation through angle $\theta$ to the second. Then add the first bit into the second modulo two. Use $\theta=\pi/4$ in repair and $\pi/6$ in work.

Every repair column gives four equal pair probabilities. Every work column gives fair marginals and agreement of either 3/4 or 1/4 according to the incoming sublabel. That sublabel is determined by the previous digits. The conditional work entropy is exactly the one used above. A known interchange of the second output names restores the same convention for agreement if desired. No swap is required for the calculation.

Route the pair $(b,j)$ by a permutation to a new pulse label encoding the required next condition. A shock occurs for $z=2$. A work group sends eight of its twelve outputs to work. A repair group in C sends four to work, and one in D sends six. The dimensions match exactly.

| Programme | Work inputs | Outputs sent to work |
|---|---:|---:|
| C | 60 | 5 × 8 + 5 × 4 = 60 |
| D | 72 | 6 × 8 + 4 × 6 = 72 |

Sort the output pairs by whether they enable work, with repair first and lexicographic order within each part. Map each to its index in that list. This specifies the entire permutation. The different sizes of the work sectors are explicit features of the two reversible encodings. There are no extra labels in D. The numerical test checks orthogonality of all 120 columns for each programme.

The two independent sufficient inputs in this realisation are logical repair channels at one relay. There is a common substrate that can fail in ways outside the model. The construction establishes a comparison between two restoration rules, without identifying every central authority with C or every social plurality with D.

### Space and time

Let $K=12$. The right and left pulse speeds have magnitude $K+1$, and the reflector moves right at $K-1$ sites per tick. All particles start at the origin, where the relay has priority. A local collision precedes streaming. If the encounter is at time $t$, the pulse leaves at

$$
d=t+2(K-1+j).
$$

The new pulse label uniquely determines $j$ by the inverse permutation. Implement the delay by finitely many parked modes for each label. At an encounter mix the incoming labels by the controller above and map the resulting labels to the tops of their countdowns. Thereafter step down deterministically, then map the last parked state to the outgoing lane. Complete the local map by sending each unused outgoing input at the relay to its incoming label. This is a unitary followed by a permutation. At the reflector swap outgoing and incoming lanes, preserving the label. All unused sectors admit identity or permutation completions. Streaming shifts each velocity lane and is reversible. Opposite unused lanes can balance the shifts as in note 17. All label and direction modes can be energy degenerate with fixed total particle number.

The reflector encounter is at $(K+1)d/2$, an integer, and the next relay arrival is at $t'=Kd$. Thus $s=1+t/(2K)$ obeys

$$
s'=Ks+j,\qquad s_0=1.
$$

Successive digits append to a leading one in base twelve. At a common tick $n$ an outgoing pulse at $x$ determines $d=n-x/(K+1)$, and an incoming one determines $d=(n+x/(K+1))/K$. A parked mode with $r$ countdown steps remaining gives $d=n+r-1$. In each case $s'=1+d/2$ identifies the word. The initially unsplit state is separate. There is no accessible collision of different history prefixes at any fixed tick. Branch vectors are orthogonal. The probability of a digit sequence is the product of the indicated conditional squared amplitudes.

The full internal record and the digit history therefore determine one another at a common horizon given the programme. The contact, shock, positions, controller state and clock are included. Even a history of positions alone reveals every completed departure delay. At most one current digit is unresolved, at a cost bounded by $\log_2 12$ bits.

### Equal physical horizons

After $k$ rounds the next encounter number lies between $K^k$ and $2K^k-1$. By completed physical tick $n\ge1$, precisely the encountered nodes with $s\le 1+\lfloor(n-1)/(2K)\rfloor$ have split. Write $k$ for the integer part of the base-$K$ logarithm of that upper bound. Every path has completed $k$ or $k+1$ rounds. The entropy contribution beyond the first $k$ rounds is bounded by $\log_2 K$, and the extra work by one operation.

The transient deviations in the recurrence of §4 are summable. So at common physical ticks,

$$
H_C(n)-H_D(n)=\frac{1-h_2(1/4)}{10}\log_{12}n+O(1),
$$

$$
\mathbb E[J_D(n)]-\mathbb E[J_C(n)]=\frac1{10}\log_{12}n+O(1).
$$

Here the arguments of $J$ denote physical ticks. Both differences diverge. Their physical rates per tick tend to zero. The 60% and 50% figures refer to logical encounters. We have made no assertion about the fraction of wall-clock time spent in service. The fixed-round coupling does not assert simultaneous physical encounters on different trajectories.

This is a discrete-time local existence proof. It does not derive a time-independent Hamiltonian, an inexhaustible external drive, or resistance to arbitrary thermal damage. The line supplies growing positional capacity. It cannot be replaced without argument by a sealed finite-dimensional device.

## 7. What is broken?

**Instrumental inference.** Even a strict expansion of sufficient restoration channels, a faster distribution of recovery and more use of a capability can accompany lower asymptotic lushness. A rational agent interested in timely restoration need not prefer the lusher policy. This remains true for an agent with a wide range of unknown future uses that all require the service.

**Ethical inference.** Gas, unused variation and failed attempts are admitted throughout. No independent reason has yet been given why these work operations should outrank every other consequence in the universe. The result challenges one proposed reason for the strong ordering. To refute that ordering itself, establish an independent whole-field preference for D on the foundations of Book I. The service and its users cannot be silently promoted to the whole field.

**Option to repair.** If an arrangement with additional independent responders can reproduce every feasible policy of the old arrangement on the same terms, its best achievable score for any fixed objective cannot fall. This follows from inclusion of feasible policies. An optimiser of historical breadth can use its extra freedom to postpone restoration. The value of retaining the option and the value of exercising it are distinct questions.

**Chance of beating the baseline.** Suppose an attempt with success probability $p>0$ gives an unbounded cumulative advantage $G(t)$ on success, with all failure losses, setup costs and differences in the remaining field bounded below in total by $-C$. For a retained success record, grouping then gives a lower bound $pG(t)-C$ on the lead. It eventually wins if $G(t)$ tends to positive infinity. This is a strong reason to preserve such a chance. A positive chance of some gain alone gives no corresponding bound. In §3 both arrangements eventually reach the same productive mode with probability one. The marginal gain concerns the time saved, and is finite.

## Reproduction

Run `python -I verify.py` for the regular clock and `python -I pulse.py` for the pulse. The latter requires NumPy. The code checks finite instances, unitarity, mode transitions, timing, and the predicted coefficients. The infinite-time claims follow from the estimates above. See [check output](checks.txt).
