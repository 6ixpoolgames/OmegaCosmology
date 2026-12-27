# Can an opportunity that almost never occurs beat a steady rate?

*Omega Cosmology · research note 11 · 13 December 2026*

**The rate argument can be reduced to a question about one draw.** Fix the entire background and a register that can produce one fresh result. Can an arrangement in which the register is increasingly unlikely ever to operate retain a fixed advantage over leaving it dormant?

If the answer is no in the precise sense below, a guaranteed positive rate beats any supply that almost surely stops, provided there is a fixed upper bound on cumulative supply per elapsed trial. Even an infinite mean lifetime is allowed. The proof uses no formula for breadth. It gives the placement neutrality required for the finite uniqueness theorem.

The answer is a substantive continuity judgement. The ordinary result for a fixed offset leaves it open.

## 1. One coin against the same coin

Take 2,940 independent fair switches. Each left result supplies no further draw. Each right result supplies two fresh fair binary draws. Retain everything. Include a separate independent fair selector in every arrangement. The only question is when to operate one additional device that makes a single fair binary draw.

| Trigger | Physical probability of operating | Factor multiplying the inverse collision count |
|---|---:|---:|
| The independent selector says yes | $1/2$ | $4/3$ |
| More than 1,680 switches land left | $3.697\times10^{-15}$ | Almost 2 |

This uses the same background as research note 10 with a common selector added. The two proposals now have exactly the same maximum payout. The second trigger is less likely to fire by a factor of about 135 trillion.

For the inverse collision count $D=1/\sum_x p_x^2$, a fair split halves the squared contribution of each affected history. If the trigger covers fraction $u$ of the squared sum, the multiplier is $1/(1-u/2)$. On each switch the left side contributes $1/4$ and the right side $4(1/8)^2=1/16$. The normalised left weight is $4/5$. The actual trigger probability is the upper binomial tail with parameter $1/2$. Its share of the squared sum is the same tail with parameter $4/5$, within $6.19\times10^{-174}$ of one.

The rival gives extra importance to precisely those histories in which earlier opportunities were scarce. It respects ordinary continuity on every fixed finite tree, common independent backgrounds, and more draws on every record. It also respects a guaranteed rate against any **fixed** upper bound. This example shows why those facts alone cannot settle the question.

## 2. A bounded test of continuity

Retain the product domain and assumptions of research note 10. Finite comparisons are complete and transitive. Common independent factors can be appended or cancelled. Weak comparisons are closed under limits of probabilities on fixed finite trees, with impossible outcomes omitted. More equally likely histories are strictly preferred among uniform experiments. Given a common base, supplying at least as many interchangeable fresh draws on every record cannot make the arrangement worse.

Let $M$ be one uniform draw with a fixed finite number $m\ge2$ of outcomes. The base retains all trigger inputs. Fresh draws do nothing further. Include a selector $J_q$ that independently says yes with probability $q$. Write $G_q$ for that same selector with one $M$ on yes. Products retain both records. The test concerns interventions differing only in operation of the extra register. A controller with different recorded states, costs or consequences outside the register would require a separate comparison.

**Finite test.** Fix $m$ and any $q$ for which $G_q\succ J_q$. On a sequence of finite backgrounds $W_i$, let $E_i$ be events in the base records with physical probability tending to zero. Include $J_q$ under both placements. Eventually operating $M$ on the independent yes must strictly outrank operating it on $E_i$.

This says nothing about two equal probabilities or even two unequal probabilities bounded away from zero. It supplies no numerical rate of convergence. The benchmark may be arbitrarily weak, but it is fixed throughout the sequence.

### Why the background can be held fixed

Here is one way to justify the test if comparisons extend to independent streams. Suppose it fails. Pass to a subsequence on which the rare placement always ties or wins and $P(E_i)\le 2^{-i}$. Put all the selected $W_i$ in consecutive independent blocks of **one** process. Give it just one common independent selector. Compare the following uses of one extra register.

- Leave it dormant.
- Operate it once if the selector says yes.
- For plan $i$, operate it once if block $i$ meets $E_i$.

For each plan $i$, every other block is a common independent background. After its block the finite comparison persists at all later block horizons. Thus each plan $i$ ranks at least as high as the fixed selector plan, which strictly improves on dormancy. This step uses cancellation for ongoing independent backgrounds, or the corresponding finite comparisons with eventual agreement and strict preservation of the independent benchmark. Timing of an otherwise inert record must introduce no extra preference.

Yet the probability that **any** trigger from plan $j$ onward occurs is at most $\sum_{i\ge j}2^{-i}$. On almost every background history, all sufficiently late plans leave the register dormant. Moreover, for any yes-or-no question $Q$ about the entire realised record, including the register,

$$
|P_i(Q)-P_{\rm dormant}(Q)|\le P(E_i).
$$

Couple the plans by keeping the same background. Their answers can differ only when the draw occurs. The question “did it operate?” attains the bound. This applies to every event in the complete record, even if a different question is chosen for each plan.

**Additional premise.** On one fixed background, plans that add at most one draw of fixed finite capacity and almost surely become dormant along the sequence cannot all rank at least as high as one fixed, strictly beneficial independent use of the same register.

The construction proves that this premise implies the finite test. The probability bound gives a reason for it. It does not prove it. A ranking of whole laws can attach importance to their structure that persists when the probabilities of all questions about realised events converge uniformly. The inverse collision example does precisely that. Ordinary continuity for a vanishing *independent* draw leaves the correlated case open.

## 3. The rate theorem

At horizon $n$, let the common base determine how many fresh draws an offer supplies. The theorem concerns sequences of finite comparisons. The base may vary with $n$. A single continuing process observed at successive horizons is a special case. Suppose

$$
0\le K_n\le bn,\qquad P(K_n>\eta n)\longrightarrow0
\quad\text{for every }\eta>0,
$$

where $b$ is a fixed positive integer. The competitor guarantees at least $d_n=\lfloor an\rfloor$ draws for fixed $a>0$. Only the extra draws differ. All their triggers are retained and the draws have no downstream uses.

**Theorem.** Under the finite test, the guaranteed supply strictly wins at all sufficiently late horizons. It can concede any fixed number of extra draws and still win.

**Proof.** Suppose instead that the offer $K_n$ ties or wins along an infinite subsequence. Write $s_n=\lfloor an/2\rfloor$ and $T_n=\{K_n>s_n\}$. Its probability tends to zero. A supply of $s_n$ certain draws plus $bn$ draws on $T_n$ covers $K_n$ on every base record.

Let $C_j$ be the common base with $j$ extra draws on $T_n$ only. By the pointwise comparison and independent cancellation,

$$
C_{bn} M^{s_n}\succeq C_0 M^{d_n},
\qquad C_{bn}\succeq C_0 M^{d_n-s_n}.
$$

Choose an integer $k\ge2$ with $ka/2>b$. For all sufficiently large $n$ in the subsequence, $k(d_n-s_n)>bn$. There must be some $0\le j<bn$ with

$$
C_{j+1}^{\,k}\succ C_j^{\,k} M.
$$

Otherwise chaining the opposite weak comparisons gives $C_{bn}^k\preceq C_0^k M^{bn}$, contradicting $C_{bn}^k\succeq C_0^k M^{k(d_n-s_n)}$. Exponents denote independent copies. The index $j$ can depend on $n$.

Now choose **one** $q$ with

$$
J_q^k\prec G_q^k\prec J_q^k M.
$$

Such a $q$ exists. At zero the middle experiment ties the lower one. At one it strictly exceeds the upper one. The lower and upper experiments are strictly ordered everywhere by independent cancellation. If the middle never fell strictly between them, the interval would be covered by two disjoint nonempty closed sets, by continuity. Also $G_q\succ J_q$ since otherwise its $k$ copies could not be strictly better.

Combining the inequalities gives

$$
(C_{j+1}J_q)^k\succ(C_jG_q)^k,
\qquad C_{j+1}J_q\succ C_jG_q.
$$

The last implication follows by replacing independent copies one at a time if the opposite weak order held. On the common background $C_j$ with selector $J_q$, **one** extra draw on $T_n$ beats the same draw on the fixed independent trigger. The existing $j$ conditional draws are common. Their presence leaves $P(T_n)$ unchanged. This contradicts the finite test.

Any fixed concession leaves a smaller positive guaranteed rate eventually, so the proof still applies. ∎

### The converse

The finite test is also necessary for this general rate theorem on the stated product domain. Suppose a draw on $E_i$ ties or beats the fixed selector offer along a subsequence. As $G_q\succ J_q$, there exists a fixed integer $h$ with $G_q^h\succ J_q^h M$. To see this, vary an independent lottery continuously from certainty to $M$. At every point the strict preference survives attaching that same lottery to both sides. By continuity and compactness, it also survives advancing only the worse side a sufficiently small step, uniformly along the path. Partition into $h$ such steps. Replace one copy of $G_q$ by $J_q$ at each step while advancing the lottery. The final arrangement is strictly worse than the initial one.

For each $r$ choose a failed comparison with $P(E_i)\le 2^{-hr}$. Repeat it independently $n=hr$ times. The rare offer now strictly beats $r$ guaranteed draws on the same combined base. It supplies at most $n$ draws and has probability at most $n2^{-n}$ of supplying even one. This contradicts the rate theorem along those horizons. The finite test and the general rate comparison therefore have the same force under the other assumptions.

## 4. A lifetime can have infinite mean

If the total supply $K_\infty$ is finite with probability one, $P(K_n>\eta n)\le P(K_\infty>\eta n)\to0$. No uniform ceiling on $K_\infty$ is needed. Under the linear capacity bound, the theorem applies even to a machine that supplies one draw per tick up to a lifetime $\tau$ with $P(\tau\ge t)=1/t$ for $t=1,2,\ldots$.

Under lushness the additional bits for fair binary outputs in this example are $\sum_{t=1}^n 1/t$. They beat every fixed head start and lose to every sustained positive rate. This reconciles the result with the abrupt failure model of research note 3.

For a whole indefinite comparison, reserve one extra independent draw for the weak side. The guaranteed supply still wins at every sufficiently late horizon. If eventual weak agreement holds, it ranks at least as high as the augmented weak side. Independent cancellation makes the added draw a strict improvement on the latter. Thus the guaranteed supply wins strictly in the indefinite comparison as well.

### The exact boundary once lushness is accepted

For a base record $x$ of probability $p_x$, adjoining $K_n(x)$ uniform draws replaces it by $m^{K_n(x)}$ equally probable completions. Expanding the logarithms gives the exact entropy gain

$$
\Delta H_n=\sum_x p_x K_n(x)\log_2 m.
$$

Consequently **the offer eventually loses to every fixed positive guaranteed rate precisely when $\mathbb E K_n/n\to0$**. In one direction divide the gap by $n$. In the other, a positive upper limit supplies a smaller positive rate that loses along a subsequence. At one specified rate $a$, the exact gap in favour of the steady supply is $(\lfloor an\rfloor-\mathbb E K_n)\log_2 m$. At equal asymptotic rates the remainder matters.

Under the assumptions of §3, $\mathbb E K_n/n\le\eta+bP(K_n>\eta n)$ for every $\eta>0$. The right side has upper limit at most $\eta$, which can be arbitrarily small. This short proof is available inside the existing measure. Using that measure to select itself would be circular. Section 3 gives a separate proof before any measure is chosen.

### Why almost sure stopping alone fails

Draw a common firing date with $P(T=t)=2^{-t}$ for $t\ge1$. At time $t$, if the machine fires, it makes $2^{t+1}$ fresh fair binary draws and then stops forever. The common firing process is recorded under either option. Compare against one guaranteed draw per tick.

The machine fires exactly once with probability one. By horizon $n$ its extra Shannon breadth is nevertheless

$$
\sum_{t=1}^n 2^{-t}2^{t+1}=2n\quad\text{bits}.
$$

The steady supply delivers $n$ bits. The machine violates the capacity bound. A linear cap is sufficient and can be weakened in particular models. Without any control on growth, even lushness rejects the proposed extension. This is a mathematical example, with no claim that such a machine is physically realisable.

## 5. What the previous assumptions leave open

The example in §1 extends to arbitrarily rare triggers. Use $7r$ switches and trigger on more than $4r$ left results. The fraction of left results has mean $1/2$ under the physical law and $4/5$ under the normalised squared weights. Its variance under either law is at most $1/(28r)$. The threshold $4/7$ lies strictly between those means. Bounding the probability of a deviation by the variance divided by its squared size gives physical probability tending to zero and squared share tending to one. Thus the rare draw continues to beat the fair selector. Even putting the experiments in one fixed stream as in §2 preserves the reversal.

For example, extend the rival to indefinite comparisons by giving A weak priority when the lower limit of $\log_2 D_A(n)-\log_2 D_B(n)$ is nonnegative. This transitive, possibly incomplete order respects common independent backgrounds and eventual weak agreement. A single extra independent binary draw of probabilities $(1-\epsilon,\epsilon)$ changes the gap by a constant tending to zero. Hence the earlier continuity condition for independent additions holds. The fixed-background test still fails. Research note 10 gives the corresponding failure against a positive rate.

The independent benchmark must be allowed to be weak. A score $0.9H+0.1\log_2 D$ disagrees with lushness on its placement ties. Yet for one fair binary draw with physical chance $p$ its gain is at most $0.9p+0.1$, while the independent half-chance yields at least $0.45$. This rival passes the half-chance test for all sufficiently small $p$. The general proof chooses its benchmark once, after the rate and capacity are known.

## 6. Consequence for the uniqueness argument

Research note 10 proves that any strict preference between matched equal-chance placements forces a preference for $n$ draws on an exponentially unlikely event over a guaranteed $n/k$ draws along $n=kr$. Those exceptional supplies meet both hypotheses of §3 with $b=1$. The contradiction forces a tie. Under the uniform-history convention and the full finite domain of research note 7, those ties give the Shannon ordering and hence the same maximisers as lushness.

Conversely, under that ordering the single draw adds $P(E_i)\log_2 m$ bits, against $q\log_2 m$ for the independent selector. This verifies the test after deriving the order. No such increment was used to prove the rate theorem.

The additional ethical question now concerns a single opportunity of bounded size. All rare histories remain in the account. Every question about what actually happens changes in probability by a vanishing amount. **Can the location of that one opportunity still make it worth a fixed, independently deliverable improvement?** Rejecting this possibility closes the finite uniqueness argument under the stated assumptions. Neither causal asymmetry nor value uncertainty alone decides it.

The [verification script](verify.py) checks the one-draw example, the pointwise cover and both lifetime examples with exact fractions and integers. See the [results](checks.txt). The general implications are proved above.
