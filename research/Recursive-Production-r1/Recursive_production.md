# When does making makers pay?

*Omega Cosmology · research note 27 · 14 December 2026*

**For every fixed limit on the depth of a productive lineage, there is a finite apparatus and a finite deadline at which a deeper lineage earns more joint history entropy than every policy observing that limit.** Within each comparison the two sides have the same original workshop, materials, contacts, records and deadline. The lead can exceed any specified finite overhead by choosing a sufficiently large instance.

The apparatus converts prepared material into further operative builders. Each conversion sacrifices current production. The unconverted material also produces fresh records. The comparison includes them, the command records and failed attempts. In the positive-probability version the entire observable alphabet is already present in the passive alternative.

This gives an existence proof for the recursive part of generativity in Book I, Chapter 12. [Note 23](../Repair-and-Timing-r1/Repair_and_timing.md) already gives a smaller example where a particular link reverses a comparison. The extra requirement here is to beat the best rearrangement of work available without that depth of production.

## 1. The workshop comparison needs a qualification

In §12.2 the policy using a new bench to build earns 23 bits against 22 for the stipulated original pair of builders. The arithmetic and the comparison of those two schedules stand. Four original benches are available. Let all four build in shift one and one original bench use the last kit in shift two. The output is $0+7+9+9=25$ bits. Even a recursive policy cannot do better. Each kit used in shift $t$ adds $4-t-1$ bits over working throughout, and at most four kits can be used in the first shift. The upper bound is $16+4(2)+1=25$.

Even if the first two builds are fixed, three of the original four benches can build next, matching the 23. The one-bit comparison measures the specified change of schedule. It does not establish that the ability to produce further builders raises the attainable optimum on that board.

### A smaller example for the book

One bench, three kits, five shifts. Every bench can do one fresh fair job or use one kit to build a new bench, available next shift. Each unused kit earns a separate fair bit at the end. Decisions here are deterministic given earlier records.

| Available builders | Builds by shift | Jobs by shift | Unused kit bits | Total bits |
|---|---|---|---:|---:|
| None | 0, 0, 0, 0, 0 | 1, 1, 1, 1, 1 | 3 | 8 |
| Original only | 1, 1, 0, 0, 0 | 0, 1, 3, 3, 3 | 1 | 11 |
| All installed benches | 1, 2, 0, 0, 0 | 0, 0, 4, 4, 4 | 0 | **12** |

Building in shift $t$ adds $5-t$ later jobs, forgoes one job now and consumes one kit worth one bit. The net is $3-t$. Only the first two shifts can add anything strictly positive. The founder can collect at most $2+1$. Its first offspring can collect the extra one. A third-shift build ties with keeping the kit. Past results cannot improve either ceiling. The next construction allows fresh random choices too.

## 2. Eight productive stations

Put eight stations at the vertices of a cube. One starts as a workshop. The other seven are productive in their ordinary mode. A workshop can convert one ordinary station in a round. Newly converted workshops inherit exactly this ability, starting in the following round. There are ten rounds.

In each round pair the stations along one axis of the cube. Use the three successive axes in the first three rounds, then cycle. Each of the four pairs has one physical command bit. A one on an armed contact between a workshop and an ordinary station commissions the conversion. On every other contact the command can still produce a recorded bit. Contacts may be left unarmed. Every station produces a pair of fair output bits in **every** round.

For a pair with disagreement probability $u$ use probabilities $((1-u)/2,u/2,u/2,(1-u)/2)$. The joint entropy is $1+h_2(u)$, where $h_2$ is binary entropy in bits.

| Station's use during the round | Disagreement $u$ | Joint bits |
|---|---:|---:|
| Ordinary production | $1/16$ | 1.337290 |
| Workshop production | $1/2$ | 2 |
| Either participant in a conversion | $1/64$ | 1.116115 |

Outcomes are fresh conditional on their physical mode, with distinct station registers. The controller may choose how to use eligible contacts and set the command probabilities using previously recorded outcomes. It has no other independent output source and cannot directly operate an ordinary station in workshop mode. This is one declared actuator, with the same ports for every programme. A separate random choice of control settings would have to enter as an additional physical record.

Put $g=1-h_2(1/16)=0.6627099334\ldots$ and $c=1+h_2(1/16)-2h_2(1/64)=1.1050599160\ldots$. A workshop produces $g$ more bits per round. The conversion costs $c$ bits immediately, relative to leaving the participating workshop and ordinary station producing. A conversion in round $t$ therefore contributes

$$
v_t=(10-t)g-c.
$$

This identity remains additive when a new workshop subsequently builds. At that later date its lost production is charged in the new conversion's $c$. Each station's status is determined by past records and the programme. Counting it again would duplicate information.

The baseline with a single workshop, no conversions and all commands fair has entropy

$$
H_0=40+10[8(1+h_2(1/16))+g]=153.6103046632\ldots
$$

For any policy the increase is the expected sum of $v_t$ over conversions less the command entropy sacrificed relative to 40 fair bits. This is the chain rule applied to complete histories. The founder-only upper bound below still holds if the controller is allowed perfect recall or costless suppression of construction while retaining a fair command.

### All schedules using only the founder to build

The founder can perform at most one conversion per round. There are only seven ordinary stations. Give this side the seven earliest opportunities even if the contact pattern would prevent that, and all 40 command bits at full entropy. The seven early values are positive and decreasing. Thus

$$
H_{\rm founder}\le H_0+\sum_{t=1}^7 v_t
=H_0+42g-7c=173.7087024532\ldots
$$

The bound holds path by path on the production part and in expectation on the command part. No alternative schedule, response to a failure, or choice of which idle station to reach can exceed it under the stated restriction.

### One feasible recursive policy

In the first three rounds arm each workshop's contact. Use a fresh command with probability $q$ of commissioning the conversion. Leave other commands fair. After round three disable further conversions and keep every command fair. The unused axis at each building round leads every workshop to a distinct ordinary neighbour, even after failures. The expected number of workshops entering round $t\le3$ is $(1+q)^{t-1}$.

First take $q=1$. The policy makes one, two and four new workshops. Seven fixed commands sacrifice seven full bits. The lead over the founder-only ceiling is

$$
(53g-7c-7)-(42g-7c)=11g-7>0.
$$

The strict inequality is equivalent to $16^{33}<16\cdot15^{33}$. Both sides are credited with seven conversions. All eleven extra workshop-rounds come from the earlier commissioning dates. Seven of the resulting bits pay for the commands.

Now take $q=0.98$. The policy can fail on any eligible contact. Its exact joint entropy is

$$
H_{\rm recursive}=H_0+
\sum_{t=1}^3(1+q)^{t-1}\left[qv_t-\big(1-h_2(q)\big)\right].
$$

| Policy or bound | Full entropy in bits |
|---|---:|
| No conversion, all commands fair | 153.610305 |
| Upper bound for every founder-only programme | 173.708702 |
| Certain recursive commissioning | 173.998512 |
| Recursive commissioning with $q=0.98$ | **174.168417** |

The last policy wins by **at least 0.459714 bits**. This number is a certified lower bound on its advantage. It need not be the best recursive policy. At $q=0.90$ this particular certificate becomes inconclusive.

Every one of the $2^{200}$ strings of command and station-output bits has positive probability under both the passive programme and the $q=0.98$ programme. There are four command bits and sixteen station-output bits per round. The distinction is in the weights of whole histories. No new record channel is awarded for a workshop designation.

### Which physical resources have been assumed?

One finite unitary realisation uses a blank register per output, a finite programme and retained command bits. Rotate an eligible command qubit to amplitudes $\sqrt{1-q},\sqrt q$. For each station prepare a fair first bit, rotate a second with probability $u$ of one, then xor the first into the second. Control the rotations on the station mode and command. Compute the next modes reversibly into clean registers and retain or uncompute the scratch work. A programme may be deterministic while controlling genuine quantum splits. There is no uncounted random seed. All subsequent operations preserve the orthogonal command and station records. The full joint entropy is exactly that calculated above.

The work modes implement a physical capability. A newly active site can enable the same transition on another site. Inhibiting this contact leaves the site's higher production rate intact. The prescribed circuit uses finite local gates, prepared station hardware, timing, connections and blank records. The drive can be common across arms with a fixed programme selector. Bare record energies may be degenerate. This is a finite driven implementation, with no claim of free erasure, an unlimited energy source or an autonomous replicator assembled from thermal matter. A controller which could repurpose the output registers at will would have a different feasible menu.

## 3. No fixed generation limit suffices on every finite hand

Call the original workshop depth zero. Each new workshop has depth one greater than the workshop that commissioned it. A cap $d$ allows the production of workshops down to depth $d$ and forbids anything deeper. Depth one is founder-only. Depth two already permits a workshop made by the founder to make another workshop.

Use $2^n$ stations addressed by $n$ bits, one original workshop at address zero, and $T=2n$ rounds. Match by changing address bit $t$ in round $t$ for $1\le t\le n$. Every newly reached site lies on the previously unused side of that coordinate. The other $n$ rounds are available for production under the displayed policy. Rivals can also build in them. Matchings are fixed in advance and shared. A finite network of swaps can route the pairs on a line with padding and the same elapsed time in both arms. No claim about constant routing time as $n$ grows is needed.

Subtract the same background of all stations producing in ordinary mode and all commands fair. For policies of depth at most $d$, before round $t$ there can be at most $\binom{t-1}{j}$ workshops at depth $j$. Each lineage is specified by its strictly increasing birth rounds, and each parent can produce at most one child in a given round. This holds separately on each history. Even waiving all conversion and command costs yields the upper bound

$$
U_d(n)=g\sum_{t=1}^{2n}\sum_{j=0}^d\binom{t-1}{j}
=g\sum_{j=0}^d\binom{2n}{j+1}.
$$

This grows polynomially in $n$ for fixed $d$.

For the recursive policy use the same fixed $q=0.98$ in the first $n$ rounds. Write $Z=(1+q)^n$ for the expected number of workshops at the end of expansion. There are $(Z-1)/q$ expected attempts and $Z-1$ expected conversions. The net gain over the same background is

$$
L(n)=g\left(\frac{Z-1}{q}+n Z\right)
-c(Z-1)-(1-h_2(q))\frac{Z-1}{q}.
$$

The positive term $gnZ$ eventually dominates every fixed multiple of $Z$ and every polynomial in $n$. For every fixed depth $d$ and every finite additional charge $D$ in bits, a finite $n$ exists with $L(n)>U_d(n)+D$. A physical setup cost that also changes the timing or resources must enter the apparatus itself.

At depth two, **128 stations and 14 rounds** suffice. The generous ceiling is 310.811 bits above the shared background. The explicit deeper policy earns 399.073, a margin of at least 88.262 bits. This comparison already lets the rival use the founder's children as builders.

## 4. Scope

The quantifier is important. For any proposed fixed depth limit there is a finite hand on which that limit is costly. The hand grows between examples. Every example has a finite ceiling and a physical stock of potential sites already present. The construction demonstrates activation of more ways to activate further sites. It supplies no proof that all apparent stock can be converted, that the universe admits indefinite compounding, or that an agent ought to maximise the result.

The finite per-repair argument in [note 26](../Remaining-Access-r1/Furnace.md) still holds for its apparatus. Here one newly operative site can change many future conversion probabilities. A bound that assumes the founder remains the sole source of those opportunities omits a transition in the physical law.

Run `python -I -B verify.py` with Python 3.10 or later. [The checks](checks.txt) exhaust the two small workshop scheduling problems and all 4,096 first-three-round command strings on the cube, summing the other labels analytically. They also check the depth formulas and include an example where the ceiling is inconclusive. [Source](verify.py)
