# Manufactured access and the thermal comparison

*Omega Cosmology · research note 1 · 13 December 2026*

**Result.** In a finite reversible stochastic system, steering an initially available resource towards configurations that offer better subsequent access can beat immediate full thermal dispersal in total history entropy. The lead can be strictly positive even when all post-launch event rates are identical, the support never changes, all reverse transitions are available and the two policies approach precisely the same equilibrium. No permanent rate difference is needed.

**Boundary.** The proof concerns a declared physical model and a declared history observable. We give a finite quantum implementation of its recorded histories, and another implementation with the same visible law whose complete random input history removes the entire gain. Equilibrium and path probabilities at one level alone cannot establish a positive whole-field verdict for a physical apparatus. This is a sufficient-condition result and an obstruction to overinterpreting it.

## 1. What is to be beaten?

Use bits for the log of the effective number of histories. Fix the initial state, a finite set of energy-degenerate configurations, the allowed operations at launch, the physical state recorded and the post-launch law. Under the thermal reference the launch disperses probability uniformly across the configurations. This is the maximum entropy distribution on that energy shell. The alternative uses the same opportunity to bias entry into one region. Both subsequently evolve without further choice. The launch result counts. Discarding it would give construction free admission.

This is a contest against immediate equilibration on a given substrate. It does not compare all possible thermal hardware, nor a rival allowed to redesign the laws at every step. If every tick a rival really has independent uniform access to every permitted successor of a regular tree, the counting bound already makes it unbeatable on that tree. A physical claim needs the same feasible interventions on both sides.

## 2. General result for one launch

Let P be a finite irreducible aperiodic transition matrix with uniform stationary law u on m states. A symmetric matrix suffices when the connectivity and aperiodicity conditions hold. Define the column g by g(i) = H(P(i,·)), the stationary rate h = u g and the offset vector

    b = Σ from t = 0 to infinity of P^t (g − h 1).
    (I − P)b = g − h 1,       u b = 0.

The series converges by finite-state mixing. For a distribution q reached by a single recorded launch followed by n steps of P, the chain rule gives

    L_n(q) = H(q) + Σ from t = 0 to n−1 of q P^t g.

L here is measured in bits, not effective numbers. Subtract the same expression for u before taking the limit. The infinite-horizon difference is exactly

    Δ(q:u) = (q − u)b − D_KL(q || u).                          (1)

The first term measures the gain from which states are reached. The second is the entropy of the initial breadth surrendered. The logarithms in the divergence are base two. A launch with further independent or hidden records needs the additional terms in §7.

**Existence theorem.** If all one-shot launch distributions are feasible, uniform dispersal can be strictly beaten if and only if the row entropies g are nonconstant. An arbitrarily small feasible bias towards a higher-offset state at the expense of a lower-offset state suffices.

**Proof.** The Poisson equation and centring imply b is constant exactly when g is constant. Transfer probability δ from j to i where b(i) > b(j). The gain is δ times the difference of the offsets. At u the divergence has zero first derivative in any direction preserving total probability. Its cost is of order δ squared. For sufficiently small positive δ the gain is strict. If b is constant the first term vanishes and divergence cannot be negative. More generally the exact optimiser is

    q*(i) = 2^b(i) / Σ_j 2^b(j).
    max Δ = log₂[(1/m) Σ_i 2^b(i)].

Substitution in (1) expresses the shortfall from this optimum as D_KL(q || q*). No optimisation across different deadlines is used. This is a single limiting policy.

**Why this helps.** The premises refer to one-step physical transition probabilities, connectivity and feasible preparation. They do not assume the long-run order. For constrained access the sufficient local condition is an allowed direction v with v b > 0 and no other cost at first order. Fixed overheads must instead be charged against the actual finite advantage. For a nonuniform equilibrium, H(q) − H(π) has an extra energy-dependent term. Equation (1) is a uniform-shell result.

This uses the finite offset argument in the earlier Omega formal appendix. The additional step is to optimise the launch itself while charging for the histories discarded at launch. The result concerns history entropy. No ordering of ethical value has been proved.

## 3. A reversible eight-state construction

Use three two-position degrees of freedom (g,x,y), for example three excitations each confined to a pair of equal-energy sites. The gate g changes which of two paths is kinetically favoured. Each elementary jump flips a single bit. The gate can switch in **both** directions at every configuration. All bit flips have their own reverse. All configurations have equal energy. Let r = 0.02, e = 0.01.

| Current gate | Flip g | Flip x | Flip y |
|---|---:|---:|---:|
| 0 | r | (1−r)e | (1−r)(1−e) |
| 1 | r | (1−r)/2 | (1−r)/2 |

Call this matrix K. At fixed time steps use P = (I + K)/2. This adds an equal probability of staying put everywhere. For continuous time use the generator K − I in units of one jump per unit time.

Every edge has exactly the same forward and reverse probability or rate. In particular changing x or y does not change g. The law is symmetric, connected and, in the time-step version, lazy. It obeys equilibrium detailed balance. In thermal language the gate changes symmetric kinetic factors, not the energy difference across an edge. A symmetric barrier on each edge can encode these rates in an activated-rate model. This does not derive the barriers from a specified microscopic material. The size of the effect is an input about kinetics, not an assigned reward for organisation.

The activity control is exact. Every state has total jump rate one in continuous time, and probability one half of moving per discrete tick. The mean number of events, their full waiting-time law and the number of immediate successors agree. The faster path loses exactly the rate gained by the slower path. No independent extra channel is appended to the favoured option.

Write H₂ for binary entropy. Conditional on a jump, gate 1 supplies more uncertainty about the direction of that jump by

    G = (1−r)[1 − H₂(e)] = 0.900822726822007 bits.

Per time step the row entropy gap is G/2. If the post-launch difference in the probability of gate 1 is d, after t ticks it is d(1−r)^t. Summing the product gives the exact benefit per unit initial gate bias,

    R_n = G [1 − (1−r)^n] / (2r),       R_infinity = 22.52056817055 bits.

This is a transient occupancy effect. The underlying gate equilibrium is 1/2 under either option. Even gate 0 can immediately reach every direction that gate 1 can. In particular spontaneous access has not been excluded.

### 3.1 Maximum initial thermal dispersal

Start from a specified configuration 000. One launch can disperse the state over all eight configurations or route it to a selected one. Both launches admit symmetric stochastic kernels: for any desired distribution q from 000 take the random bitwise addition of a mask drawn from q. The kernel is a mixture of self-inverse bit permutations and preserves the uniform distribution. Both use the same initially localised resource. There is no reset of a thermal state to a pure state. Section 6 gives a unitary implementation with an explicit finite record supply.

Give the thermal launch all three bits of initial breadth. Targeted launch sets (g,x,y) = (1,0,0) with certainty. Then d = 1/2 and the cost is three bits. A second access policy randomises x and y fully while putting g at 1. It spends just one bit. The complete comparison at tick n is

    Δ_n = R_n / 2 − C,       C = 3 or 1 respectively.

| Ticks after launch | Exact target minus thermal | Gate only minus thermal |
|---:|---:|---:|
| 0 | −3.0000 | −1.0000 |
| 5 | −1.9181 | +0.0819 |
| 15 | −0.0562 | +1.9438 |
| 16 | +0.1101 | +2.1101 |
| 100 | +6.7670 | +8.7670 |
| Limit | **+8.2603** | **+10.2603** |

Uniform dispersal also beats or ties **all** one-shot releases whose probability of gate 1 is at most 1/2. Any such launch gives no more than three initial bits and no positive subsequent occupation advantage. Thus the construction beats the optimum of that whole restricted class. Policies able to favour gate 1 are the manufactured-access class in this model. The optimum does not require certainty.

A reader can object that the two launches accomplish different numbers of elementary moves, or that construction has to compete for time under the same local constraints. The next comparisons remove those privileges.

### 3.2 One local stroke, identical support

Require exactly one flip at launch. From 000 choose g, x or y with probabilities q, (1−q)/2 and (1−q)/2. The unbiased launch uses q = 1/3 and is uniform over every possible one-flip result. The directed launch uses q = 0.9. All reverse moves are still present. For the shared post-launch law,

    Δ_n = (q − 1/3) R_n − [log₂ 3 − H₂(q) − (1−q)].

The directed launch pays 1.0159669 bits, trails through four further ticks, leads at five, and settles 11.7456884 bits ahead. Both options make exactly one initial move. At each later tick the probability of moving is identical for every possible current state. Turning off the effect of the gate (e = 1/2) leaves a loss equal to the entire cost. Making the gate switch too rapidly (r = 1/2 with e unchanged) leaves a loss of 0.7555250 bits. The mechanism can fail while respecting all of the equilibrium requirements.

### 3.3 A thermodynamic distinction

Three lost bits of initial history are not three bits of heat. Under a uniform equilibrium on eight equal-energy states, a definite state carries three bits of relative entropy to equilibrium. Immediate mixing expends this localisation. A deterministic permutation retains it in a different place. The gate-only allocation retains one bit. Under isothermal bookkeeping, multiply relative entropy in bits by k_B T ln 2 for the corresponding nonequilibrium free energy. All options start with the same amount and converge to the same zero excess. At fixed state energies the ideal jump heat and driving work from varying state energies vanish. Changing barriers or operating a physical switch can require work and produce entropy in an external controller. Those costs do not follow from these transition rates.

## 4. Finite-duration, single-bath Markov protocol

Replace the single stroke by one unit of time under a continuous-time generator with total exit rate one. It flips g at rate z and x and y each at rate (1−z)/2. Select z = 0.9 or z = 1/3. Thereafter use the same generator K − I forever. Both preparation protocols start at 000, have the same support and satisfy pairwise detailed balance at all times. Only the routing during the first unit differs.

During preparation g flips as a two-state process at rate z. The excess probability of occupation of gate 1 at the switch is

    d = [exp(−2/3) − exp(−1.8)] / 2 = 0.1740591154.

It decays subsequently as d exp(−2rt). The first unit costs C = log₂ 3 − H₂(0.9) − 0.1 bits on average. The complete clocks have the same unit-rate Poisson law. Counting the directions of all jumps conditional on their times, the lead at a further duration t is

    Δ(t) = −C + d G [1 − exp(−2rt)] / (2r).

The lead crosses zero after a further 7.49998 time units and tends to **+2.90394327 bits**. The long-run rates are equal. This compares conditional jump identities and equal clock laws, without assigning a finite entropy to an exact real-valued jump time.

### A finite pulse theorem, including optimisation over schedules

Allow arbitrary deterministic, state-independent routing schedules during the first unit of time. At time t let the three flip rates be z(t), x(t), y(t), nonnegative and summing to one. They apply from all current states. There is no observation or feedback. All admissible schedules have exactly the same Poisson clock.

Let a be the integral of z over that unit. The gate is toggled by an inhomogeneous Poisson count of mean a, so the probability of ending open is (1 − exp(−2a))/2. Equivalently solve the two-state forward equation. Thus every schedule of the same a has the same subsequent advantage. Its entropy of launch directions conditional on the clock, averaged over clocks, is the time integral of the three-way entropy of its rate vector. Concavity bounds this by the entropy of the average vector. At fixed a the bound is achieved by constant rates a, (1−a)/2, (1−a)/2.

With b₀ = 1/3 and R = G/(2r), the greatest total advantage at a given a is therefore

    D(a) = R[exp(−2b₀) − exp(−2a)]/2 + H₂(a) + 1 − a − log₂ 3.
    D'(a) = R exp(−2a) + log₂[(1−a)/(2a)].

For every r strictly between zero and one and every e in (0,1) other than 1/2, G is positive. Therefore D(b₀) = 0, D'(b₀) > 0 and D is strictly concave. A small bias always beats the maximally random local routing. The derivative tends to negative infinity as a approaches one. There is a unique optimal constant pulse, here a = 0.8800036881, with a 2.9083469372-bit lead. It also beats all schedules with a ≤ b₀. There is no requirement to choose a different policy at each horizon.

The same strict finite-pulse advantage survives sufficiently fine fixed-cadence sampling by the cadence limit below. The optimisation theorem is for the identical clocks and recorded jump directions. A state-dependent feedback competitor, a redesign of the material or a non-negligible physical cost of adjusting the rates changes the optimisation problem. The open-loop controls can be selected in advance and require no knowledge of the realised jumps.

### Checking the cadence limit separately

At fixed sampling interval δ = 1/m use exp(δQ) for each appropriate generator Q. Let C_δ be m times the difference of the thermal and directed preparation row entropies. Each preparation kernel has spatially constant row entropy. Let G_δ be the post-launch gap between gate-1 and gate-0 row entropies of the sampled matrix. For the full sampled state history, the limiting difference is exactly

    Δ_δ = −C_δ + d G_δ / [1 − exp(−2rδ)].

For a finite chain of equal unit escape rates, each row entropy at spacing δ is the binary entropy of a move plus δ times the jump-direction entropy up to O(δ² |log δ|). This follows by expanding the matrix exponential. Multi-jump outcomes first enter at order δ². The common move term cancels. Consequently C_δ tends to C and G_δ/δ tends to G, giving the same +2.90394327-bit limit. The infinite-horizon difference is taken first. Separate absolute histories diverge as time resolution increases.

| Sample spacing | Computed limiting difference in bits |
|---:|---:|
| 1 | 2.29766 |
| 1/4 | 3.35180 |
| 1/16 | 3.22943 |
| 1/256 | 2.94951 |
| 1/32768 | 2.90463 |

The cadence dependence is real. This convergence result concerns time sampling of the same eight-state process. It gives no invariance under refinement of the physical state space.

## 5. What thermodynamics did and did not supply

For a fixed uniform energy shell there are no energy differences to exploit across an edge. We use an initially localised state and the ability to route a finite preparation. The subsequent dynamics are a bidirectional thermal relaxation. The thermal equilibrium is the same in both arms. The thermal launch maximises immediate entropy. The stationary physical measure need not maximise the entropy of a history beginning from the prepared resource.

Detailed balance constrains rate ratios. It does not prescribe the symmetric kinetic factors. A structure that changes those factors is one physically admissible mechanism at the level of stochastic thermodynamics. The model specifies a constitutive kinetic effect and then derives its total return. It does not demonstrate how to assemble the hardware from initially undifferentiated matter, what a controller costs at a finer level, or whether our universe supplies this law as its fundamental history measure.

See C. Maes, [Local detailed balance](https://arxiv.org/abs/2011.09200), on the scope of local detailed balance, and U. Seifert, [Stochastic thermodynamics, fluctuation theorems and molecular machines](https://doi.org/10.1088/0034-4885/75/12/126001), on stochastic thermodynamic accounting. These sources supply background. The specific comparisons here are calculations for this note.
## 6. A finite unitary realisation with explicit records

Here is a stronger test than merely specifying a stochastic matrix. Take a finite n and keep a blank three-qubit launch register plus n blank two-qubit records for the post-launch steps. The same registers and initial three-bit device state are supplied to both policies. All the logical states can be put in energy-degenerate subspaces. The blank records are a resource. Their initial purity is common and finite for each n.

For the launch, rotate a blank register into a vector with amplitudes equal to the square roots of the chosen mask probabilities. Add the mask to the state by bitwise exclusive-or without changing the register. For a subsequent tick in state s, prepare the next blank register in a superposition over four labels, stay, flip g, flip x or flip y. Their amplitudes are the square roots of the corresponding probabilities in P(s,·). The preparation is controlled on the current state. Then apply the indicated permutation to the device, keeping the label.

Each rotation on the blank has an orthogonal completion, for example the Householder reflection used in the code. Controlled rotations and controlled permutations are unitary. For each initial state the next record label uniquely specifies the next state, and vice versa. Distinct histories end in orthogonal records. By induction the squared amplitude of a complete record is the product of the stipulated conditional probabilities. The final device state is fixed by its record. Counting the whole final record and the device adds no duplicate bits. A common circuit can select the launch rotation by a fixed program register, conditioned on the option, with all later gates identical. The proof needs no independent unobserved classical random source.

At 16 subsequent ticks the exact-target policy has the positive advantage in §3.1, within a register budget of 35 blank qubits and a three-bit device in either arm. The gate-only policy already leads at five ticks. For the single-flip case, two launch qubits suffice and the code also enumerates the complete amplitudes through six subsequent ticks. The positivity can be obtained in finite time and with finite memory.

This is a statement about a specified orthogonal record family, a possible unitary dynamics and its Born weights. The thermal launch produces an exactly microcanonical reduced device state by entanglement. The joint pure state is not a global thermal ensemble. A physical thermalisation experiment cannot be identified with this preparation merely by matching the reduced density matrix. A closed unitary state has constant von Neumann entropy. The entropy here is Shannon entropy of distinguishable recorded paths. A finer account of preparation, a different family of records or eventual loss of record separation requires its own analysis.

Any common subsequent continuation with equal conditional entropy on both sides preserves a finite lead; a specifically designed finite circuit can leave the completed records invariant. Unbounded running of this particular recording scheme would require unbounded memory or a separate analysis of reuse. This construction proves neither that free blank registers exist on demand nor that an autonomous, finite, closed system can record unlimited new independent bits.

## 7. The microscopic qualification can be demonstrated exactly

For the rational single-stroke laws in §3.2 there is a different realisation. Supply a uniform index with 60 possibilities at launch, then a fresh uniform index with 10,000 possibilities per tick. For each index and state deterministically choose a flip or stay according to the interval lengths prescribed by the corresponding row. Use the same set of indices for flipping g from either value of g. Among the remaining indices the x and y selection depends only on g. Each fixed-index map is its own inverse. It is a reversible permutation. The program verifies all the permutations and the resulting kernels.

If the indices themselves are retained as distinct physical alternatives, the complete history has entropy log₂ 60 + n log₂ 10,000 for either launch. All device changes are determined by the indices and the known initial state. The apparent 11.7457-bit improvement in the projected device account is exactly absorbed by the difference in unresolved index histories. One can realise the common random indices by orthogonal uniform records if a quantum rather than a classical source of alternatives is required.

If instead the entire sequence is preloaded and fixed in the exact present, no new branching is due to those indices. Either interpretation gives a tie at this level. This is a different implementation, not a refinement that every implementation must admit. It is a direct counterexample to inferring a strictly positive whole-field advantage from a reduced stochastic matrix and detailed balance alone.

More generally, let X be the measured path, Z all other retained distinctions of the complete path. At a fixed horizon exactly

    ΔH(X,Z) = ΔH(X) + H_access(Z | X) − H_thermal(Z | X).

Thus a sufficient margin for the maximum-dispersal example with one-bit preparation cost is that the conditional deficit in the rest of the field remain strictly below 10.26028 bits in the limit, with a nonvanishing margin. For the continuous model it is 2.90394 bits at the specified limiting resolution. One must compare histories with compatible definitions and limits. Energetic cost in joules cannot simply be subtracted from a history entropy in bits.

## 8. What to try to falsify next

1. Derive the two routing regimes from one time-independent physical interaction with a finite control degree of freedom. Allow the controller to decay and to be reached spontaneously. Include every preparation and reset record.
2. Give a thermal competitor the same material inventory and clock. Optimise over passive designs and controls with identical information and work resources. Distinguish immediate equilibrium of a fixed substrate from the best thermal apparatus that can be built.
3. Resolve or bound the missing conditional term in §7 on an explicit criterion for physical history distinctions. Match the random-source control as a negative case. Demonstrate why the relevant physical realisation has residual branching rather than a mere rearrangement of common input alternatives.
4. Add one further stage at which an accessible mode constructs another gate. Disable that link without removing the same resources from the rival. The single gate establishes an access effect, not recursive generativity, agency or any moral ordering.

## Reproduction

Run `python -I verify.py` with NumPy. The script writes three CSVs. It checks stochasticity, symmetry, common activity, entropy differences against the finite matrix calculation, the limiting Poisson equation, convergence under time sampling, two negative controls, permutation lifts and unitary completions. The proofs supply the asymptotic claims. The checks use floating-point arithmetic.

- [Calculation and tests](verify.py)
- [Full-equilibrium launch comparison](equilibrium.csv)
- [Single-stroke comparison](single_stroke.csv)
- [Continuous-time sampling checks](cadence.csv)
- [Test output](checks.txt)

The original Omega project anchors are Appendix A §§A.2–A.3 of the formal core, the probability-shaping panel of 12 November 2026, the 29 November activity and compression tests and the review of the steward proposal. This note is separate from the manuscript.
