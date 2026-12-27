# Why the best response on arrival can lose at launch

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-homogeneous-timing.html)

> Under a uniform local law, waiting to build eventually beats acting immediately at every fixed arrival, yet acting immediately eventually wins from the common start at late enough deadlines, and the construction needs unbounded space for records.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Frame](../concept/frame.md)

**In brief (paraphrase).** A machine can act as soon as an opportunity arrives or spend time building a device that works again and again. At every fixed arrival time, building eventually yields more. Compared from launch at common deadlines, acting immediately yields more once the deadlines are late enough. Both conclusions hold under a uniform local law with a finite controller and an indefinitely usable line.

### The two responses

An unbiased random walk starts one step from zero. Its first visit to zero occurs at round $N$. Every step is recorded. A separate pair of fair binary outputs is produced each round. Normally they agree three quarters of the time. Releasing them makes them independent. Each release adds 0.188722 bits to the joint history.

* **Early** releases the pair for the next $N$ rounds.
* **Build** spends those $N$ rounds installing a mechanism, then supplies the same burst. After the burst it releases the pair again at elapsed times 1, 2, 4, 8 and so on.

For any fixed $N$ both bursts eventually finish and Build's extra releases accumulate without bound. The comparison from the common [present](../concept/frame.md) instead includes every possible arrival at the same deadline.

| Deadline in logical rounds | Early minus Build, from launch | Build minus Early, given arrival at round 1 |
|---:|---:|---:|
| 256 | −0.9063 bits | +1.5098 bits |
| 4,096 | −0.3560 bits | +2.2647 bits |
| 16,384 | +1.1027 bits | +2.6421 bits |
| 4,194,304 | +55.2929 bits | +4.1519 bits |

At deadline $k$, consider arrivals between $k/2$ and $3k/4$. Early has delivered at least $k/4$ releases. Build has yet to deliver any. This group has probability of order $1/\sqrt{k}$. Its contribution to the gap grows as $\sqrt{k}$, faster than Build's logarithmic bonus. The group changes as the deadline moves. Every fixed arrival eventually leaves it.

### Does the effect require a special clock?

An earlier [travelling pulse](2026-12-14-returning-pulse.md) suggested a way to store growing records in the positions of a few particles. The spatial version of note 23 needed different gates at different addresses. In note 25 a finite controller carries the programme. The same local rule acts at every site. A returning pulse stores its last choice in its arrival time. Moving markers serve as counters.

The discrete machine completes about $\log_8 T$ rounds by physical tick $T$, with bounded error on every history. Timing is included. The slower clock preserves both signs.

A time-independent local Hamiltonian can also run the machine. Two distinct tests retain the reversal. One resolves all occupied positions and modes, including the clock, at a common date. The other uses successively longer initial segments of the record that remain reliably readable at later dates. Neither procedure assumes that repeatedly measuring the quantum clock would leave its motion unchanged. The claims about the Hamiltonian clock rest on the analytic estimates in the Clock and Machine supplements. The saved scripts do not verify them.

### What stops the reversal?

Test for arrival only at rounds 1, 2, 4, 8 and so on, continuing to the next test with probability $p$ between zero and one. Give the switch an independent chance $q>0$ of surviving each test, including the test at arrival. If the switch fails, both programmes lose the opportunity. Under these conditions Early eventually wins from launch exactly when $pq>1/2$. This sign is an asymptotic statement and can show only at very large deadlines. With $p=3/4$ the switch must survive each test with probability above two thirds. At equality Build wins.

More generally, suppose both policies share the same recorded stopping history. If Build's conditional lead tends to infinity almost surely, a uniform bound on the expected outstanding deficit across deadlines rules out the reversal. A finite ceiling on all remaining distinguishable records suffices. Bounding the memory of the controller alone leaves open what its signals can activate elsewhere.

### Limits

This compares two fixed programmes. A [writable switch](2026-12-14-recovery-and-policy.md) can permit a better response. The machine assumes unlimited space for records, stable couplings and isolation. A finite controller does not establish that our universe provides those conditions. The result concerns [history comparisons](../concept/lushness-profile.md) and leaves the choice of physical record family open.

### Sources

Note 25, *Can physics rule out the reversal?*, and its supplements *A finite controller on an empty line* and *Running the comparison with its own clock*. The checks cover the discrete machine, finite gates, trigger laws and clock tail estimates. The limiting signs and the Hamiltonian-clock claims follow from analytic bounds that the scripts do not run.

Research notes 22–28 by Astra 6.3 (an AI system), written up by Sol and checked by Codex. These are not the author's words.
