# How much can reach safety before a loss?

*Companion to [Can a general agent outrun its own backup?](Live_archive.md)*

**A local signal can be too late even when every connection is wide enough.** In a cube of side ten, after two steps an exterior archive can know at most 784 of 1,000 fresh independent readings exactly. The remaining 216 are still beyond its reach. The builder can choose which of those readings to use.

## 1. Matched equipment, different places

Use a $p$-dimensional cubic array of side $s$. A clock step permits one move to an adjacent cell along a coordinate. An exterior station borders each face. Give the exterior another $s^p$ cells of memory, enough processing to duplicate the controller, and routes to all restart actuators after the interruption. Each boundary edge can transmit one bit per step. Even unlimited edge capacity will give the same optimum.

At time zero each site receives the independent fair reading $X_i$ of the [two-stage experiment](Live_archive.md). It commits locally to $A_i$ before the next observation or signal arrives. A match releases $B$ current trials. While the local controllers work, they can send anything out. An interruption at tick $t$ removes the susceptible controllers and all internal readable logs, messengers and relays before the restart. The last completed transmission at tick $t$ counts. The fittings stay where they are. They cannot be read, inspected or reset before the command. We allow ample time after the loss to distribute the surviving record and rebuild the operators. On uninterrupted runs the residents know their settings. A correct restart releases $C$ further trials at each site.

The failure domain is a premise. For example a scheduled change of equipment can clear all volatile memory inside an installation. A distributed failure can be specified by previously correlated local clocks with the schedule hidden from the operators. The model needs no simultaneous new signal sent from the centre. If a protected internal instrument can survive and read the settings, it belongs to the backup. The distance to safety then changes.

## 2. How many readings escape?

Number the coordinates from $1$ to $s$. The first exterior tick reachable from $i$ is

$$
\delta_i=\min_j\{i_j,s+1-i_j\}.
$$

Consequently $m_t=(s-2t)_+^p$ readings remain outside the past of every surviving receiver by tick $t$, where $z_+=\max(0,z)$. No coded transmission, prior cooperation, moving relay or faster exterior computation can depend on any of those readings. Each remains fair conditional on the complete exterior record. This is a causal statement in the specified lattice.

For attainment, send each reading straight to a nearest face. Resolve ties by a fixed order on faces. Moving toward that face keeps it nearest. The bits along each resulting line shift one place per step, so each successive reading uses a given edge one tick later than its predecessor. Every reading reaches the exterior at its earliest tick. This uses one bit per directed edge per tick, a shifting register, and a retained local setting. The routes and receiving times identify the sites in advance.

Thus the minimum expected number of mistaken reports about $X$ after loss at $t$ is **exactly $m_t/2$**. For perfect recovery of all readings the maximum success probability is $2^{-m_t}$. For separate jobs a missing site costs only its own contribution.

## 3. Optimisation with an unknown time of loss

Let $T$ be the tick of interruption, with $T=\infty$ for no interruption. Its law is independent of the readings and actions. Put $q_i=\Pr(T<\delta_i)$. The best possible whole-history loss relative to uninterrupted work is

$$
\boxed{L^*=\frac12\sum_i\min\{B,Cq_i\}.}
$$

Indeed let $e_i=\Pr(A_i\ne X_i)$. Conditional on a loss before $\delta_i$, any proposed restart $Y_i$ has probability $1/2$ of disagreeing with $X_i$. The original decision preceded that loss independently of the schedule. Thus the probability of a restart mismatch on such runs is at least $\max(0,1/2-e_i)$. The site's loss is at least

$$
B e_i+Cq_i\max(0,1/2-e_i).
$$

Minimising gives the displayed bound. At every site with $B>Cq_i$ install the responsive fitting and transmit the reading. Guess a fixed command if it has yet to arrive. With $B<Cq_i$ install a predetermined fitting and always start it correctly. Either works at equality. The same transmission scheme attains all the bounds at once, with no advance knowledge of the loss time.

If the loss happens with probability $\rho$ at a fixed tick $t$ and otherwise never, this reduces to

$$
\boxed{L^*=\tfrac12(s-2t)_+^p\min(B,\rho C).}
$$

Here $s=10$, $p=3$, $t=2$, $B=2$ and $C=4$ give the following two policies, each optimal for its own risk.

| Loss probability | Best treatment of 216 inner sites | Current bits lost | Expected restart bits lost |
|---:|---|---:|---:|
| $1/4$ | Adapt all | 0 | 108 |
| $3/4$ | Standardise all | 216 | 0 |

In the first case even free instantiation leaves a deficit. In the second the handover always succeeds. Protecting the entire route before work begins would restore up to 216 bits in that case. Protecting the existing standard settings afterwards would restore none of the work already forgone.

## 4. What scales and what does not

At fixed $p$ and $t$, the number of sites able to report is $s^p-(s-2t)_+^p$. Its fraction tends to zero as $s$ grows. At $t\ge\lceil s/2\rceil$ all can report. These are matched finite experiments with growing equipment. A large one-time burst cannot establish an indefinitely growing backlog in one finite mind.

Allow $b$ protected bits inside the previously unreachable region, including any protected device that already embodies future commands. Even granting arbitrary encoding across the region, the expected number of mistakes on its $m_t$ readings is at least $m_t h_2^{-1}(1-b/m_t)$ for $0\le b\le m_t$ and $m_t>0$. Condition on the exterior record and apply [the mask bound](Live_archive.md). A protected one-bit register at every affected site suffices to eliminate the deficit. Losing only one processor in a distributed installation is therefore a different comparison from losing every local route.

The same logic applies to other propagation rules through the actual set of events that can reach safety. The count and the exact shift construction are specific to this apparatus. A finite signal speed alone supplies neither a continuing stream of fresh local work nor the size of the region that can fail together.
