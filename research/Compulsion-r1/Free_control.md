# What can a free override cost?

*Companion to [compulsion](Compulsion.md) and [the argument for plurality](../Plurality-r1/Plurality.md).*

**If the centre can always reproduce what a protected choice would have done at the same cost, keeping an additional option to overrule it cannot lower the best whole-history entropy.** Even a centre that must maximise afresh at every decision can do at least as well. Under a further condition it can ignore the actual endorsements altogether.

## 1. A larger menu

Consider a finite tree of complete recorded histories. At history $h$ a controller chooses a feasible law $p$ for the next record $x$. The record includes every new physical distinction being counted. Include any actual random selectors once. All information needed for subsequent choices and their costs is in the history. Continuations may be chosen separately after different records. Take finite menus for simplicity.

Suppose every move available with protection is still available with central discretion, including its effects on the rest of the field and its subsequent opportunities. The centre can read the necessary reports and implement the same actions on time. Nothing else changes merely because a veto exists.

Let $V(h)$ be the best remaining entropy in bits under central discretion. It is zero at the leaves. The chain rule gives

$$
V(h)=\max_p\left[H(p)+\sum_x p(x)V(hx)\right].
$$

Every protected policy is feasible in this recursion. More precisely, if it uses $p_h$ at each history, its shortfall from $V(\varnothing)$ is exactly

$$
\sum_{h\ \mathrm{nonterminal}}\Pr(h)
\left[V(h)-H(p_h)-\sum_x p_h(x)V(hx)\right].
$$

Expand the sum. Every continuation value cancels against its occurrence at the next step. The remaining entropy terms sum to the entropy of the complete history. Each bracket is nonnegative. Protection ties the optimum exactly when a protected policy can make every reached bracket zero.

In [the eight workshops](../Plurality-r1/Plurality.md), if all eight calibrations can be compelled without other changes, the centre selects the more productive project everywhere. That gives 112 additional bits against the voluntary optimum of 106. The participation constraint did the work. Compelling labour alone need not secure accurate testimony, knowledge of the means, or the ability to reproduce a local response.

## 2. When the actual endorsements can be ignored

Let $h$ now record the physical history, including earlier actions, **apart from** the endorsements. At each step a new endorsement $L$ is drawn and recorded with law $\mu_h$. The controller chooses $a$ and the next physical record has law $K_{h,a}$. Given $h$, the action menu and the kernels are the same for every endorsement history. In particular the present endorsement supplies no further evidence about an unknown physical condition affecting the result. An action and its cost remain feasible if the operator endorses a different project.

Allow a deterministic policy $\pi$ to use every endorsement so far. All other draws are included in the recorded process. Assume the centre can run the same policy on substitute endorsements at no extra cost.

**There exists a fixed table of substitute endorsements, one for each possible physical history, that earns at least as much whole-history entropy as $\pi$.** The actual endorsements are still generated and recorded. Their influence on the decisions can be disconnected.

For the proof draw an auxiliary table $u$ with independent entries $u_h\sim\mu_h$. For each *fixed* table run $\pi$ on the entries encountered along the physical path, ignoring the real endorsements. Call this policy $\pi^u$. Averaged over tables, the physical histories and actions have exactly their original law. At each new history the table supplies a fresh entry with the right distribution.

For both the original policy and each fixed table, the chain rule gives the whole score as

$$
\mathbb E\sum_{\text{steps}}\big[H(\mu_h)+H(K_{h,a})\big].
$$

The summand depends only on the physical history and action. Thus the average of the fixed tables' scores equals the original score. Some table does at least as well. No auxiliary lottery runs in the winning apparatus. The table can prescribe different endorsements after different discoveries. Freezing one realised sequence can fail when earlier actions change which discoveries occur.

If the entire endorsement tape $L$ is drawn independently of the other physical inputs and retained unchanged, its entries can even be correlated with each other. For the remaining records $X$, choose a tape $\ell$ maximising $H(X\mid L=\ell)$ among possible tapes. Feeding that tape to the controller while retaining the real one gives $H(L)+H(X\mid L=\ell)\ge H(L,X)$, provided the real tape has no other physical effect.

This equality uses complete records. If endorsements are erased from the account, their effect on a later action can supply observable variation that a fixed table loses. If the endorsement source itself is eliminated, its entropy has to be accounted for too. Reproduction of the score also leaves open whether the same projects run or the same people can change them.

## 3. Information and authority

Suppose a local report reveals which of two fittings will mate with an existing tool. A centre that ignores the report can lose production. A centre with full discretion can use it, fit the tool and still retain the power to refuse. The report has physical information, so the freezing argument no longer applies. The larger-menu argument still does.

The intervention that tests protection is to exercise the strongest physically available countermand after a revised local choice. A centre that always permits the revision in ordinary operation may still be able to reverse it. If preserving that ability changes the hardware, risks, resources or behaviour of others, the inclusion of menus must be proved again. That is where a strict advantage for protection can enter.
