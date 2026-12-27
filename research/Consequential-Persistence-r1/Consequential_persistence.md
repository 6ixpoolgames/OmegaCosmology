# When does a persistent relation force greater lushness?

*Omega Cosmology · research note 15 · 14 December 2026*

**A relation can carry one distinction for ever. A relation that can continue only by responding to fresh differences has a stronger property.** Its persistence puts a lower bound on the breadth of the history that sustains it. Under pure elimination of alternatives we can turn that bound into a proof of asymptotic advantage. When the alternative has its own dynamics, even certain eventual extinction can leave it ahead at every sufficiently late horizon.

The distinction matters twice. A persistence filter can concentrate a population on responsive arrangements without a prior preference for any of them. A comparison of whole fields also has to account for what would have happened to the same material otherwise.

## 1. Starting before any preference

Take a device with two possible connections. At each encounter only one can carry the next signal. A physical difference $x\in\{0,1\}$ determines which one works. A contact closes on side $a$. If $a=x$ a pulse gets through and enables another encounter. Otherwise the circuit goes inert. Each enabled encounter supplies a new fair $x$.

Two independent fair settings at assembly determine where the contact goes under each possible input. They generate all four tables $f$ with equal probability. Nothing measures a reward. Nothing changes a table after assembly.

| Assembled table | Chance of still transmitting after $m\ge1$ encounters |
|---|---:|
| $f(x)=x$ | $1$ |
| $f(x)=1-x$ | $0$ |
| $f(x)=0$ | $2^{-m}$ |
| $f(x)=1$ | $2^{-m}$ |

The chance that a randomly assembled device is still operating is $(1+2^{1-m})/4$. Among those still operating, the fraction in probability with the matching table is

$$
\Pr(f(x)=x\text{ for both inputs}\mid\text{still operating})=\frac{1}{1+2^{1-m}}.
$$

After ten encounters this is $512/513$. Every surviving device has the same wiring it started with. The change is in which arrangements remain represented. It is possible for survival to become rare and for one form to predominate among survivors at the same time.

More generally two forms with initial odds $o$ and retention probabilities $s_1,s_2$ have odds $o\,s_1/s_2$ among survivors, when the denominator is positive. Differences in the supply of variants, competition, rebuilding and shared environments can each change the result. The table example supplies variation and a physical interaction. Deriving this supply from gas dynamics would be further work.

This is the modest sense of *filter* used here. The physical constitution of a particular organisation determines what can maintain it and what can interrupt it. The arrival of a pulse on one side rather than the other now matters to its continuation. This is a possible interpretation of the minimal direction in prototeleology. An organism need never judge that it ought to continue. A structure known only to exist might also have been imposed from outside, or be transient. Its existence alone cannot establish a history of selection or corrective action.

## 2. Count the same assembly as a whole field

Compare A, with the contact as assembled, and B, in which the contact always receives input zero. The same two assembly settings are made and recorded under both. The actual condition $x$ still governs transmission. The fixed setting in B is therefore $f(0)$. At launch the options differ only by a deterministic connection. This is a finite stochastic model of a specified field. All the draws are primitive events of the model.

Let $N_m$ count the number of encounters actually attempted through $m$ ticks, including a final unsuccessful one. A contact still working at the beginning of a tick makes one attempt. Every attempt adds one bit. The contact movement, transmission and subsequent condition are determined by the existing record. Conditional on a fixed contact the expected number of attempts is $2(1-2^{-m})$. Therefore

$$
\begin{aligned}
\mathbb E_A N_m&=\tfrac14[m+1+4(1-2^{-m})],\\
\mathbb E_B N_m&=2(1-2^{-m}),\\
H_A(m)-H_B(m)&=\mathbb E_A N_m-\mathbb E_B N_m
=\tfrac m4-\tfrac34+2^{-m},\qquad m\ge1 .
\end{aligned}
$$

The two profiles tie for the first two ticks. From the third onward A leads. The advantage tends to a quarter of a bit per tick. We counted the arrangements that failed as well as those that survived. Using the distribution among survivors to evaluate the entire field would have given the wrong rate.

Now let the source carry on drawing after disconnection. Both profiles become $2+m$. The selection among contacts is unchanged. If disconnection instead lets the same source generate $d$ fresh bits per inactive tick, its whole history has breadth $2+dm+(1-d)\mathbb E N_m$. At $d=2$ the ordering reverses. This variant concerns the elimination of one relation in a field where other events continue. Section 6 treats the harder case where every source in B eventually stops.

## 3. A test for fresh dependence

A deterministic relay can transmit a given signal down a chain indefinitely at lushness one. If the initial signal is a fair draw, copying it faithfully forever gives lushness two. In both cases erasing the signal can change every later output. An unlimited number of consequential dependencies can thus be supported by a bounded number of distinctions.

Here is a stronger test. Identify a physical condition whose continuation can be checked, such as the availability of a next pulse. Allow any successor that meets the condition. Let $S_n$ mean that it has been maintained through tick $n$, so the events are nested. The test must be passable by a fixed action when circumstances permit. Defining success as “using feedback” would make it circular.

Record the entire history $X_n$ of A, including its actual responses $U_n$ and the facts deciding $S_n$. Define

$$
p_n=\Pr_A(S_n),\qquad b_n=\sup_u\Pr(\text{maintained through }n\text{ with responses fixed to }u).
$$

A fixed script can be nonperiodic and programmed with full knowledge of the law. It cannot consult the differences being tested as they occur. Compare the same physical sites, times and constraints. A random mixture of scripts chosen independently in advance cannot beat the best one. A fixed script here is a test of the relation. It need not be the proposed alternative B.

**Consistency requirement.** When a script prescribes exactly the responses that occurred, fixing those responses leaves the tested process unchanged on that history. For example use common underlying disturbances and replace just the contact settings. The unused disturbances in a mathematical coupling are not physical records unless actually generated. If installing a clamp causes its own failures, this requirement needs an independent check.

On the event $S_n$ and $U_n=u$, replay of $u$ passes. Hence

$$
\Pr_A(S_n,U_n=u)\le b_n.
$$

This has two consequences. Any collection of $M$ scripts accounts for at most $M b_n$ of the original probability of survival. Every particular successful history has probability at most $b_n$. Taking just those histories in the entropy sum gives

$$
\boxed{H_A(n)\ \ge\ p_n\log_2(1/b_n).}
$$

The bound applies when $b_n>0$. With a finite response alphabet, $b_n=0$ implies $p_n=0$. If the chance of continuing indefinitely is $p>0$ and $b_n\to0$, breadth must grow without bound. In the perfectly wired contact with one encounter per tick, $p=1$, $b_n=2^{-n}$ and the inequality is exact.

Under consistent tests with a finite response alphabet, $b_n\to0$ is equivalent to saying that every single preassigned infinite script has zero chance of passing forever. If arbitrarily long scripts passed with probability at least $\epsilon>0$, their prefixes would also pass with that probability. Repeatedly keep a next response admitting arbitrarily long such extensions. This gives one infinite script whose every prefix passes with probability at least $\epsilon$, so its chance of passing forever is at least $\epsilon$.

The test is sufficient. A preassigned script might work forever in some conditions despite extensive fresh variation elsewhere. Nor does an outsized advantage over one particularly poor script establish the bound. The comparison is with the best fixed sequence. A related question in control theory asks how much information a controller needs to keep a state inside a set. See [Tomar, Rungger and Zamani](https://arxiv.org/abs/1706.05242). Here we bound the probability-weighted breadth of entire histories using the fraction of cases a single sequence can cover.

## 4. If elimination really is deletion

**A strict lead requires less than an unbounded lead.** First take B to be A stopped at a time $\tau$ decided from the history so far. Keep the stopped prefix and record termination consistently. After the cut the rest is determined. Let $h_t(x)$ be the entropy of A's next transition at prefix $x$ of length $t-1$. The two processes have the same probability of reaching each prefix still active in B. The chain rule gives

$$
H_A(n)-H_B(n)=\sum_{t=1}^n\mathbb E_A\!\left[\mathbf1_{\{\tau<t\}} h_t(X_{t-1})\right].
$$

The difference never falls. It is eventually strictly positive exactly when the cut removes a genuine future fork on histories of positive probability. Erasing only a deterministic consequence of an earlier draw leaves the count unchanged. One lost fork suffices for a lasting lead. Beating an arbitrary finite head start demands more.

**Theorem.** Suppose A can continue indefinitely with probability $p>0$ and every fixed script has zero probability of doing so. Suppose B can be obtained from A by a deterministic map of each history through the same horizon, preserving the probabilities of the grouped histories. Suppose also that B has only countably many possible complete histories up to a null set. Then

$$
H_A(n)-H_B(n)\ \longrightarrow\ +\infty .
$$

An example of B is A stopped by a fixed rule on its observed history, with a deterministic continuation after stopping and finite stopping time almost surely. No bound on the expected stopping time or on B's total entropy is required. If the rule uses an extra random draw, include it in the common preparation or account for its cost below.

**Proof.** Write $Y_n$ for B's record, $R_n=\log_2(1/b_n)$. Choose $K$ complete histories of B of combined probability at least $1-\epsilon$. Their prefixes at $n$ form a set $F_n$ of at most $K$ records. At least $p_n-\epsilon$ of A's probability lies on successful histories paired with that set.

For any such pair $(x,y)$, $\Pr(x\mid y)\le b_n/\Pr(y)$. Its conditional surprise is therefore at least $R_n+\log_2\Pr(y)$. Sum over those pairs. The magnitude of the negative term is at most the entropy of the $K$ chosen prefixes and a single “other” outcome. Thus

$$
H(X_n\mid Y_n)\ge(p_n-\epsilon)R_n-\log_2(K+1).
$$

Since $Y_n$ is a function of $X_n$, the left side is the whole gap. Choose $\epsilon<p$ and let $n$ grow. In fact the lower limit of the gap divided by $R_n$ is at least $p$, by taking $\epsilon$ arbitrarily small after the limit. This proves the claim even for extremely slow loss of the ability to preassign the responses.

**What deletion costs.** The same inequality holds for any joint realisation with the stated marginal laws. In general the gap is

$$
H_A(n)-H_B(n)=H(X_n\mid Y_n)-H(Y_n\mid X_n).
$$

The result survives if the last term grows more slowly than $R_n$. That term counts distinctions in B that A's history does not specify. A finite random cut with bounded entropy is affordable. Rearranging the matter into a new stochastic process may be expensive. Merely having fewer permitted paths does not establish the required relationship between the probability laws.

For a common fluctuating background $C_n$ with the same law, compare $H(X_n\mid C_n)$ with $H(Y_n\mid C_n)$. The proof works conditionally if the bounds apply after revealing that background, for example with a uniform replay bound and a uniform finite cover of the remaining B histories. The fixed script may then use the revealed background. If it reveals every challenge, the replay bound can become one. Counting all of the challenges again as the effect of the switch would double count them.

## 5. A finite autonomous system forces a rate

The following version needs no map between the histories. Let the whole process A be a time-homogeneous Markov chain on $M$ states, recording every transition and response, enlarging the state to retain any stochastic labels. The history through $n$ consists of the initial state and $n$ transitions. Suppose again that $p>0$ and $b_n\to0$.

Let $h_*$ be the smallest positive entropy among transition rows. It is positive whenever there is a branching row, by finiteness. A path with $M$ consecutive transitions from deterministic rows must revisit a state and follow a deterministic cycle for ever. There are only countably many paths with an eventually deterministic tail. None can carry positive probability of indefinite success, since its particular response sequence could then be fixed in advance and succeed with positive probability.

Almost every indefinitely successful path must therefore visit at least one branching row in each block of $M$ transitions. In particular such a row must exist. The entropy chain rule averages the sum of the row entropies under the original law. Keeping the contribution on these paths gives

$$
\boxed{H_A(n)\ \ge\ p\,h_*\,\lfloor n/M\rfloor .}
$$

Let B have at most $d<\infty$ possible next records at each tick, finite initial entropy and almost surely a last stochastic transition after which every next event is certain given the past. Its conditional row entropies tend to zero almost surely and are bounded by $\log_2 d$. Their expectations and hence their running averages tend to zero. Thus $H_B(n)=o(n)$. A has a strictly positive asymptotic rate advantage over B. B can have unbounded memory and an infinite mean time to closure.

There is also a direct version for any A with $b_n\le 2^{-cn}$ for some $c>0$ at all sufficiently late dates. Section 3 gives a rate of at least $pc$ without finite-state assumptions. A common independent background cancels from either proof. A background changed by the alternatives belongs in the calculation.

## 6. A persistent relation can still lose to complete extinction

Remove the finite-state restriction on A and the deletion relation between A and B. Both choices below use a fixed rule, at most one fresh fair binary draw per tick, and a deterministic choice of mode from one present. No unobserved random tape is generated. Every draw changes the subsequent physical state.

**A.** At tick 1 and subsequently at ticks $4,9,16,\ldots$ the two-contact circuit from §1 must respond to a fresh difference. Use the correct table. It always passes. Between encounters the signal travels deterministically on the selected side. Implement the spacing by waiting three ticks from the first encounter to the next, increasing the interval by two after each encounter. The counter has unbounded range. This is a fixed update law. For $n\ge1$,

$$
p_n=1,\quad b_n=2^{-\lfloor\sqrt n\rfloor},\quad H_A(n)=\lfloor\sqrt n\rfloor.
$$

**B.** A displacement starts at zero and takes a fair unit step left or right at every tick until its first return to zero. Then all further transitions are deterministic. Each step changes where the process can go next and how soon it can close. The displacement can grow without bound. Write $T$ for the first positive return time. Its tail is

$$
\Pr(T>2k)=\Pr(T>2k+1)=c_k=\binom{2k}{k}4^{-k}.
$$

For the even-time formula, count walks that stay positive after the first step and double by reflection. Given a first upward step, the remaining $2k-1$ steps, shifted down one, form a nonnegative walk. Reflection at the first visit to $-1$ subtracts the walks from $-2$ to each nonnegative endpoint from those starting at zero. The differences telescope over the endpoints, leaving $\binom{2k-1}{k}$ for $k\ge1$. See also [Lototsky's summary of the simple symmetric random walk](https://dornsife.usc.edu/sergey-lototsky/wp-content/uploads/sites/211/2023/06/SSRW-onR-summary.pdf). The probabilities tend to zero. B closes almost surely.

Only active ticks add a bit. In particular there is no extra draw for the closing time. At even dates the whole breadth is

$$
H_B(2m)=\mathbb E[\min(T,2m)]=2\sum_{k=0}^{m-1} c_k=4m c_m.
$$

The last equality follows by subtracting successive terms using $c_{m+1}/c_m=(2m+1)/(2m+2)$. An odd date adds $c_m$. By Stirling's formula,

$$
H_B(n)\sim\sqrt{8n/\pi},\qquad
H_B(n)-H_A(n)\sim(\sqrt{8/\pi}-1)\sqrt n\ \longrightarrow +\infty.
$$

| Tick | A still operating | B still operating | A bits | B bits |
|---:|---:|---:|---:|---:|
| 100 | 1 | 0.07959 | 10 | 15.92 |
| 10,000 | 1 | 0.00798 | 100 | 159.57 |
| 1,000,000 | 1 | 0.00080 | 1,000 | 1,595.77 |

Almost every single B history stops adding bits at a finite date. On any such history A eventually has greater accumulated surprise. At each late comparison date the increasingly rare B histories still in motion contribute enough to reverse the comparison of means. Both average rates tend to zero. The accumulated gap decides the ranking under Book I §6.5.

This is a counterexample in the discrete framework. A different physical requirement could exclude it. It needs an unbounded counter in A, unbounded possible displacement in B and a law supplying fair transitions only when enabled. A thermodynamic implementation would have to include its own sources, costs and residual motions. It would be a mistake to infer from this construction that an actual gas loses all consequential relations.

## 7. An exact boundary for a guarantee against every extinction process

We can ask a sharper question without picking one particular competitor. Call A a winner against a class here if for **each fixed B** in the class, $H_A(n)-H_B(n)\to+\infty$. This asks whether it eventually beats any finite head start. There need be no single winning date against the entire class.

**Finite mean duration.** Allow any B with a bounded number of outcomes per tick, finite initial entropy and a finite expected time until all subsequent transitions are certain. The exact criterion is $H_A(n)\to\infty$. For each such B the expected total number of ticks with a nonzero conditional entropy is finite, and each contributes at most $\log_2 d$ on the histories where it occurs. Thus its total breadth in bits is bounded. Conversely if A's breadth is bounded, B can make more than that many fair draws and then close. This class includes time-homogeneous finite-state processes that enter deterministic cycles almost surely. From each reachable state some path of bounded length reaches such a cycle. Finiteness gives a common length bound and a positive minimum probability of reaching one within a block of that length. The tail of the waiting time is therefore bounded by a geometric sequence in blocks.

**Almost sure extinction with no bound on the mean.** Allow any B as in §5, including arbitrary fixed schedules, with finite initial entropy and a finite bound on the number of next outcomes at one tick. Then the exact criterion is

$$
\boxed{
\text{A wins against every such B}
\quad\Longleftrightarrow\quad
\liminf_{n\to\infty}\frac{H_A(n)}{n}>0 .
}
$$

Sufficiency follows from $H_B(n)=o(n)$. For necessity, suppose the lower limit is zero. Choose strictly increasing checkpoint ticks $n_j\ge4^j$ at which $H_A(n_j)/n_j\le2^{-j}$, starting with $j=1$. Fix the entire schedule once. B makes a fair draw at each active tick. At each checkpoint the draw already made on that tick closes the process if it comes up zero. A closed process stays inert. There is no separate random draw for the lifetime.

After checkpoint $j$ the chance of still operating is $2^{-j}$, which tends to zero. Up to and including that checkpoint every tick was reached with probability at least $2^{1-j}$. Thus

$$
H_B(n_j)-H_A(n_j)\ \ge\ n_j(2^{1-j}-2^{-j})\ \ge\ 2^j .
$$

One fixed extinction process therefore wins by unbounded amounts at arbitrarily late dates. This already disproves a permanent guarantee for A.

If $H_A(n)/n\to0$, we can make B win permanently. Choose $n_j\ge4^j$ so that $H_A(n)/n\le2^{-j-1}$ for **all** $n\ge n_j$. For $n_j\le n<n_{j+1}$ the same construction gives $H_B(n)\ge n2^{-j}$. The lead is at least $2^{j-1}$ throughout that interval, tending to infinity. Section 6 gives a simple example without a schedule tailored to the competitor.

These are guarantees over classes of discrete laws. Necessity uses the freedom to choose a schedule, potentially with unbounded memory. It is not a claim that any particular physical environment admits the constructed competitor. When both alternatives are constrained by a common mechanism, the lower bar in §4 can apply. In particular, a logarithmic gain can still beat every **fixed offset** even though it cannot beat every **process that stops**.

## 8. What follows for the foundations

The existence of an organisation can furnish a physical reference for a distinction between what sustains it and what interrupts it. Differential persistence can then make certain responses more common. Neither step requires a mind to prefer the result. This addresses the origin of a direction relative to a structure, before the question of who else counts.

The mathematical question is whether that direction forces the whole-field comparison. If all the difference can be carried by a single inherited signal, indefinite consequence has no compulsory growth in breadth. If fresh responses become indispensable in the sense of §3, they force breadth somewhere. If the alternative progressively deletes that supply and leaves only countably many complete records, §4 establishes an unbounded advantage. In a finite autonomous field §5 supplies another sufficient route. Section 7 identifies precisely what is required when the guarantee covers every extinction process in the specified class.

For the comparison between gas and structure, the useful next measurement is the change in *what the matter can do next* when transmission succeeds or fails. The same enrichment among survivors in §2 is compatible with all three signs of the whole-field comparison. The minimal question of what makes a difference to this structure and the ethical extension to the conditions for caring generally can therefore be stated separately.

[Verification script](verify.py) and [results](checks.txt) check the assembly, replay, deletion, finite-chain, first-return and checkpoint calculations. The general implications above rest on the proofs.
