# Quantum Omega

*Research note 20 · 14 December 2026 · working mathematics for Omega Cosmology*

Read [When branches meet](Merging.md) first for the question about Wolfram, the quantum eraser and the physical meaning of a merger. Read the five parts in order for the complete argument.

| Part | Question | Result |
|---|---|---|
| [I. Quantum Omega](Quantum_Omega.md) | What sets the scale of a discernible distinction? | A sharp action bound, a finite alphabet example and a derivation of Holevo information from refinement neutrality. |
| [II. Coherent histories](Histories.md) | When do ordinary probabilities apply to routes? | A reconstruction from phase probes, a finest classical partition under a strong test and a finite-time obstruction. |
| [III. Lasting records](Autonomous.md) | Can a continuous-time quantum system generate enduring alternatives? | A commuting limit with fair binary histories in one specified model. Its sharp leading coefficient is one half in units of bits per doubling of elapsed time. |
| [IV. The present frame](Frame.md) | What has to cross a hypersurface? | Order independence for fixed events, a sharp bound on the price of forgotten information and a reversal between unmatched late cuts. |
| [V. When branches meet](Merging.md) | Can distinct futures converge? | A two-input test for graph realisations, a quantitative eraser criterion and the role of causal access. |

The results are proposed mathematical arguments under the conditions in each part. Standard quantum information results are linked where used. No priority claim is made. These are ordinary proofs with finite numerical checks, without formal proof-assistant verification.

## What the results do not license

Do not replace the full continuation object by a density matrix entropy, a count of graph nodes, or a total over all settings someone could choose. The source, the physical carrier and the accessible tests can answer different questions. The work gives no universal detector bandwidth, inaccessible-environment boundary, preferred spacetime slicing, or unique scalar for incompatible counterfactual settings. Ethical sufficiency remains a separate argument.

## Reproducing the examples

Run **python -B verify.py** in this directory with Python 3 and NumPy. The [recorded output](checks.txt) gives the numerical checks. The [finite implementation](quantum_omega.py) builds and tests paired history matrices. The [driver](verify.py) also uses [note18.py](note18.py), a local copy of the original autonomous pulse simulator, so it works without the earlier directories. Dense arrays grow exponentially with the number of slots. A floating-point zero is never a proof of an exact or infinite-horizon claim.

The archive includes earlier research notes for context. Dates, numerical assumptions and the scope of conclusions belong to the individual notes. Some older notes point outside the research series to separate manuscript files.
