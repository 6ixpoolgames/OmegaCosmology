# The timing comparison with a travelling pulse

*Supplement to research note 23 · 14 December 2026*

[Section 3 of the note](Repair_and_timing.md#3-a-test-without-an-outside-objective) uses a growing supply of distinguished output records. The following slower realisation retains the reversal at equal physical horizons. It uses three mobile or stationary particles in the geometry of [note 17](../Returning-Pulse-r1/Returning_pulse.md), **plus an unbounded prearranged spatial programme**. The latter is a genuine resource common to both choices. It encodes a rule for every possible prefix and contains no random outcomes in advance. The result leaves open a homogeneous finite-resource implementation.

## The pulse

The relay stays at the origin. At integer ticks the reflector advances seven sites to the right and the pulse moves nine sites to the right or left, or is parked at the relay. All start at the origin. At each tick the collision precedes the motion. The relay takes priority at the initial coincidence. The pulse carries a digit in base eight, initially zero, and a programme selector. The very first zero is a fixed timing symbol and contributes no breadth.

Arriving at the relay at time $t$ with digit $j$, the pulse departs at $d=t+2(7+j)$. The meeting with the reflector is at time $a=9d/2$ and site $x=7a$. The collision mixes digits as specified below and reverses direction. The pulse returns at $t'=8d$. All these times are integers. The finite parking countdowns, reversible completions and balanced streaming lanes work as in [note 22 §6](../Recovery-and-Lushness-r1/Recovery_and_lushness.md#6-a-reversible-returning-pulse). The outgoing-to-incoming unitary at the reflector can be completed by its inverse on the opposite lane.

The encounter number $s=1+t/16$ obeys $s'=8s+j$. Since $x=63(s'-1)$, at each reachable reflector site the integer $1+x/63$ written in base eight starts with the two digits 10, followed by the word already emitted. This is why position can select the next local gate. The first split occurs in the update ending at tick 64.

At a fixed tick $u$, outward position $y$ determines $d=u-y/9$ and inward position determines $d=(u+y/9)/8$. The parked digit and countdown also determine the pending departure. At an inward position the latest digit is additionally carried by the pulse. Thus distinct occupied prefixes have orthogonal basis records at any common tick. The history of positions alone can lag by at most the newest digit.

## What is written into the line?

Determine the local table at each site once, from its position. At unused sites take an arbitrary fixed table. From the base-eight word described above, read the high bit of each digit as the walk step until the first visit to zero. Thereafter the high bit is fixed to zero. The other two bits are the pair of outputs. For each policy compute whether the next pair is ordinary or released from the length of the word and the first hitting time. Also record the last digit, which is the incoming label expected at that site. These instructions require only a finite alphabet of table types. The line contains an unbounded number of them. The source code computes their placement in advance from the address.

The local gate first applies a permutation taking the expected incoming label to zero by exclusive-or. When the walk is running, rotate the high bit to a fair superposition. When the walk has stopped, leave it at zero. Prepare the middle bit with a fair rotation and the final bit with probability of one equal to $1/4$ or $1/2$. Add the middle bit into the final bit modulo two. These invertible operations give precisely the required column of amplitudes. A binary rotation of parameter $p$ has columns $(\sqrt{1-p},\sqrt p)$ and $(-\sqrt p,\sqrt{1-p})$.

Every occupied input at that site has the expected label because its position encodes the word. No amplitude is discarded. The other columns complete the unitary. Selector sectors remain orthogonal. The shock-free walk and the two outputs are genuine branch alternatives, with no extra retained ticket. The static pattern is fixed and is the same in both arms.

One can install the selector before launch or set it at the relay after the first visit to zero has been encoded. Both tables agree on every input history up through that visit. A flag for arrival can be computed at the scattering site from the fixed history prefix and the new high bit, and uncomputed after signalling if required. Alternatively, for the comparison of continuations simply condition on the complete arrival record. The physical cost of an observer discovering that record in a proposed laboratory is a separate question.

## Equal physical times

The $r$th scattering address has $8^r\le 1+x/63\le 9\cdot 8^{r-1}-1$. The split is complete at tick $9[(1+x/63)-1]+1$. For a physical horizon $T\ge1$, let

$$
k=\max\left(0,\left\lfloor\log_8\left(1+\frac{T-1}{9}\right)\right\rfloor-1\right).
$$

Every path has completed $k$ or $k+1$ logical rounds. The full entropy in each arm differs from its value through $k$ rounds by at most three bits. This comparison does not choose a different horizon for different trajectories.

Consequently the advantage of Early from the initial present grows as a positive multiple of $\sqrt{\log T}$, up to a smaller correction of order $\log\log T$. At each fixed finite visit, Build's advantage grows as a positive multiple of $\log\log T$ up to a bounded error. Slowing the clock and paying for the time to encode the expanding record preserve both signs.

The pattern of fixed gates is where the conditional schedule resides. The construction does not show how to prepare that infinite pattern from a finite homogeneous region or how to maintain it against disturbances. It assumes a bounded-range discrete update. No equality of matter costs with an unprogrammed empty line is claimed. The comparison is between two responses available on the same already programmed line.

Run `python -I spatial.py` in this folder. The [script](spatial.py) checks the 24 relevant local tables, pulse arithmetic, mixed-length horizons and exact enumeration through six complete rounds. The asymptotic signs follow from the bound above.
