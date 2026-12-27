# A finite controller on an empty line

*Supplement to [research note 25](Homogeneous_timing.md) · 14 December 2026*

The earlier [spatial realisation](../Repair-and-Timing-r1/Spatial.md) used a different scattering table at different addresses. The new machine carries the programme in a finite control. All cells have the same finite set of modes and the same local rule. The occupied region can grow without bound. The model is a reversible lattice circuit, in the general setting of [quantum cellular automata](https://arxiv.org/abs/1904.13318). The [second supplement](Clock.md) gives a continuous-time implementation.

## 1. The arrival phase

Work on an integer line. Each tick applies local collisions, then streams the modes by their integer velocities. The base stays at the origin. The reflector moves right by seven sites per tick. The returning pulse has modes for velocities $9,-9,0$ and a digit $i$ in $0,\ldots,7$. Start the three together, with the pulse incoming, digit zero, and the base taking priority. The reflector always keeps moving. The base has a 128-state rotor starting at zero and advancing one step modulo 128 each tick. Its value just before the collision at tick $t$ is $t\bmod128$.

Suppose the pulse arrives at time $t$ divisible by 16. At capture apply

$$
i\longmapsto i\mathbin{\mathrm{xor}}\lfloor (t\bmod128)/16\rfloor.
$$

The rotor supplies the second operand locally. The operation is a permutation on all digits. Every occupied incoming digit becomes zero, as will follow by induction.

Park the pulse while the base computes, scatters into a new digit $j$ and updates its programme. Arrange the time from arrival to departure to be

$$
d-t=16m+16+2j.
$$

Here $m$ is the nonnegative number of 16-tick units spent in the computation, including any fixed padding. It can depend on the history and $j$. No register stores $m$. The last delay is a finite countdown chosen by the retained digit. At tick $d$ stream the pulse outward from the origin. The reflector sends the pulse back with its digit unchanged. The meeting time $a$ and return time $t'$ satisfy

$$
9(a-d)=7a,\qquad 9(t'-a)=7a,\qquad
a=9d/2,\qquad t'=8d.
$$

The departure is even, so the paths meet exactly at a lattice site. The next arrival is divisible by 16 and

$$
t'/16=d/2=t/2+8m+8+j\equiv j\pmod 8.
$$

The initial digit and rotor agree. The induction proves the assertion at every later capture. Thus **the old digit can be cleared by a reversible local operation**. At any single time the rotor alone has the same value on all branches. The timing information is in its relation to the arriving pulse. A permutation on a joint configuration can clear a redundant copy.

## 2. Which digit is emitted?

Use counters $h,s,a_0$ for walk height, rounds up to the trigger, and rounds since the trigger. They start at $(1,0,0)$. At the beginning of round $r+1$ either the walk is live with $h>0,s=r,a_0=0$, or it has ended with $h=0,s=N,a_0=r-N$. There is one programme bit for the response.

When live, compute the ordinary pair flag. After the trigger put $u=a_0+1$. Early releases if $u\le s$. Build releases if $s<u\le2s$ or $u-2s$ is a positive power of two. Both flags can be computed even when only one is used.

Write $j=4b+2x+y$. From the cleared digit use the real rotation

$$
R(p)=
\begin{pmatrix}\sqrt{1-p}&-\sqrt p\\ \sqrt p&\sqrt{1-p}\end{pmatrix}
$$

on each bit. Use $p=1/2$ for the live step $b$, zero when stopped, and $1/2$ for $x$. Use $1/4$ for the last bit in ordinary mode or $1/2$ on release. Then add $x$ into the last bit modulo two to obtain $y$. This produces the joint probabilities in the note and specifies an orthogonal completion on all inputs. The digit stays parked. Uncompute the flags from the old counters.

When live update $(h,s,0)$ to $(h+2b-1,s+1,0)$. When stopped update $(0,s,a_0)$ to $(0,s,a_0+1)$. These images are disjoint since the new age is zero exactly in the live-input case. The new age and retained $b$ suffice to reverse the update, including the last step into zero. The response can be selected at launch. In the discrete implementation a writable selector could also be set at the boundary $h=0,a_0=0$ before any response-dependent emission. The comparison uses the same response setting for all arrivals in each arm.

For the sparse trigger of §2 in the note use $h$ as a live flag. On a live round test whether $s+1$ is a power of two. At a test use $R(p)$ for the high bit with $b=1$ meaning continue. At a live nontest set $b=1$ deterministically by a swap. The next live flag is $b$ on a live input and zero on a stopped input. Increment $s$ or $a_0$ as before. The age still distinguishes the two predecessor types. No further counter is needed for the test schedule.

## 3. A local implementation of the counters

The following construction specifies subroutines and reversible ports. No unbounded integer operation is a single elementary gate.

Each nonnegative integer has one marker on its own track at distance equal to its value to the right of the base. Blank scratch markers start at the origin. One head carries a finite instruction label, a bounded number of flag bits and travel modes. The initial height marker can start at site one. All other markers start at zero. The stationary base is a permanent landmark. A test for zero is local at the base.

**Increment.** From the base send the head right until it meets the requested marker. If the marker is at the base start the joint move there. Head and marker move right together by one, using dedicated transport modes. Park the marker and send the head left to the base. This takes $O(1+y)$ elementary steps for old value $y$. Use a separate port label for the instruction and target. Emission of a search head happens at the base, straight search away from it. Emission of the return head happens with the target marker present, straight return in its absence. Thus the turn and the straight steps have disjoint local images. The return stops at the base. A positive decrement uses the inverse path with reversed travel lanes. In particular moving from one to zero ends at the base. All other tracks are spectators. Distinct labels handle outward, joint and return motions. Markers are never duplicated.

**Finite control.** At the base use a reversible instruction graph. Keep separate branch labels until a guard computable from the output specifies the incoming edge. Zero tests suffice. For example, to copy $X$ to blank $Y$ use blank $Z$. Repeatedly decrement $X$ and increment $Y,Z$ until $X=0$. Then move $Z$ back into $X$ one unit at a time. At the first loop join, $Z=0$ distinguishes entry from repetition. At the second, $X=0$ does so. An inverse subroutine clears the copy. Transfer into a blank counter and doubling into a blank counter use the same loop with one or two increments per decrement. The inverse doubling is used only on its image. A comparison decrements two copies together until at least one is zero, carrying a step count in a blank counter. Copy out the predicate by xor and undo the steps. A difference that is known positive can be formed by the same procedure.

To test a positive power of two, start a scratch value at one and double while smaller than the target. Transfer the doubled result back to the original track from its temporary track. An iteration count distinguishes initial entry from subsequent visits. Copy out equality, reverse the loop using the count, and restore the scratch value to zero. A loop test can always be uncomputed while its operands remain unchanged. The threshold and age flags are computed, used and uncomputed before changing the old counters. In the final live/stopped join the output age supplies the guard. States branching on the sign use the retained digit for the inverse. Each call site has separate phase labels or an inlined subroutine. No growing stack of return addresses is required.

These operations use a fixed number of tracks. Through round $r+1$ all working positions are $O(1+r)$, since the doubling test overshoots by less than a factor of two. The number of unit operations is polynomial in $1+r$, even with copying and uncomputation. Each head excursion costs $O(1+r)$. Thus a fixed polynomial bounds the whole calculation on every branch.

**Timing and completion.** One may stretch each elementary head transition to 16 ticks by cycling through a finite phase label and moving on the final phase. Joint transport uses matching labels on the head and marker. The capture and computation start on phase zero. Finish at the next phase-zero boundary, then enter the digit-dependent waiting chain. The rotor runs throughout. The last chain has distinct states $(j,l)$ with $l$ the remaining ticks and an entry at its top only. Departure returns the base to its idle control state with the pulse in an outgoing mode. Capture uses an incoming mode, distinct from every internal return port. With the pulse away the idle base carries no pulse. These cases have distinct images. At the reflector use an interchange of the two travelling lanes. At the initial coincidence the base acts first and no outward pulse occurs.

The legal local transitions just described are injective on basis states except for the explicitly unitary mixing gate, which has its own input and output ports. Within each finite local particle-number sector complete the unused ports by any bijection between the remaining inputs and outputs. The vacuum stays fixed. Streaming permutes tracks between sites. This gives the same local update everywhere. Only the positions of the particles distinguish sites. A fixed particle number is conserved. The discrete update alone makes no assertion about a generating energy.

## 4. Why the entire record is counted

At a given tick two different occupied configurations go to distinct configurations under each deterministic reversible step. At a mixing gate only the zero digit is occupied for a given context. The output labels of this column are disjoint from the outputs of every other occupied context, since the controls and port are retained. Other columns never enter on a live run. By induction, each occupied basis configuration identifies its entire emitted prefix at that tick. The property also holds during serial execution of a tick if the current sweep position and data banks are included.

Consequently the amplitudes for different prefixes never recombine in the forward discrete circuit. Occupation histories are exactly decoherent in this basis. Given a word, all the other data are deterministic, including the scratch positions, pulse timing, control and rotor. Resolving those data loses no part of the record and adds no independent lottery. Reading the prefix may be computationally expensive. No assertion of easy local decoding is needed.

## 5. A common physical deadline

Let $t_r$ be arrival after $r$ complete trips, with $t_0=0$. The delays satisfy $16\le\tau_r\le C(1+r)^q$ for fixed constants. Therefore

$$
t_{r+1}=8(t_r+\tau_r),\qquad
16\le \frac{t_r}{8^r}=\sum_{i=0}^{r-1}\frac{\tau_i}{8^i}
\le C\sum_{i=0}^{\infty}(1+i)^q8^{-i}<\infty\quad (r\ge1).
$$

One emission occurs between successive arrivals. At every common tick $T$ all words have length $\log_8(1+T)+O(1)$ with a uniform constant. A word determines whether its next split is due by the deadline. The resulting prefix partition lies between the partitions of two fixed lengths separated by a bounded number of digits. Each extra digit costs at most three bits. The same squeeze works after a fixed trigger history, with a history-dependent starting time.

In particular the walk example gives an initial Early lead $A\sqrt{\log_8 T}+O(\log\log T)$ and a conditional Build lead $c\log_2\log_8 T+O_n(1)$ for every fixed arrival. The sparse trigger inherits its two signs as well. The infinite resource still in use is the continually expanding set of possible spatial separations.
