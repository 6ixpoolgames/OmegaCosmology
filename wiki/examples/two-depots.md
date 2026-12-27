# Two depots

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/two-depots.html)

> Worked example from Book I v5.2 Chapter 5 (section 5.2): two depots using opposite white/black label rules leave a lost-address shipment at even 1/2 odds (0 bits recovered), whereas a common labelling rule keeps the same four shipment probabilities and raises label-only recovery to 1 (1 bit).

This example appears in Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§5.2](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#52-what-a-route-costs). It is v5.2's smallest model of **[robust recovery](../web/concept/robust-recovery.md)**: why having a working manual for every individual case does not guarantee a single procedure that works when the identifying address is lost.

## The story

Two depots ship wheat to a curator, and the address has fallen off a consignment. Both depots send spring wheat and winter wheat, and both use white and black labels, but with opposite local conventions:

- At the **first depot**, a white label means spring wheat and a black label means winter wheat.
- At the **second depot**, a white label means winter wheat and a black label means spring wheat.

Both the variety and the originating depot are decided by independent fair draws. The curator sees a white label. Without the address, she cannot tell whether she is holding spring wheat from the first depot or winter wheat from the second. Now compare this with a **common convention** in which both depots use white for spring wheat and black for winter wheat.

## Set-up

| Shipment (prob. $1/4$ each) | Depot | Label under local rules | Label under common rule |
| --- | --- | --- | --- |
| Spring | First | White | White |
| Spring | Second | Black | White |
| Winter | First | Black | Black |
| Winter | Second | White | Black |

All numbers below are checked by a script (standard library, exact fractions).

## Calculation

Each of the $4$ combinations of $(\text{variety}, \text{depot})$ has probability $1/2 \times 1/2 = 1/4$.

### 1. Local rules (lost address)

Count the shipments that carry a white label: $(\text{Spring}, \text{First})$ with probability $1/4$, and $(\text{Winter}, \text{Second})$ with probability $1/4$. Thus:

$$P(\text{White}) = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}, \qquad P(\text{Black}) = \frac{1}{2}.$$

Conditioning on a white label gives:

$$P(\text{Spring} \mid \text{White}) = \frac{1/4}{1/2} = \frac{1}{2}, \qquad P(\text{Winter} \mid \text{White}) = \frac{1}{2}.$$

The odds are exactly even. Checking all four deterministic label-only rules (follow Depot 1's manual, follow Depot 2's manual, always guess Spring, always guess Winter) yields the same success rate on every one:

- Depot 1 manual ($\text{White}\to\text{Spring},\ \text{Black}\to\text{Winter}$): succeeds on $(\text{Spring}, \text{First})$ and $(\text{Winter}, \text{First})$, probability $1/4 + 1/4 = 1/2$.
- Depot 2 manual ($\text{White}\to\text{Winter},\ \text{Black}\to\text{Spring}$): succeeds on the two second-depot shipments, probability $1/2$.
- Constant guess (always Spring or always Winter): probability $1/2$.
- Independent fair coin toss: probability $1/2$.

The mutual information between variety $V$ and label $L$ vanishes:

$$I(V; L) = H(V) + H(L) - H(V, L) = 1 + 1 - 2 = 0\text{ bits}.$$

### 2. Common rule

Under a common convention, $(\text{Spring}, \text{First})$ and $(\text{Spring}, \text{Second})$ both carry white labels, while both winter shipments carry black labels. The shipment count ($4$ equally likely cases) and the label split ($P(\text{White}) = P(\text{Black}) = 1/2$) do not change at all. Yet conditioning on a white label now gives:

$$P(\text{Spring} \mid \text{White}) = \frac{1/4 + 1/4}{1/2} = 1, \qquad P(\text{Winter} \mid \text{Black}) = 1.$$

One fixed label-only rule identifies every sample with probability $1$, and the label carries the full $1$ bit of variety information:

$$I(V; L) = 1 + 1 - 1 = 1\text{ bit}.$$

## What it shows

- **Per-case remedies do not imply [robust recovery](../web/concept/robust-recovery.md).** Each depot has a flawless decoding manual, yet no single procedure using the label alone beats a fair coin across both (v5.2 [§5.2](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#52-what-a-route-costs)).
- **Access can jump from $0$ to $1$ bit without changing marginal counts.** Putting a common rule in place leaves the number of shipments ($4$), the variety split ($1/2, 1/2$), and the label colour split ($1/2, 1/2$) untouched, while restoring full identification (v5.2 [§5.2](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#52-what-a-route-costs)).
- **Procedures cannot consult unavailable facts.** Robust recovery asks for one rule that works across the specified failure range using only the information available when the repair is made (v5.2 [§5.2](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#52-what-a-route-costs)).

## What it does not show

- **Which kind of recovery is needed.** Even after a common label identifies the variety, v5.2 notes that the consignment may have been cooked in transit (v5.2 [§5.2](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#52-what-a-route-costs)). Answering which variety was shipped (an answer), still being able to plant it next season via an unlabelled farm duplicate (a capability), and undoing the fuel, delay, and memory of the mishap (full physical restoration) are three different standards.
- **How costly it is to impose a common convention.** Changing labels at the depots is outside this four-row table and must be charged in a full comparison.

## Try changing it

1. **Let Depot 1 send $3/4$ of shipments and Depot 2 send $1/4$ (local rules, varieties still fair).** Seeing a white label now yields $P(\text{Spring} \mid \text{White}) = 3/4$. Following Depot 1's manual succeeds $3/4$ of the time ($0.75$) and extracts $I(V; L) = 1 - h(3/4) \approx 0.188722$ bits—better than a coin, yet still wrong on every shipment from Depot 2 ($1/4$ error rate). The common rule stays at $100\%$ accuracy and $1$ bit.
2. **Scale to $3$ varieties and $3$ depots with cyclic local rules.** Under uniform draws, each label still maps equally to all $3$ varieties ($1/3$ accuracy, $0$ bits), whereas a common convention delivers $100\%$ accuracy and $\log_2 3 \approx 1.584963$ bits.

## Links

- Book I v5.2: v5.2 [§5.2](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#52-what-a-route-costs)
- Full chapter walkthrough: [Access](../argument-v52/05-access.md)
- Related concepts: [Robust recovery](../web/concept/robust-recovery.md), [Access](../web/concept/access.md), [Recoverability](../web/concept/recoverability.md)
