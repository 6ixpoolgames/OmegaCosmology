# How much routing can a biased sender be trusted with?

*A finite alternative to [the reliance game](Reliance.md) · [The cost of interrupted learning](Trust.md)*

**Left in charge of one job, this sender always sends it to site 1. Given a fixed number of journeys to each site, the same sender allocates them as accurately as someone who knows every future condition.** Both parties can prefer this arrangement to checking every job. In a sixteen-job example the receiver chooses to check just one.

Here the crew must work. If either party declines delegation, the receiver runs the jobs independently. The sender still earns everything its installations can produce on those trips. This gives the sender a genuine reason to refuse.

## 1. The equipment and the offer

Each job has a fresh fair condition $X$ identifying the powered site. The sender sees it before dispatch. The receiver can read it independently in time by giving up $C$ fresh binary trials. The condition becomes public afterwards anyway.

* A correct dispatch enables $W=65$ additional trials for the receiver, using the [eight-shift workshop](Generativity.md).
* A small instrument belonging to the sender can run $s=1$ further trial when the crew reaches the powered site.
* Site 1 also supports $B=16$ trials for the sender whenever the crew goes there, regardless of power for the first two installations.

All enabled trials are fresh, independent and fair. Each party maximises expected production on its own equipment. Take $0<C<W/2$ and $0<s<B$. On a low condition the sender would gain $B-s$ by sending the crew high. Acting alone, the receiver checks every job because guessing costs $W/2$ on average.

There are $N$ jobs and one single-use route cartridge per job. At the depot the receiver can set a cartridge to either destination. For work it keeps, it can set each cartridge after reading the condition. For work released to the sender, it must load both magazines before the batch leaves. The sender can choose which cartridge to use next but cannot reset or replace one on the road. Every job consumes one cartridge. No inspection of a report is required to enforce the stock limit.

The receiver may first handle some jobs itself. It offers the remaining $n$ jobs with $K$ high cartridges and $n-K$ low ones. Acceptance comes before the sender sees any of those conditions. Refusal leaves the cartridges at the depot for independent dispatch. Once accepted, each selection by the sender directly operates the routing switch. There is no further message before commitment. The receiver cannot use a later check to change that selection.

This is a finite control channel. For sixteen jobs the two counts fit in five bits each, followed by one acceptance bit and at most sixteen binary selections. The apparatus reserves that capacity under every policy. All these settings are determined by the contract, the conditions and the parties' decisions. No lottery over contracts or private random selector is needed. Blank slots earn nothing. The comparison assumes equal overhead for the reserved controls and no cheaper way to reset a loaded cartridge.

## 2. Why the sender allocates well

Let $Y$ count high conditions in the released batch. The sender gets $BK$ trials from site 1 whatever it does. Its remaining interest is in matching as many conditions as possible. At least $|Y-K|$ assignments must be wrong.

While both magazines have stock, use the matching cartridge. When one empties, use the other for the remaining jobs. If high cartridges run out first, the only errors are the $Y-K$ excess high conditions. If low ones run out first, the only errors are the $K-Y$ excess low conditions. This reaches the bound on **every** input sequence without advance knowledge.

The matching choice is strict while both magazines have stock. After seeing the present condition, there is positive probability that the remaining conditions will exactly fit the stock left by matching it. A mismatch would spoil that perfect allocation and cannot improve on the bound on any other path. At $s=0$ this argument fails. A fixed total of high trips would leave the sender indifferent to their assignment.

## 3. Which offer will both sides accept?

Write $g(n,K)=E|Y-K|$ for $Y\sim\mathrm{Binomial}(n,1/2)$. Relative to independent checked dispatch, the expected gains are

$$
\begin{aligned}
R &= Cn-Wg(n,K),\\
S &= B(K-n/2)-s g(n,K),\\
H_{\rm delegated}-H_{\rm checked} &= R+S.
\end{aligned}
$$

The receiver recovers the reader's productive time and loses workshops on mistakes. The sender compares its fixed traffic to the $n/2$ high trips it would have received on average, and also loses work on mistakes. The same fair conditions are counted once on both paths. All other enabling decisions are deterministic, so the sum is the complete entropy difference in bits.

The receiver wants a median of $Y$. With an even batch the exact midpoint leaves the sender worse off. With an odd batch the upper median gives it an extra half-trip in expectation at no cost in accuracy relative to the lower median. This explains the otherwise surprising use of **one check**.

For $N=16$ and $C=8$, the best acceptable offer without transfers is $n=15,K=8$. Here are the leading alternatives. Values are gains over checking all sixteen.

| Jobs checked first | High cartridges released | Expected errors | Receiver | Sender | Whole |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 1.571 | +25.882 | −1.571 | +24.311 |
| 0 | 9 | 1.767 | +13.117 | +14.233 | +27.350 |
| 1 | 8 | 1.571 | +17.882 | +6.429 | +24.311 |
| 16 | 0 | 0 | 0 | 0 | 0 |

The first offer is refused. The receiver prefers the third to the second even though the second earns the whole field more. Voluntary agreement and maximum whole production come apart.

### Checking every possible subset

Let $e_n=\min_K g(n,K)$ and $a_m=4^{-m}\binom{2m}{m}$. Then

$$
e_0=0,\qquad e_{2m-1}=e_{2m}=m a_m\quad(m\ge1),\qquad
e_{2m+2}-e_{2m}=a_m/2 .
$$

To see this, centre the count at $n/2$, a median. A fresh fair step of size $1/2$ raises expected absolute distance by $1/2$ only at zero and leaves it unchanged elsewhere on this grid. Zero has probability $a_m$ at $2m$ and is impossible at odd times. The formula follows by induction.

The increments $a_m/2$ decrease. Hence $Cn-We_n$ is convex on the even batch sizes. For $n\le14$ its maximum is bounded by the better of zero and $14C-We_{14}$, since each odd size is dominated in this upper bound by the next even size. At $C=8$ that maximum is $16.690$ bits to three decimals. At $n=15$ the upper median attains $15C-We_{16}=17.882$ to three decimals. At $n=16$ participation requires $K\ge9$, and the smallest error there is $e_{16}+a_8$ by symmetry. This proves optimality. Earlier checks may determine when to make the offer. Conditional on any such history the remaining inputs are still independent fair bits, so an adaptive stopping rule cannot improve the maximum.

At $C=7$ the fifteen-job offer still wins. It earns the receiver $2.882$ bits, above the fourteen-job bound of $2.690$, and releasing all sixteen with nine high cartridges would lose $2.883$ bits. At $C\le6$ even the unconstrained bound at sixteen is negative, so convexity makes independent checking optimal.

### An optional payment in productive time

If the depot can load the sender's own experiments into two of the freed reader slots as part of the handover, it can offer all sixteen jobs with eight high cartridges. The slots are assigned at acceptance regardless of future conduct. An extra eight-bit register suffices to specify any count from zero through 128 under either policy. This moves two bits of production from the receiver to the sender and adds nothing to the whole.

At $C=8$ the receiver gains $23.882$ and the sender $0.429$ bits in expectation. At $C=7$ the receiver still gains $7.882$ bits. Two is the smallest acceptable integer transfer for this balanced offer. No other batch size or quota can beat it for the receiver at either cost with nonnegative integer transfers, by the bounds above.

## 4. Can reliance grow?

For even $N=2m$ release all jobs and set $K=m+x$ where

$$
x=\left\lfloor\frac{s e_N}{B-s}\right\rfloor+1 .
$$

Since $g(N,K)\le e_N+x$, the sender strictly prefers this offer without any transfer. Also $e_N\le\sqrt N/2$ by the variance of the count. Thus for sufficiently large $N$ the quota fits, expected mistakes are $O(\sqrt N)$ and the receiver strictly prefers delegation at any fixed positive check cost.

Even the receiver's own optimal acceptable offer must therefore leave at most $O(\sqrt N)$ jobs checked and $O(\sqrt N)$ errors. Its loss relative to free accurate direction is $C(N-n)+Wg(n,K)$ and the displayed offer bounds that loss. The traffic change is at most the expected number of mistakes in absolute value. Whole production per job consequently approaches the free accurate benchmark. Each comparison uses a finite batch with its own stock and time. This limit requires the ability to pool increasingly many assignments.

## 5. The tempting rescue that breaks the arrangement

Suppose that when either magazine empties, all **later** jobs return to the depot for flexible dispatch. Before those future conditions arrive the receiver has no signal about them. It will check them all. While both magazines have stock the sender still makes the current routing choice irrevocably.

Let $V(h,l)$ be the sender's expected excess over checked dispatch with $h$ high and $l$ low cartridges left. Write $r=B-s>0$. Then

$$
V(h,0)=V(0,l)=0,\qquad V(h,l)=rh/2\quad(h,l>0).
$$

Induct on the remaining stock. On a low condition using a high cartridge earns $r+r(h-1)/2$, while using a low one earns at most $rh/2$. On a high condition the high cartridge earns $r(h-1)/2$, while the low one earns at most $rh/2-(B+s)$. Both comparisons strictly favour high. Averaging proves the formula.

The sender now spends every high cartridge first. Each such job costs the receiver $W/2$ in expected missed production to save $C<W/2$. The receiver declines the arrangement. The prospect of rescue has removed the sender's reason to save the scarce trips for the jobs that need them.

The result concerns delegation through a constrained physical choice. It establishes no general willingness to tell the truth in unrestricted conversation. Its requirements include a real stake in some matching work, a stock limit that survives inconvenient outcomes, and the ability to agree before the next conditions are known.
