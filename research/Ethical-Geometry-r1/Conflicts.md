# Which responses can be secured together?

*Companion to [The geometry of ethics](Geometry.md)*

**The cost of a conflict is the least work that must be given up to resolve it. With several conflicts, charge a shared sacrifice only once.** The exact calculation uses the minimal sets of requirements that cannot be met together.

## 1. From the history tree to a finite list of demands

Take finitely many complete plans. Use the common upper bound $U$ from [the main result](Geometry.md). At a node $h$ let $d_P(h)=P(h)\ell_P(h)$, including zero if the node is never visited. List the distinct possible positive amounts across the comparison as $0<a_1<\cdots<a_m$ and put $a_0=0$. Create one demand for each level.

* Demand $(h,j)$ asks for $d_P(h)<a_j$.
* Missing that demand costs $a_j-a_{j-1}$.

For a plan incurring $a_i$, exactly the first $i$ demands at that node are missed. Their costs add to $a_i$. Summing over all nodes gives exactly the whole shortfall $L(P)$. This construction handles changed branch probabilities. In simpler applications the demands can be identified directly as physical opportunities with fixed expected output. Either construction needs an additive accounting of what is missed.

Fix the arrangement. Call a group of demands a **minimal conflict** if no admissible plan satisfies all of them but each proper subset can be satisfied. A single impossible demand qualifies. Let $\mathcal C$ be this family, $w_j$ the cost of missing demand $j$, and $S$ a set of demands we permit ourselves to miss.

$$
\boxed{\min_P L(P)=
\min_{S:\ S\cap E\ne\varnothing\ \forall E\in\mathcal C}
\sum_{j\in S}w_j.}
$$

Every plan must miss at least one member of every conflict. Conversely, if $S$ meets every conflict, its complement must be feasible. Otherwise the complement would contain a minimal conflict missed by $S$. A plan satisfying the complement costs at most the sum on $S$. This proves both inequalities. The empty family of conflicts gives zero.

This is a weighted hitting set calculation. It does not promise a quick solution. Constructing all missed levels from a catalogue of laws already presupposes substantial knowledge. The predictive use comes when a physical or strategic constraint identifies a conflict **before** the feasible plans have been enumerated.

### Certificates without searching the entire menu

Assign nonnegative charges $\lambda_E$ to any proven conflicts, with $\sum_{E\ni j}\lambda_E\le w_j$ at every demand. Every plan loses at least $\sum_E\lambda_E$. A feasible plan meeting this bound proves optimality. Summing charges for all demands the plan misses counts every conflict at least once.

The bound can be strict. With three unit demands and every pair incompatible, putting one half on each pair certifies a loss of $1.5$. An indivisible plan must actually lose two. [The justice calculation](../Justice-r1/Price.md) has divisible claims and a separate exact dual. Overlaps matter in both cases.

## 2. A universal ordering for separately productive tasks

Fix a common list of binary requirements. Suppose the arrangements have equal baseline production and a satisfied requirement $j$ opens $w_j\ge0$ additional conditional bits. Their effects add. Which bundles can be satisfied stays fixed as the output weights change. Let $\mathcal F_I$ contain all bundles one plan of $I$ can satisfy, including subsets of what it achieves.

$$
\boxed{\forall w\ge0,\quad H_A^*(w)\ge H_B^*(w)
\quad\Longleftrightarrow\quad \mathcal F_B\subseteq\mathcal F_A.}
$$

Sufficiency follows by reproducing a best B bundle. For necessity take a bundle B can meet and A cannot. Give one unit to each of its members and zero elsewhere. B earns the entire amount. A loses at least one. Strictly positive tests suffice by giving the remaining demands sufficiently small weights. The same proof works for *guaranteed bundles* if production is explicitly based on guarantees. For realised work under opposition use [the guarantee theorem](Guarantees.md).

In particular, the **fewest separately valuable demands that can witness a reversal** is the size of the smallest minimal A conflict that B can satisfy. A smaller support cannot reverse the comparison because every B bundle on that support can be met by A. A smallest witness works by the construction above. If there is no such conflict, no weighting works.

Do not assume that every pricing of the levels in §1 is physically possible. Their actual prices came from the history tree. The equivalence in §2 is a separate statement about a family of devices whose additional work can be varied independently. A change to participation or the available equipment requires a new feasibility calculation.

## 3. There is no universal bound on the order of a conflict

Take $n$ possible calls for service. One will arrive after preparation. Each call needs a dedicated socket installed beforehand. One arrangement has $n-1$ usable sockets, the other can prepare all $n$. Both can meet any specified $n-1$ calls. Neither needs to serve two calls at once. They first differ on the full set because one installation must face every possible call.

If call $i$ occurs with probability $p_i$ and produces $B_i$ fresh trials when served, the final socket is worth exactly $\min_i p_iB_i$ bits. Install all the others first. A fixed cost above that amount reverses the sign. Comparison by pairs, or by any fixed maximum group size, will miss some such disagreements.

In fact **every finite pattern of minimal conflicts** can arise in this way. Start with any family of nonempty sets $E$ of calls, none containing another. For each $E$ provide a separate rack with $|E|-1$ connectors. Wiring call $i$ requires one connector in each rack for which $i\in E$. A wired set is possible precisely when it contains no whole $E$. Necessity is the connector count. For sufficiency allocate the connectors rack by rack. All wiring precedes the call and cannot be changed later. The calls draw on a common retained input. Only successful operation releases fresh trials. The devices need no preference about which callers they serve.

This proves a limit to simplification. A list of how much each route is worth on its own cannot in general determine what a collection of routes is worth. The obstruction is the same one exposed by [the hollow triangle](../Deception-r1/Triangle.md), here extended to arbitrary finite patterns of joint feasibility.
