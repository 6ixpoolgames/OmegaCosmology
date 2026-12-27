# Independent tests of the earlier arguments

[Calculation script](counterchecks.py) · [Results](checks.txt) · [Institutional tests](ethics/Audit.md)

All comparisons below start both alternatives with the same equipment, information, time, initial stock and admissible controls. Changing the apparatus in a second test is identified explicitly. Logarithms are base two. $H_q$ is log Hill breadth, with Shannon at one, log support at zero and negative log maximum mass at infinity. No entropy bonus is assigned to an analyst's menu of controls.

## 1. A new risk can improve every order

**Same present.** A finite producer can deliver $N$ equiprobable, permanently distinct histories by the common end. From the same starting state a switch can instead expose it to a new random stop before production. On a stop, nothing else happens, leaving one distinguishable terminal history. On continuation, it delivers exactly the old conditional law. In safe mode the switch is deterministic. Both modes have the same number of slots, and unused slots remain blank. No additional random selector already exists in the retained background. The switch outcome is identified by whether the run stopped. This is a specification of a small machine, with the same kind of control over probabilities as in several earlier examples.

The two complete probability lists, padded with a zero in safe mode, are

$$
P=(1/N,\ldots,1/N,0),\qquad Q_e=((1-e)/N,\ldots,(1-e)/N,e).
$$

If $0<e<1/N$, every atom of $Q_e$ is smaller than $1/N$. Thus $H_\infty(Q_e)>\log N=H_q(P)$ for every order, and $H_q(Q_e)\ge H_\infty(Q_e)$. When $e=1/(N+1)$ all $N+1$ histories are equally likely. This **maximizes every order simultaneously** in the stated family. The maximum is unique for positive orders, including infinity. Every interior risk gives the same support size at order zero.

Take $N=16$. Safe completion produces four fair answers. At risk $1/17$ the whole record has 17 equiprobable histories, or 4.087463 bits. Completion falls from certainty to $16/17$, and expected answers fall from four to $64/17$. The additional distinction is the loss itself. If a blank stop is compared with the first $j$ of four sequential fair answers, every risky atom is smaller than $2^{-j}$ for $j=0,1,2,3,4$, counting from the switch. The strict ranking thus survives comparison of all those prefixes.

**Extension.** For a finite positive law $P$ let $\mu$ be its least atom. Let $R$ be any disjoint failure law. For $0<e<\mu$, the mixture of $(1-e)P$ and $eR$ on separate records is strictly more spread in the majorization order. For any $k$ up to the size of $P$, choose any $k$ atoms of the mixture. Each chosen old atom has shrunk. Replace each selected failure atom by a distinct unused atom of $P$, each of which is larger. The resulting sum is bounded by the sum of the $k$ largest old masses. Above the original support the old sum is one. This proves the comparison. Strict concavity or convexity of the power sums gives the strict finite positive order comparisons, and the maximum mass drops strictly too.

**Control with common randomness.** Now install a uniform $N+1$-way source that fires and is retained in both modes. Risky mode uses its first outcome to stop. Safe mode ignores it. The observed probabilities of stopping and completing stay the same. Safe mode now gives $N(N+1)$ equal atoms. Risky mode merges $N$ of them into one. Every Hill order prefers safety, and the Shannon loss is $\log N/(N+1)$ bits. For $N=16$ this is 0.235294 bits. This is a change of physical implementation across tests. Each comparison still uses the same present internally.

**Interpretation.** The first result is a prediction of counting all fresh distinctions. It becomes an objection to a target if an optimizer can choose the risky coupling and the intended objective rules out choosing it solely to make the terminal record broader. No independent ethical answer has been assumed in the calculation. A separate harmless use of the same randomness, downstream effects, recovery, physical control costs, or a pre-existing tape can change the feasible optimum. The risk maximizing this finite example goes to zero as $N$ grows. It supplies no fixed positive optimal extinction probability for an infinite future.

## 2. Response can decline while the whole record grows

[Note 31](../Ethical-Sufficiency-r1/Ethical_sufficiency.md) gives a tie between a capable station and a restricted one. The December 21 audit already considered an extra independent register. This variant changes the signal used by the actuator itself. It gives the correct reply a productive consequence.

Choose independent fair bits $X,Y$ and a uniformly drawn four-entry binary instruction table $T$. The six input bits stay in the record. The receiver sees $Y,T$ and the delivered signal $M$. The wire either copies $X$ or makes a fresh binary transmission error with probability $e\le1/2$. Retain the actual received signal in both modes. The response is $T(M,Y)$. The question was $T(X,Y)$. All sixteen functions are exercised, with the same frequencies in both arms. There is no draw on a separate irrelevant register.

For fixed $Y,T$ the two possible inputs either require the same answer or opposite answers. In the first case the response always succeeds. In the second, using the signal is optimal and succeeds with probability $1-e$. Half the table-column combinations differ. Mean success is therefore $1-e/2$. A perfect wire can ignore its signal. A noisy wire cannot recover all the lost information by a better decision rule. The claim concerns decisions about the original inputs, not preferences over noise as a new product.

With no further work the complete log breadth is $6+H_q(1-e,e)$. Now give **only a correct response** the ability to open four fresh fair binary trials. An error loses them all. Blank positions are deterministic. Clean mode has 1,024 equally likely histories. With $e=1/32$, the largest possible masses are

- $(1-e)/1024$ when transmission is correct,
- $e/1024$ when the wrong signal leaves the answer unchanged,
- $e/64$ when the reply fails and no further trials occur.

All are below $1/1024$. The noisy machine wins at every order despite a drop in successful replies from 100% to 98.4375% and an expected loss of 0.0625 productive trials. Its Shannon lead is $h(1/32)-4/64=0.138122$ bits. For any finite return of $b$ bits per correct reply the same argument works at $0<e<2^{-b}$ with $e\le1/2$.

This is deliberately a test of the strong reading of *more value within reach*. It does not follow that the extra distinction must receive zero value. It does follow that greater breadth fails to guarantee better performance on all tasks involving the earlier conditions, even if every tested task has productive consequences. The error is a newly generated distinction, just as the post-success draws are. A common retained source of errors would require new accounting.

## 3. What fixes the order?

The observer proof derives the Shannon weights from a restricted monotonicity requirement, uniform calibration, ordinary finite-law symmetry, auxiliary refinements and continuity. Its conclusion survives this audit. In particular, refining between equally priced endpoints forces equal residual costs. Splitting activation into disjoint events then makes the price additive. The step identifying residual cost with a difference in the same scalar is a premise about composition.

A separate test from the [common background argument](../Common-Surface-r1/One_bit.md) shows what can be lost by changing orders. A fair recorded flag selects between two conditions. In A the first gets no fresh bit and the second gets three. B gets one in either condition. Add the same independent fair answer in the first condition in both arms. It has no control role.

| A minus B in bits | Before | After |
|---|---:|---:|
| Shannon | +0.500000 | +0.500000 |
| Order two | −0.169925 | +0.263034 |

The order-two verdict reverses while every conditional difference in production stays the same. This background shares a flag, so unconditional independence is not being asserted. The [one-bit theorem](../Common-Surface-r1/One_bit.md) imposes further assumptions including strict improvement on splitting a positive atom. Treating the rare stop in §1 as a useful new alternative exposes the ethical substance of that requirement. The observer proof by itself supplies no orientation.

## 4. The furnace at different orders

Keep the [eight-state gate](../Manufactured-Access-r1/Manufactured_access.md) and the Chapter 8 comparison unchanged. Both launches start at 000. Prepared mode launches into 100 with certainty. Dispersal launches uniformly into all eight configurations. Every tick stays with probability 0.5, flips the gate with probability 0.01, and divides 0.49 between the two other flips according to the gate. The complete paths are retained.

The script sums powers of individual path masses over eight last states. At positive order other than one, propagate $v_{t+1}(j)=\sum_i v_t(i)P_{ij}^q$ from the powered launch probabilities. Only positive edges contribute. Compare to explicit path enumeration through four ticks and to the Shannon series from the appendix.

| Ticks | Order 1/2 | Shannon | Order 2 | Order 10 | Order infinity |
|---:|---:|---:|---:|---:|---:|
| 16 | −1.98518 | +0.11012 | +2.19004 | −1.69613 | −3 |
| 100 | −1.93384 | +6.76695 | +6.17238 | +3.11100 | −3 |
| 1,000 | −1.93384 | +8.26028 | +6.17238 | +3.11100 | −3 |

Entries are prepared minus dispersed, in log Hill bits. At zero the gap stays at −3 since all rows have four possibilities. At infinity the largest path stays put each tick, so the factor of eight at launch survives forever. This confirms the Shannon existence example and defeats an order-independent interpretation of **that comparison**. It does not show that every other preparation fails at a chosen order.

The [rate and offset theorem](../Rate-and-Offset-r1/Rate_and_offset.md) is arithmetic. The gate's Shannon lead tends to a finite constant. It cannot repay an arbitrarily large extra deficit. The original gate note also constructs an implementation with the same visible laws and tied complete input histories. That warning predates this audit.

## 5. A resolution limit on replacement

The delivery theorem prices the extra expected number of adjustable binary draws needed for an exact signal contract in a large batch with a fixed calendar. It uses sufficient memory, control of the conditional odds, and time for conversion.

Take an order for one fair bit. Supply a three-outcome variable with probabilities $a,(1-a)/2,(1-a)/2$, where $h(a)+1-a=1$ and $a=0.772907805\ldots$. The supply and order have identical one-bit profiles. A deterministic map cannot deliver a fair bit because the largest atom exceeds half. A converter given that atom must randomize. A single adjustable draw on that atom with probability $1/(2a)$ of output one is sufficient, returning zero otherwise. Minimum expected extra draws for one instance are exactly $a$. For many independent instances the theorem gives zero limiting additional rate. There is no contradiction. The benchmark does not grant one-off exact replacement, access to the cause of an answer, or restoration of someone who supplied it.

## 6. Generative depth and the persistence filter

**What survives about depth.** In Appendix D.6, for each cap $d$ a board of $T+1$ stations and $T=4d+8$ rounds defeats all plans capped at that depth. For $d=2$ the independent calculation reproduces the 9.715399-bit lead over even the generous upper bound. This is stronger than beating a badly chosen shallow policy. It is a family of finite witnesses with growing resources. No single finite installation is shown to need arbitrary depth.

**Which price matters.** Keeping the conversion probability parameter at $1/64$, replace the ordinary disagreement chance $1/16$ by $1/4$ in both arms. The same proof's certified margin becomes −7.348171 bits. A negative difference from an upper bound says that the guarantee is gone. It does not prove a reversal. At ordinary disagreement probability $1/2$ a working workshop adds no entropy and conversion still costs output. Never converting then weakly dominates because ordinary operation already exhausts the local binary allowances. The original schedules are informative because the workshop opens a genuinely more productive mode.

**Older evidence already stronger than the last audit.** [Note 68](../Universal-Surplus-r1/Universal_surplus.md) addresses precisely the possibility that the previous persistence example was too passive. Production actively maintains the machinery. On an engaged board the policy chooses separation chance $q$. Given separation, ten independent contacts each deliver with probability $1/3$. Every two deliveries form a kit. Each kit is viable with probability $18/25$. The independent check sums all 1,024 binary delivery patterns. Viable offspring have mean $mq$ with $m=167306/164025$. Replacement requires $q$ near $r=1/m=0.980389$ on average.

When the neutral modes are split with parameter $\beta$, a working contact adds $g=h(1/3)+(2/3)h(\beta)-1$. Launch loses part of the entropy of placement. Net Shannon gain is $d(q)=h(q)-h(2/3)+(1+10g)(q-2/3)$. Both cases below have exactly the same delivery and viability parameters.

| Neutral split | Gain at replacement | Gain at full engagement |
|---|---:|---:|
| $1/16$ | −0.016211 | −0.107776 |
| $1/2$ | +1.369836 | +1.364913 |

The negative row is more than a sign at one point. Concavity and $d'(r)<0$ give $d(q)\le-\eta+w(1-mq)$ with $\eta=-d(r)>0$ and $w=-d'(r)/m>0$. In expectation over all engagements, the stock term telescopes to at most the founding stock. Each engagement costs at least $\eta$ beyond that finite allowance. Any positive probability of indefinitely continuing this lineage forces unbounded expected engagements and eventually loses to ordinary operation. The alternative leaves the physical substrate productive. There is no conclusion about destroying the last productive substrate. The [strong prototeleology result](../Strong-Prototeleology-r1/Strong_prototeleology.md) concerns renewal of a bounded passive lifetime. This counterexample blocks the stronger inference from such maintenance to positive whole-field surplus.

## 7. Extinction depends on the menu of risk settings

**Within the specified menu.** On the original even ring a mixed pair has probability $q\in\{0,1/2,1\}$ of changing its population, equally likely up or down. It also records one fair bit conditional on the change indicator. The entropy premium is $h(q)$ and the conditional gain in squared population is $q$. The proof uses $h(q)\le2q$ on those three points. The original indefinite Shannon premium is bounded by $2(K-1)$ and attaining it forces ultimate extinction probability $1-1/K$. This argument survives.

On exactly that board, under the independent setting at the first step a probability-$1/4$ history ends immediately. Its mass alone bounds order-two log breadth by four bits at every later date. Safe routing earns one bit per round. The [original higher-order analysis](../Higher-Orders-r1/Ring.md) already proves the general fixed-policy reversal for every finite order above one. A known last round is a different optimization problem.

**Add just one setting.** Allow a direct mixed-pair law assigning $q/2$ each to empty and double occupancy, $(1-q)/2$ each to the two singleton positions. Supply this control to all competitors. No separate instruction lottery. The entropy per mixed encounter remains $1+h(q)$. Use the new setting until the first population change or a fixed date $T$, whichever comes first, then use safe routing forever. The former population of one becomes zero or two with equal conditional chances on the first change. Its expectation stays one. Therefore

$$
\Delta H_1=\frac{h(q)}q[1-(1-q)^T],\qquad
\Pr(\text{eventual extinction})=\tfrac12[1-(1-q)^T].
$$

For $K=4$, $q=1/512$, $T=512$, the premium is **6.603905 bits** and the extinction probability **31.624%**. The old maximum was six bits with extinction probability 75%. This beats the old ceiling while preserving more lines in probability. It makes no claim of optimality in the expanded game.

For any fixed $K$ and any desired positive upper bound on extinction risk, one can choose a small positive $c$ and $T=\lfloor c/q\rfloor$. The extinction probability tends to $(1-e^{-c})/2$ and the premium becomes arbitrarily large since $h(q)/q$ diverges. These are separate fixed policies with finite cutoff dates, using increasingly precise settings and longer deadlines. There is no uniform free source of timing or control precision being asserted. The argument shows why the three-setting law cannot be extended to all forms of gambling by analogy.

## 8. Practical evidence

The saved [Access Lab study](../Access-Lab-study01/README.md) was rechecked offline with the study's finer numerical integration. The main case count and every verdict reproduced. The independent recount uses only the saved CSV, selects the full policy scope and two-point margin, and checks decision inclusion directly.

| Method | Decisions out of 188 | Decisions without the largest panel, out of 56 |
|---|---:|---:|
| Access Lab | 88 | 19 |
| Gaffke | 122 | 31 |
| Tseng independent runs | 137 | 35 |

The 188 directed comparisons cover 94 unordered pairs within panels. One panel supplies 132 rows. Neither reversing a pair nor reusing a task produces an independent dataset. Both comparators agreed with every decision Access Lab reached at this margin. The number of decisions measures resolution under different assumptions, not ground-truth accuracy. The diagnostic identifies potential losses obscured by one-attempt averages. The saved study reports no certified harm by Access Lab among the nineteen such full-sample threshold crossings. No new model calls, benchmark collection, or claims of general benchmark prevalence enter the audit.


