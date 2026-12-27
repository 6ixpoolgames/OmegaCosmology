# One chance to start a machine

*Supplement to [the generativity study](Generativity.md) and [the deception study](Deception.md)*

**A single mistaken dispatch can change the rate of whole-history production after every disputed fact has been settled.** At the boundary it can also cost an unbounded number of bits while leaving the limiting rates equal. The machine below can run at most two trials per tick. What varies is how long it can keep itself running.

## 1. One dispatch

Use the first round of the [two-route apparatus](Deception.md). The sender sees a fair condition $X$ and reports which site has power. Sending the crew to site $X$ enables eight private fair trials. Route 1 also enables sixteen fair trials for the sender's installation, regardless of $X$. A spare private trial can be sacrificed to read $X$ before dispatch. All enabled trials are fresh and independent. The condition and an independent uniform eight-way scheduling ticket are retained in both histories. Neither programme uses the ticket.

The dispatcher gives prior weights $19/20$ to truth (T) and $1/20$ to always reporting high (C). A high report gives probability $20/21$ to site 1. Direct dispatch there earns $1+8(20/21)>8$ expected private trials, beating a check. A low report establishes site 0. Both reports are acted on directly. A sender interested in its own installation maximises its production by reporting high on both inputs. The prior describes the dispatcher's beliefs. We compare the two programmes separately.

Only the powered site can start a third party's machine. The crew has one commissioning window. The actual condition is verified at its close. There are no later dispatches or second attempts. The dispatcher and sender have no share in the machine's trials. Direct dispatch remains optimal under the dispatcher's beliefs and C remains optimal for the sender over the entire run.

On $X=1$ the two programmes do the same work. On $X=0$ C gains sixteen trials, loses eight and misses commissioning. The complete first-round entropies are 21 bits under T and 25 under C. Subsequent differences arise entirely from the machine. This isolates the consequence of one error even with perfect correction of the record.

## 2. Count the working ticks

Commissioning supplies one starting charge. Each of $m$ later ticks provides one feed lot and two trial slots to the same machine under either rule. An active machine spends one charge and runs two fresh independent fair trials. It converts the feed into two replacement charges on success and none otherwise. Feed alone cannot restart it. Unused slots stay blank. Success requires both bits high, the first bit high, or either bit high, giving $p=1/4,1/2,3/4$ respectively. Fix the same design on both sides of each comparison.

The charge stock therefore moves up or down by one until it reaches zero. Let $\tau$ be the number of working ticks from one charge, including the tick spending the last charge. Take $\tau=\infty$ if it never stops. Write $U_m=E\min(\tau,m)$. The whole difference in bits is

$$
\boxed{H_T-H_C=-4+\tfrac12(2U_m)=U_m-4.}
$$

Each active tick adds exactly two conditional bits. The stock, stopping time, success indicator and verification of $X$ are determined by outcomes already counted. In particular there is no independent draw deciding survival.

For a finite check let $u_t(j)$ be the expected number of working ticks in the next $t$ from stock $j$. Set $u_0(j)=u_t(0)=0$. For $j>0$,

$$
u_{t+1}(j)=1+p\,u_t(j+1)+(1-p)u_t(j-1),\qquad U_m=u_m(1).
$$

The difference increases strictly with $m$ because any finite run of successes has positive probability. These are the first strict crossovers, excluding the dispatch itself.

| Success rule | Last negative difference | First positive difference |
|---|---:|---:|
| Both high | Negative throughout | Never |
| First high | $m=9:\ -5/64$ | $m=10:\ 43/256$ |
| Either high | $m=5:\ -3/32$ | $m=6:\ 303/512$ |

## 3. Three different long runs

For each finite comparison, storage for $m+1$ charges suffices. First allow that much space.

* **Both high.** Stopping the stock after $m$ ticks gives expected stock $1-U_m/2\ge0$. Thus $E\tau\le2$. The stopped stock tends to zero and is bounded by $1+\tau$, so its expectation tends to zero. Hence $U_m\to2$. C retains two bits of its initial lead.
* **First high.** Survival through $t$ ticks requires a fair walk from zero to stay nonnegative. For each endpoint $j\ge0$, reflecting paths through their first visit to $-1$ subtracts $\binom{t}{(t+j)/2+1}$ from $\binom{t}{(t+j)/2}$ for admissible parity. Summing telescopes to $P(\tau>t)=2^{-t}\binom{t}{\lfloor t/2\rfloor}$. The machine stops almost surely. Yet summing this tail for $0\le t<m$ gives $U_m\sim\sqrt{8m/\pi}$ by Stirling's formula. The loss grows without bound at zero limiting rate.
* **Either high.** Starting from $j$ charges, the probability of reaching $K$ before zero is $(1-3^{-j})/(1-3^{-K})$ for $0\le j\le K$. This solves the one-step recurrence with boundary values zero and one. Letting $K$ grow gives survival probability $2/3$ from one, since a walk confined indefinitely to any finite interior has probability zero. Averaging the survival probabilities gives $U_m/m\to2/3$.

## 4. How much storage does the rate require?

Cap the stock at $K\ge1$, discarding overflow. Replace $j+1$ by $\min(j+1,K)$ in the finite check. For any fixed cap, $K$ consecutive failures force extinction, so the mean lifetime is finite. Let $f_j$ be that mean from $j$. Then $f_0=0$, $f_{K+1}=f_K$ and $(1-p)(f_j-f_{j-1})=1+p(f_{j+1}-f_j)$. Thus

$$
A_K=f_1=\frac{1}{1-p}\sum_{i=0}^{K-1}\left(\frac p{1-p}\right)^i.
$$

Truth eventually wins exactly when $A_K>4$. The smallest winning caps are three charges for the first-bit rule and two for the either-bit rule. At equality C stays ahead at every finite end. No fixed cap gives a rate advantage.

For the either-bit rule $A_K=2(3^K-1)$. Write $U_m^{(K)}$ for capped expected operation. Then

$$
\tfrac13\min(m,A_K)\ \le\ U_m^{(K)}\ \le\ \min(m,A_K).
$$

Indeed, stock reaches $K$ before zero with probability at least $2/3$. From $K$ the probability of dying before the next return is $1/A_K$ by taking one downward step and applying the hitting formula above. An upward step returns immediately. Conditional on reaching $K$, at most $t$ such excursions can begin by tick $t$. A union bound gives survival through $t$ of at least $(2/3)\max(0,1-t/A_K)$ unconditionally. Sum the triangular bound for $0\le t<m$.

Consequently a positive lower limiting advantage per tick holds exactly when $\liminf_m 3^{K(m)}/m>0$. Logarithmically growing storage can suffice. The comparison still needs fresh feed and trial capacity across time. A single mistaken dispatch changes the continuing use of those resources only because commissioning cannot be repeated.
