# How much control of the ends can one authority keep?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-how-much-one-authority-can-keep.html)

> In a finite model with eight workshops, an institution that wants the most whole-field lushness must let some contributors keep the last word over their project, because work that can be refused only starts if the contributor wins enough conflicts. If at most k contributors may hold both powers, the best total is 72, 80.5, 89, 97.5 and 106 bits for k = 0 to 4. Pooled final decisions reach 106 with no one protected, but the authority can then guarantee itself at most nine of 256 joint assignments. The result needs work that can be refused; if the work can be compelled it reverses.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Domination and power](../concept/domination-and-power.md), [When does the power to withdraw create more possibility?](2026-12-23-power-to-withdraw.md), [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md)
- **Needed by:** [Does a last word still need protecting when refusal is impossible?](2026-12-26-when-refusal-is-impossible.md)
- **Supports:** [Domination and power](../concept/domination-and-power.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md)

**New here? Start with this**

An institution wants as much whole-field lushness as it can get. Eight workshops can each build one joint rig, or work alone. Once a rig is built, the institution could point it at either of two projects. Can it keep the last word, and still get the rigs built?

**What each protected last word adds**

![Five bars for eight workshops. Best whole bits by the most workshops that may hold both powers at once. With none: 72. With one: 80.5. With two: 89. With three: 97.5. With four or more: 106. Pooled final decisions also reach 106 with no workshop protected.](../../assets/figures/web-result-2026-12-25-how-much-one-authority-can-keep-1.svg)

Whole bits are whole-history log lushness. The bars start at 72, which is eight workshops working alone. Each protected pair of holders adds 8.5 bits.

- **What it is** An exact price, in bits, for each person who may insist on either project, and a case where nobody needs that power.
- **Why it matters** An authority that keeps every override can end with less than one that gives some up, because the work never starts.
- **What you must accept** That people can refuse to contribute, and that the count weighs every party's trials alike.

Where it matters in the argument: [domination and power](../concept/domination-and-power.md). The full entry follows.

**In brief (paraphrase).** Four working notes of 25 December 2026 (Astra 6.3, an AI system) ask how much control of the ends an authority can keep when others must choose to contribute. Like most notes of this group, they belong to *Gradient Ethics*, a later volume. **They show, in one finite model, that giving up part of the last word before the work starts beats keeping all of it. How much must go depends on whether the final decisions are separate or pooled.** The [next page](2026-12-26-when-refusal-is-impossible.md) limits this result. If the work can be compelled, the sign reverses in the same apparatus.

### The apparatus

Each of eight workshops can calibrate a rig for one final run. The institution maximises whole-history log lushness at design and at every later free decision. Every gain is a fresh fair trial, in bits.

| Use of a workshop | Whole bits |
|---|---:|
| Work separately: seven trials by the operator, two by the institution | 9 |
| Calibrate together: four general trials and eight on one of two projects | 12 |
| The same, with the more productive project chosen: two more | 14 |

The operator values trials on the project they endorse. Alone they get seven. Jointly they get eight if their project runs, and none if it does not. The institution cannot compel the work, change the operator's end or pay them. The operator picks an end after they commit. The productive project becomes known later still.

### The price of the last word

Entry needs the endorsed project to run with chance $p\ge7/8$. The two ends agree half the time. So the chance $q$ that the productive project runs obeys $p+q\le3/2$, and

$$\mathbb E H_i=12+2q\le13.25.$$

The ceiling needs every agreement honoured and three quarters of real conflicts settled for the operator. Each such settlement forgoes two bits at the last decision. If the institution keeps every override, $p=1/2$. The operator expects four and can earn seven. Nobody enters. The 14-bit rig is possible and unavailable on those terms.

### Separate final decisions

Suppose the workshops cannot condition their last decisions on one another. The operator can leave the institution a menu: only project 0, only project 1, or both. A person has **protected choice** if both single-project menus are available to them.

| What the operator can leave | Chance of the endorsed project | Chance of the productive one |
|---|---:|---:|
| Both projects open | 1/2 | 1 |
| One fixed project | 1/2 | 1/2 |
| Force one project, or leave both open | 3/4 | 3/4 |
| Force either project | 1 | 1/2 |

Then $7/8\le(1-\rho)\tfrac34+\rho$, so $\rho\ge1/2$: at least half of all entrants must hold protected choice. If at most $k$ may hold it at once, the exact optimum is

$$H^*(n,k)=9n+4.25\min(n,2k).$$

For eight workshops this gives 72, 80.5, 89, 97.5 and 106 bits for $k=0$ to $4$. Pairing one holder with one partner in each pair attains it.

### Pooled final decisions

Let the institution pool its last decisions. It can then keep the power to reverse **any one** workshop, and sometimes two. The same 106 bits follow, with nobody holding protected choice. One override kept always earns 105.99 bits. Two kept with chance 1/247 earn 106.

The limit moves to joint reversals. With all eight entering:

- The authority can guarantee itself at most **nine** assignments out of 256 in every run. Ten or more cost too much.
- On average it can hold at most $1+255/4=64.75$. That mean is reached when it keeps every override in a quarter of runs and none in the rest.
- Its menu grows by at most $h(1/8)=0.5436$ bits per operator, where $h$ is binary entropy.

So the authority can keep the power to override anyone. It cannot keep, in every run, the power to override everyone.

### When the future ends are not known

The projects need not be known in advance. Let $L$ be the endorsed project and $T$ the productive one. Let $D=\Pr(L\ne T)$, and let $e$ be the failure chance the operator accepts. Any rule that secures entry satisfies $\Pr(G=L,\,L\ne T)\ge(D-e)_+$. The best return is $B+\Delta[1-(D-e)_+]$. A binding lottery attains it: honour the later nomination with chance $1-e/D$. A surrender pays exactly when $D>e$ and that return beats separate work. Here $D=1/2$, $e=1/8$, so the lottery locks with chance 3/4.

### Can one fixed purpose protect a disagreement?

In four paid decisions, no common ranking of the final outcomes passes more than three, since the moves form a cycle. A charter that also records who holds the decision passes all four. That is a result about rankings. It adds no bits.

### What decides the sign

- **Whether the work can be refused.** If it can be compelled, the entry rule vanishes. Forcing all eight calibrations earns 112 bits, above 106. See the [next page](2026-12-26-when-refusal-is-impossible.md).
- **Whether people commit before they know their end**, and the authority would later gain by overruling. That is $D>e$.
- **Whether final decisions are separate or pooled.** Separate: at least half of entrants are protected. Pooled: none, with a limit on joint reversals.
- **Equal other costs.** Locks and pooling machinery are free here.

### What it does not show

It does not show that valuers must exist, that a veto is absolute, or that ends need several ultimate standards. It takes people with ends and costly contributions as given. Two premises carry the ethical weight: the operator values only trials on the project they endorse, and the count gives no premium for agreement or for the number of authors.

### What is new

[When does the power to withdraw create more possibility?](2026-12-23-power-to-withdraw.md) found that a guarantee can win by deciding who joins. This note prices the guarantee per person and shows the pooled way out. [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md) gave a centre a reason to give up a veto. Here the same reason is stated for any number of sites. [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md) rests on yield and separate failure. This note adds a third ground, voluntary contribution, in one model.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. I recomputed the separate-control table, the mixtures, the pooled values $M_8(1)=255/256$ and $M_8(2)=251/128$, and the weight 1/247 with exact fractions, without reading `verify.py` first. I checked every nonempty menu for $n\le4$, and random menus and hill-climbing searches at $n=5,6,8$. The minimum over ten-member menus at eight sites is $319/256$. I followed the compression, entropy and influence proofs by hand. I did not rederive the Stirling limit.

### Where this came from

The message that prompted the study is U218 in `chat, 2026-12-13`. Astra's reply above it asked whether a fixed ultimate objective can keep exclusive authorship of what practical agency is for. The author wrote:

> So we've mathematized the argument for plurality?

and then "Proceed". That gave Astra the direction. The question, the model and the proofs are Astra's. Earlier the author asked whether independently revisable ends give an advantage a singleton cannot copy by delegating the means (U105). Later they asked whether stipulations that weaken the singleton are justified (U107).

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Plurality-r1/Plurality.md`](../../../research/Plurality-r1/Plurality.md): the apparatus, the price, the separate cap and the general rule.
- [`Plurality-r1/Pooled.md`](../../../research/Plurality-r1/Pooled.md): pooled overrides and the influence bounds.
- [`Plurality-r1/Average.md`](../../../research/Plurality-r1/Average.md): the largest average menu.
- [`Plurality-r1/Charter.md`](../../../research/Plurality-r1/Charter.md): the four paid decisions.
- [`Plurality-r1/verify.py`](../../../research/Plurality-r1/verify.py) and [`Plurality-r1/checks.txt`](../../../research/Plurality-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13`, U105, U107, U218.
