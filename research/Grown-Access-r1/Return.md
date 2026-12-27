# When must a replacement eventually succeed?

*Companion to [grown access](Grown_access.md) and [recursive access](../Recursive-Access-r1/Recursive_access.md).*

**In a finite workshop, a positive chance of repair from every reachable condition can suffice for eventual repair with certainty.** For one interruption to cost a lasting rate of production, something in that argument has to break. A working process can itself spend the reserve that would have kept repair possible.

## 1. A finite repair test

Suppose the conditions relevant to repair form a finite set. Include remaining fuel, hidden faults, clock phases and any damage caused by failed trials. The transition law for each action is fixed given the current state. Recovery is recognisable. The searcher can try any finite sequence from a common set of actions until recovery. A wrong attempt may change the state.

Assume that from **every** reachable unrepaired state some finite action sequence has positive probability of reaching recovery. The appropriate sequence may depend on a state the searcher cannot see.

There is one fixed sequence that has a positive chance from every state. Begin with the empty sequence. If some starting state still has zero chance of recovery under the sequence so far, pick any state reached from it with positive probability at the end. Append a sequence that can recover from that state. The extension covers at least one more starting state. It cannot spoil earlier successes, since the searcher stops on recovery. After finitely many extensions all starting states are covered.

Let the resulting sequence take $k$ ticks, with minimum success probability $\epsilon>0$. Repeat it after each unsuccessful block. Whatever the posterior after those misses, the next block succeeds with probability at least $\epsilon$. The recovery time $\tau$ satisfies

$$
\Pr(\tau>jk)\le(1-\epsilon)^j,\qquad \mathbb E\tau\le k/\epsilon.
$$

This proof needs no free random tape. It requires the actions in the sequence to remain available. A state in which the last starter has been consumed belongs in the test.

Suppose uninterrupted operation earns $V(N)$ additional history bits over $N$ ticks, with $V(0)=0$ and increments at most $B$. After recovery the replacement can earn at least $V(n)-C$ over any remaining $n$ ticks, uniformly over recovered histories. Assume nonnegative increments during search, a common account of background records and no omitted costs. The shortfall at any horizon is at most $C+B\mathbb E\tau$ by conditioning on the recovery history. One interruption then costs at most a finite offset.

Two qualifications matter. A successful repair that restores a machine too late to recover its downstream capacity can violate the bound on $C$. Repeated damage also changes the question. If a fresh fault independently occupies each tick with probability $r$, takes that tick to repair and prevents its $B$ trials, the rate loss is $rB$ despite certain one-tick repair.

## 2. Spending the last spare

A working stroke produces two charges and routes its output into one of four contacts $A$. Engagement at that contact is the only way to run another stroke. The first charge powers an ordinary start, sending one pulse to one contact. A miss spends it. There is no external supply of starters.

Before routing, the workshop allocates the second charge. It can energise a parallel starter covering the remaining three contacts, or drive a separate device recording one public binary output $Y$. Charges cannot be banked across strokes. The operating reader sees $A$. With probability $r$ a handover interrupts that reading before startup. The physical mark remains in the history, but the replacement has only the public output and earlier records. The handover is independent of the outputs and occurs at most this once. No other information can pass before firing.

Allow the workshop to choose any distribution of $A$, and any joint distribution of $(A,Y)$ when producing the extra output. It can standardise the contact or encode information about it in $Y$. Each stroke uses the same equipment. Count the physical outputs once. The charge allocation is fixed before the fresh draws, all other operations are deterministic, and the handover record is common.

After a successful start let $n$ further strokes be available. With no more interruptions each can produce three bits by choosing four equiprobable contacts and an independent fair public output. The live reader directs the next pulse. With the reserve the best total is therefore $2+3n$.

When spending the charge, let $e$ be the best error probability in guessing $A$ from $Y$. The total is $H(A,Y)+3n(1-re)$. The public output carries at most one bit. Conditional on it, specifying whether the guess failed and, on failure, which of three alternatives occurred gives

$$
H(A,Y)\le 1+h(e)+e\log_2 3,
$$

where $h$ is binary entropy in bits. Equality holds with a fair $Y$, one preferred contact for each value of $Y$ and the remaining mass split equally among the other three. Maximising over $0\le e\le3/4$ gives

$$
e^*=\frac{3}{3+2^{3nr}},\qquad
V_{\rm spend}=3n+1+\log_2(1+3\cdot2^{-3nr}).
$$

**Spending wins exactly when $3nr<\log_2 3$.** At $r=1/4$ with two strokes ahead, spending earns 8.0431 bits against 8 and risks permanent loss of the starter with probability 12.87%. With three strokes ahead, keeping the reserve wins.

The failure state violates the first result's return condition. The workshop creates the vulnerability by putting its spare to productive use. An independent copy of the live reading or a free second ignition route removes that vulnerability. A longer horizon can make the workshop protect itself. The finite example supplies no preference for an irreplaceable design over an indefinitely long run.
