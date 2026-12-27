# How far can a line of workshops get?

*Omega Cosmology · research note 30 · 14 December 2026*

**Seventeen stations in a row and sixteen rounds suffice.** Passing the ability to build down the line under fair commands beats every allowed policy stopping at two generations. It wins on joint history entropy, information carried to an imperfect receiver, information from one fixed measurement, and time in one specified finite test of continued operation. Each comparison has its own argument.

For every integer depth limit $d\ge0$ use $T=4d+8$ rounds and $M=T+1$ stations. The same policy works for every mark overlap $s<1$ and every positive allowance in the service experiment below. On a line, depth limits the distance from the founder. In [note 27](../Recursive-Production-r1/Recursive_production.md) a founder can reach many fresh sites without handing on the ability to build. That comparison answers the stronger objection about other uses of the founder.

## 1. A local rule

The leftmost station starts as a workshop of depth zero. All other stations already produce ordinary work. In each round every rightward link records one binary command, even where it can do nothing. If armed, a command of one lets a workshop convert the ordinary station immediately to its right. The new workshop operates from the following round and has its parent's depth plus one. Both participants pay for conversion in the round of the command. Workshop sites always form a prefix of the line, so only the last has a fresh neighbour.

Each station produces two binary readings per round. Record them as the first reading and whether the two disagree. This coding is invertible. The first reading is fair and the independent disagreement bit has probability

| Operating mode | Probability of disagreement |
|---|---:|
| Ordinary production | $p=1/16$ |
| Workshop production | $1/2$ |
| Either participant during conversion | $v=1/64$ |

Conditional on the modes and past, these production draws are fresh and independent. The full source word $X$ has $N=T(2M+M-1)$ positions for commands and readings. The programme and earlier records determine the remaining flags. Enabling a link and selecting its command bias precede that command. Policies may respond deterministically to earlier records and use any conditional command probabilities. For upper bounds we can grant access to all the past. The menu has no other fresh records, shortcuts, moving workshops, or direct control of production draws.

Use a finite driven device with the same prepared stations, time, connections, blank records and permitted controls in each comparison. A local implementation can sample the link commands, set the conversion flags using adjacent sites, produce readings with the indicated biases and update station status. Splitting adjacent operations into alternating edge sets takes a bounded number of stages per round. Status for the next round is held separately until the update. A fixed clock, drive and stored programme can be common to both choices. This construction spends hardware and prepared resources. It does not establish autonomous growth in an equilibrium bath.

Our policy arms all contacts with independent fair commands. Every source word has positive probability under this policy and under a policy leaving all contacts disabled with fair commands. The improvement concerns their probability laws. The raw count of possible words is identical.

## 2. One count and a ceiling on all competitors

The boundary moves one station with probability $1/2$ at every round, including the last. It cannot reach the far end earlier than round $T$. At the start of round $t$ the mean workshop count is $1+(t-1)/2$. Summing yields

$$
W=T+\frac{T(T-1)}4,\qquad K=T/2
$$

for expected workshop-rounds before paying for construction, and expected conversions. A programme of depth at most $d$ on every realised path can use only the first $d+1$ stations as workshops, for at most $T(d+1)$ workshop-rounds.

For a single binary score $f$ put

$$
g=f(1/2)-f(p),\qquad c=f(1/2)+f(p)-2f(v).
$$

Use a common reference number $B_f=T\{M[f(1/2)+f(p)]+(M-1)f(1/2)\}$. This is ordinary production everywhere plus fair commands. The founder is available to *both* policies. Subtracting the reference only simplifies the arithmetic.

For source entropy take $f=h_2$, binary Shannon entropy. The fair policy earns exactly $B_f+gW-cK$ by conditioning on the commands. For any capped rival, command and first-reading entropies are each at most one bit. Disagreement beyond the first $d+1$ stations has marginal probability at most $p$, and inside it at most $1/2$. Summing marginal entropies gives an upper bound even with adaptive controls. Giving the rival every allowed workshop from round one and waiving its construction costs therefore gives a ceiling $B_f+gT(d+1)$. The fair policy leads by at least

$$
D_f=g\big(W-T(d+1)\big)-cK.
$$

Whenever $g>0$ and $c\le3g$, the choice $T=4d+8$ gives $D_f\ge gT/4>0$. Section 5 checks these conditions for all the scores used here.

For $d=2$, $W=76$, $K=8$ and the ceiling grants 48 workshop-rounds. Of 800 recorded binary positions, the fair policy earns **661.2684 bits** of joint entropy. The ceiling is **651.5530 bits**. Even that allowance leaves a gap of **9.7154 bits**.

As a check, optimise the capped source directly. Let $V(t,k)$ be the best excess over the reference with $t$ rounds remaining and $k$ conversions so far. Start with $V(0,k)=0$. Define $a=g(k+1)+V(t-1,k)$ for waiting. At the limit take $V(t,k)=a$. Otherwise put $b=g(k+1)-c+V(t-1,k+1)$. Arming with bias $u$ gives $(1-u)a+ub+h_2(u)-1$ after subtracting the fair command allowance. Leaving the contact off earns $a$. Maximising yields

$$
V(t,k)=\max\{a,\log_2(2^a+2^b)-1\}.
$$

All irrelevant commands can stay fair. The past affects future production opportunities only through $t,k$, so conditioning on more records cannot improve the recurrence. The depth-two optimum including the reference is **646.2234 bits**. The simpler ceiling already proves the comparison.

## 3. Imperfect marks and a particular readout

Use [note 28](../Quantum-Generativity-r1/Quantum_generativity.md). The classical source is retained. Each position of value $j$ sends the pure mark $|\psi_j\rangle=\sqrt{s}|\bot\rangle+\sqrt{1-s}|j\rangle$ in an orthonormal three-state basis. The overlap amplitude is $0\le s\le1$. For bit probability $u$, the smaller eigenvalue on the two-mode span is

$$
z_s(u)=\frac{1-\sqrt{1-4(1-s^2)u(1-u)}}2 .
$$

The score $f_s(u)=h_2(z_s(u))$ gives the entropy of the average mark. The full conditional state is pure, so the [Holevo information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=48) equals the entropy of the joint average receiver state. The same marginal ceiling applies by subadditivity and monotonicity up to $u=1/2$.

For the lower bound let $C$ denote the command word, $R_C$ its marks and $R_Y$ the station marks. By [strong subadditivity](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=32),

$$
S(R_C R_Y)\ge S(R_C)+S(R_Y\mid R_C C)
             =S(R_C)+S(R_Y\mid C).
$$

Under the fair policy the commands are independent and, given $C$, so are the station outcomes with their specified modes. The right side is $B_f+gW-cK$ for $f=f_s$. The receiver need never be given the original command word. This proves a Holevo lead of at least $D_{f_s}$.

Now measure every mark in the displayed three-state basis on both sides. The measurement returns the correct label with probability $1-s$ and a blank otherwise. The set $J$ of answered positions is independent of $X$. The resulting mutual information is $\mathbb E_J H(X_J)$. It is at most $(1-s)\sum_i H(X_i)$ by subadditivity and at least $(1-s)H(X)$ by the chain rule, since conditioning on only the earlier answered positions can only increase conditional entropy. The lead for this specific readout is at least $(1-s)D_{h_2}$.

## 4. One finite test of persistence

Run a separate experiment after production. A selector draws one of the $N$ positions uniformly and independently. Its mark controls a response through the two modes of its span. The source keeps its record elsewhere. The pressure mechanism knows the selected position and its probability law, but cannot see the source word, any other marks or the actual preparation label before committing its basis and shares. Every selected position has the same threshold and the same remaining $\ell>0$ doublings. The selector is part of this physical test. No extra credit for its random draw is added to the production comparison.

By [note 29 §4](../Finite-Pressure-r1/Finite_pressure.md) the minimum mean service is

$$
\frac1N\sum_i f_{s,\ell}(u_i),\qquad
f_{s,\ell}(u)=\min\{h_2(z_s(u)),\ell z_s(u)\},
$$

where $u_i$ is the marginal probability of a one in position $i$. The function increases up to one half and is concave in $u$. For concavity, the mean for each fixed basis and assignment is linear in the density matrix, hence affine in $u$. Taking a minimum preserves concavity.

The same ceiling applies. For the fair policy use the exact fair marginal on command positions. For station positions concavity bounds the score of each marginal below by the average of the scores conditional on the commands. Thus the service lead is at least $D_{f_{s,\ell}}/N$ in pressure doublings. Correlations between positions have not been added to give a joint information measure. This average is valid because **one position is actually selected**.

For $d=2$ the guaranteed margins are

| Overlap $s$ | Carried information, bits | Fixed readout, bits | Mean extra service, one doubling available |
|---:|---:|---:|---:|
| 0 | 9.715399 | 9.715399 | 0.01000000 |
| 0.9 | 2.984928 | 0.971540 | 0.00080194 |
| 0.99 | 0.502515 | 0.097154 | 0.00007859 |

Entries are rounded lower bounds on the leads. At $s=1$ the marks are identical. No positive receiver margin holds uniformly as overlap tends to one. If the pressure mechanism learns the actual pure label first, it can end the response at once.

## 5. The uniform cost bound

Set $a=2\sqrt{p(1-p)}=\sqrt{15}/8<1/2$ and $x=\sqrt{1-s^2}$. Write $F(x)=h_2((1-\sqrt{1-x^2})/2)$. Then $f_s(p)=F(ax)$ and $f_s(1/2)=F(x)$. As in note 28, $F(0)=0$ and $F''(x)=(\operatorname{atanh}y-y)/(y^3\ln 2)\ge0$ on the interior, with $y=\sqrt{1-x^2}$. Hence $f_s(p)\le a f_s(1/2)$. Rationalising the square root also gives $z_s(p)\le a^2 z_s(1/2)$. Taking the minimum preserves the weaker factor $a$ for $f_{s,\ell}$. The source is the case $s=0$ of $f_s$.

For all these scores with $s<1$ and positive allowance, $g>0$ and $c/g\le(1+a)/(1-a)<3$. This proves all the strict comparisons, even for a short positive deadline.

## 6. What the example supplies

Only one frontier advances. The number of operating workshops grows linearly in expectation during expansion. The accumulated workshop-rounds grow quadratically across this family, as does the available record space. No fixed line grows forever. The locality restriction is consequential. A different menu of contacts, a new vulnerability or a different selection mechanism requires a new comparison.

The depth result needs neither exponential growth nor a diagnosis of wanting. The agreement with one persistence experiment supplies a constructive example. The reversal in note 29 still rules out inferring that agreement in general.

[verify.py](verify.py) uses the Python 3.10+ standard library. It enumerates the 65,536 possible paths of the moving boundary at sixteen rounds, solves the capped entropy recurrence, checks the service calculation directly from position marginals, and samples the overlap and deadline inequalities. See [checks.txt](checks.txt).
