# Telling quantum states apart (Watrous)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/watrous.html)

> John Watrous's 2018 textbook on quantum state discrimination, fidelity, Uhlmann's theorem, and quantum entropy; cited in Book I v5.2 as reference [6] for Appendix A on quantum records.

*Entry (generated):* **outside** · status **cited** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **The Theory of Quantum Information** (quantum information theory, 2018): a mathematical textbook covering quantum state discrimination, fidelity, Uhlmann's theorem, and quantum entropy.
> [Wikipedia](https://en.wikipedia.org/wiki/Quantum_state_discrimination); key book: [Watrous 2018](https://doi.org/10.1017/9781316848142) (free chapters: [Ch. 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), [Ch. 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf)).

| Facts | |
|---|---|
| Field | Quantum information theory |
| Originator | John Watrous (*The Theory of Quantum Information*, Cambridge University Press, 2018) |
| Relation to the framework | Cited (reference [6] in Book I v5.2) |
| First appearance in the sources | 15 December 2026, Book I v5.2 (LLM-written draft) |
| Last updated | 16 December 2026 |

### What it is

John Watrous's *The Theory of Quantum Information* (2018) is a graduate textbook presenting the mathematical foundations of quantum information. Chapter 3 treats the distance and similarity of quantum states and channels: optimal state discrimination (the Holevo–Helstrom theorem), fidelity between density operators, and Uhlmann's theorem relating the fidelity of two mixed states to the maximum overlap of their purifications. Chapter 5 treats classical and quantum entropy and source coding, including the Holevo information of an ensemble of quantum states, which enters Holevo's bound on the classical information a quantum register can hold.

### How the framework uses it

Book I v5.2 explicitly **cites** Watrous (2018), Chapters 3 and 5, as reference [6] in `manuscript (20_References)` for three results in Appendix A:

- **Single-use distinguishability** (`manuscript (13_Records)` §A.2): a qubit admits only two perfectly distinguishable orthogonal states in any chosen basis, so bounding alphabet size still leaves open which physical question and operations define a record.
- **Holevo information of a signal** (`manuscript (13_Records)` §A.4): the information a quantum state $R(x)$ carries about a physical source label $x$ is the Holevo quantity $\chi = S(\sum p(x) R(x)) - \sum p(x) S(R(x))$, evaluated for two equal-prior pure marks with overlap $s$.
- **Aligning consequence states** (`manuscript (13_Records)` §A.5): acting unitarily on a controlled set $S$ aligns two pure consequence states exactly when their reduced states on the untouched complement $B$ agree; "More generally the largest attainable absolute overlap is the unsquared fidelity of the two marginals on B, by Uhlmann's theorem."

### Where the framework differs

Appendix A uses Watrous strictly as a standard mathematical reference for finite-dimensional quantum information facts; it makes no claim to extend or revise Watrous's theorems (compiler). The framework's own step is interpretive: using these bounds to define which physical records count as distinguishable histories and to price the joint control required to erase a distinction between two futures.

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Cited as Ref [6] (Ch. 3 and Ch. 5) for distinguishability, Holevo quantity, and Uhlmann's theorem | `manuscript (13_Records)` §A.2, `manuscript (13_Records)` §A.4, `manuscript (13_Records)` §A.5, `manuscript (20_References)` |

### Sources

| Source | Supports |
|---|---|
| `manuscript (13_Records)` §A.2, `manuscript (13_Records)` §A.4, `manuscript (13_Records)` §A.5 | Citations of Ref [6] for qubit distinguishability, Holevo quantity, and Uhlmann's theorem |
| `manuscript (20_References)` | Full citation entry [6] linking Watrous Chapters 3 and 5 |
