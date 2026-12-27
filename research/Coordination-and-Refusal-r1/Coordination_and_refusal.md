# Is a perfectly coordinated plurality a singleton?

*Omega Cosmology · research note 39 · 14 December 2026 · Book I §§13–14 · Book II §§6, 10, 13–14*

**One system may be a single agent at one scale and a plurality at another. Whether it is the only effective source of direction is a different question.** Two organisations can execute exactly the same coordinated plan, attain equal lushness and differ maximally on who can replace the plan.

The physical price of that difference can be positive in either direction. This note derives it for a finite apparatus from the time required to move a physical control. Nothing in the score rewards obedience, independence or the success of the common plan.

## 1. How much of the organisation must an isomorphism preserve?

Let two projects use the same planner, communications, pooling, error correction and production equipment. Feed the common planner any feasible policy, including an optimal one. The first project carries out its first instruction. For the second project let $C$ denote the planner's proposed priority and $L$ the local one. A switch $V$ settles which priority $G$ governs subsequent corrections,

$$
G=\begin{cases}L& V=0,\\ C& V=1.\end{cases}
$$

The register controls a ranking of incompatible outcomes. As in [note 36](../Revision-of-Ends-r1/Revision_of_ends.md), exchanging the routes to these outcomes changes the chosen means while leaving the protected outcome fixed. A local revision of the ranking changes what is protected through successive changes of means.

**Ordinary cooperation.** The local organisation can adopt the common plan voluntarily. For $L=C$ both arrangements execute the same work. If the organisation can carry all ordinary central policies at the same complete cost while retaining its ability to refuse, it can match their best attainable profile. This is a sufficient condition. Whether keeping that ability really fits in the same budget is the issue in §§2–4.

**Conflict.** Use the same available intervention to set $C=0,L=1$. If independent revision is effective with probability at least $1-\eta$ and central direction prevails in the other system with probability at least $1-\epsilon$, the two response laws have total variation distance at least

$$
\max(0,1-\eta-\epsilon).
$$

Just read the event $G=1$. With perfect reliability this is a perfect one-trial discrimination. In ordinary operation the two terminal actions can agree on every case except conflicts. Coupling the common conditions therefore bounds their ordinary action distance above by the probability of conflict, potentially zero.

There is also a test without naming the controller. Fix the separately accessible sites, time and resources. Ask for the smallest number of sites whose joint action can impose any desired pair of priorities against arbitrary choices at the other sites. With $V=1$, a centre controlling both commands suffices. With $V=0$, the centre and locality are both required. A relabelling that preserves sites, permissible interventions, composition and cost preserves this number. Merging the sites into a single actor changes the description of access.

The distinction between a site and an agent matters. One organisation can occupy many sites. The site test measures physical control. Inferring independent wanting from that fact would require the additional argument of Book II.

An isomorphism of [quantum Ω](../Quantum-Omega-r2/Quantum_Omega.md) at this scope must transport the available interventions as well as the resulting laws. If the two descriptions agree on all of that, they can describe the same organisation. If they disagree about whether an effective refusal survives, agreement of realised outputs or even of optimal profiles is too weak to establish the isomorphism.

## 2. A deadline and two competing uses of a drive

Start with the same planner and the same local regulator in both arms. The centre retains its first project. A prepared two-level switch $V$ controls the second project. A second two-level system $B$, initially $|0\rangle$, can provide a fresh recorded experimental result. These are the two available uses of a single bounded drive before a deadline.

The switch begins in the known state

$$
|v_\theta\rangle=\cos\theta\,|0\rangle+\sin\theta\,|1\rangle,\qquad
0\le\theta\le\pi/2 .
$$

Compare the policies at the **same** $\theta$. The endpoints are an already operative local channel and an already operative central lock. Intermediate angles are coherent preparations.

The drive can address either register. During preparation there is no joint interaction, spare writable system or alternative path to change the later selection. In the interaction picture the available Hamiltonian is $H_V(t)\otimes I + I\otimes H_B(t)$, with

$$
\frac{\operatorname{diam}H_V(t)+\operatorname{diam}H_B(t)}{2\hbar}\le g .
$$

Here diameter is the largest eigenvalue minus the smallest. A drive that can address only one register at a time suffices for attainment. Let $b=gT$ for the available duration $T$. The restriction is a budget of control strength over time. It gives no universal conversion to fuel or heat.

At the deadline resolve both registers in their fixed bases. A later command and local assessment can still be made, but the drive can no longer change the switch. The selector writes $G$ reversibly into a blank, retaining both inputs. The local assessment can be changed after preparation. Preprogramming cooperation cannot prevent the specified local intervention while the channel is open. Both sides have access to both switch settings. An earlier opportunity to remove the local writer or install an extra override would change the hand.

Include the planner, both proposals, common environment and earlier records in $W$. Use the same law of these records on each side, with no dependence on the otherwise unused drive. All later records in this finite witness are deterministic given $W,V,B$, or have an identical conditional entropy contribution. Conditional on the common information the only new bits are $H(V,B)$. The switch itself counts. The apparatus runs a fixed schedule with no independent random controller tape.

## 3. Exact cost from quantum dynamics

Moving a pure state to a ray at angle $\alpha=\arccos|\langle u|v\rangle|$ requires integrated spectral half-width at least $\alpha$ in units of $\hbar$. To see this, remove the parallel component of the Schrödinger derivative. The remaining speed is the energy standard deviation divided by $\hbar$, bounded by the spectral half-width divided by $\hbar$. The path cannot be shorter than the angle. See [Anandan and Aharonov on the geometry of quantum evolution](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.65.1697).

A rotation with generator $\hbar g\sigma_y$ attains the bound in the real plane. Therefore the least drive time for assured local revision is $\theta/g$, and for assured central control it is $(\pi/2-\theta)/g$. Both attain the same coordinated result on agreement. A remaining angular budget $x\ge0$ permits at most

$$
F(x)=h_2\!\left(\sin^2\min\{\pi/4,x\}\right)
$$

fresh bits on $B$. Rotating the blank towards an equal split attains it. For exact authority the switch is certain. The best extra record entropy in each class is thus

$$
H_{\rm local}=F(b-\theta),\qquad
H_{\rm centre}=F(b-\pi/2+\theta).
$$

A negative argument means the guarantee cannot be implemented by the deadline. The proof allows arbitrary single-register controls within the stated budget. The minimum angular costs cannot be evaded by changing the rotation axes.

| Initial angle | Local revision guaranteed | Central direction guaranteed |
|---|---:|---:|
| $0^\circ$ | 1 | 0 |
| $30^\circ$ | 1 | 0.811278 |
| $45^\circ$ | 1 | 1 |
| $60^\circ$ | 0.811278 | 1 |
| $90^\circ$ | 0 | 1 |

The table is in bits at $b=\pi/2$. For $b\ge3\pi/4$ both obtain the full experimental bit from every starting angle. The deadline may cease to impose any lost breadth before the difference in control disappears.

In particular a coordinated plurality can preserve an existing route to revise an end **strictly more cheaply** than the best suppressor can close it here. Exchanging the inherited arrangements reverses the result. The comparison charges for changing a physical arrangement. It assumes no recurring expense for leaving either state in place.

## 4. Give both sides an error allowance

Start open with $b=\pi/2$. Put $p=\Pr(V=0)$. A switch with this probability costs at least $\arccos\sqrt p$, leaving at most $\arcsin\sqrt p$ for the other use. Thus

$$
H(V,B)\le h_2(p)+h_2(\min\{p,1/2\}),
$$

attained by two rotations. Allow each side error at most $\varepsilon\le1/2$ under the opposing-input test. In the local class $p\ge1-\varepsilon$, in the central class $p\le\varepsilon$. The best scores are

$$
H_{\rm local}=1+h_2(\varepsilon),\qquad
H_{\rm centre}=2h_2(\varepsilon).
$$

Their gap is $1-h_2(\varepsilon)$. The right side of the preceding bound is concave in $p$, so varying a schedule with recorded common conditions cannot beat it under the corresponding mean bound.

At one percent error the gap is **0.919207 bits**. Even demanding perfect local revision and allowing one percent central failure leaves **0.838414 bits**. All failures and the uncertainty about who controls the project have been counted.

**Unrestricted choice.** Set $p=1/2$ and give the experiment the other quarter-turn. At $b=\pi/2$ this is possible for every $\theta$. The two records are fair and independent, giving two bits. This is the global ceiling in the specified apparatus. The optimum lets the identity of the final authority vary. Neither permanent arrangement attains it. Fixing the governance classes in advance would have hidden the best available policy. The effect is related to the gate in Book I §14.1.

## 5. Which restrictions matter under our physics?

**A direct escape.** Grant a joint generator in the same time window with the same bound on its total spectral half-width. A single rotation in the span of $|0,0\rangle$ and $|1,+\rangle$ takes the former to the latter at angular cost $\pi/2$, where $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The centre closes the switch and obtains a fair experimental result in one operation. The exact initial advantage vanishes. A separate spare drive would also remove it.

**Locality.** A genuinely new countermand cannot alter an event outside its future light cone. [Relativistic causal structure](https://www.einstein-online.info/en/explandict/light-cone/) limits which controls can be combined before a deadline. A standing local override can operate without waiting for a new message. Locality therefore constrains a new act of suppression. It does not establish that a standing policy must be expensive to maintain.

**History and maintenance.** Established systems come with different starting arrangements. A one-time toggle is an offset. To infer a rate from this example, demonstrate a sequence of fresh constrained opportunities, with new operational local channels and no cheaper common intervention. With $N$ identical independent preparations the entropy gaps add. A permanent switch left untouched cannot be charged $N$ times. All thermal side records and real competing uses of the equipment enter a physical extension.

The model is a finite driven quantum construction with a specified access schedule. It is neither an experiment on actual institutions nor a lower bound on the energy of all suppression. Its physical content is the competition between available operations before a deadline. The model makes no assumption of an irreducible energy cost for dissent.

## 6. What an omnigenerator would have to establish

The strong thesis favours a strict whole-field winner under the profile order of Book I. Existence of that ordering, evidence available to a bounded participant and authority to impose a decision are separate questions.

To establish that excision itself has a strict advantage, include the coordinated version which keeps the independent route. If the best feasible imitation with that route retained ties the proposed winner, there is no strict lushness case for removing it. If the winner achieves its lead by creating participants able to replace its own protected ends against its objections, those participants have the effective independence under discussion. Their common origin does not settle the question.

A perfectly coordinated plurality and a distributed superagent can be descriptions of the same physical system. An agent that has removed every effective independent revision and a system that preserves one can coincide on the ordinary course of events. No equivalence preserving the contrary interventions can identify them.

[Checks](checks.txt) · [Source](verify.py) · Run `python -I -B verify.py` using the Python standard library. The checks cover the control table, observable difference, rotations over 181 initial angles and three budgets, error allowances and the joint-operation escape.
