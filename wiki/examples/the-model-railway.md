# The model railway

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/the-model-railway.html)

> Worked example from Book I v5.2 Chapter 6 (sections 6.1 and 6.2) and Appendix B (section B.1): four biased railway routes (97, 1, 1, 1 per cent) score below two fair routes under both collision count (1.062) and average surprise (1.183), yet the two rules reverse their ranking against a two-route railway (96.5, 3.5 per cent: 1.072 versus 1.164).

This example opens the measurement chapter of Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§6.1](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#61-four-routes-can-count-for-less-than-two), v5.2 [§6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers), and v5.2 [§B.1](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b1-two-candidates). It demonstrates two things at once: why four heavily biased histories count for less than two fair ones, and why basic symmetry requirements still leave rival counting rules that disagree on which railway to build.

## The story

A model railway has two forks. At each fork the train goes left ($L$) or right ($R$), the tracks rejoin after each fork, and every journey ends in the same shed (v5.2 [§6.1](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#61-four-routes-can-count-for-less-than-two)). Checking the shed at the end of the day sees only one final state, so we record the sequence of two turns instead.

Compare four control settings:

- **One fair switch** controlling both forks: $2$ equally likely records ($LL, RR$).
- **Two independent fair switches:** $4$ equally likely records ($LL, LR, RL, RR$).
- **Adjusted four-route controls:** $LL$ happens $97\%$ of the time, and each of $LR, RL, RR$ happens $1\%$ of the time.
- **Alternative two-route controls:** one route happens $96.5\%$ of the time and the other $3.5\%$ of the time (v5.2 [§6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers)).

Under the adjusted four-route controls, the stationmaster can guess the entire journey $97$ times in $100$ without leaving his office, whereas with two fair routes he can manage at most $50$ in $100$. Four biased routes should count for less than two fair ones—but two natural rules disagree on how to rank the adjusted four-route railway against the $96.5 / 3.5$ railway.

## Set-up

| Railway | Route probabilities | Collision count ($1/\sum p_i^2$) | Count from average surprise ($2^H$) |
| --- | --- | --- | --- |
| One fair switch | $50\%,\ 50\%$ | $2$ | $2$ |
| Two fair switches | $25\%,\ 25\%,\ 25\%,\ 25\%$ | $4$ | $4$ |
| Adjusted four routes | $97\%,\ 1\%,\ 1\%,\ 1\%$ | $1.062$ | $1.183$ |
| Alternative two routes | $96.5\%,\ 3.5\%$ | $1.072$ | $1.164$ |

All numbers below are checked by a script (standard library, exact fractions).

## Calculation

### 1. The two candidate rules

For a probability list $p = (p_1, \dots, p_n)$ (v5.2 [§6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers), v5.2 [§B.1](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b1-two-candidates)):

1. **Collision count:** run the railway twice independently. The probability of seeing the same journey both times is $C(p) = \sum_i p_i^2$, and the effective count is its reciprocal $N_2(p) = 1 / \sum_i p_i^2$.
2. **Count from average surprise ([lushness](../web/concept/lushness.md)):** assign each outcome surprise $\log_2(1/p_i)$ bits, take the average $H(p) = \sum_i p_i \log_2(1/p_i)$, and convert back to an effective count $L(p) = 2^{H(p)}$.

Both rules return $2$ for $(1/2, 1/2)$ and $4$ for $(1/4, 1/4, 1/4, 1/4)$.

### 2. Adjusted four routes ($97\%,\ 1\%,\ 1\%,\ 1\%$)

For the collision count:

$$C = \left(\frac{97}{100}\right)^2 + 3\left(\frac{1}{100}\right)^2 = \frac{9409 + 3}{10000} = 0.9412,$$

$$N_2 = \frac{10000}{9412} \approx 1.062473 \quad (\text{v5.2: } 1.062).$$

For the average-surprise count:

$$H = -\frac{97}{100}\log_2\frac{97}{100} - \frac{3}{100}\log_2\frac{1}{100} \approx 0.241941\text{ bits} \quad (\text{v5.2: } 0.242),$$

$$L = 2^H \approx 1.182582 \quad (\text{v5.2: } 1.183).$$

Both rules place the four biased routes well below two fair routes ($1.062 &lt; 2$ and $1.183 &lt; 2$).

### 3. Alternative two routes ($96.5\%,\ 3.5\%$) and the ranking reversal

For the collision count:

$$C = \left(\frac{965}{1000}\right)^2 + \left(\frac{35}{1000}\right)^2 = \frac{931225 + 1225}{1000000} = 0.93245,$$

$$N_2 = \frac{1000000}{932450} \approx 1.072444 \quad (\text{v5.2: } 1.072).$$

For the average-surprise count:

$$H = -\frac{965}{1000}\log_2\frac{965}{1000} - \frac{35}{1000}\log_2\frac{35}{1000} \approx 0.218878\text{ bits},$$

$$L = 2^H \approx 1.163828 \quad (\text{v5.2: } 1.164).$$

Comparing the two rows reveals the reversal:

- **Collision count prefers $(96.5,\ 3.5)$:** $1.072 &gt; 1.062$.
- **Average surprise prefers $(97,\ 1,\ 1,\ 1)$:** $1.183 &gt; 1.164$.

## What it shows

- **Histories are sequences, not final states.** Every journey ends in the same shed, so counting only final locations collapses all four railways to $1$ (v5.2 [§6.1](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#61-four-routes-can-count-for-less-than-two)).
- **Four biased routes can count for less than two fair ones.** Both rules agree that $(97, 1, 1, 1)$ is far narrower than $(50, 50)$ (v5.2 [§6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers)).
- **Basic axioms do not uniquely fix [lushness](../web/concept/lushness.md).** Continuity, relabelling invariance, dropping zero-probability entries, calibration on uniform distributions, and invariance under perfect copying are all satisfied by both rules, yet the two rules still disagree on which railway to build (v5.2 [§6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers), v5.2 [§B.1](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b1-two-candidates)). That disagreement is why v5.2 introduces the observer principle in the next section.

## What it does not show

- **Which rule is right.** This example only establishes that the choice between collision count and Shannon entropy matters; the argument that selects Shannon entropy comes in v5.2 [§6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn) and v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight).
- **Anything about the value of turning left or right.** Both rules are deliberately indifferent to the content of the journeys (v5.2 [§6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers)).

## Try changing it

1. **Split the $3\%$ rare share into $30$ tiny routes of $0.1\%$ each ($97\%$ plus thirty $0.1\%$ routes).** The collision probability barely moves, from $0.9412$ to $0.94093$ (collision count $1.062778$, still below $1.072$), because squaring tiny probabilities makes them nearly invisible. Average surprise rises to $0.341599$ bits, lifting [lushness](../web/concept/lushness.md) to $1.2672$—showing why Shannon entropy registers rare diversity that collision count barely registers (it moves from $1.0625$ to $1.0628$, while lushness moves from $1.183$ to $1.267$).
2. **Shift the two-route railway to $95\%,\ 5\%$.** Collision count rises to $1.104972$ and lushness rises to $1.2196$ ($H \approx 0.286397$ bits). Both rules now agree and prefer $(95, 5)$ over $(97, 1, 1, 1)$.

## Links

- Book I v5.2: v5.2 [§6.1](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#61-four-routes-can-count-for-less-than-two), v5.2 [§6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers), v5.2 [§B.1](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b1-two-candidates)
- Full chapter walkthroughs: [Lushness](../argument-v52/06-lushness.md), [Appendix B: Counting](../argument-v52/b-counting.md)
- Related concepts and claims: [Lushness](../web/concept/lushness.md), [Observer principle](../web/claim/observer-principle.md)
