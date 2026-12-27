# Can selection discover when to build and what to listen to?

*Omega Cosmology · Research note 58 · 19 December 2026 · Book I §§8–10 and 12 · Book II §4*

**Yes. Starting with every instruction set to wait, a population can learn which signal to act on, when to build, when to stop and how far to pass on the capacity to build. Every fixed limit on depth eventually fails the replacement test.**

Two signals have very different consequences. Access to one allows the population to generate more than four times the extra breadth available to any rival that receives it too late. Access to the other lets it improve its own reproduction by giving up a small but strictly positive part of the greatest breadth attainable across the whole field.

[Derivations](Proofs.md) · [Verification code](verify.py) · [Recorded results](checks.txt) · [Previous result](../Generative-Ratchet-r1/Generative_ratchet.md) · [Physical source test](../Source-and-Selection-r1/Source_and_selection.md)

## 1. Remove the instructions

In [note 57](../Generative-Ratchet-r1/Generative_ratchet.md) we supplied a rule. Build as early as possible, subject to an inherited limit, then leave the final two rounds for production. The population evolved the limit. We also found a way for a rival to beat the resulting population by looking at live readings from the production line.

Two questions followed. Would the population find the timing rule for itself? If the same feedback were available to everyone, would any fixed depth still suffice?

Begin with sixteen founders on sixteen lines. Each founder is a workshop. It can turn the adjacent station into another workshop, which can build the next. Both pay a production cost during the conversion. **Depth** counts successive generations of workshops built on one line. All the stations already produce, even on empty lines. At handover every parent retires.

Each line gets a job lasting at least sixteen rounds. The length is drawn and announced at the start. The mean is 31 rounds. The same distribution applies every season. Rare long jobs occur from the beginning.

A workshop has two contacts. Each round a fair switch opens one of them. The workshop can wait, address the left contact or address the right. Addressing the open contact initiates a conversion. A missed attempt leaves the workshop working and its neighbour in ordinary production.

An inherited table supplies one instruction for each combination of job length, round, progress and permitted readings. **Every entry initially says wait.** A missing entry does too. On 2% of copies, overwrite one randomly chosen entry. The new instruction is wait half the time, left one quarter and right one quarter. No procedure tests whether an edit helped.

The apparatus gives the population a clock, memory, sensors, actuators and a way to copy instructions. It has to acquire the rule for using them. The more expensive version charges the population for every installed table entry, including blanks and upgrades to existing lines.

## 2. How pressure arises

Each station sends two equal pulses per round. A working workshop sends them to different ports half the time. An ordinary station does so once in sixteen. Each participant in a conversion does so once in sixty-four.

After production, two different pairs are sampled uniformly. The first charges the two ports. Each can store one unit. The second fires them. A port needs two units to start a successor. A protected line keeps the earlier charge. When there are more lines than protected places, allocate protection by lottery after production.

If the firing pair stays together, one successor starts. If it splits, an unprotected line leaves none and a protected one leaves either one or two. Let q be the chance the firing pair splits and w the chance the charging pair split given that the firing pair split.

Let x count excess requests per protected place. At the start x is zero. At any later load, a rule produces an expected number of starts
$$
m(x)=1+\frac{q(w-x)}{1+x}.
$$
It can replace itself on average while $w\ge x$. This is an absolute number of starts. Its share of a growing population could still fall.

The population can build more protected places. An installer inspects one randomly chosen protected line each season. When it produces two starts, the installer can spend the second on a unit of construction. The corresponding child is forgone. Once the equipment is paid for, the next such child occupies the new place. The work and energy stock are supplied.

Successful handovers therefore produce both new requests and some of the means to meet them. The population determines the shortage.

## 3. What the population learns

Every line records two facts. Which contact is open? How many pulse pairs have split so far?

First give the workshop the open contact in time to act. Delay its pulse readings until the job ends.

**The population recovers the two-round stopping rule.** For each fixed job length, the fraction of jobs that depart from the best schedule tends to zero. Each early conversion leaves enough productive rounds to repay the loss of work at the two stations. A conversion with only one productive round left cannot do so. No initial instruction said which rounds would pay.

We can test a much simpler piece of the acquired rule. Take the first round of a sixteen-round job. Ask each inherited table what it would do under **both** possible readings of the contact.

| How family sizes are assigned before copying | Limiting fraction correct on both readings |
|---|---:|
| Each parent's own successful starts | 100% |
| The same family sizes reassigned at random among the parents | 6.25% |

The shuffled control has the same errors and the same number of accepted children at the handover being shuffled. It removes the association between a rule and the number of descendants it earns. The future can then diverge.

The result holds with or without live pulse readings. It is also visible in what the ancestors of later lines actually did. With probability one, for every sufficiently large n, **every line alive at season 2n** has ancestors who encountered a sixteen-round job and carried the correct two-input response in more than 4% of the seasons since n.

These are long-time mathematical results. They provide no short waiting time for discovering the rule.

## 4. What the two signals are worth

Count all extra bits of history over the ordinary production of the same equipment. Each bit doubles the effective number of histories relative to that baseline. The following comparisons concern the leading growth of the **extra bits** over equal numbers of complete seasons.

| Evidence available in time to act | Result |
|---|---|
| Which contact is open | Selection reaches the largest attainable leading gain. |
| Open contact and earlier pulse counts | The population tolerates slightly greater demand. Its leading gain falls strictly below the maximum by less than two parts in 100 billion of that gain. |
| Earlier pulse counts, with the current open contact hidden | Even the best permitted controller earns less than 23.1% of the leading gain of the population with both signals. |

The signal identifying the open contact is useful because it changes which command works. A rival denied that signal can still choose when to attempt construction, use all prior pulse readings and learn from every previous attempt. It can succeed on at most half its attempts on average. A new independent setting arrives each round.

The pulse count has a different use. Suppose a sixteen-round job reaches its final round without a single split. There is no time left for a new workshop to produce. Ordinarily it would be wasteful to convert. But this line has almost no chance of supplying two successors. A split on firing risks leaving it with none. A conversion makes splits rarer. The loss of present production buys a better chance of leaving one successor.

**The population learns to make that last conversion on an exceptionally bad line and to abstain when the earlier count is sufficiently high.** More precisely, the conditional error on the zero-split case and on counts of at least forty tends to zero. The incidence of the first case is extremely small. If the population could ignore these readings it could still attain the maximum breadth. Selection favours using them.

The [whole-population calculation](Proofs.md) includes the descendants saved by this move, the storage those descendants can install, unused equipment and abandoned opportunities. A strictly positive loss remains. The numerical scale is specific to this job distribution and pulse law.

## 5. Why a finite rule can beat yesterday's threshold and fail tomorrow

The largest pressure a rule can tolerate when pulse readings arrive late is about 0.262521 excess requests per protected place. Access to the readings raises that threshold by between $8.1669\times10^{-15}$ and $8.1671\times10^{-15}$. That is enough for some finite rules to clear the old threshold.

Now let everybody use the readings. Give a rival any fixed depth limit d and any adaptive controller. Keep its decisions on every job except one sufficiently long assignment. On that assignment even perfect timing cannot make its first d workshops account for much of the production. Let successive builders continue instead. They can appreciably improve the chance of transmission even at the highest attainable pressure.

That single change gives a strict improvement. It works for every proposed finite cap. The remaining question was whether evolution could find the improved behaviour.

The key step in the [selection proof](Proofs.md) is an identity. Before copying errors, the change in average reproductive surplus at a fixed load is the variance of that surplus across parents divided by a positive quantity. Families that start more children transmit more copies of the behaviour that produced them. The changing load takes back some of this gain.

We can bound how fast pressure can fall. We can also bound from below the number of copies carrying any fixed finite set of useful instructions, however rare. If the population stayed below the best available pressure by a fixed margin, those copies would grow faster than the whole installation can expand. The two bounds force pressure to the best attainable threshold.

On one trajectory, some finite programme actually present exceeds replacement after paying for expansion. Eventually every programme restricted to that depth fails even before paying. A deeper programme present then exceeds replacement after costs. This repeats. For each fixed depth, every sufficiently late surviving ancestry actually exceeds it in a positive fraction of seasons. That fraction can be extremely small.

## 6. Conditions worth carrying forward

The proof uses an indefinitely supplied growing apparatus with a finite population at every date. Each fixed experiment can be approximated by finite equipment and stock to any specified accuracy. The typical job remains finite. A fixed maximum job size or fixed memory ceiling would cap the depth result.

As storage grows, each line gains a page of instructions for each new level of the addressing tree. One copying error then hits any particular important instruction less often. If instead an indispensable instruction has a fixed chance of being corrupted on every copy, exact convergence fails. The tiny advantage of live pulse readings is particularly fragile. A final independent resampling of one important entry with probability $2.2\times10^{-11}$ per copy already suffices to erase that advantage over the ideal threshold with delayed readings. Comparing two populations exposed to the same noise requires a separate calculation.

The literal table reserves 46,512 entries just to cover every key for a sixteen-round job. This construction gives no practical waiting time.

The comparison of the two signals assumes a particular physical source of pulse records. [Note 59](../Source-and-Selection-r1/Source_and_selection.md) gives three outcomes under the same reproductive process by changing what the receiver can put to work.

For prototeleology the result is that a persistence filter can select a conditional response to the world and repeatedly raise the depth required for replacement. The same experiment separates that response from the maximisation of lushness. The controller acts differently when a relevant fact changes. We have supplied the means to observe and act. The origin of those means, revision of ends, subjective wanting and ethical obligation remain separate questions.
