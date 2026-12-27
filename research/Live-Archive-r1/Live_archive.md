# Can a general agent outrun its own backup?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [Cheap instantiation](../Instantiation-r1/Instantiation.md) · Book II, chapter 6*

**A general agent can have a perfect backup. But a system that must keep adapting to local discoveries can face a measurable choice between doing all the work and making all of it recoverable. Even a perfectly successful handover can conceal the cost. The system may have given up the harder work in advance.**

## 1. What generality alone implies

Give a classical machine and a second machine the same initial state, clock, transition rule and every new input in time. Include all fresh random choices among the inputs. Suppose the copies have separate protection against the failure under consideration. Give the second machine a working route to take over the first machine's actuators. Only one of them acts at a time.

If their states agree at one step, the new inputs and the transition give the same next state. By induction they agree after every step. Instructions that alter later instructions are part of the state. An action can build an instrument that supplies the next input, and that input can be shared too. Only the actual input stream needs to be split. The replica need never enumerate the unrealised branches of the policy.

This requires real hardware, power, input paths and a timely transfer of control. A programmable controller with a duplicated input bus, a second equal processor and a protected selector is a counterexample with comparable resources. It can implement the [general workshop](../Branch-Point-r1/Universality.md) with the same provision for growth on each side. Even a large behavioural repertoire gives no lower bound on the rate of *unshared* information.

For a fixed finite controller, the information needed to name its current internal state is bounded by its storage. Counting all the facts it ever learned can vastly overstate what must survive. A continuing loss needs renewed demands, a growing relevant state, or consequences of a missed action that cannot later be replayed.

## 2. Let the agent design for its own replacement

Start from one present with $n$ working sites. Each receives a fresh local observation $X_i$ indicating which of two fittings will make productive use of the current material. The agent chooses the fitting $A_i$. Either choice installs a usable machine. A match with $X_i$ also releases $B$ independent fair trials of current work.

The installed fitting determines how to start the next job. The right command is $A_i$. An uninterrupted controller knows its own installation. A replacement gets the archive and one command per site, with no time to inspect the fitting or undo a wrong command. Each correct start releases $C$ additional independent fair trials. Any number of copies may collaborate on the command. There is no test that can select the correct one from a list. A parallel test would change the result as in [Study 15](../Instantiation-r1/Fidelity.md).

The agent knows the independent probability $\rho$ of interruption before deciding how to work. It can standardise the fittings, fit them to the material, use a mixture, or design a joint code across the entire plant. Give it the best feasible archive before the interruption and the same knowledge of the recovery strategy. Allow unrestricted joint processing here. [A local implementation](Distance.md) will do without that allowance.

The observations and interruption draw are common to all policies. Their entropy cancels. Include any independent controller tapes as common inputs. Fix the resources, opportunities and horizon. Apart from the released trials, all actions, outcomes and archive records are deterministic given the draws. Work records are counted in the physical history but cannot serve as extra readouts in time. Any side channel that does provide a timely readout belongs in the archive. Conditional entropy therefore gives one whole-history bit per released fair trial in expectation. Merely storing a new setting supplies no bonus. This is the finite classical comparison of Book I.

## 3. The exact price of making the work replaceable

Write $d$ for the number of differing coordinates. Let $Y$ be the vector the recovery procedure would issue after interruption. Let

$$
D=\min_{\text{feasible records and responses}}\mathbb E\,d(X,Y)
$$

be the smallest expected error when asked to report the local observations themselves. This is a separate communication problem. For example, if no record escapes and the observations are fair, $D=n/2$. They need not be independent for the next result.

Assume the same record can be sent for either fitting policy. The builder can implement $A=X$ or use the archive's agreed reconstruction $A=Y$ before committing. For a fixed message alphabet and no later private side information both are available. If the decoder learns something later that the builder cannot predict, the bound below still holds but the second construction may fail.

Relative to a fully informed controller, loss in expected whole bits is

$$
L=B\,\mathbb E d(X,A)+\rho C\,\mathbb E d(A,Y).
$$

**The optimum over the design, the archive and the response together is**

$$
\boxed{L^*=\min(B,\rho C)\,D.}
$$

Each discrepancy between $X$ and $Y$ requires a discrepancy in at least one of the two steps through $A$. The triangle inequality gives the lower bound. Use the best archive for $X$. With $A=X$ the whole discrepancy occurs at recovery, costing $\rho CD$. With $A=Y$ the whole discrepancy occurs during construction, costing $BD$. Both are feasible. This also proves the result for any metric with the same two linear loss terms.

The strict sides say more about **every** optimal design. For $B>\rho C$,

$$
L-L^*\ge (B-\rho C)\,\mathbb E d(X,A).
$$

Every optimum adapts fully. A design within $\epsilon$ bits of optimum can give up at most $\epsilon/(B-\rho C)$ expected matches. For $B<\rho C$ the corresponding lower bound is $(\rho C-B)\mathbb E d(A,Y)$. Every optimum makes the handover exact. At equality both constructions work.

This exposes a selection effect. Measure only failures at handover in the second regime and the measured cost is zero. Measure from the common present before design and the lost work is $BD$. The fully informed benchmark assumes a feasible uninterrupted path with no extra cost. If securing it consumes $r$ otherwise available bits before design and changes nothing else, it wins strictly when $r<L^*$. After installation the foregone work is sunk. The same comparison cannot be applied twice.

## 4. When a high rate of work forces a high rate of reporting

Take $n$ independent fair observations and a total of $b$ bits of timely record. Include timing and every other informative outcome. For $0\le b\le n$ let $u$ be the expected fraction of current mismatches and $v$ the expected fraction of restart mismatches conditional on interruption. Then

$$
\boxed{u+v\ \ge\ D/n\ \ge\ h_2^{-1}(1-b/n).}
$$

Here $h_2$ is binary entropy in bits with inverse on $[0,1/2]$. To see the second inequality, reconstruct the observations from the record and a mask of the reconstruction errors. Their joint entropy is at most $b+n h_2(D/n)$ by subadditivity and concavity. It must reach $n$. [The coding argument](../Instantiation-r1/Fidelity.md) establishes limiting attainment under unrestricted processing.

In particular, if both error fractions approach zero, the record must carry at least $n-o(n)$ bits. For a succession of fresh tasks at $g$ independent fair settings per unit time, an archive of rate strictly below $g$ cannot keep both errors vanishing, even when it can combine records across tasks before answering. This lower bound follows from useful performance on a specified class of tasks. It imposes no identification test on the rest of the mind.

## 5. What supplies the gap?

* [The working memory bound](Window.md) gives a necessary and sufficient condition for correct responses at every possible interruption. Forgetting can cap the protected storage required even when the agent generates new facts faster than it transmits them.
* [Distance and the time of interruption](Distance.md) derive the deficit from the reach of the last signal. Equal hardware outside the endangered region can still be too far away. A protected local copy changes the result.
* [When the work restores the next opportunity](Return.md) derives the long-run rate, the threshold for standardisation and the effect of rebuilding after a miss. A fully reliable handover can accompany a persistent loss of production.
* [A question chosen after the handover](Wiring.md) shows how even one answer can require a very detailed archive when the later use is unknown.

The protective argument attaches to the route by which information can still guide action. It can justify preserving a working relationship, a timely local record or the continuing agent. To distinguish those remedies, compare their physical consequences and costs. These results leave personal continuity and the ethical sufficiency of the ranking open.

[Finite checks](checks.txt) · [Reproduce](verify.py)
