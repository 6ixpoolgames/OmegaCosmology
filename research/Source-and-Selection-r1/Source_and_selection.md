# When does the information that wins selection increase lushness?

*Omega Cosmology · Research note 59 · 19 December 2026 · Book I §§8–10 · Book II §4*

**Keep the inherited rules, observed signals, production pulses and entire family tree the same in law. Use the same kind of fair switch throughout. The response that spreads can increase whole-field lushness, leave it unchanged or decrease it. The sign is determined by the additional work activated at the receivers and the work forgone in getting there.**

[Preceding experiment](../Evolving-Feedback-r1/Evolving_feedback.md) · [Mathematical bounds](../Evolving-Feedback-r1/Proofs.md) · [Exact enumeration](verify.py) · [Recorded results](checks.txt)

## 1. Make the pulse source explicit

In [note 58](../Evolving-Feedback-r1/Evolving_feedback.md) each station emits a pair of pulses every round. The first pulse goes left or right with equal chances. The second takes the other port with probability 1/16 at an ordinary station, 1/2 at a working workshop and 1/64 during conversion. That experiment takes the distribution of the recorded pair as primitive.

Here is another way to build it, using only fair binary draws.

1. Draw the first direction.
2. Run a sequence of fair tests. Stop as soon as a test fails. Send the second pulse in the opposite direction if all n tests pass. Otherwise send it to the original port.
3. Each port that receives at least one pulse operates r independent fair switches. Two arrivals at one port trigger the switches once. The port responds only to occupancy. No sensor reads the type of the sender.

Set n to four for ordinary production, one for a working workshop and six for either participant in a conversion. Each operation has an equal supply envelope of one direction, six potential tests and r potential switches per port. Unused gates remain in a specified fixed condition for now. Retain every test that ran, every port reading and every inactive mark. The two output pulses are passed on unchanged to the storage and handover apparatus. A switch can, for example, direct a separate supplied unit to one of two permanent records.

This is a different source preparation. The additional port records are not available as live instructions. They have no path to reproduction. All experimental comparisons of policies are **within** one preparation with the same r, storage ledger, opportunities and common auxiliary records. Changing r between experiments tests which physical feature controls the verdict.

The probability of a split is $x=2^{-n}$. Thus every split probability conditional on the operating mode is preserved. In particular, the new controller sees exactly the same input law as before. Couple two experiments by using identical job assignments, contact settings, split indicators, storage draws and copy trials. The new intermediate records can be drawn from their conditional laws given the pairs. This is a mathematical coupling. No common random tape is added to the physical record. Induction preserves every construction, success, family size, inherited table and pressure. It also preserves the selection results in the control where contact information arrives too late.

## 2. Count all the draws

The probability of reaching test j is $2^{-(j-1)}$. Thus the expected number of executed tests is
$$
1+1/2+\cdots+2^{-(n-1)}=2(1-x).
$$
The number of occupied ports is one plus the split indicator. Each executed fair switch contributes one conditional bit. The transcript reveals which switches fired. Every route and every stopping time is determined by the draws already counted. Hence total history bits per station-round conditional on its mode are
$$
h(x)=1+2(1-x)+r(1+x)=3+r+(r-2)x .
$$
This identity also follows directly by listing the possible transcripts. A transcript of length k has probability $2^{-k}$ and contributes k bits of surprise. The [checker](verify.py) enumerates them and verifies that none is the prefix of another.

| Fair switches per occupied port | Ordinary station | Working workshop | One site converting | Working gain over ordinary |
|---:|---:|---:|---:|---:|
| 1 | 3.9375 | 3.5000 | 3.984375 | −0.4375 |
| 2 | 5 | 5 | 5 | 0 |
| 3 | 6.0625 | 6.5000 | 6.015625 | +0.4375 |

Higher splitting probability takes fewer tests here. It also puts more receivers to work. At two additional bits per occupied port the two effects cancel exactly.

Let W count workshops at round starts summed over an occupied line, D count conversions and $P=Bp+aW-bD$ be the predictable split sum of note 58. Here $p=1/16$, $a=7/16$, $b=17/32$ and $B=T(T+1)$. Write $\mathcal A_S$ for the expected sum of $P-Bp$ across all occupied lines in the first S seasons. This equals the expected excess number of split pairs over an all-ordinary apparatus. It includes the loss of splits from using two stations to build.

For any two policies U and V in the common apparatus,
$$
\boxed{\mathcal H_S(U)-\mathcal H_S(V)=(r-2)[\mathcal A_S(U)-\mathcal A_S(V)].}
$$
Here $\mathcal H_S$ is the joint entropy of the retained field histories. The equality follows by summing conditional entropies. Every inactive line continues in the ordinary mode and all real auxiliary randomness is common. Different installed sizes and family numbers change the sums of occupied work. The identity holds at **every** horizon. No appeal to a limiting rate is needed for the sign given an ordering of the two activation totals.

## 3. Apply it to the population that discovers feedback

Compare the population that evolves with both signals to a population restricted to programmes that cannot see the current open contact. Give the latter any timing and all earlier output pulses. The [bounds in note 58](../Evolving-Feedback-r1/Proofs.md) determine the long-run ordering of $\mathcal A_S$ without reference to r.

For A, which builds in every round except the last two, the activation mean per line is
$$
J_A^{\rm act}=615a-29b=253.65625 .
$$
The counts 615 and 29 follow from $E B=1232$ and $E T=31$. Under live evolution the limiting upper bound on the shortfall in this quantity is $E[B\Gamma_T(y)]/(y-\Omega_L)<7\times10^{-10}$ by note 58 §5. This formula measures the lost expected splits directly. A controller denied the contact in time can undertake at most the fair sequence of opportunities. Its activation mean is at most $(253.65625+31a)/2=133.609375$.

Use the same scaling $l(S)/S^2$ as in note 58 §6. It accounts for the optional additional price of memory. The lower limit of the live activation coefficient exceeds 5.5202. The upper limit for every late-contact rival is below 1.2697. These bounds include all changes in the number of installations and active lines. The first exceeds the second by a factor greater than 4.34.

The sign follows for all sufficiently long supplied runs under the same resource ledger.

* With **three** fair switches per occupied port, the evolving population generates strictly greater whole-field lushness than every rival denied timely contact information.
* With **two**, the complete entropy comparison is exactly equal at every horizon, even while only one population can condition its actions on the contact.
* With **one**, the evolving population generates strictly less whole-field lushness than every such rival. Its reproductive advantage remains intact.

Those rivals operate in their own populations from the same starting conditions. Testing them at the live population's load is a separate experiment. They fall below replacement at that load in all three preparations.

For positive coefficient the slight disagreement of timing and selection also survives. Replace J by activation in note 58 §6. The new loss in one job is exactly $B\Delta q_T$, averaged over that length. At $x\le0.30$ the largest possible credit for extra offspring is at most
$$
(J_A^{\rm act}/Q)\,0.30/1.30 < 0.83(272)
$$
per unit of $\Delta q$, since $\Delta z\ge0$. Thus at least 17% of the activation loss survives the population accounting. The live relative shortfall in the leading activation coefficient against A is strictly between $10^{-15}$ and $1.3\times10^{-11}$ by the same summation, using the numerical enclosures of note 58. The major reversal above comes from physical preparation. The residual disagreement here comes from the treatment of very unlikely histories.

## 4. What could the idle equipment have done?

Let every unused test slot do an independent alternative job providing $h_t$ conditional bits. Let every unused receiver slot provide $h_r$ bits. These opportunities are real, supplied and retained, and have no path to the controllers. Occupying a slot now sacrifices its alternative use. The constant term changes, and the coefficient of x becomes
$$
\boxed{\beta=r(1-h_r)-2(1-h_t).}
$$
Indeed the unused test slots number $6-2(1-x)$ on average and the unused receiver slots $r(1-x)$. Adding those contributions to $h(x)$ proves the formula. The policy difference in §2 holds with $\beta$ in place of $r-2$. When every slot makes a fair record anyway, $\beta=0$. A generator earns credit only for the change in the complete account.

For a receiver with a more general response the same local subtraction works whenever the conditional mean net returns depend only on whether one or both ports are occupied and there are no other changes downstream. Replace $r(1-h_r)$ by the extra net conditional bits from two occupied ports over one. Shared records, delayed use, a borrowed reserve, a reset cost and competition for future production must be included if present. Independent local addition need not survive those changes.

## 5. Consequence for strong prototeleology

No inference from the entire law of successful reproduction, installed capacity, learned behaviour and pulse records alone can determine the sign in these preparations. Those observations agree even though the total fields differ. Measuring how many tests and receiver jobs take place, including their unused alternatives, can determine it.

The number two follows from the particular sequence of fair tests. It is not a universal physical threshold. The experiment supplies work, routing, fresh conditional records and enough time for the longest operation, including any alternative uses of idle equipment. It is a causal probability model at a declared resolution. A thermodynamic implementation or a quantum preparation that accounts for all source degrees of freedom remains to be established.

The next physical question is whether the same operation that makes a successor viable also powers further independent production at a net gain over the alternative use of its resources. The experiment shows why that link has to be measured and where it enters the sign.

## Reproduction

Run **verify.py** with Python 3.10 or later from this directory. The checker uses only the standard library. The time-limit bounds import the displayed, outward-rounded numerical enclosures of [note 58](../Evolving-Feedback-r1/checks.txt). Run its separate checker to reproduce them.
