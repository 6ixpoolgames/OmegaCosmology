# The last day to enrol

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/the-last-day-to-enrol.html)

> Worked example from Book I v5.2 Chapter 4 (sections 4.2 to 4.4): three enrolment contracts for one two-subject choice show why waiting for an investigation doubles the pupil's policies from 2 to 4, raises her match rate from 1/2 to 1 under identical registrar figures, and fails if the results arrive the morning after the deadline.

This example appears in Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§4.2](https://omegacosmology.fyi/book-one-v52/04-omega.html#42-the-last-day-to-enrol), v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible), and v5.2 [§4.4](https://omegacosmology.fyi/book-one-v52/04-omega.html#44-a-promise-made-in-advance). It shows how the timing of information sets which policies exist, even when the form, subjects, and registrar figures look identical.

## The story

A school has spare capacity and will run two second-term subjects, **geology** and **electronics**, without excluding anyone or hiring extra staff. A pupil wants to find out why a local reservoir is losing water. A first-term investigation will always settle whether the cause is a **leak** (for which she needs geology) or a **meter discrepancy** (for which she needs electronics).

Compare three contracts for choosing the second-term subject:

- **First contract:** the pupil must nominate her subject today, before the investigation finishes.
- **Second contract:** she may submit an instruction today or wait until the end of term, after the investigation reports.
- **Third contract:** she may wait until the end of term to enrol, but the laboratory releases its results the following morning.

Under all three contracts, the form lists the same two subjects. What changes is whether the finding can reach the pupil before her choice is locked in.

## Set-up

| Quantity | First contract (enrol today) | Second contract (enrol after results) | Third contract (results next morning) |
| --- | --- | --- | --- |
| Subjects on the form | $2$ (Geology, Electronics) | $2$ (Geology, Electronics) | $2$ (Geology, Electronics) |
| Possible findings | $2$ (Leak, Meters) | $2$ (Leak, Meters) | $2$ (Leak, Meters) |
| Finding reaches pupil before enrolment? | No | Yes | No |
| Complete useful policies | $2$ | $4$ | $2$ |
| Best match rate (equal findings) | $1/2$ | $1$ | $1/2$ |

All numbers below are checked by a script (standard library, exact fractions).

## Calculation

A **policy** specifies what to do in each situation the participant can distinguish in time to act (v5.2 [§4.2](https://omegacosmology.fyi/book-one-v52/04-omega.html#42-the-last-day-to-enrol)).

### 1. Counting policies under the three contracts

Under the **first contract**, the pupil cannot distinguish the two findings when she signs the form, so her enrolment must be the same in both cases. That leaves $2$ complete instructions: always Geology, or always Electronics.

Under the **second contract**, she can condition her choice on the finding. Each of the $2$ findings can be paired with either of the $2$ subjects, giving $2^2 = 4$ complete instructions:

| If there is a leak | If the meters disagree | Available under |
| --- | --- | --- |
| Geology | Geology | First, second, or third contract |
| Electronics | Electronics | First, second, or third contract |
| Geology | Electronics | Second contract only |
| Electronics | Geology | Second contract only |

Under the **third contract**, waiting until the end of term changes nothing: because the laboratory reports the following morning, no evidence of the finding reaches her before she enrols. She is back to $2$ useful instructions (v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible)).

### 2. Identical registrar figures, different outcomes

Suppose the two findings are equally likely: $P(\text{leak}) = P(\text{meters}) = 1/2$.

- **Second contract, preferred policy** (Geology if leak, Electronics if meters):
  $P(\text{Geology}) = 1/2$, $P(\text{Electronics}) = 1/2$, and $P(\text{match}) = \frac{1}{2}(1) + \frac{1}{2}(1) = 1$. The joint record $(\text{finding}, \text{enrolment})$ takes only $(\text{leak}, \text{Geology})$ and $(\text{meters}, \text{Electronics})$, so mutual information is $I = 1$ bit.
- **First contract, independent fair coin toss:**
  $P(\text{Geology}) = 1/2$, $P(\text{Electronics}) = 1/2$. The registrar sees the exact same enrolment counts, yet because the coin is independent of the reservoir, $P(\text{match}) = \frac{1}{2}(\frac{1}{2}) + \frac{1}{2}(\frac{1}{2}) = 1/2$ and $I = 0$ bits.

### 3. Why hindsight is not a replacement

After the investigation, the first school can point to a September form that would have placed the pupil in the right class (v5.2 [§4.4](https://omegacosmology.fyi/book-one-v52/04-omega.html#44-a-promise-made-in-advance)). The chapter says there may be no form any of those pupils could have filled in at the time that would have done the job. The promise it asks for is stronger: one arrangement, made with today's information, must meet every permitted request as it arrives, using readings, messages and reserves where needed (v5.2 [§4.4](https://omegacosmology.fyi/book-one-v52/04-omega.html#44-a-promise-made-in-advance)). Holding a place open is one way to keep that promise.

## What it shows

- **Ability to respond is a physical consequence.** Waiting for the finding expands the policy set from $2$ to $4$ and lifts the match rate from $50\%$ to $100\%$ (v5.2 [§4.2](https://omegacosmology.fyi/book-one-v52/04-omega.html#42-the-last-day-to-enrol), v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible)).
- **Marginal distributions hide correlation.** The registrar's half-and-half split cannot separate informed choice from a coin toss; only the joint record sees the difference (v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible)).
- **Delay without information buys nothing.** The third contract shows that calendar time alone creates no responsiveness unless the signal arrives before the deadline (v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible)).
- **The wrong-way policy still has value.** v5.2 notes that the fourth row (Electronics on a leak, Geology on a meter discrepancy) serves a pupil who can repair meters herself (v5.2 [§4.2](https://omegacosmology.fyi/book-one-v52/04-omega.html#42-the-last-day-to-enrol)).

## What it does not show

- **Which policy the pupil will choose.** Listing four rows does not assign each row probability $1/4$; v5.2 warns against calculations where a participant becomes luckier merely because an analyst writes down more plans (v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible)).
- **That the second contract is free.** If keeping the option open requires selling the instruments to pay fees, the advantage has to be established again. The chapter ends v5.2 [§4.4](https://omegacosmology.fyi/book-one-v52/04-omega.html#44-a-promise-made-in-advance) with a question: the last bus leaves the valley before the pupil's first train arrives, so what has the school secured by holding a place open? It gives no answer there (v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible), v5.2 [§4.4](https://omegacosmology.fyi/book-one-v52/04-omega.html#44-a-promise-made-in-advance)).

## Try changing it

1. **Skew the reservoir odds to $3/4$ leak and $1/4$ meter discrepancy.** Under the second contract, the preferred policy still matches with probability $1$. Under the first contract, always picking Geology matches $3/4$ of the time ($0.75$), whereas flipping a $3/4$–$1/4$ coin to mimic the registrar's marginal distribution matches only $(3/4)^2 + (1/4)^2 = 5/8 = 0.625$ of the time.
2. **Expand to $3$ equally likely findings and $3$ subjects.** The first and third contracts still allow only $3$ constant policies (matching $1/3$ of the time), while the second contract unlocks $3^3 = 27$ complete policies, including one that matches every finding ($100\%$).

## Links

- Book I v5.2: v5.2 [§4.2](https://omegacosmology.fyi/book-one-v52/04-omega.html#42-the-last-day-to-enrol), v5.2 [§4.3](https://omegacosmology.fyi/book-one-v52/04-omega.html#43-which-responses-remain-possible), v5.2 [§4.4](https://omegacosmology.fyi/book-one-v52/04-omega.html#44-a-promise-made-in-advance)
- Full chapter walkthrough: [Omega](../argument-v52/04-omega.md)
- Related concepts: [Omega](../web/concept/omega.md), [Policy space and weave](../web/concept/policy-space-and-weave.md), [Access](../web/concept/access.md)
