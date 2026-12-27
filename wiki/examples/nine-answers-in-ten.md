# Nine answers in ten

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/nine-answers-in-ten.html)

> Worked example from Book I v5.2 Chapter 5 (section 5.5) and Appendix A (section A.4): a fair source keeps 1 bit even when a receiver reads 9 answers in 10 (0.9 bits), and in the quantum three-state apparatus at overlap s = 1/2 the three levels separate cleanly as 1 bit at the source, 0.811 bits in the Holevo bound, and 0.5 bits in the blank/0/1 readout.

This example pairs Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§5.5](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#55-what-reaches-the-receiver) with its explicit quantum calculation in v5.2 [§A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets). It separates three quantities that are easy to blur together: what is recorded at the source, what the signal carries, and what a particular measurement recovers at the receiver.

## The story

A physical source keeps a perfect record of a single fair binary answer ($0$ or $1$, probability $1/2$ each) and sends a signal to a receiver. In the opening classical picture (v5.2 [§5.5](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#55-what-reaches-the-receiver)), the apparatus lets the receiver read the right answer on $9$ trials in $10$ and prints a blank on the tenth, independently of the answer.

In the quantum version (v5.2 [§A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets)), the two answers prepare two pure states that can overlap. Specifically, using three orthogonal basis states $|\text{blank}\rangle$, $|0\rangle$, and $|1\rangle$, the source prepares:

$$|\psi_0\rangle = \sqrt{s}\,|\text{blank}\rangle + \sqrt{1-s}\,|0\rangle, \qquad |\psi_1\rangle = \sqrt{s}\,|\text{blank}\rangle + \sqrt{1-s}\,|1\rangle,$$

where $s \in [0, 1]$ is the overlap $\langle\psi_0 \mid \psi_1\rangle = s$. Measuring in the $\{\text{blank}, 0, 1\}$ basis returns the true label with probability $1 - s$ and prints a blank with probability $s$.

## Set-up

| Quantity | Classical erasure (9 in 10) | Quantum apparatus ($s = 1/2$) |
| --- | --- | --- |
| Source prior $p(0), p(1)$ | $1/2,\ 1/2$ | $1/2,\ 1/2$ |
| Source record entropy $H(X)$ | $1$ bit | $1$ bit |
| Blank probability | $1/10$ | $s = 1/2$ |
| Information carried by signal ($\chi$) | — (classical channel) | $h(3/4) \approx 0.811278$ bits |
| Information recovered by $\{\text{blank},0,1\}$ readout | $9/10 = 0.9$ bits | $1 - s = 0.5$ bits |

All numbers below are checked by a script (standard library; the eigenvalues are found numerically).

## Calculation

### 1. Classical erasure channel (nine answers in ten)

Write $X \in \{0, 1\}$ for the source record and $Y \in \{0, 1, \text{blank}\}$ for the receiver's printout.

- At the source, $H(X) = \log_2 2 = 1$ bit.
- Joint probabilities are $P(0,0) = P(1,1) = 9/20$ and $P(0,\text{blank}) = P(1,\text{blank}) = 1/20$.
- Given $Y = 0$ or $1$, $X$ is certain ($0$ residual bits); given $Y = \text{blank}$ (probability $1/10$), both answers remain equally likely ($1$ residual bit).

Hence $H(X \mid Y) = 0.1$ bits and the receiver recovers:

$$I(X; Y) = H(X) - H(X \mid Y) = 1 - 0.1 = 0.9\text{ bits}.$$

The receiver loses a tenth of the answers; the source still holds the full $1$ bit.

### 2. Quantum three-state apparatus at overlap $s = 1/2$

For pure states $R(x) = |\psi_x\rangle\langle\psi_x|$, each conditional entropy vanishes ($S(R(x)) = 0$), so the Holevo quantity in v5.2 [§A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets) reduces to the entropy of the average state $\bar{\rho} = \frac{1}{2}R(0) + \frac{1}{2}R(1)$:

$$\chi = S(\bar{\rho}) - \sum_x p(x) S(R(x)) = S(\bar{\rho}).$$

On the span of $|\psi_0\rangle$ and $|\psi_1\rangle$, $\bar{\rho}$ has eigenvalues $\lambda_+ = (1 + s)/2$ and $\lambda_- = (1 - s)/2$ (v5.2 [§A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets)). At $s = 1/2$, these are $3/4$ and $1/4$, giving:

$$\chi = -\frac{3}{4}\log_2\frac{3}{4} - \frac{1}{4}\log_2\frac{1}{4} = 2 - \frac{3}{4}\log_2 3 \approx 0.811278\text{ bits}$$

(v5.2: about $0.811$ bits). Measuring in the $\{\text{blank}, 0, 1\}$ basis returns the true label with probability $1 - s = 1/2$ and a blank with probability $s = 1/2$. Since blanks carry no news about the label, this readout recovers $I_{\text{readout}} = 1 - s = 0.5$ bits (v5.2: half a bit). The three levels separate cleanly:

$$1\text{ bit (source)} \;&gt;\; 0.811\text{ bits (signal }\chi\text{)} \;&gt;\; 0.5\text{ bits (readout)}.$$

## What it shows

- **Existence and access are distinct.** Losing a tenth of the answers at the receiver does not erase a tenth of the record at the source (v5.2 [§5.5](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#55-what-reaches-the-receiver)).
- **Signal capacity and measurement readout are also distinct.** At $s = 1/2$, the signal still carries $0.811$ bits in principle, but the $\{\text{blank}, 0, 1\}$ measurement extracts only $0.5$ bits (v5.2 [§A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets)).
- **A physical source is required.** v5.2 notes that writing an arbitrary mixture of states does not by itself create a source record, and when the original label is already counted, adding a signal determined by it does not double-count that bit in the joint record (v5.2 [§A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets)).

## What it does not show

- **That $0.5$ bits is the best possible single-copy readout.** The book says only that this readout recovers half a bit at $s = 1/2$. Other measurements can recover more. For two pure states with overlap $s = 1/2$, the best two-outcome measurement gives about $0.645$ bits, still below $\chi$ (a standard result, calculated here; it is not in v5.2).
- **How much access is needed downstream.** Whether a receiver needs the full $1$ bit, $\chi$, or a partial readout depends on what later sources or decisions rely on the signal (v5.2 [§5.5](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#55-what-reaches-the-receiver)).

## Try changing it

1. **Set the quantum overlap to $s = 1/10$ (matching nine answers in ten).** The eigenvalues of $\bar{\rho}$ become $11/20 = 0.55$ and $9/20 = 0.45$. The source still holds $1$ bit, the signal carries $\chi = h(0.55) \approx 0.992774$ bits, and the $\{\text{blank}, 0, 1\}$ readout recovers $1 - 0.1 = 0.9$ bits—connecting the classical erasure rate directly to the quantum model.
2. **Raise the overlap to $s = 3/4$.** The eigenvalues become $7/8 = 0.875$ and $1/8 = 0.125$. The Holevo quantity falls to $\chi = h(7/8) \approx 0.543564$ bits, while the $\{\text{blank}, 0, 1\}$ readout drops to $1 - 3/4 = 0.25$ bits—less than half of what the signal carries.

## Links

- Book I v5.2: v5.2 [§5.5](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#55-what-reaches-the-receiver), v5.2 [§A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets)
- Full chapter walkthroughs: [Access](../argument-v52/05-access.md), [Appendix A: Records](../argument-v52/a-records.md)
- Related concepts: [Quantum access](../web/concept/quantum-access.md), [Access](../web/concept/access.md), [Distinction](../web/concept/distinction.md)
