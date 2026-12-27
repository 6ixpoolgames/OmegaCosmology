# What if the customer can ask a second question?

*Omega Cosmology · research note 53 · 15 December 2026 · Book I §§5, 9 and 13 · supplement to [note 52](../Replacement-and-Reserve-r1/Replacement_and_reserve.md)*

**A laboratory can meet either order placed in advance and still be short one bit per specimen when the order can depend on its first answer.** The relevant capacity is determined by the most demanding admissible lines of enquiry at each deadline. One converter can serve all of them without being told in advance which enquiry will be made.

## An example for the manuscript

A first test returns one of two classes with equal probability. Tomorrow the breeder can order either of two follow-up tests. On a specimen of the matching class the test makes two further independent fair distinctions. Otherwise it returns a fixed blank. The report being ordered is the entire service in this experiment. The class is generated in the first round. There is no separate specimen record known to the customer against which a simulated answer must be checked.

The supplier has one fair draw per specimen each morning. Compare two contracts from that same starting position.

* **Book today.** Any fixed list of second tests matches half the specimens on average. The two mornings require one bit per specimen and then one more on average.
* **Book after the first result.** A breeder ordering the matching test uses two new bits on the second morning on every specimen. The supplier has only one. A single additional fair answer per specimen both suffices and is necessary.

In a batch of $n$ independent specimens with a fixed order, the number $K$ of matches has the binomial law with parameters $n,1/2$. Issue the first answers directly. Pool the next $n$ draws and buy $(2K-n)_+$ further answers. This is exactly optimal. The first and second cumulative input surprises are $n$ and $2n$, while the required output surprises are $n$ and $n+2K$. Conditional surprise cannot be negative or smaller than the difference of output and input surprises. Its expectation lower bounds the number of extra binary decisions. Thus the mean cost per specimen is at most $1/(2\sqrt n)$ by symmetry and the variance of $2K-n$. For one specimen the fixed order still needs half a call on average.

The test changes no probability of the first result. It changes which response is physically available after that result. A laboratory that must answer both kinds of customer needs to budget for the second contract. A laboratory reporting its actual production must use the policy that actually ran.

## The general result

Use a fixed finite calendar and finite alphabets. At date $t$ a requester issues an admissible command $u$ after observing the public history $h$ of previous commands and answers. The requested service has a known reply law $P_t(\cdot\mid h,u)$. The request may change all later menus and laws through the public history. A state that controls what can still be requested belongs in that history. A precommitment can restrict later choices.

The converter can draw on an independent finite source process $X$ as in note 52. It also receives a fresh private symbol with law $Q_t(\cdot\mid h,u)$ at the time of the request. Conditional on the public history and command this symbol is independent of previous private inputs, the passive source and outside switches. Either supply can be absent. The private symbol allows the supplier's productive capacity itself to depend on the requests. The observable reply is issued after the inputs for this date arrive.

As in note 52, deterministic routing, memory, tables and enough time are supplied. Each extra adjustable binary draw costs one operation. Require exact joint replies across $n$ parallel copies, independent conditional on the public past and current commands. Requesters may coordinate all their commands across copies using previous public results. They have no access to the private sources or converter state. Any private randomisation they use is independent of these sources. Conditioning on their random tapes reduces the proof to deterministic requesters.

For deadline $d$, put

$$
V_d=\max_\pi\ \mathbb E_\pi\sum_{t=1}^{d}
  \left[H(P_t(\cdot\mid h,u))-H(Q_t(\cdot\mid h,u))\right].
$$

The maximum is over admissible single-copy policies. For each current command add the current difference to the mean best remaining value after the reply, weighted by $P_t$. Take the largest result. This backwards calculation starts at zero beyond $d$. It prices actual available choices without averaging over imagined purposes. With no private supply $Q$ this is the largest joint answer entropy attainable by an admissible deterministic requester through $d$.

Let $C_n$ be the least worst-case expected number of outside calls over universal converters, taking an infimum if needed. One converter has to handle every requester as commands arrive. With $V_0=H(X^0)=0$,

$$
\boxed{\quad
\lim_{n\to\infty}\frac{C_n}{n}
=\max_{0\le d\le T}\{V_d-H(X^d)\}.\quad}
$$

The limit concerns the rate of outside purchases. The delivery law is exact at each finite $n$.

### Proof

**Necessity.** Fix a deadline and run a deterministic maximising policy independently on every copy. All commands are determined by earlier replies. Expand the entropy of the process chronologically. Through that date the passive inputs contribute $nH(X^d)$, the private symbols contribute the sum of their conditional entropies, and each outside call contributes at most one bit. The public replies require the sum of their conditional entropies. Subtracting gives the lower bound at this deadline. The contract includes the maximiser for every deadline.

**One implementation.** Use the interval construction in [note 52, §4](../Replacement-and-Reserve-r1/Replacement_and_reserve.md). Within each public history extend the private rows by the actual next source laws, including $Q$ for the commands just received. Subdivide the same total mass into the requested product law of outputs. Use the overlap lengths to choose the replies, retaining the private rows for the next date. Normalise within each public history. A likelihood for a command selected by the customer would multiply every row in that group by the same factor and cancels. The converter uses no future command and no knowledge of the customer's strategy.

For a fixed deterministic requester let $A_d$ be the cumulative surprise of the passive inputs plus the sum of the negative log probabilities of the private symbols at their actual commands. Let $B_d$ be the cumulative surprise of the public replies under their requested laws. These are causal products in order of delivery. The row mass before a reply is its previous joint mass times the actual private transition probability. Therefore the same overlap recursion as in note 52 bounds the expected calls by

$$
\mathbb E\max_{0\le d\le T}(B_d-A_d)+2T.
$$

The bound also follows by taking minus the log of the joint path mass, subtracting $A_d$ and observing that the remaining increment is the surprise of the converter's reply conditional on its private row. This avoids conditioning an earlier choice on a future input influenced by that choice.

**Uniformity over adaptive requests.** For a fixed deadline $d$, let $v_t(h)$ denote the backwards value for dates $t$ through $d$. At each date and copy form the random increment

$$
-\log_2 P_t(Y_t\mid h,u)+\log_2 Q_t(S_t\mid h,u)
  +v_{t+1}(h,u,Y_t)-v_t(h),
$$

where $S_t$ is the private symbol and $v_{d+1}=0$. Conditional on the public history and commands, the sum over copies has mean at most zero by the backwards inequality. Its conditional variance is bounded by a constant times $n$. Indeed the public reply vector has product law, as does the private symbol vector, and the variance of the difference is bounded by twice the sum of their variances. Independence between those two vectors is unnecessary. All positive transition probabilities and all date ranges belong to fixed finite tables.

Thus the expected positive part of each date's sum is $O(\sqrt n)$, uniformly in the commands. Add over dates. The values telescope and the initial sum is $nV_d$. The passive surprise has expected absolute deviation $O(\sqrt n)$ from $nH(X^d)$. Finally the maximum positive deviation over the fixed set of deadlines is bounded by the sum of their positive deviations. The expected calls are at most $n\max_d[V_d-H(X^d)]+O(\sqrt n)+2T$. This proves the result.

## Scope

The construction reproduces a controlled response law at a specified interface. A request can change what comes back, the next available requests and the fresh supply. A customer who can inspect a separate correlated world, test private machinery, impose unprovided computational deadlines or change an unobserved substrate expands the contract. The theorem makes no claim of physical equivalence in that larger world. For a complete ethical comparison include the requester, any physical lottery over commands, the implementation, and all other affected records exactly once.

[Checks](checks.txt) · [Code](verify.py). The example and small controlled trees are checked independently of the limiting argument.
