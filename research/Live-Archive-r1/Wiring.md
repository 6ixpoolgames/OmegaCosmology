# When the question comes after the backup

*Companion to [the live archive](Live_archive.md).*

**Answering one binary question can require saving every bit of a working arrangement.** The issue is when the builder learns which question will matter.

## 1. The order of work

1. A workshop installs $n$ contacts. Each passes a signal straight through or reverses it. The orientation word $X$ initially consists of independent fair bits. The working controller retains it.
2. Seal the backup, then lose the controller. The entire surviving record usable by the substitute has at most $2^b$ possible values about $X$, with $0\le b\le n$. Include all timely copies, observations, prepositioned devices carrying information about $X$ and surviving logs in this allowance. No further query of the old state is available.
3. Only now is the wiring specified, independently of $X$ and the backup. Each of $r$ lines passes through a selection of the contacts. Its net reversal is the parity of the selected orientations. The substitute sees which contacts each line uses. It cannot inspect the orientations or run a trial first.
4. Up to $K$ different settings can be installed simultaneously. Any one correct setting starts a single bank of $B$ independent fair trials. A wrong guess produces no feedback before commitment. More correct installations cannot start extra banks.

Use binary arithmetic. The required settings are $QX$, where the rows of $Q$ specify the selections. Choose uniformly among ordered lists of $r$ linearly independent rows, $1\le r\le n$. Write $D=2^r$ and take $1\le K\le D$.

This grants the substitute arbitrary encoding, computation and coordination. The physical arrangement must provide the contacts, signal paths, combining gates and time to compute the answer. A single line can use all $n$ contacts. Several lines can require order $nr$ connections. Count their preparation, any extra launch positions and the cost of keeping the backup current before applying the result to a particular machine.

## 2. How often can the substitute succeed?

For one line and one attempt,

$$
\boxed{P_{\rm hit}\le\frac12+\frac12\sqrt{\frac{2^b-1}{2^n-1}}.}
$$

If the number of missing bits grows without bound, the best performance approaches a coin toss. For several lines the general bound is

$$
\boxed{
P_{\rm hit}\le \frac K D+
\sqrt{K(1-K/D)(1-1/D)\frac{2^b-1}{2^n-1}}.
}
$$

**Proof.** Fix independent random tapes. A backup message groups together a set of $s$ equally probable words. For a given wiring let $p_y$ be the fraction requiring answer $y$. Then $\sum_y p_y^2$ is the probability that two independent draws from the group give the same answer.

They are the same word with probability $1/s$. For different words the difference is nonzero. Every wiring maps exactly $2^{n-r}-1$ nonzero differences to zero. Every nonzero difference has the same probability of being among them, since invertible changes of input coordinates permute the allowed wirings. The chance of coincidence for distinct words is therefore $(2^{n-r}-1)/(2^n-1)$. Subtracting $1/D$ from the mean coincidence probability gives

$$
\mathbb E_Q\sum_y(p_y-1/D)^2
=(1-1/D)\frac{2^n/s-1}{2^n-1}.
$$

Average over messages with weights $s/2^n$. The average of $2^n/s$ is the number of nonempty groups, at most $2^b$.

The substitute may now choose its best set of $K$ answers for this message and wiring. Its success above $K/D$ is the inner product of $p_y-1/D$ with the indicator of that set minus $K/D$. The latter vector has squared length $K(1-K/D)$. Cauchy–Schwarz, followed by averaging, gives the bound. Averaging over any fixed-in-advance independent tapes preserves it.

Even $K$ successive attempts with feedback limited to success or failure obey the same bound. The controller can list the guesses it would make if every attempt failed. Its first hit must be on that list. Partial diagnostics can change the problem.

### The scale of the transition

Success tends to zero if $\min(n-b,r)-\log_2 K$ tends to positive infinity. Conversely **$K\ge 2^{\min(n-b,r)}$ always suffices**. Save $b$ raw bits and enumerate the answers from all remaining words, or offer every possible output, whichever takes fewer positions. These statements settle the exponential scale. The bound need not be tight for a finite machine.

For $n=3,b=1$, enumerate all 256 binary backup functions. For each message and wiring, count the words giving each answer and keep the $K$ largest counts. There are seven one-line wirings and 42 ordered independent two-line wirings. The exact maxima are

| Lines | Attempts | Best success |
|---:|---:|---:|
| 1 | 1 | $37/56$ |
| 2 | 1 | $156/336$ |
| 2 | 2 | $252/336$ |

## 3. What if the builder can standardise its work?

With $n=8,b=4,r=3,K=2$, the bound is $1/4+\sqrt{21/272}\simeq0.52786$. The resident always succeeds. At $B=8$ this costs the substitute at least 3.77 expected trials. This difference is a loss of whole-history bits if the orientation and wiring records, random tapes, other costs and alternative uses are common. The answer itself adds nothing conditional on these records.

Now let the builder choose **any** law $\mu$ of orientations, counting the actual orientation record once in the history. For a fixed backup and response rule let $f(x)$ be the chance of success on word $x$, averaging over the later wiring. Its uniform mean is at most the bound $u$ above, capped at one. Then

$$
\begin{aligned}
H(\mu)+B\,\mathbb E_\mu f
&\le \log_2\sum_x2^{B f(x)}\\
&\le n+\log_2[1+(2^B-1)u].
\end{aligned}
$$

The first inequality follows by applying concavity of the logarithm to $2^{Bf(x)}/\mu(x)$ on the support of $\mu$. The second uses the chord between $f=0$ and $f=1$. The bound holds for every design, including one tailored to the chosen law. The resident can achieve $n+B$. Standardising the contacts can secure a fit, but sacrifices part of the productive variation in this comparison.

If the wiring is known before the backup, $r$ bits always suffice. If an independent replica can follow every new orientation it can answer every later question. Neither the expense of the wiring nor the scarcity of timely records follows from general agency alone.
