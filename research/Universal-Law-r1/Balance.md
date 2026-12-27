# A balance law for the whole field

*Omega Cosmology · Working theorem · 21 December 2026*

**A policy changes the growth of lushness by changing how much new distinction arises at the histories both policies reach, and by changing which histories are reached. The second contribution is signed. Its magnitude is bounded by how far the policies separate and how much the branches differ in later production. The balance holds at every depth.**

[Recursive profiles](../Futures-Within-Futures-r1/Futures_within_futures.md) · [Ethical extension](Overlap.md) · [Numerical checks](checks.txt) · [Code](verify.py)

## 1. The entire comparison in one equation

Take two physically available courses A and B from one present, with their real costs and policy restrictions. Fix a common end $T$ and nested finite records of complete distinguishable histories. Include action records and environmental effects where consequential. Ended branches can be padded deterministically. Use log base two.

At a history $h$, let $a=P_A(h)$ and $b=P_B(h)$. The local next-step laws are $p_h,q_h$. Write $H^A_h(T)$ for the entropy of all remaining history under A through $T$ given $h$, and similarly for B. Define

$$
o_h=\frac{2ab}{a+b},\qquad
\bar H_h(T)=\frac{aH^A_h(T)+bH^B_h(T)}{a+b}.
$$

Omit histories absent from both. On a history reached by only one policy use just its continuation in the average. A zero weight never requires a counterfactual policy on an inaccessible branch. The root has $o=1$. The weights are symmetric bookkeeping for two laws. They do not draw a coin to decide which policy happens, and no entropy of such a coin is counted.

Then the signed verdict is exactly

$$
\boxed{
\log_2\frac{L_A(T)}{L_B(T)}
=\sum_{\substack{|h|<T\\o_h>0}}o_h
\left[H(p_h)-H(q_h)
+\sum_i(p_{hi}-q_{hi})\bar H_{hi}(T)\right].
}
$$

Here $p_{hi}$ and $q_{hi}$ denote conditional probabilities of the next outcome $i$ at $h$. The first term counts the immediate change at that fork. The second multiplies each shift of access by what remains possible on the branch receiving or losing it. A branch closed forever under B enters through its full continuation under A at the point of separation. It is never charged again below that point.

**Proof.** Put $\delta_h=H^A_h-H^B_h$ where both exist, and take $o_h\delta_h=0$ on exclusive histories. Expanding the two conditional entropies gives

$$
o_h\delta_h=o_h\left[H(p_h)-H(q_h)+
\sum_i(p_{hi}-q_{hi})\bar H_{hi}\right]
+\sum_i o_{hi}\delta_{hi}.
$$

For each child this follows from $a_{hi}=a p_{hi}$ and $b_{hi}=b q_{hi}$ by collecting coefficients. In particular $o_{hi}=2ab p_{hi}q_{hi}/(a p_{hi}+b q_{hi})$. Sum over parents. All interior continuation differences cancel, and terminal remaining entropies are zero. This is an equality for finite changes, including entry or loss of support. Stopping at any intermediate cut leaves exactly the unresolved sum $\sum_h o_h\delta_h$ there.

If the policies differ at only one fork whose probability is $m$ in both laws and have identical descendants conditional on each child, the formula reduces to $m$ times the immediate entropy change plus $m$ times the shift in expected continuation entropy. An immediate loss wins precisely when the gain in further possibilities exceeds it.

## 2. Geometry of the rate

For one later interval $[u,u+1]$ let $r_h^A(u)=H^A_h(u+1)-H^A_h(u)$ at prefixes through depth $u$. At depth $u$ this is the local entropy $H(p_h)$. At earlier depths it is the expected rate further down. Use the same definitions for B. Set

$$
m_h=\frac{a+b}{2},\qquad s_h=\frac{a-b}{a+b},\qquad
g_h=\frac{a r_h^A+b r_h^B}{a+b}.
$$

The signed number $s_h$ identifies which policy more often reaches a prefix. The rate $g_h$ is the pooled forecast, with each policy evaluated under its own law. Both numbers at any parent equal the weighted mean of their child values under $m$. This follows by summing their numerators.

Cut the record at depth $d\le u$. A sum over $h$ at that cut uses each reached prefix once. Define

$$
D_d=\sum_{|h|=d}o_h(r_h^A-r_h^B),\qquad
O_d=\sum_{|h|=d}o_h,\qquad
F_d=\operatorname{Var}_{m}(g_h).
$$

$D_d$ tracks remaining differences inside the shared prefixes, $O_d$ is their total overlap, and $F_d$ measures how far their pooled growth forecasts have separated over the whole cut. The last variance includes exclusive prefixes. Then

$$
\boxed{\Delta r(u)=D_d+2\operatorname{Cov}_{m}(s_h,g_h)
=D_d+2\rho_d\sqrt{(1-O_d)F_d}.}
$$

$\rho_d$ is the ordinary correlation of $s$ and $g$ at the cut. Take the product term to be zero if either variance vanishes. At $d=u$ the first term compares immediate production on shared histories. At $d=0$ the entire difference still lies ahead. Each choice of cut gives the same total.

To prove it, expand one term,

$$
a r_h^A-b r_h^B=o_h(r_h^A-r_h^B)+(a-b)g_h .
$$

Sum and use $\sum m_hs_h=0$, $o_h=m_h(1-s_h^2)$ and $\sum m_h=1$. This also proves $0\le O_d\le1$. The bound $|\Delta r-D_d|\le2\sqrt{(1-O_d)F_d}$ follows by Cauchy–Schwarz.

**What the bound says.** If the conditional rates at a cut agree between policies on shared histories, steering alone cannot gain a rate $k>0$ unless $(1-O_d)F_d\ge k^2/4$. A gain also needs the correct sign and sufficient alignment. If the conditional rates themselves change, retain $D_d$. This is an upper bound on the effect of the actual comparison. The two factors need not be controllable independently.

## 3. Where the policy and the field align

On each edge $e:h\to hi$, let $\Delta_e s=s_{hi}-s_h$ and likewise for $g$. With $m_e=m_{hi}$, the two forecast identities give

$$
\begin{aligned}
1-O_d &=\sum_{e\ \mathrm{through}\ d}m_e(\Delta_e s)^2,\\
F_d &=\sum_{e\ \mathrm{through}\ d}m_e(\Delta_e g)^2,\\
\Delta r(u)-D_d&=2\sum_{e\ \mathrm{through}\ d}m_e\,\Delta_e s\,\Delta_e g .
\end{aligned}
$$

Expand the products at one fork. The child means equal the parent values, so the new cross term is the weighted change of $sg$. Summing cancels interior products, just as in the variance calculation. Also $2m_{hi}\Delta_e s=o_h(p_{hi}-q_{hi})$. Thus the last line is the rate version of the exact steering term in §1. The sign and the size both come from the same geometry.

This separates three questions. Does the policy change reach? Do the branches lead to different production? Does the change in reach favour the productive side? With the specified record, the answers enter as the lengths and the angle of two vectors with coordinates $\sqrt{m_e}\Delta_e s$ and $\sqrt{m_e}\Delta_e g$. Each edge appears exactly once.

**A sharp example.** A reaches left with probability $3/4$, B with $1/4$. Their immediate entropy is equal. Later, left supplies two fresh fair bits per round and right none. With otherwise matched consequences, $O=3/4$, $F=1$ and $\rho=1$. The exact gain is one bit per round. Swap the productive side and the gain becomes minus one. Give each side one bit and the gain vanishes even though the reach difference is unchanged. If the productive side alternates, the cumulative difference returns to zero every two rounds.

### Several dates at once

Use the same cut before all intervals of interest. Write $K_{uv}=\operatorname{Cov}_m(g_h(u),g_h(v))$. For any real coefficients $c_u$ on finitely many intervals,

$$
\left|\sum_u c_u(\Delta r(u)-D_d(u))\right|
\le 2\sqrt{(1-O_d)\,c^\top K c}.
$$

Apply the previous proof to the linear combination of forecasts. With all coefficients one this bounds accumulated steering over a window. In the alternating example the two forecasts have opposite deviations at every prefix. The bound for their sum is zero even though each individual bound is one bit. Treating each date as if the policy could independently redirect the initial fork overstates its power.

## 4. Scope of universality

The exact balance requires a common physical comparison and a joint account of the selected histories, including costs and lasting correlations. It assumes no free switching, independent replicas, maximiser, differentiability or uniform reference over policies. It applies to a given compatible nested quantum record. It neither selects a universal quantum history space nor combines incompatible records.

An early label can reveal which policy ran. If the two courses separate immediately, all of the later difference is assigned to that fork. This is valid accounting but may explain very little. The assignment to particular forks depends on the information available at each cut. The total is invariant under faithful regrouping. Only a physically justified intervention gives it causal meaning. At a coarse cut keep every unresolved distinction in the conditional remainder.

The signed log ratio through $T$ is the sum of the signed rates before $T$. A positive limiting rate beats any finite deficit. Equal limiting rates require the accumulated comparison. Each equation applies before taking any limit.

The covariance identity itself works for other conditional quantities. What is special here is that the chain rule makes the quantity being forecast the production of complete log lushness. This is a law of the measure across admissible comparisons. No tendency for nature to maximise that measure follows. [The overlap argument](Overlap.md) specifies a separate sufficient condition for a strict ethical ordering.
