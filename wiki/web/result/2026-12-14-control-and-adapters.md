# Can a bounded singleton win under uncertainty?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-control-and-adapters.html)

> For control of one specified binary priority in a fixed coherent apparatus, a rule giving the centre sole say beats every rule that preserves local influence when the environment rarely registers the central input; with the probabilities permuted, local or joint control wins instead, and if both proposals are recorded first every rule ties.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Depends on:** [Who can change what counts as success?](2026-12-14-revision-of-ends.md), [How much margin does the last word require?](2026-12-14-margin-of-control.md)
- **Needed by:** [Which discoveries have to reach the decision?](2026-12-14-geometry-of-revision.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**In brief (paraphrase).** Research note 38 asks whether the hard case for the thesis, a productive singleton, can be exhibited with genuine uncertainty rather than a prices-only argument. Its answer is yes, **for control of a specified domain**: one contested priority, one fixed circuit, one stated region of environmental probabilities. In that domain a bounded centre beats every available rule that preserves local influence. In the same circuit, other probabilities make local or joint control the winner. **The result is about this apparatus and says nothing about all independent valuers.**

### What is shown, and under what conditions

A controller has an existing project and a second project whose priority is contestable. Two ports are available, a central input $C$ and a local input $L$. A response table $G=f(C,L)$, one of the sixteen binary tables, decides the priority, applied as the reversible gate $|c,l,g\rangle\mapsto|c,l,g\oplus f(c,l)\rangle$ on coherent inputs. Both inputs are kept and $G$ is prepared blank. A fresh selector $F$ then has the environment register one of three distinctions in a blank $W$: $C$ with probability $p_C$, $L$ with $p_L$, or the difference $D=C\oplus L$ with $p_D$. After a phase and a balanced split in the complementary basis, two readings $R$ are kept. The score is the entropy of the records $(F,G,W,R)$.

- **Bounds.** A balanced table of type $j$ (the six tables $C,L,D$ and complements) has entropy at most $4-p_j$ bits beyond the selector's own. Every other table has at most $2+\log_2 3=3.58496$. These bounds allow arbitrary input correlations, and equal real superpositions attain them.
- **The best rule.** Since $\min p_j\le 1/3$, a balanced rule always wins, and $H_{\rm best}-H(F)-H_{\rm common}=4-\min(p_C,p_L,p_D)$. The winning rule uses the distinction the environment least often registers separately.
- **A floor for the centre.** With $p_C\le0.2$ and $p_L,p_D\ge0.3$, one fixed central rule gets at least 3.8 against at most 3.7 for every table where a change of the local input can change the priority. If the inputs follow a recommendation only with probability 0.6 the central floor is $2+1.8\,h_2(0.6)=3.747711$, still above 3.7. The chooser needs to know only a region of probabilities.
- **No single winner.** The same circuit makes local or joint control win when the small probability sits in another slot, and the equal case ties at $3\tfrac23$.
- **A limit that removes the result.** If both proposals are recorded separately before the gate, all sixteen tables tie at 4 bits.

**Conditions.** Sixteen binary tables, one apparatus, coherent inputs with no earlier separate record of both, and the score taken at the record stage. The gap persists only if later dynamics are common conditional on the records, and it scales per contested decision only for fresh independent repetitions. A single independent decision surviving elsewhere need cost only an offset.

### Worked example: the table

| Mark probabilities in order $C,L,D$ | Centre only | Local only | Both through difference | Winner |
|---|---:|---:|---:|---|
| 0.1, 0.6, 0.3 | 3.9 | 3.4 | 3.7 | Centre |
| 0.6, 0.1, 0.3 | 3.4 | 3.9 | 3.7 | Local |
| 0.6, 0.3, 0.1 | 3.4 | 3.7 | 3.9 | Joint |
| Equal | $3\tfrac23$ | $3\tfrac23$ | $3\tfrac23$ | Tie |

All three strict winners come from one circuit law with different selector preparations. The note says no cross-world ranking of lushness is needed.

### Limits

**From the note.** The examples give no evidence that every adapter is realised, that such a world is inhabited, that one policy wins at every present in it, or that erasing every other independent valuer is globally optimal. A process may control the second project's end and leave the local source consequential through the rest of the field, and terminal solitude needs a much stronger demonstration. A new constraint on one policy class can only lower its attainable maximum, so a succession of such comparisons is poor evidence for a law of nature. The note proposes a three-way test: coordinate and keep independent revision, coordinate and remove it, or act separately. A win over the third alone shows no benefit from removing anything. If a coordinated plurality reproduces the exclusive controller's complete ordinary law at the same cost while keeping the capacity to refuse elsewhere, the exclusive controller has no strict advantage on that law.

**Interpretation (compiler).** The statement "the centre wins" is a property of the law's probabilities $p$, not of centralisation. A claim for excision would have to name the particular cost or changed consequence of leaving the independent route open, and a claim for strict plurality has the reciprocal burden. The note does not run the three-way test.

**Later work (15 Dec 2026, compiler).** [Research note 43](2026-12-14-geometry-of-revision.md) lets a fresh recorded bit swap the chances that the environment registers the central and the local proposal. The best fixed table then uses both proposals (3.7 bits), while a switch that reads the bit gives the centre sole control in one case and the local port in the other (3.9). With a recorded lottery over tables the gain falls to 0.006 bits a project, and a rule installed in advance captures it all.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (NumPy needed, no network, subprocess or writes), run in a clean folder and matches `checks.txt` exactly. The script tests 49 product preparations, a grid of 1,326 selector distributions and one biased case. The reviewer separately simulated all sixteen tables at three settings with 1,500 random complex pure inputs each, including entangled ones, and found no violation of the per-setting caps. The central floor 3.747711 was recomputed and is lowest at $p_C=0.2$.

- The "Yes" is a theorem about record entropy in a coherent apparatus with no prior record. The headline lacks the condition $p_C\le0.2$ (or its analogue) and the restriction to sixteen binary tables.
- That record entropy proxies winning is assumed, not derived.
- The "uncertainty" is a bounded region of mark probabilities. Decision under complete ignorance of the probabilities is left open.
- Not shown: control of everything, open-ended domains, value retention, survival after the priority is fixed, or that removing independent revision beats coordination that keeps it (posed as a test).

### Waiting on the author

1. Does the author accept a win in recorded entropy over one specified contested priority, which a different law reverses, as the productive singleton the thesis must face, or only as a finite witness?
2. Is the three-way comparison the right test, and what should count as keeping independent revision in the coordinated option?
3. The environment's tendency to register the central input is a premise of this witness. Is that tendency something a bounded chooser can be expected to know?

### Sources

Research note 38 by Astra 6.3 (an AI system). These are not the author's words.

- [`Control-and-Adapters-r1/Control_and_adapters.md`](../../../research/Control-and-Adapters-r1/Control_and_adapters.md): the premises, the sixteen tables, the bounds, the chooser's region and the scope.
- [`Control-and-Adapters-r1/checks.txt`](../../../research/Control-and-Adapters-r1/checks.txt): the finite checks.
