# When making another generator creates a reason to yield

*Gradient Ethics · Study 18 · [The geometry of ethics](../Ethical-Geometry-r1/Geometry.md) · [Endogenous pressure](../Endogenous-Pressure-r1/Endogenous_pressure.md)*

**A single workshop can prosper by taking every opportunity it sees. It can finance a second workshop that makes both operators better off. Once both are working, no policy can sustain the pair indefinitely unless at least one sometimes forgoes an opportunity because the other is ready to use it.** In this example a costly truthful warning and voluntary restraint achieve the best physically available rate. Either operator can disobey.

There is no corresponding theorem for all generativity. Give each descendant an independent receiver, stock and supply. It can reproduce the original process without acquiring any new reason to consult its neighbour. The question is which part of doing more work produces the dependence.

## 1. Start with one working site

One workshop knows how to make working workshops, including its own replacement. There are two possible sites. At a renewal boundary an existing workshop can install the next generation at either or both sites. Each installation uses $m$ units of stored capacity and lasts one round. Either installation has the original construction ability. No external producer replaces a lost last workshop. All comparisons have the same starting site, stocks, potential second site and receiver.

During a round each active site independently finds usable material with probability $p$. Only its local operator sees this in time. A ready workshop can send a load to a common receiver at cost $d$. One load releases $B$ fresh units of usable capacity from an external supply. Two simultaneous loads spoil the batch. Both senders pay. There is no time to observe a load and withdraw the other. An unready site has no load to send.

Between learning readiness and committing loads, a station can send a mark heard at the other site for $s$ units. Silence is free. Allow a finite sequence of exchanges, including adaptive protocols. A mark is the only way fresh information can cross in time. The first opportunity to send can be scheduled in advance. No device can test the joint state without communication. Charge for marks sent even if they turn out to be useless. Grant the planners every prior history, common instructions, random tapes independent of the new readings and complete authority over both sites for the upper bounds.

Use $p=1/3$, $B=72$, $d=36$, $m=7$ and $s=1$. One unit can alternatively run one independent fair trial. The plant never creates energy from nothing. It unlocks a pre-existing flow under a specified operating condition. A separate reserve pays for installation, communication and loads until the next receipt. [The stock calculation](Renewal.md) accounts for failure, consumption and the distinction between production and lushness.

## 2. What changes when the second site opens?

The solo workshop has no interference. Its best net production per round is

$$
p(B-d)-m=12-7=5.
$$

Each success after expenses adds 29 to its store if it reinvests everything. A finite run of successes can therefore finance expansion and a working reserve. No one has yet had to yield to another producer.

For two sites freeze the past and every independent scheduling or random tape for this round. Test the resulting rule in all four fresh readiness configurations. Say that a site **yields** if it would send when it alone was ready and would hold back, still ready, when the other was also ready. Its own opportunity and the earlier information stay fixed. A permanent prohibition on one site's sending does not qualify.

If neither ever yields, the senders scheduled in the two single-ready cases must also send in the double-ready case. Consider the number of single-ready cases served.

| Single-ready cases served | Best receipt less load costs before installation and messages |
|---:|---:|
| 0 | At most $36/9=4$ from the double-ready case |
| 1 | At most $36(2/9+1/9)=12$ |
| 2 | At most $36(4/9)-72/9=8$ |

Thus the very best rule with no yielding loses **two units per round** after installing two workshops. A central owner can do this well by using just one site while maintaining the other. Past-dependent priority, rotation, prior lottery and arbitrary common planning cannot beat the bound. We have even allowed access to the joint state in deciding what to do, provided no one yields.

If a site yields, at most one batch can succeed in each nonempty case. The gross ceiling after load costs is $36(1-4/9)=20$. At least one mark must be possible. Along the path of silence take the first point at which any station would send a mark for some local state. No previous mark has been possible for any input. That local state has probability at least $1/3$. Hence the expected charge is at least $1/3$ even for an interactive protocol. The net ceiling is

$$
20-\tfrac13-14=\boxed{17/3}.
$$

This bound is attained. The first workshop sends a mark exactly when ready, then sends its load. The second sends its own load when ready and no mark arrived. Empty cases remain empty. Every other case produces one success.

## 3. Exactly how much restraint is necessary?

Let $y$ be the fraction in expectation of two-site rounds using a rule with a yielding response, averaged over pasts and the tapes fixed before the fresh readings. Each such round actually exercises that response with probability $1/9$. Let $w$ be the mean surplus per two-site round after renewal and before any outside subsidy. Then

$$
\boxed{w\le -2+\frac{23}{3}y.}
$$

The line is attainable in the funded comparison by alternating the two extremal rules. At zero surplus at least $6/23$ of the rules must contain a yielding response. On at least $2/69$ of all rounds in expectation a ready sender must actually stand down for its counterpart. Positive surplus requires strictly more. To beat the best solo rate of five requires $y>21/23$. These bounds allow obedience, voluntary choice or a central interlock. They govern the consequential behaviour.

During sustained operation the same lower bound applies to long-run frequencies on surviving paths with probability one. A finite founding stock cannot cover a permanent deficit. [The proof](Renewal.md) also covers policies that fall back to one site, feed the pair from solo operations or die out. No claim about every single realised sequence is needed.

## 4. Why would anyone do it voluntarily?

Consider two operators who care only about their own expected net units on the current contract. Each pays its own installation and load costs and receives its own successful batch. Give the first the opportunity to signal and the second the opportunity to respond. A mark carries no legal force. Either can send a load regardless of the message. The sender can lie. Both know the use of the signal in the candidate equilibrium.

* A ready second operator who sees a mark expects a collision from sending. Sending pays $-36$, yielding pays zero. After silence sending earns $36$.
* A ready first operator who marks and sends earns $35$ after the mark and load costs. Sending without the mark earns $72(2/3)-36=12$ in expectation. Withholding earns at most zero.
* An unready first operator gains nothing by making the other stand down. A false mark costs one. Silence earns zero.

Each action is a strict best response at the information sets reached. There is no reward for truth, a rule of priority imposed by the receiver, or threat of later retaliation. The warning protects the sender's own load. The second participant protects its own stock by respecting it. With no credible messages both ready operators would want to send even against an opponent who always sends when ready.

The first operator's mean after renewal is $12-7-1/3=14/3$. The second earns $8-7=1$. The first can stay alone for five, so **the physical improvement does not by itself induce expansion**. If a new operator can buy access to the newly manufactured site in a spot exchange, any fee strictly between $1/3$ and $1$ makes both better off. For example $2/3$ gives $16/3$ and $1/3$ against five and zero. The access fee transfers stock and creates no extra trials. The private example assumes an idle potential operator with working capital and an excludable installation. The founder can instead finance and own both sites. The physical result requires neither a market nor a second owner.

There is also a pooling equilibrium. If messages are ignored, nobody pays to send one. If neither type ever sends a mark, beliefs following an unexpected mark can sustain that response. With no agreement on how the channel will be used, the expansion can fail to attract an entrant. [A selection calculation](Selection.md) shows when the profitable convention develops from any initial pair of rules and when it can fail to develop. The one-round private incentives and the long-run physical stock claim are separate results.

## 5. When does growth pay?

Let $G=p(B-d)$ and $T=(2p-p^2)(B-d)-ps$. For $0<p\le1/2$, $B>d$ and $d\ge B(1-2p)$, the best no-yield output before installation is $G$. Indeed serving both single-ready cases forces both to send together, giving $2p[B(1-p)-d]\le G$. The yield ceiling $T$ follows from the first-mark bound and is attained by the priority rule.

The strict interval

$$
\boxed{G/2<m<\min\{G,T-G\}}
$$

makes the solo site viable, the unresponsive pair unsustainable and the responsive pair strictly more productive than staying alone. It is nonempty if $s<(1/2-p)(B-d)$. For the voluntary example also require $s<pB$ so marking is worthwhile and $B(1-p)>d$ for the stated no-message incentives.

Vary only the batch size around the example.

| Question | Strict threshold |
|---|---:|
| Can one working site earn a surplus? | $B>57$ |
| Can the responsive pair earn a surplus? | $B>309/5=61.8$ |
| Can expansion beat solo work and fund a mutually profitable entry fee? | $B>69$ |
| Can a common owner maintain two installations with positive surplus while using just one? | $B>78$ |

Thus **$69<B<78$** is an open interval of profitable expansion followed by dependence on restraint. Above it the strict necessity for simple replacement can disappear. A higher rate can still require the response. The whole-field verdict includes every opportunity displaced to build the receiver, change the signal path or find a better use of the sites.

## 6. What has been derived?

The founder makes a second source of activity. That opens work in circumstances the founder could not use and creates an opposing claim in circumstances it previously controlled alone. The mechanism uses a receiver with finite capacity. The competition is latent at the original present. The founder creates the second actual user. Removing the second site removes both the conflict and the extra production. A second independent receiver, free observation of readiness, cheap capture of both loads or lower renewal costs can change the result.

This is a limited structural origin for an ethical relation. Preserving a strictly higher rate requires conduct responsive to another's opportunity. Under independent control it can make truthful notice and voluntary restraint profitable. Under common ownership the same geometry can be implemented by an automatic controller. The calculation does not force equal shares, an unconditional right to control the receiver, a moral motive, or universal cooperation. A need for restraint and the origin of an institution that supplies it remain distinguishable.

The resource competition in [note 56](../Endogenous-Pressure-r1/Endogenous_pressure.md) made deeper construction necessary. Here another producer changes which responses can sustain the enlarged system. Simultaneous transmission games already have a substantial literature, including [Altman, El Azouzi and Jiménez on slotted Aloha](https://www-sop.inria.fr/members/Eitan.Altman/PAPERS/aloha1.pdf). The comparison here adds the founder's option, renewal accounting, a lower bound on causal restraint and the separation of private incentives from whole-history production. No priority claim is made.

[Stock, survival and history entropy](Renewal.md) · [Rényi orders](Renyi.md) · [Checks](checks.txt) · [Code](verify.py)
