# Can a universal builder replace a lost source of action?

*Companion to [the branch-point study](Branch_point.md) · Gradient Ethics §10*

**A workshop can build every controller in a class and still have too little evidence to replace the one it just lost.** In the example below the replacement has the right tools, materials and time. It lacks part of the recipe. We can calculate exactly what that costs.

## 1. A constructive analogue of universality

On each round a station receives a bit and must immediately set a physical switch left or right. It can use every input received so far. A deterministic policy gives one setting for each nonempty input prefix. The switch might route a load, release a construction kit or decide which instrument receives the next reading.

Give a workshop the following standard parts. A fork routes an incoming pulse according to the current input bit. A settable contact operates either side of the switch when the pulse reaches it. A latch keeps the selected branch active for the next round. The workshop can join these parts, set contacts from a binary description and leave the resulting controller in place. There is room to lay out the wiring and time for a selected contact to operate before each deadline.

**For any finite horizon $n$, exactly $L=2^{n+1}-2$ independent binary settings suffice to realise every such policy, and fewer cannot suffice.**

Start with one fork. Install two contacts, one for each possible first input. At each contact short of the last round install another fork and its two contacts. At depth $j$ set the contact reached by the string $w$ to the prescribed action on $w$. There are $2^j$ contacts at depth $j$. A single assembly procedure can visit them in prefix order, remembering which branches remain unfinished. The finished controller uses $2^n-1$ forks and $L$ contacts. The builder can leave.

Induction on the rounds shows that the active branch follows the actual input prefix and operates the prescribed switch. This also works when earlier actions influence later inputs. Put both controllers in the same environment with the same external draws and the same connections. Their actions and the resulting external history agree step by step. This conclusion requires that the environment interacts with the controller only through the specified interface.

For necessity, every one of the $L$ settings can be chosen independently. Two different prescriptions disagree on some testable prefix. There are $2^L$ distinct policies, so any apparatus capable of selecting them all needs at least $2^L$ distinguishable configurations. Wiring choices count if they carry part of the prescription. This is a worst-case capacity bound. A particular policy can have a short description.

### Where the Turing analogy applies

Suppose a policy is given by a finite programme that halts with an action on every finite prefix. A fixed interpreter can read the programme's table of instructions, keep the simulated state, tape and head position in working storage, and look up and perform one instruction at a time. For a requested horizon $n$ it can enumerate the prefixes, run the programme on each and send the answers to the same assembly tool. The finite list of computations finishes because each one halts. This constructs a controller for every finite deployment of every such policy.

One interpreter and one assembly procedure work across all these descriptions. Storage, material and preparation time can grow with the job. There is no promise of a common finishing time. A simulator without the actuator cannot move the load. A builder unable to make another builder can still pass every test above. Recursive amplification in §10.2 requires a further physical fact about which future means of acting its switches can actually create.

## 2. What can be learned before the original goes?

Consider a plant with one concealed calibration bit at each contact. The resident controller has a matching setting at every contact. The bits came from $L$ independent fair draws at installation. The controller and plant share that calibration. It is counted once. The workshop knows the design, can manufacture every controller above and cannot read the sealed calibration directly.

Before the resident is removed the workshop can reset it for $m$ rehearsals. On each it can supply any $n$ successive inputs and see every action along that path. Later inputs and rehearsals may depend on everything already seen. Then the resident is gone. The replacement gets one fresh independent fair input per round. It must set all $n$ contacts correctly. The plant reveals no information about the match until the run ends.

**Exact replacement on every possible path requires and suffices to have $2^n$ rehearsals.** One rehearsal visits only one final contact. With fewer rehearsals there is an unseen final contact whose setting can be changed without altering any evidence. Testing every path supplies the complete recipe.

There is also an exact best probability of a successful run:

$$
\boxed{P_{n,m}=2^{-n}\left[1+\tfrac12\sum_{j=1}^n\min(m,2^j)\right].}
$$

To prove it, condition on a complete rehearsal record. Unvisited settings are still independent fair bits. Adaptive choices were functions of the settings already seen. The visited contacts form a tree closed under taking earlier prefixes. On the fresh path let $K$ be the number of consecutive known contacts before the first unknown one, with $K=n$ if all are known. The best success probability on that path is $2^{-(n-K)}$. Copy the known settings and guess the rest.

If $c_j$ contacts were visited at depth $j$, then $P(K\ge j)=c_j/2^j$. Use

$$
2^K=1+\sum_{j=1}^n 2^{j-1}1[K\ge j].
$$

Averaging gives $2^{-n}(1+\tfrac12\sum_j c_j)$. At most $\min(m,2^j)$ contacts can be visited at depth $j$. To attain every bound together, number the rehearsals from zero and feed each number's $n$ binary digits **least significant first**, stopping after all paths have been tested. The first $j$ digits then cycle through every remainder modulo $2^j$. No adaptive procedure improves this coverage.

For $m=2^{n-k}$ rehearsals the probability simplifies to $(1+k/2)2^{-k}$. Even with optimally chosen tests, covering a vanishing fraction of the paths drives the chance of full success to zero. This follows by rounding the number of rehearsals up to the next power of two and letting $k$ grow.

## 3. Turn an unobserved setting into a consequence

Let correct routing open a line for sixteen fresh independent fair trials. A mismatch leaves all sixteen positions blank. The plant retains the calibration, the inputs and every result. Compare keeping and replacing the resident with the same initial equipment, rehearsal window and deadline. Reserve the same construction resources on both paths and give them no alternative use here. No new random source is needed for guessing. Conditional on the common records, all routing and assembly steps are deterministic.

| Rehearsals at $n=4$ | Best replacement success | Whole bits lost relative to keeping the resident |
|---:|---:|---:|
| 0 | $1/16$ | 15 |
| 3 | $13/32$ | 9.5 |
| 4 | $1/2$ | 8 |
| 8 | $3/4$ | 4 |
| 16 | $1$ | 0 |

The difference is $16(1-P_{4,m})$. The missed work supplies the sign. The hidden calibration already existed in both histories. If the same line works regardless of the settings, the bit advantage disappears even though the identification problem remains. If the line instead supplies the only installation window for a new workshop, the comparison must include what that workshop could subsequently build.

## 4. When substitution succeeds

An accessible copy of the recipe, delivered early enough, removes the rehearsal requirement. A small known family can also change the result. Given $r$ candidate programmes with pairwise distinct behaviour and guaranteed termination on each prefix, choose two survivors and search prefixes until their actions differ. One rehearsal on that prefix eliminates at least one. At most $r-1$ such rehearsals suffice, provided the required lengths and computation fit. This is a bound on the number of runs alone.

Without a bound on the possible programmes, no finite collection of finite rehearsals certifies agreement forever. Take any programme fitting the observations and change its response at a single longer prefix. The altered programme still has a finite description and passes every completed test. This obstruction survives perfect computation after the loss if no further evidence about the original can arrive.

The exponential example uses a fresh finite calibration problem at each size. It makes no claim that every agent carries an incompressible table. It separates the ability to construct any specified response from the ability to determine which response a particular source would have supplied. Neither ability alone determines the value of preserving that source, its willingness to cooperate or the moral standing of its successors.

[The moving front](Moving_front.md) · [Verification](verify.py) · [Results](checks.txt)
