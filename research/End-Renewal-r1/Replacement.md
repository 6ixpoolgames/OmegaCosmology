# What has to survive replacement?

*Companion to [the two workshops](Renewal.md), [the last bearer and the last route](../Last-Route-r1/Last_route.md) and [quantum access](../Quantum-Omega-r2/Merging.md).*

**We can replace a workshop with one that has exactly the old distribution of projects, preserve even the distribution of the pair, and lose the knowledge the two had acquired together.** We can also preserve that particular knowledge with a one-bit record. Neither experiment settles whether the original individual continues.

## 1. A replacement from the same present

Take the mature independent workshops with $\delta=1/34$. Their product choices $L_1,L_2$ are jointly uniform. The bit $P=1\oplus L_1\oplus L_2$ predicts the hidden coupling $R$ with error $c=1/10$. The error $R\oplus P$ is independent of the pair. The pair carries $1-h(1/10)=0.531004\ldots$ bits about $R$. Each member alone carries none.

At the next commitment compare retaining both settings with replacing the second. Keep the actual coupling and the first setting. Give the substitute the best use of every timely surviving record $Z$, including the first setting. First assume $Z$ comes only from the pair and independent ancillary randomness. In particular there is no separate timely evidence about $R$ from a maintenance log, a witness or a fresh inspection.

Let $d$ be the smallest possible probability of estimating the old $P$ incorrectly from $Z$. Either estimate can be installed by choosing the second setting. Since the original error is independent, the least probability of failing to cover both shafts is

$$
c_{\rm new}=c(1-d)+(1-c)d=c+(1-2c)d.
$$

A repeated reading misses the required connection half the time. With eight fresh trials per fit the first-round loss in expected trials is exactly

$$
\boxed{4(1-2c)d=3.2d.}
$$

| Timely evidence | Best chance of a fit |
|---|---:|
| Both old settings | 95% |
| First setting alone | 75% |
| First setting and a fresh independent second setting with the correct marginal distribution | 75% |
| First setting and a record of whether the two old settings agreed | 95% |

In the third row the new pair is again uniform over all four possibilities. What changed is its relation to the same external machinery. In the last row the missing setting can be reconstructed exactly. Since $P$ is fair even given $L_1$, zero loss requires a classical backup $W$ with $H(W\mid L_1)\ge I(P;W\mid L_1)=1$ bit under the assumed sources. The agreement record attains it. A backup of a single setting also works if the other survives. A surviving outside record of the equipment can change the answer.

## 2. Which part of the loss is irreversible?

Let both cases use the original independent renewal rule from this point forward. The initial difference in collision probabilities is multiplied by $12/17$ each round. If only the first setting survives, the cumulative expected trial deficit after $N$ rounds is

$$
\frac{136}{25}\big[1-(12/17)^N\big].
$$

The lost trials had deadlines. The ability to earn future trials recovers. The deficit tends to 5.44 bits under the common background accounting of [Study 12](Renewal.md), with zero limiting rate deficit. This assumes the same other records and costs, with the old setting rendered inaccessible to the controller rather than deleting its history from the account.

Give both sides optimal subsequent control instead. Begin at the same mature hand as above, with the available evidence specified in the table. The next informative shaft comparison arrives with probability one half each round and resets both estimates. Between such observations drift multiplies a difference in prediction accuracy by $16/17$. The deficit therefore contracts by $8/17$ per round and sums to $1.6/(1-8/17)=136/45$ bits in the limit. Both comparisons distinguish a closed opportunity from permanent inability to perform the function.

## 3. The quantum version of the first decision

Suppose the surviving evidence about the fair configuration $R$ consists of an accessible quantum register in conditional states $\rho_0,\rho_1$. Include any surviving classical evidence as labelled orthogonal sectors. Give the receiver all measurements on these registers before commitment. Put $D=\tfrac12\|\rho_0-\rho_1\|_1$. The best probability of identifying $R$ is $(1+D)/2$ by the [Holevo–Helstrom theorem](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.3.pdf). Indeed the best binary decision projects onto the positive part of $\rho_0-\rho_1$. Thus the greatest expected number of trials is

$$
8\left[\frac{1+D}{2}+\frac12\frac{1-D}{2}\right]=6+2D.
$$

The mature classical pair gives $D=0.8$ and one setting alone gives $D=0$. This is a test of a particular physical ability. The quantum expression prices the trial bank alone. A whole-field comparison must also count any measurement records, other uses of the states, and implementation costs. A local deadline may rule out the optimal joint measurement.

For this single known question, saving the outcome of its optimal measurement suffices for the same expected performance. A richer comparison asks which *later* questions the original could still have answered, including incompatible ones. [No-cloning](https://www.nature.com/articles/299802a0) limits universal exact copying of unknown quantum states. [Quantum teleportation](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/quantum-teleportation) illustrates that a suitable transfer can preserve correlations without leaving a second copy. Neither result establishes that a human cognitive capacity requires a particular coherent quantum state or that a transfer preserves personal identity.

The ethical question concerns the particular continuations at risk. An inaccessible microscopic distinction carries that argument only if it changes something that can follow. The old trajectory, the work it can do, and the possibility of growing another source of that work require separate tests.
