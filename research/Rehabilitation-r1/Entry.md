# Who will be the first to trust the operator?

*Equilibrium selection in [the junction study](Rehabilitation.md)*

**The original permissions support another equilibrium. Every customer refuses.** If all later customers refuse, there is no future work to lose. The operator would divert on either opportunity if hired today. Refusing is then the best choice today as well. Even the strict incentives in the productive equilibrium do not settle how cooperation starts.

Here is a change to the equipment that removes that equilibrium. Its cost and scope matter.

## 1. A guarantee after refusal

Give every institution the same additional option. Before entry it may reserve 31 of the 54 positions already scheduled on the automatic line. If a customer declines a **full** job, those 31 positions can be assigned to the operator instead and the programme ends. The operator cannot trigger this payment by declining. The order is customer first, then operator, then temptation. There is no payment after a refusal on probation. Refusing ends the offer. No earlier actor can collude, change the default or transmit an additional signal.

The fallback runs privately without switching the customer's equipment. All 54 positions still produce their usual number of trials. This is a new power to redirect their use on refusal. It requires a binding commitment, and we first take the reservation itself to consume no trials.

Use the simple two-state rule from the main study. Every service earns a full offer next time. A full-job diversion earns probation. A probation diversion ends eligibility. Activate the guarantee on full-job refusals.

## 2. All sequentially rational responses lead to entry

Let $m_F,m_P$ be the infima of the operator's remaining work on starting fresh full and probation shifts, across histories, before the customer decides. No assumption of stationary acceptance is needed. The [upper bound](Bounds.md) of 33 survives. The largest payment on refusal is only 31 and ends the programme. In every offered job the operator prefers to accept once the customer has joined. Refusing then earns zero.

On a full shift the operator can always serve the low opportunity and divert the high one if hired. Therefore

$$
m_F\ge\min\{31,18+3m_F/8+m_P/8\}\ge\min\{31,18+3m_F/8\}.
$$

This gives $m_F\ge144/5$. On probation even this preliminary bound makes service on a low temptation strictly worthwhile. It costs two to give up that diversion and earns at least $m_F/2$ in continuation value. The customer thus gets at least a three-quarter chance of service and accepts strictly.

Consequently $m_P\ge2+m_F/2$ by choosing service on both opportunities. Substitution gives

$$
m_F\ge\min\{31,18.25+7m_F/16\}\quad\Longrightarrow\quad m_F\ge31 .
$$

Probation value is at most $2+\max(16,33/2)=18.5$, since diversion ends eligibility. On any accepted full job the operator now risks at least

$$
(31-18.5)/2=6.25>6 .
$$

The higher temptation still pays. Every full-job customer therefore accepts strictly. With refusals eliminated the first minimum no longer contains 31, so $m_F\ge292/9>32$. This in turn deters even the high temptation on probation. These arguments apply after every eligible history.

We recover the same strict productive responses and $256/9$ additional whole bits. **The guarantee is never paid.** A private fallback after a customer's refusal makes serving a different customer today credible.

## 3. Compare on equal terms

The guarantee cannot raise the $55/2$ upper bound for full-or-off policies. The operator's value still cannot exceed 33. A paid refusal produces zero additional whole work while granting the operator positive private work, preserving $H\le(15/18)V$. It also preserves the upper bound $459/16$ for the three sections. If an institution can decline the guarantee, its best attainable equilibrium value is unchanged.

The strict rule's advantage over the on/off ceiling is $256/9-55/2=17/18$ of a bit. If reserving the fallback consumes extra independent work at setup, the comparison survives a total charge below that margin even against an on/off institution paying nothing. If the charge changes what anyone can promise or earn, recalculate the incentives.

The original [zero-risk proof](Bounds.md) and [collateral threshold](Exposure.md) concern the initial menu with no independent private award on refusal. The extra power in this note changes that premise. The result is a sufficient means of obtaining entry, with no claim that 31 is the cheapest possible guarantee.
