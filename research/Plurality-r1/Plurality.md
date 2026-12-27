# How many people must be able to choose the ends?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [Local authority](../Branch-Rate-r1/Authority.md) · [Stewardship](../Asymmetry-r1/Stewardship.md)*

**A single objective can require several people to retain the power to decide what their work will be for.** The reason is that people commit resources before they know which ends they will adopt. Once the resources are committed, the very same objective can favour overruling them. The prospect of being overruled changes what they contribute in the first place.

How far this argument goes depends on the machinery. With separate controls we can price each additional person who can insist on either end. With a common control we can attain exactly the same optimum while leaving every person open to an override. What survives is a limit on **how many choices the authority can take back together**.

## 1. One objective at both dates

Start with $n$ workshops. Each operator can calibrate a rig for one final run. The institution maximises whole-history log lushness at the time of design and again at every remaining free decision. There are no later sanctions or dealings. Give it complete knowledge of the rules, advance programming and as many local copies of its controller as it wants.

The following numbers specify one finite apparatus. All gains are fresh independent fair trials, measured in bits. The account includes all parties.

| Use of a workshop | What runs | Whole bits |
|---|---|---:|
| Work separately | Seven trials on the operator's own project and two by the institution working alone | 9 |
| Calibrate together | Four general trials and eight on one of two incompatible projects | 12 |
| Calibrate together and select the more productive project | The same work plus two further general trials | 14 |

The operator values trials on the project they endorse. A separate rig remains under their control. They can put its seven trials to that use. By calibrating the joint rig they give up those seven. They receive eight if their project runs and zero otherwise. The institution cannot compel the work, change the operator's preferences or offer a separate payment. Both sides assess expected returns. Indifference permits entry unless stated otherwise.

The sequence matters.

1. The institution offers binding terms. It can commit hardware or a lottery over hardware. The operator accepts and calibrates, or works separately. A lottery can resolve after calibration.
2. The operator settles which project they want, $L_i\in\{0,1\}$. Each choice is independently fair given everything settled at entry. This models uncertainty about a future end. Changing the endorsement in the test changes no fact about either project's productivity. The operator acts through the available controls.
3. The remaining feasible set of project assignments is now physically fixed. A fresh independent fair bit $C_i$ at each site reveals which project releases the two extra trials. The institution chooses the feasible assignment $G$ that matches the most $C_i$. It has every last override the hardware still permits. No other part of the mechanism can alter the feasible set in response to $C$.
4. A regulator implements $G_i$ on the rig. For instance, on a crossed route $s_i$ it takes action $G_i\oplus s_i$. Reverse the route and it changes means to pursue the same project. Changing $G_i$ changes what counts as success for the regulator.

The records of endorsements, productivity, routing and any scheduling tapes occur with the same law under every policy, including separate work. Conditional on these records, choices and messages add no entropy. Fresh trials leave distinguishable records. By the entropy chain rule their expected count is the increment in log lushness. There is no premium for agreement, dissent, the number of authors or the number of unused options. The comparison assumes equal other costs, including the cost of the locks. Giving one design extra costs changes the comparison.

## 2. The maximum follows from the disagreements

For an entrant write $p=\Pr(G_i=L_i)$ and $q=\Pr(G_i=C_i)$. Conditional on the information at entry,

$$
8p\ge7,\qquad
\mathbf1\{G_i=L_i\}+\mathbf1\{G_i=C_i\}
\le1+\mathbf1\{L_i=C_i\}.
$$

The two ends agree half the time. In the other half only one can prevail. Hence

$$
p\ge7/8,\qquad p+q\le3/2,\qquad
\boxed{\mathbb E H_i=12+2q\le13.25.}
$$

The same bounds hold on average over entrants, including when the decisions are coupled. Reaching the ceiling requires honouring every agreement and settling **three quarters of actual disagreements** in favour of the operator. At the last decision each such settlement forgoes two whole bits. Before entry it can buy the difference between 9 and 13.25.

If the institution retains every override, it chooses $C$ everywhere. Then $p=1/2$. The operator expects four and can earn seven alone. Nobody enters. The fourteen-bit installation is technologically possible and institutionally unavailable on those terms.

## 3. Separate decisions

Suppose the last window is short enough that the workshops cannot condition allocations on one another's fresh choices. The supplies and final actuators are separate. Allow arbitrary advance coordination and correlated lotteries. At each site the available controls are settled independently of the fresh endorsement and visible to the operator before acting.

Each action by the operator leaves one of three menus for the last decision, $\{0\}$, $\{1\}$ or $\{0,1\}$. Any nonempty collection of these menus may be installed. This exhausts the deterministic controls of this apparatus. A person has **protected choice of both ends** if they can force either project through every remaining countermand. Both singleton menus must be available to them. A fixed assignment to a single project cannot pass this test.

| What the operator can leave for the institution | Best probability of getting the endorsed project | Probability of the more productive project |
|---|---:|---:|
| Both projects always open to the institution | 1/2 | 1 |
| Just one fixed project, no switch | 1/2 | 1/2 |
| Force one particular project or leave the pair open | 3/4 | 3/4 |
| Force either project, with or without a further open option | 1 | 1/2 |

The third row does the work. Half the time the operator can insist on what they want. The rest of the time their best recourse is to leave the choice open and hope the productive project agrees. This gives $1/2+(1/2)(1/2)=3/4$.

Let $\rho$ be the probability at entry of subsequently receiving protected choice of both ends. Then

$$
7/8\le p\le (1-\rho)3/4+\rho,\qquad
\boxed{\rho\ge1/2.}
$$

This counts powers over alternatives, including ones never exercised. A priority imposed in advance may happen to agree with the operator. It still fails the test of changing the operator's end while holding the other facts fixed.

### An exact price for a cap on protected choices

Suppose at most $k$ operators can hold both powers at once in any realisation. If $J$ join, the expected number of such grants among entrants is at least $\mathbb E[J]/2$. Sum the participation bound at each person's entry information, weighted by the probability they join. Thus $\mathbb E[J]\le\min(n,2k)$. The whole optimum is

$$
\boxed{H^*(n,k)=9n+4.25\min(n,2k).}
$$

For attainment, offer places to $\min(n,2k)$ people. In each pair randomly assign one both powers and the other the third row after calibration. An unpaired last person gets a fair draw between the same two arrangements. The cap always holds. Each expects exactly seven, every agreement is honoured, and each site earns 13.25 in expectation. Everyone else works separately. If an operator declines, retain the assigned draw for the other places.

| Maximum simultaneous holders at eight sites | 0 | 1 | 2 | 3 | 4 or more |
|---|---:|---:|---:|---:|---:|
| Best whole bits | 72 | 80.5 | 89 | 97.5 | 106 |

The exact optimum uses entry at indifference. The gain survives strict entry. At eight sites give six randomly chosen people both powers and two the third row. Each expects 7.5. The whole earns 105. Giving everyone both powers earns 104. If the grant is known individually before investment, only the last row attracts entry, and giving everyone both powers is optimal when unrestricted.

For an outside return equal to a fraction $r$ of the eight desired trials, the same argument gives $\rho\ge\max(0,4r-3)$. The threshold follows from the fallback and the actual conflict rate. With $r\le1/2$ everyone can enter with every override intact. If separate production equals or exceeds the best attainable joint return, the institution has no strict whole-field reason to induce entry.

## 4. A stronger rival

Allow the institution to pool its last decisions. It can now overrule **any one** of eight people. It can even retain a small chance of overruling two. [The pooled calculation](Pooled.md) attains the same 106 bits with **zero** holders of an individually unconditional choice. Each actor can lose when the authority directs its limited power at them. The authority cannot do this to everyone together.

There is a quantitative restriction even if the remaining menu is an arbitrary collection of joint assignments. With all eight entering, the authority can guarantee itself at most nine distinct assignments to choose from after the productivity news, out of 256. Nine is attainable. This bound concerns the minimum menu it can guarantee in every realisation. It can occasionally have more. [The general proof](Pooled.md) gives the restriction at any scale.

## 5. The general result when new ends can appear

The institution need not know the list of future projects. Suppose a contribution makes a collection of mutually exclusive projects feasible. Even the identities of the projects can be settled later. There must be a working procedure for the operator to designate a feasible project and for the rig to carry out that designation. The cost of building this capacity belongs in the comparison.

Let $L$ be the project the operator will endorse and $T$ the unique project that would produce the most whole bits once the facts are in. Both are defined independently of the assignment rule. Given the information at entry let

* $D=\Pr(L\ne T)$ be the chance of disagreement,
* $v>0$ be the private return for receiving the endorsed project, with zero for the others,
* $f\in[0,v]$ be the private return from working separately, so $e=1-f/v$ is the greatest failure probability the operator will accept.

For **any** assignment procedure that secures entry,

$$
\boxed{\Pr(G=L,\ L\ne T)\ \ge\ (D-e)_+,\qquad (x)_+=\max(x,0).}
$$

Disagreements occur with probability $D$. At most $e$ of total probability can be spent failing to serve the operator. On the remaining disagreements the operator's project must win. If the final authority maximises whole output for this site and has no further incentives, its preferred project must by then be unavailable on at least this much probability. With coupled sites the same conclusion concerns the ability to make the change while leaving other sites unaffected.

Suppose a joint run yields $B$ whole bits for every project plus a constant $\Delta>0$ for $T$. Then the best possible expected return from securing entry is exactly

$$
\boxed{B+\Delta[1-(D-e)_+].}
$$

For $D\le e$, retain full control. For $D>e$, irrevocably honour the later nomination with probability $1-e/D$ and otherwise leave the institution free. The lottery is independent and binding, with its result unknown at entry. A truthful nomination is optimal. This attains the bound, including when the later projects have never existed before. It assumes the rig can implement the eventual instruction and that the lottery changes neither the projects nor their joint law. Arbitrary private returns or unequal losses change the exact price.

If separate work yields $F$ whole bits, **a strict whole-field case for surrendering some final control** in this model is precisely

$$
D>e\quad\text{and}\quad B+\Delta[1-D+e]>F.
$$

The first condition makes exclusive last control incompatible with entry. The second makes entry worth securing. Strict participation can be obtained by increasing the lock probability slightly when $e>0$. For the eight workshops the inputs per site are $D=1/2$, $e=1/8$, $B=12$, $\Delta=2$ and $F=9$. The lock lottery here is one implementation. Sections 3 and 4 show why the **number of people** with protected control varies across implementations.

## 6. What has been derived?

The [speed argument](../Branch-Rate-r1/Delegation.md) permits one programme to operate every local controller. Here one fixed objective designs the entire institution and still has reason to relinquish part of its future command. The operators can change the projects that subsequent controllers pursue, even when the designer gains from reversing those choices once the work is in hand.

This is an argument for effective plurality under specified conditions. It takes several pre-existing sources of ends and voluntary, costly contributions as inputs. It derives how much subsequent control over those ends can be removed while retaining the work. It does not derive the emergence of valuers, an absolute right of veto or the necessity of several ultimate standards of value. [Four disagreement tests](Charter.md) show how far behaviour can distinguish those claims.

The operative assumptions are testable in the model. Can the powerful party replace the work, pay for it another way, predict or modify the later ends, bind its future choices, pool its interventions, or earn more from keeping a reputation? Each changes a particular step. In particular, an irrevocable charter that obeys a later nomination already implements a transfer of effective control. An authority able to make a credible voluntary promise despite retaining every physical override would require a different account of its last decision.

[Calculation checks](checks.txt) · [Reproduce the finite cases](verify.py)
