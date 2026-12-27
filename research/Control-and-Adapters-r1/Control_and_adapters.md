# Can a bounded singleton win under uncertainty?

*Omega Cosmology · research note 38 · 14 December 2026 · Book I §14.4, Book II §14 and the later cosmology*

**Yes, for control of a specified domain.** A bounded centre can beat every available rule that preserves local influence over an operative priority. In the same apparatus, changing which distinctions the environment typically registers can make local control or joint control optimal. Every case below has genuine physical uncertainty. None settles the fate of all independent valuers in a universe.

## 1. What the previous results actually assumed

A new constraint on one policy class can only reduce its attainable maximum or leave it unchanged. A succession of such comparisons is poor evidence for a law of nature. In particular, the strength of the centre's required authority changed between [note 36](../Revision-of-Ends-r1/Revision_of_ends.md) and [note 37](../Margin-of-Control-r1/Margin_of_control.md).

| Premise | Standing |
|---|---|
| Distinctions can be related and have directed consequences | The role of Alpha in the proposed cosmology. It gives no sign to the comparison. |
| Fixed present, physical means of acting, no free lottery over policies, complete accounting of consequences | Conditions of the proposed comparison. Apply them symmetrically. |
| A message or resource can fail to arrive before a consequential deadline | Physically credible in our world. Its likelihood, the existence of alternatives and the cost of waiting depend on the case. |
| A sole authority must be able to issue a new arbitrary order to every site | An operational specification of one kind of power. A permanent end, a shared constraint or a single veto may be far cheaper. |
| Selection has to survive every combination of delays and independent records in a given set | A robustness requirement. A bounded optimiser can accept failures or relinquish control on selected occasions. |
| A carrier that cannot act elsewhere has no productive alternative, or a saved resource can be reused at full value | Either premise needs a physical construction. Both can decide the verdict. |
| Independent revision has to add entropy to the complete history | An open claim. A changed response can merely transform information already present. |

The most important distinction is between a single controlling end and a single physical point through which all fresh instructions travel. The former can run on many distributed devices. The latter is a communication architecture.

## 2. Give each candidate the same board

Consider a controller with an existing project and a second project whose priority is still contestable. Keep the first project unchanged. At the second, two physical input ports are available, one controlled by the centre $C$ and one by the locality $L$. Which proposed priority governs the second project is determined by a response table $G=f(C,L)$. The centre takes exclusive control if the local port loses all ability to affect $G$. A local victory leaves two separately directed projects. In a joint rule both inputs can matter.

As in note 36, $G$ governs which of two incompatible outcomes the project pursues. A later change of routes reverses the required action and preserves the selected outcome. All further corrections are deterministic given the recorded circumstances and priority. Treating an arbitrary output lamp as a goal would not supply this test.

Every one of the sixteen binary tables is available before the uncertainty resolves. Each definite pair of inputs must install its designated priority. This defines the equipment. On arbitrary quantum inputs the installation acts by the reversible gate

$$
|c,l,g\rangle\longmapsto |c,l,g\oplus f(c,l)\rangle .
$$

Retain both input systems. Prepare the priority blank. There is no extra fresh lottery over tables. Apply equal padded schedules and count all controller records. A table such as exclusive-or is allowed even though neither party then has unilateral control. We do not require disagreement, independent mistakes or inferior coordination from the parties.

After the priority is fixed a fresh selector $F$ causes an environmental system to register **one** of the following distinctions in a second blank $W$.

| Setting | Physical question | Probability |
|---|---|---:|
| $C$ | Which central input? | $p_C$ |
| $L$ | Which local input? | $p_L$ |
| $D$ | Did they differ, $C\oplus L$? | $p_D$ |

The three probabilities sum to one. The apparatus uses a controlled copy in the input basis, with two successive controlled flips for the difference. It does not consult the identity of the winning policy. The selector and mark are retained. There is no earlier separate record of both inputs. Fix the law before comparing the candidate tables.

Finally, if $F=C$, give the local rail 1 a relative phase $i$. For either other setting give the central rail 1 that phase. Resolve each input through a balanced splitter in the complementary basis, retaining the two readings $R$. These operations can be fixed in the hardware and use the same physical selector on all policies. They add at most two bits to the joint record.

A common programme register can select the table. Physical settings of either input are independently testable by preparing its rail 0 or 1. A fixed programme choice contributes zero random bits. Comparisons begin from the same available apparatus. Ordinary input preparations may be coherent. Unrecorded paths through the instrument are never charged as a second classical history. The final records are $(F,G,W,R)$ together with the common other project and any common context. The finite controlled operations admit the [clock construction of note 34](../Singleton-and-Renewal-r1/Singleton_and_renewal.md).

## 3. Solve all sixteen policies

Subtract the common selector entropy and common background. Six tables are balanced, meaning that two input pairs produce each answer. They are $C,L,D$ and their complements.

For a balanced table of type $j$, when $F=j$ the mark and priority determine each other. Together they carry at most one bit. In the other two settings they carry at most two. Thus the record entropy is at most $4-p_j$ bits including the final readings.

Every other table is constant or has one exceptional input pair. For every selector setting the two records $(G,W)$ then have at most three joint values. The total is at most $2+\log_2 3=3.58496\ldots$ bits. These bounds even allow arbitrary input correlations.

**Attainment.** Prepare both inputs in equal real superpositions. For the balanced tables the joint records saturate the stated one-bit and two-bit bounds. Conditional on a recorded pair, the remaining input state is either a definite input pair or a superposition of two pairs sharing the mark. In the latter case the chosen phase puts the amplitudes a quarter turn apart, so there is no cross term in any final real splitter probability. All four final readings are equally likely in either case. This gives the full two remaining bits.

Since $\min_j p_j\le 1/3$, some balanced rule always attains at least $4-1/3>2+\log_2 3$. Therefore

$$
\boxed{H_{\mathrm{best}}-H(F)-H_{\mathrm{common}}=4-\min(p_C,p_L,p_D)}
$$

for the independent common background in this construction. The best rule uses the distinction least often supplied separately by the environment.

| Mark probabilities in order $C,L,D$ | Centre only | Local only | Both through difference | Winner |
|---|---:|---:|---:|---|
| 0.1, 0.6, 0.3 | 3.9 | 3.4 | 3.7 | Centre |
| 0.6, 0.1, 0.3 | 3.4 | 3.9 | 3.7 | Local |
| 0.6, 0.3, 0.1 | 3.4 | 3.7 | 3.9 | Joint |
| Equal | 3⅔ | 3⅔ | 3⅔ | Tie |

In the first row, either central orientation beats **every** table for which some change to the local input can change the protected priority. This includes voluntary cooperation and the cases of extremely asymmetric influence. No policy is scored for its organisational description.

For the fair preparation the best rule also matches the maximum at the earlier priority-only stage. At the stage with $F,G,W$ its advantage is already established. Each final reading then adds one bit. These are comparisons at the specified record stages. If all later dynamics are common conditional on the records with the same conditional entropy, the difference persists. Repeating the finite experiment with fresh supplies scales the gap per contested decision. A single surviving independent decision somewhere in a long run need cost only an offset.

## 4. The chooser need not know the law precisely

Suppose the only information about the probabilities is

$$
p_C\le0.2,\qquad p_L,p_D\ge0.3 .
$$

One fixed central rule attains at least 3.8 bits against at most 3.7 for every table with local influence. No averaging over unknown laws and no adaptation after seeing the selector are needed. On the particular event $F=C$ the central rule does poorly. The claim is a uniform comparison of **laws** over this region of parameter values, not a claim about every realised hand.

The result can survive a preference for particular answers. Give both sides the same prior records of two recommendations. Each input independently follows its recommendation with probability 0.6, using real amplitudes with those squared magnitudes. For $G=C$, the joint contribution before the final two readings is $H(C)+(1-p_C)H(L\mid C)$ conditional on the recommendations. The phase argument still applies to unequal amplitudes. Thus this particular programme attains at least

$$
2+1.8h_2(0.6)=3.747711\ldots > 3.7 .
$$

Its rivals were granted even the freedom to optimise their input laws. A controller following a fixed one-bit rule can therefore win over a region of genuine uncertainty. With no information about which parameter region obtains, a different question about decision under ignorance remains.

### A check against overinterpretation

Record both proposals separately before the gate and retain them. Then $W$ and $G$ are deterministic given those records and the selector. Every table ties for independent fair inputs, with two proposal bits and two final reading bits. The mark probabilities no longer decide anything. The policies still differ on who can change the pursuit.

This is a serious limit in applying the example to institutions. An already articulated opinion can have extensive prior records. A realistic comparison must then trace what the decision does later, including whether another project, method or source of revision can be established. The apparatus also restricts the response to a deterministic table on definite inputs. A new random actuator, a more extensive programme register or a different quantum instrument calls for a new comparison.

## 5. Alpha, adapters and the scope of the claim

The archived *Alpha, Logos and Omega* draft distinguishes formal admission, physical realisation and habitation in §10.1. In §§10.2–10.4 Alpha supplies distinction, relation and asymmetry. An adapter specifies the possible states and their lawful developments under an orientation. The later terminology also considers this lawful articulation under the name Logos. A finite model of a piece of the world may expose only a restriction of that structure.

Keep four levels separate.

1. The primitive structure allows the question of whether an organisation can alter what follows.
2. A particular law supplies the possible interactions, causal restrictions and physical weights in conjunction with a present.
3. A present supplies the actual equipment, resources, record makers and accessible interventions. A policy comparison takes place here.
4. A bounded participant has some information about this situation. Its uncertainty need not coincide with the physical distribution of events.

All three strict winners above can be realised with one fixed circuit law by changing the initial state of its selector across examples. Within each row the preparation is common to all rivals. These are separate comparisons of policies from their own common presents. No cross-world ranking of lushness is needed.

Consequently a formally admissible world can contain a region where exclusive control of a project is the optimal policy. The examples give no evidence that every possible adapter is realised, that such a world is inhabited, that one policy wins at every present in it, or that erasing every other independent valuer is globally optimal. A process may control the second project's end and still leave the local source consequential through the rest of the field. Terminal solitude requires a much stronger demonstration.

**The useful cosmological question is which properties of a law preserve a given ordering as the present varies.** A finite witness of reversal rules out a universal ordering at the level of the primitives. A law-specific defence of plurality must locate the physical restrictions that exclude or outweigh the reversal.

## 6. A practical test for the sharper claim

Compare three options wherever the apparatus permits them. Coordinate the work and retain independent revision. Coordinate it and remove independent revision. Let the projects act separately. A victory over the third option alone establishes no benefit from removing anything.

As an illustration of how much can be delegated, [JPL's account of Perseverance's autonomous drive](https://www.jpl.nasa.gov/images/pia24934-perseverances-sol-200-auto-nav-drive/) describes a rover choosing its own route to a target. [JPL also describes the communication delay](https://www.jpl.nasa.gov/edu/resources/project/map-a-mars-rover-driving-route/). Together those facts motivate local correction. They do not tell us whether the rover should be able to replace the mission.

If a coordinated plurality can reproduce the complete ordinary law of the exclusive controller at the same cost while preserving the capacity to refuse in other circumstances, the exclusive controller cannot have a strict advantage on that law. A claim for excision must identify the particular cost or changed consequence of leaving that route available. A claim for strict plurality has the reciprocal burden.

[Checks](checks.txt) · [Source](verify.py) · Run `python -I -B verify.py` with NumPy. The script exhausts the sixteen tables, evaluates the quantum records, checks a grid of 1,326 selector distributions, tests biased preparations and checks the case where both proposals have already left records.
