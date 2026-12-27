# What does the trust result establish about ethics?

*Foundation check · 25 December 2026 · With Sol*

**The assignment theorem explains when a party can rely on another whose interests conflict with its own. The ethical thesis makes a further prediction about how to rank the resulting worlds. We can separate the two on the same 32 jobs.**

## 1. Where the result sits

In [the reliance game](Reliance.md) an allocation of equipment and a limit on trips make accurate routing productive for a sender who always prefers more traffic at one site. Neither player has to compute whole-field lushness. The mechanism works even if the players disagree about the ethical assessment.

There is close prior work. [Jackson and Sonnenschein](https://web.stanford.edu/~jacksonm/linking.pdf) link decisions by budgeting the frequencies of reports. [Ball and Kattwinkel](https://arxiv.org/pdf/2309.07363) give finite error bounds for quota mechanisms, discuss the strict cycle condition for every best response on page 16, and connect cyclical monotonicity to asymptotic implementation in Theorem 3. Our [assignment note](Assignment.md) asks for robustness to every strategy whose loss per job tends to zero, includes sequential arrival, and proves bounds for a particular physical menu. These overlaps make mechanism design a useful independent check. The priority of any technical extension has not been established.

One detail affects how much evidential weight the example can bear. Both parties maximise expected numbers of trials. In the original apparatus every enabled trial is an independent fair bit given the schedule. Adding the two gains therefore gives exactly the change in joint history entropy. The strategic result earns the explanation of why the work is undertaken. The agreement between aggregate production and Shannon entropy follows from the choice of sources.

## 2. Hold the two parties' incentives fixed

Compare separate work and delegation in each of two versions of the same apparatus. Keep the timing, stock, outside work and all the deployments fixed. Production results arrive after decisions. The parties still care only about the number of trials they complete. Let $Y$ count high conditions and $D=|Y-16|$. The balanced stock makes exactly $D$ mistakes. The [original calculation](Reliance.md) gives

$$
E D=2.239198945,\qquad
\Delta H=440-64E D=296.691267\ \text{bits}.
$$

In the second version change the source of each sender result on a **correct** joint job. Use two distinct recipient bits $U,V$ and give the sender $U\mathbin{\mathrm{xor}}V\mathbin{\mathrm{xor}}E$, where $E$ is a fresh independent error bit with probability $\epsilon$ of one. Use disjoint pairs. At most 18 sender results need 36 of the 63 recipient positions per job. All other trials stay as before. The recording circuit and its reserved operating slots are common to both policies. The error bit is the only extra draw per triple. There is no discarded independent fair result. Counting the error register as well would give the same entropy because the triple determines it. The model specifies the complete random sources and assumes no other change in ancillary records.

Conditional on the job and route, each lab's own output law is unchanged. Even every pair of trial results remains independent and fair. Each triple now has $2+h_2(\epsilon)$ bits instead of three, with $h_2$ the binary Shannon entropy. No party's decision changes. Separate production still uses independent devices.

The number of affected triples is $2(32-D)+16\min(Y,16)$. By symmetry its expectation is $10(32-E D)$. Consequently

$$
\Delta H_\epsilon=296.691267\ldots-297.608011\ldots[1-h_2(\epsilon)].
$$

| Source for joint work | Recipient gain | Sender gain | Whole-history gain in bits |
|---|---:|---:|---:|
| Independent trials | 10.930466 | 285.760801 | 296.691267 |
| Correlated triples, $\epsilon=2^{-14}$ | 10.930466 | 285.760801 | −0.636234 |

These are two within-apparatus policy comparisons. The second is a deliberately strong correlation test, not an estimate of ordinary work. Under the stated horizon the thesis ranks separate work higher in the second case even though both agents still choose to cooperate. The independence checks that would miss the change are all local to one lab or restricted to pairs. A subsequent use of the joint pattern would have to be included if available in the model.

## 3. Hold the physics fixed and vary the ranking

Return to the original independent apparatus. Conditional on each of the $2^{32}$ equiprobable input strings the output bits, after common offsets, are

$$
f_{\rm separate}=1888,\qquad f_{\rm joint}=2328-64D.
$$

This time hold that complete law fixed. Compare Shannon entropy $H$ to the anonymous rival $J=(H+H_2)/2$ from the [common-surface audit](../Common-Surface-r1/Common_surface.md), with $H_2=-\log_2\sum_x p_x^2$. The latter term measures the effective count from the chance that independent draws coincide. For outputs of length $f$ the complete collision entropy is $32-\log_2 E[2^{-f}]$ plus common independent offsets.

With probability $2^{-31}$ all conditions coincide, giving the joint arrangement only 1,304 output bits. These two input strings alone bound its collision entropy by $32+31+1304$, against $32+1888$ for independent work. Thus the delegation advantage in $H_2$ is at most $-553$ bits. It loses on $J$ by at least 128.15 bits despite gaining 296.69 on $H$. Both criteria include every history and neither names a preferred beneficiary.

There is a price to that rival judgement. Give both alternatives the same separate device using only the common input string. It produces $64D$ fresh fair bits after all decisions, is inaccessible to the operators, and cannot affect their work. Reserve the same capacity in each comparison. Now the joint arrangement has a constant 2,328 output bits and the other arrangement has $1888+64D$. Shannon's difference is unchanged. The collision entropy of the second arrangement cannot exceed its Shannon entropy, since $-\log_2 E[2^{-f}]\le E f$. Thus the rival now strictly favours delegation too.

The two situations ask different questions. In §2 the work itself produces fewer independent distinctions. In §3 something else happens in the very histories where delegation was weak. Should the latter affect the verdict on delegation even though its causal contribution has stayed identical? The [one-bit theorem](../Common-Surface-r1/One_bit.md) explains how much follows from answering no, under its explicit assumptions on finite probability laws. This is a concrete reason to defend the aggregation rule. The ethical case still has to explain why that invariance should govern the exchange.

[Reproduce both comparisons](verify_foundation.py)

The [three-town study](Triangle.md) now lets the hidden relation affect the work the parties can do and the arrangements they can sustain.
