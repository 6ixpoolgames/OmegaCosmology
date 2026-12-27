# When a project makes its own prediction come true

*Companion to [the two workshops](Renewal.md) and [selection by return](Returns.md).*

**A project can tell us which equipment will be available because pursuing it helped make that equipment.** This mechanism can operate with no selection among projects. It gives a particularly sharp warning about the distinction between the value of pursuing an end and the value of revising it.

## The equipment

A workshop produces one of two kinds of casting. Its end $L_t$ determines which product it will finish even when the routes to the two products exchange. Either casting consumes the same stock and leaves a reusable mould of its own shape. At the end of the round this mould replaces a uniformly chosen member of a mixed store of $N$ moulds. Initially all are independently fair and independent of the end.

Before this replacement, a second machine commits to a product on the basis of the current workshop programme. A feed then draws a uniformly selected existing mould with type $T_t$, returning it to the store after use. The machine can supply eight extra independent fair trials if the casting line and mould fit. No mould can be inspected or sorted before the decision. The first workshop always completes its own job, even if the second machine cannot run.

The initial end is fair. Between rounds the owner of the project can revise it. For the first calculation take an independent probability $\nu$ of changing to the other product each round, $0<\nu<1/2$. There is no observation of the equipment that favours either choice. Keep the records of the initiatives, supply and routing draws in every comparison. Storage and output costs are equal and the extra trials are the only difference in whole log lushness.

## The correlation follows from use

Let $z_t=2\Pr(T_t=L_t)-1$, and write $r=1/N$. A random draw from tomorrow's stock selects today's new mould with probability $r$. In that case it matches today's end exactly. Otherwise it has the previous average agreement because replacement was uniform. A project change reverses the sign of the agreement. Thus

$$
z_1=0,\qquad z_{t+1}=(1-2\nu)[r+(1-r)z_t].
$$

The initial alignment is zero. The limiting error is

$$
\boxed{p_\infty=\Pr(T\ne L)=\frac{\nu}{2\nu+(1-2\nu)r}.}
$$

At $N=4$ and $\nu=1/74$ the error falls from one half to one twentieth. The current end predicts a mould it has never inspected. The information about the sampled type rises from zero to $1-h(1/20)$ bits. In the limit no original mould remains with positive probability. Every mould that carries the relationship was manufactured during the experiment.

For a general stationary sequence of fair ends independent of replacement, let $C(j)=2\Pr(L_t=L_{t-j})-1$. The age of a uniformly sampled surviving mould has the geometric distribution on $j=1,2,\ldots$ with parameter $r$. Hence

$$
z_\infty=\sum_{j\ge1}r(1-r)^{j-1}C(j).
$$

What matters is persistence over the ages of the equipment actually in use. Alternation can make the relationship negative. With a single surviving mould and strict alternation, the current end perfectly identifies the *opposite* mould. A regulator that can invert the prediction can exploit it.

## Two causal tests

**Exchange the stores.** Run two equally supplied workshops with independent project histories and identical rules. Give each second machine the other workshop's moulds, keeping the original programme as its only timely guide. The end process and the marginal law of the equipment at each site are unchanged. The expected fitting rate falls to one half. Returning each store restores the advantage. A link to the other programme or a direct inspection would change this result.

**Permit standardisation.** Let a common controller impose one product permanently on the two stages. The original proposals can still be recorded. With $r>0$ every mould eventually has the imposed shape. The limiting yield is eight, compared with 7.6 in the changing example. The fixed programme made the environment predictable while removing the need to learn a fresh answer.

This is why correlation alone cannot establish a case for plurality. [Selective return](Returns.md) can make a project reflect the world. Repeated production can make the world reflect a project. In [the two-workshop experiment](Renewal.md) the part of the world that demands renewed information changes independently of the programme. Standardising the projects cannot standardise that hidden condition.
