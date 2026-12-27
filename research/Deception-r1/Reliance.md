# When does it pay to make another party reliable?

*Gradient Ethics · Study 2 · 25 December 2026 · Developed with Sol*

**Two parties can gain access to work that neither checking every instruction nor simply believing the sender makes worthwhile.** Give the sender a limited stock of trips on its preferred route and a productive use for a small part of the equipment when a job succeeds. The recipient chooses to give up some of its output. The sender then chooses where to use each trip. Neither has to value honesty, remember a betrayal or expect another contract.

[Trust after an error](Trust.md) · [Limits of delegation](Assignment.md) · [Alternative arrangements](Delegation.md) · [Checks](reliance-checks.txt) · [Code](verify_reliance.py)

## 1. Start with a reason to mislead

There are 32 jobs in one batch. For each job a fresh fair bit says which of two sites has power. Only the sender can read that bit in time without displacing other work. The recipient owns the crew. Its independent reader can find the answer before departure by giving up eight other trials. Each job must be routed before the next condition is seen. No production results reach either party until the batch ends, when the conditions and results become public. The crew can instead decline the batch before it starts.

All trial counts below refer to fresh independent fair results, conditional on the physical work performed. Each party maximises its own expected completed trials. The comparison for the whole field counts every result once, whichever party used the equipment. The conditions themselves, common to all arrangements, supply 32 bits. Routing decisions use available records. There is no free source of random commands. Blank slots, ownership settings and copies of readings supply no additional uncertainty.

* **Working separately.** The crew's equipment can run 58 trials per job. The sender can run one.
* **Working together.** Reaching the powered site enables 65 trials, the net yield of the [eight-shift workshop](Generativity.md). A small unit supplied by the sender powers two of those trials. It can instead run a single ordinary trial for the sender if the site is unpowered. The other 63 positions always belong to the crew when powered. Common unused-kit values are already deducted.
* **Sender's other installation.** Every trip on route 1 enables 16 additional trials for the sender, regardless of the condition. No crew means no such trip.

Before the batch the recipient can place the pair of powered positions in either party's lab. Write $g=0$ if the crew keeps the pair and $g=2$ if it gives the sender their use. This setting routes the actual production. Nobody has to verify a statement or enforce a later payment.

For route $a$, actual condition $x$ and $I=1[a=x]$, output per job before reader costs is

$$
\begin{aligned}
R&=(65-g)I,\\
S&=16a+1+(g-1)I,\\
R+S&=16a+1+64I.
\end{aligned}
$$

The assignment of the pair cancels from the whole-field count for every fixed physical route. Any gain has to come from a change of behaviour.

## 2. Why the obvious arrangements fail

Checking everything earns the crew at most $65-8=57$ per job. Working separately earns 58. Sending the crew blind earns at most $65/2$. With unrestricted route choice the sender prefers route 1 on **both** conditions for **either** equipment setting. Its traffic gain of 16 dwarfs the difference of one trial for a match. The pair by itself cannot fix that.

There is a stronger obstruction when the crew keeps the pair. Allow any communication protocol with no independent evidence of the conditions until all routes are set. It may have many rounds, memory, public randomness or a limit on traffic. Every job must receive one route. The sender can run its strategy on the complement of every condition it sees. The simulated input has exactly the original law. In expectation the other installation therefore gets exactly the same traffic. The number of matches becomes the previous number of mistakes in distribution.

When $g=0$, the sender earns a trial on each mistake. If a best response achieved more than half correct it could improve by this substitution. **No unaudited communication protocol in this class can get the crew more than half right with the original allocation.** This argument requires that the sender can substitute the inputs, and excludes a separate physical observation, an enforceable performance contract or outcome feedback during the batch.

## 3. A limited stock of trips

The recipient can load the vehicle with $K$ single-use route-1 cartridges and $32-K$ route-0 cartridges. Each job requires one cartridge. The sender issues the routing instructions and chooses which available cartridge to use. The stock is fixed before conditions arrive. Either order of trips is possible. There is no resupply before the end. Preparing the rack displaces eight of the recipient's other trials **once per batch**. This is a specified setup cost. Its maximum affordable value is derived below.

The sender can decline in advance. Once the batch starts the machine executes one available instruction per job. A missing instruction uses a remaining cartridge by a fixed rule. Stopping the machine, changing the stock, communicating further physical evidence and reallocating a missed job after the deadline are outside this apparatus.

With $g=2$ the sender still gets its $16K$ trials, but can no longer increase that number by misdirecting a job. It earns one more trial for every successful match. Its best use of the cartridges is therefore to maximise the number of matches.

Write $Y$ for the number of powered sites on route 1. Even knowing the entire future, at least $|Y-K|$ jobs must go wrong. The following rule achieves the bound on **every** sequence.

1. Send each job to the powered site while that cartridge is available.
2. Once a stock is exhausted use the remaining stock.

Only one type of error can then occur. Its count is the absolute difference between required and available trips. Since every input string has positive probability, every expected-output maximiser must attain this bound almost surely. A deliberate early mismatch can be strictly worse on a continuation needing exactly the remaining stock that correct dispatch would have left. The sender cannot improve its own position by saving a useful cartridge for a hypothetical later job.

The recipient minimises $E|Y-K|$ by choosing a median of $Y$. Indeed increasing $K$ by one changes expected errors by $2P(Y\le K)-1$. For $N=2m$ independent fair jobs the unique median is $m$ and the minimum is

$$
D_N=E|Y-m|=m\binom{2m}{m}4^{-m}.
$$

For the identity, pair the two tails and telescope using $(j-m)\binom{2m}j=m[\binom{2m-1}{j-1}-\binom{2m-1}j]$ above the median.

## 4. Both decisions and the whole field

For $N=32,K=16$, the expected number of mistakes is $D_{32}=2.239199$. The sender accepts because its expected total exceeds 32. The recipient chooses the paired allocation and rack over withdrawing, independent verification, unrestricted delegation and the unaudited alternatives that keep the pair.

| Expected fresh trials | Recipient | Sender | Whole |
|---|---:|---:|---:|
| Separate work | 1,856 | 32 | 1,888 |
| Check every job and keep the pair | 1,824 | 256 | 2,080 |
| Give the pair and load 16 of each cartridge | 1,866.930 | 317.761 | 2,184.691 |

Each row omits the same conditions, reserve outputs and idle reader baseline. Reader and setup costs have been subtracted. In the last row the recipient earns $63(32-D_{32})-8$ and the sender earns $16^2+64-D_{32}$. Their sum agrees with the direct physical count. Relative to separate work, the gain is **296.691 bits of whole-history entropy**. No extra value has been assigned to either party's satisfaction.

The setup can displace any number of trials below $5N-63D_N$ and still leave the recipient strictly better off. At 32 the boundary is 18.930. With setup cost eight the first profitable **even** batch is 28. The finite comparison grants the recipient the listed choice of arrangements. It does not claim the rack is optimal over every imaginable institution. A single profitable feasible arrangement suffices to show that a receiver with this option can secure more than it gets by leaving.

## 5. What becomes accessible

For even $N$, $D_N/N$ approaches $1/\sqrt{2\pi N}$. The fraction of jobs sacrificed to the discrepancy between forecast and actual need vanishes. Under the balanced arrangement the sender's other installation gets exactly the same **average** traffic as if every job had been routed correctly. Relative to that informed benchmark the loss in whole output is $64D_N$ plus setup. For any fixed setup cost the loss per job tends to zero. Each comparison uses finite stock. Larger batches require more jobs, storage and time. A continuing setup cost per job must be charged.

In [the earlier study](Trust.md) a reliable history made independent checking unnecessary. Here the recipient can rely on a stranger in their first and only batch. Its grounds are the sender's ability to do useful work with the powered equipment and the physical limit on extra trips. At exhaustion the sender can knowingly issue an instruction to the wrong site. Credible assignment of scarce equipment is narrower than literal truthfulness. An unaudited recommendation about a different matter has earned no such credibility.

### Does scale alone do it?

For a fixed stock the exact mistake count $|Y-K|$ holds for any sequence under the matching rule. If all necessary route counts are known but their order is private, the rule is perfect. More generally the relevant quantity is the expected discrepancy in **counts**, not independence by itself.

Now let all jobs share one fair condition. Every job still has exactly the old marginal odds. In an unaudited batch let $Q$ be the number of high trips. On the all-low input sender output with the powered pair is $2N+15Q$. On the all-high input it is $N+17Q$. Both types strictly prefer more expected traffic. Either can imitate the other. In any best response both obtain the same expected $Q$, so expected mistakes are exactly $N/2$ under **any** of the unaudited protocols in the [general comparison](Assignment.md). There is no improvement with scale.

But one independent reading now suffices for the entire batch. With the original reader the crew can keep the pair and obtain $65N-8$, which exceeds separate work as soon as $N\ge2$. The sender also gains on average. Holding the one-job probabilities fixed has reversed which arrangement opens the work. Shared conditions let one check serve many decisions. Predictable aggregate demand with privately varying jobs lets one stock constraint serve many decisions. The full history includes one independent condition in the first world and $N$ in the second. These are within-world comparisons of policies.

The [general argument](Assignment.md) identifies exactly what must be true of the parties' differing uses for a fixed stock to work at large scale. The [alternative comparison](Delegation.md) asks what happens if the recipient must operate anyway and the sender can demand its share of the verified arrangement.
