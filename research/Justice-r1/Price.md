# When does expansion beat every combination of restrictions?

*General result for [justice and the cost of securing cooperation](Justice.md)*

**The cheapest way to keep an agreement depends on which groups can leave together.** Those groups have overlapping claims on the same positions. The pattern of overlap determines how much extra production a restriction can save. To judge the restriction, compare that saving with the work it destroys across the rest of the field. One must test the restrictions together. Each may be wasteful on its own while a combination wins.

## 1. Inputs from a common present

There are finitely many participants and a finite family of nonempty groups $S$ that can leave. Group $S$ can secure $b_S$ units of divisible work on departure and share them freely. A stable agreement assigns nonnegative shares $x_i$ with $x(S)=\sum_{i\in S}x_i\ge b_S$. Use the same test for individual departures. These are conditions on a proposed agreement. The groups need never leave simultaneously.

* Joint capacity starts at $V$. Adding $a\ge0$ assignable units costs $wa$ in whole-history log lushness, with $w>0$. This is the **net** cost across the full distribution of histories after counting the added work.
* There are finitely many possible restrictions $j$, at least one. Applying amounts $d_j\ge0$ lowers the fallback claims to $b-Ld$, where $L_{Sj}\ge0$ records how much claim $S$ falls per unit of restriction $j$. The whole cost is $p\cdot d$, with $p_j\ge0$. These costs must follow from changes in the physical histories. A blocked unit that would never produce anything can cost zero.
* The joint capacity constraint is $\sum_i x_i\le V+a$. Apart from these effects the operating histories agree. The cost expression must include displacement elsewhere and any interactions between the controls must respect this linear specification. All comparisons below are among stable agreements.

The [three-town calculation](Justice.md) derives the production costs directly. For the general necessity result suppose the minimum expansion with no restrictions is available and all sufficiently small nonnegative combinations of restrictions are feasible together with the remaining expansion they require. The sufficiency bound also works for discrete controls when the indicated open agreement exists.

## 2. Which claims make the joint offer expensive?

Give the claims nonnegative weights $\lambda_S$ subject to $\sum_{S\ni i}\lambda_S\le1$ for every participant $i$. Write $\Lambda$ for this compact polytope. Adding the weighted demands never counts any person's share more than once. The [minimum total share calculation](../Deception-r1/FallbackClaims.md) gives

$$
T(b)=\min_{x\ge0,\ x(S)\ge b_S}\sum_i x_i
=\max_{\lambda\in\Lambda}\lambda\cdot b .
$$

The right side is the linear programming dual of the left. A sufficiently large allocation is feasible and the minimum is bounded below. Allowing weight less than one accommodates a missing individual claim. These weights express overlap in promises. Probabilities enter separately through the costs.

Assume $D=T(b)-V>0$. With $D\le0$ the original offer can already be made stable at zero intervention cost. Let $M$ be the set of all maximizing weights at $b$. For each $\lambda\in M$ the inequality $\sum_i x_i\ge\lambda\cdot b$ certifies the full shortfall $D$.

## 3. The criterion

**Pure expansion is optimal among all stable repairs if and only if one set of maximizing weights satisfies every cost inequality at once.** In symbols,

$$
\boxed{\exists\,\lambda\in M\quad
p_j\ \ge\ w\sum_S\lambda_S L_{Sj}\quad\text{for all }j.}
$$

**It strictly beats every repair with a nonzero restriction if and only if the inequalities can all be made strict for one such set of weights.**

The right side is the price of replacing the portion of the joint offer that one unit of restriction might save. The left side is the loss caused by exercising that control. A large reduction in a claim may save little when another group can still insist on the same work.

### Global bound

For any stable repair and any $\lambda\in M$,

$$
V+a\ge\lambda\cdot(b-Ld)=V+D-\lambda\cdot Ld.
$$

Multiply by $w$ and add the physical cost of the restrictions. This gives

$$
wa+p\cdot d-wD\ \ge\ (p-wL^\top\lambda)\cdot d .
$$

A single choice of weights meeting the test proves the stated advantage for every size and combination of restrictions. Strict inequalities even give a lower bound proportional to total restriction. This direction only needs the stated upper bound on relief from restrictions and lower bound on costs. It still works if some restrictions damage the joint plant as well.

### Why the test is necessary

For a chosen $d$ the least total cost is

$$
F(d)=p\cdot d+w\max\{0,T(b-Ld)-V\}.
$$

Take a nonnegative direction $h$ with $\sum_j h_j=1$. For sufficiently small $t>0$,

$$
F(th)-F(0)=t\max_{\lambda\in M}(p-wL^\top\lambda)\cdot h .
$$

This is exact near zero. The maximum defining $T$ uses finitely many vertices. Those below the maximum at zero have a positive gap and cannot catch up immediately. Also $D>0$, so expansion remains necessary for small $t$.

Define $C=\{p-wL^\top\lambda:\lambda\in M\}$. This is a compact convex set. If it misses the closed nonnegative orthant, strict separation gives a vector $h$ with $\max_{c\in C}c\cdot h<0$. Indeed the separating vector must have nonnegative coordinates or its infimum on the orthant would be unbounded below. Normalize it to sum to one. The corresponding small joint restriction wins.

If $C$ misses the **open** positive orthant, ordinary separation gives a nonzero $h\ge0$ with $\max_{c\in C}c\cdot h\le0$. The same argument gives a small restriction that ties or wins. This proves necessity for strict preference as well. The small feasible moves matter here. A single indivisible switch can skip over the entire region of improvement.

## 4. What the weights say in two different geometries

**The three towns.** Each pair has a claim of 24, each individual a claim of four, and the joint base is 32. Half weight on each pair certifies 36. The allocation $(12,12,12)$ attains it. The individual claims are slack and the three pair weights are uniquely fixed by counting each participant once. With cost $w=q/2$ per assignable unit and $p_e=r_e$ per bridge position, the inequalities are $r_e\ge q/4$. Here $q$ is the probability all three have work and $r_e$ the probability that just pair $e$ does. Cutting every bridge could also damage joint production. The global bound allows that additional loss. The [integer experiment](Justice.md) proves the converse directly by attaining both endpoints without needing fractional switches.

**Two overlapping claims.** Suppose AB and AC can each secure two, all other claims are zero, and $V=1$. Both demands can be met by giving A two. Any split of unit weight between the two demands certifies the same shortfall of one. Let $w=1$ and let two separate controls reduce the two claims one for one. The remaining expansion is

$$
\max(0,1-\min(d_1,d_2)).
$$

Either control used alone saves nothing. At a cost of $0.4$ per control unit, using one of each costs $0.8$ and saves one. At $0.5$ equal small cuts tie. At $0.6$ expansion strictly wins, certified by half weight on each demand. Checking only a single demand at a time would miss both the cheap combined intervention and the strict certificate.

## 5. More than three participants

For $n\ge3$, suppose every group missing exactly one participant can secure $b>0$ and the other claims are slack at the equal division $x_i=b/(n-1)$. Each share occurs in $n-1$ of the large-group claims. Equal weights $1/(n-1)$ certify $T=nb/(n-1)$. They are unique because every share is positive and the only tight groups omit one member each.

Suppose $V<T$, one additional assignable unit costs $\kappa>0$ net on a full shift, and restricting one such group's fallback by a unit costs exactly one trial when precisely that group has work and nothing otherwise. Each participant is independently ready with probability $0<u<1$. Assume the same small moves and no additional interactions as in §1. Then the condition for expansion becomes

$$
u^{n-1}(1-u)\ge\frac{\kappa u^n}{n-1}
\qquad\Longleftrightarrow\qquad
\boxed{u\le\frac{n-1}{n-1+\kappa}.}
$$

The three-town example has $\kappa=1/2$. The comparative result across $n$ holds for this family of departure claims and costs. It says nothing general about whether large groups are better. A restriction that disables many groups at once has a different column of $L$ and may cost much less than applying separate switches.

## 6. Boundaries

The test concerns the cost of obtaining a stable allocation from fixed opportunities. It does not establish how the authority to impose a rule arose, whether the participants will select it, or whether stability is worth its cost compared with going separate ways. If the agreement changes investment, the later plant and its claims must first be derived from those decisions. The [investment example](Investment.md) handles this explicitly.
