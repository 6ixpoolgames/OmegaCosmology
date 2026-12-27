# When does the power to withdraw create more possibility?

*Gradient Ethics · Working study 1 · 23 December 2026 · Developed with Sol*

**An enforceable right to withdraw can earn its entire advantage before anyone tries to use it.** In the apparatus below, overriding a withdrawal always produces more fresh output at that moment. The best policy permitting override leads after the first production round. At the second round a binding guarantee of withdrawal beats every positive override probability available to the same gate.

Give the gate access to one previously inaccessible signal and exact protection loses again. We can solve both comparisons over the full set of rules on each gate. Nobody receives a reward for respecting a decision. The sign comes from what participation starts, how long it keeps producing, and which signals can change the response in time.

[Programme](Programme.md) · [The structure of effective refusal](Fallback.md) · [Numerical checks](checks.txt) · [Code](verify.py)

## 1. A common present

A project needs a participant's equipment. The participant can keep it outside, commit it, or withdraw permission after a fault appears. Once started in good conditions, the project opens a line that produces one fresh public binary record per round. Each result is fair and independent. The line runs for the available $T$ rounds. A fault prevents the line from starting.

On a fault the equipment can instead finish one private trial for its owner. Forcing it to stay with the project enables two public trials immediately and exhausts the equipment. The emergency trials require no ongoing line. All the equipment and blank registers are present under both rules. Idle positions stay deterministically blank. The model measures the whole record through the same end under each policy.

The timing is part of the geometry.

1. A binding rule for the withdrawal gate is announced. It cannot be revised after equipment is offered.
2. The participant privately knows the chance $s$ of a personal return on a successful start. A fraction $\theta$ have $s=s_L=1/16$, the rest $s=s_H=3/4$. This is one retained random type, with one participant per experiment.
3. The participant chooses whether to enter. A fresh fair fault flag $D$ is then revealed. There is time for a withdrawal signal before the equipment locks. Other than that signal and the fact that the equipment was committed, the gate has no access to private information. Its rule on a withdrawal is fixed. The participant cannot prevent an override once committed.
4. A retained eligibility flag $K$, with chance $s$ of being one, arrives too late to affect either decision. It is drawn for everyone, including nonparticipants, independently of the fault and the gate given type. On an ordinary start $K=1$ enables one private trial in addition to the public line.
5. Count every fresh result through the common horizon. A recorded, calibrated binary source at the gate is available once under **every** outcome. Its use is specified in §3.

| Outcome | Private fresh trials | Public fresh trials through round $T$ |
|---|---:|---:|
| Outside, no fault | 0 | 0 |
| Outside, fault | 1 | 0 |
| Committed, no fault, continues | $K$ | $T$ |
| Committed, fault, withdrawal honoured | 1 | 0 |
| Committed, fault, equipment retained | 0 | 2 |

Withdrawing without a fault restores the outside arrangement if honoured. The same gate is used if needed. The no-fault participant strictly prefers continuation to an effective withdrawal. On a fault withdrawal is strictly preferred to acquiescence whenever honour is possible.

The participant maximises the expected number of its own completed trials. It places no independent value on authority, trust or autonomy. This local end is a behavioural assumption. It is deliberately different from the whole-field count, which includes private and public trials alike. The participant has no separate randomising apparatus. Deterministic choices, signals, mode changes and copies of already recorded results add no fresh entropy. The later trials are genuine conditional sources. An unused supply of bits already written somewhere would change the model.

Compare policies on this same apparatus. The physical assumptions include matched budgets and no unmodelled changes in waste, failure paths, preparation, enforcement, reputation or downstream use. This is a finite ideal mechanism. A claim about a real institution would have to establish its actual continuation laws.

## 2. Derive entry before counting the whole field

Let $p$ be the chance that the gate overrides a withdrawal, as assessed at entry under the announced rule. Outside the participant expects $1/2$ private trial. Inside it expects $(s+1-p)/2$. Thus

$$
\boxed{\text{Private gain from entering}=(s-p)/2.}
$$

A participant joins if $s>p$ and stays outside if $s<p$. At equality we check both choices. Neither optimum depends on the tie. A public policy mixture whose component is disclosed before entry is evaluated component by component. No probability distribution over possible policies is included in a history unless a physical selector produces it.

In particular, the gate need never overrule a low-return participant. A credible rule can remove the branch in which that participant supplies equipment in the first place.

## 3. The price of making the ruling

First consider a gate with one adjustable fresh binary result. It can run that trial fairly and keep its record without using it to make the ruling. All other inputs on an actual withdrawal are fixed. The gate may apply any deterministic function of the result. No other signal, private seed or unseen selector is available in time.

There are four Boolean maps of one bit. Two are constant. Either constant permits a fair trial retained in full. The two nonconstant maps give a probability $0<p<1$ of override only by setting the trial's bias to $p$ or $1-p$. Its maximum history entropy is then $h_2(p)$ bits, where $h_2$ denotes binary entropy. The ruling is a deterministic consequence of that trial, so it cannot be counted again. The source runs fairly whenever it has no work to do.

On a fault, relative to honouring the withdrawal and retaining a fresh fair trial, the largest net gain per signer is

$$
g(0)=0,\qquad g(1)=1,\qquad g(p)=p+h_2(p)-1\quad(0<p<1).
$$

The $p$ term is the expected gain of one extra completed trial on override. The last two terms record the alternative use of the gate. The discontinuity near zero is real **in this device**. A constant rule frees the binary source. A very rare override requires an almost deterministic source.

On the open interval the derivative is $1+\log_2[(1-p)/p]$ and the second derivative is negative. The unique interior maximum is

$$
p_*=\tfrac23,\qquad G=g(p_*)=\log_2 3-1\simeq0.584963.
$$

All type, fault and eligibility records contribute the same entropy $C$ under every policy. Include any other common source in $C$. Under guaranteed withdrawal the total is

$$
H_0(T)=C+1+\tfrac12(T+E s+1).
$$

The separate one is the gate trial. The last one inside the parentheses is the restored private trial in a fault. Every conditional output has been counted once.

## 4. Every policy on this gate

Let $I_s$ indicate entry. For the highest entropy realisation of a rule with override chance $p$, the exact whole-field difference in bits is

$$
\boxed{2[H_p(T)-H_0(T)]=E[I_s g(p)-(1-I_s)(T+s)].}
$$

For a continuing entrant only the fault case changes. For a deterred entrant the fault case produces exactly what it did under honour. The lost term is the ordinary start. The factor two comes from the two equally likely fault states.

* For $0<p\le s_L$, $g(p)\le g(s_L)<0$. Losing an entrant at the boundary also lowers the score.
* For $s_L<p<s_H$, only the high-return type participates. The unique best probability is $2/3$. Its doubled lead over full withdrawal is $(1-\theta)G-\theta(T+s_L)$.
* At $p=s_H$, either the remaining type withdraws from participation or the outcome is bounded by the preceding maximum. Above it nobody enters. The apparently attractive value $g(1)=1$ has no signer on whom to operate.

Consequently the high-return-only optimum beats guaranteed withdrawal exactly when

$$
(1-\theta)G>\theta(T+s_L).
$$

The reverse strict inequality makes guaranteed withdrawal superior to **every** positive override probability. This is a sign test, not a claim that the high-return-only rule is always the least bad positive rule. At equality that rule ties the guarantee. Any less efficient use of the source can only lower the corresponding score.

Take $\theta=1/4$ from one common present. Compare the same two policies through successive rounds.

| End | $H_{2/3}-H_0$ in bits | Best rule |
|---|---:|---|
| Round 1 | +0.086548 | Override with probability $2/3$ |
| Round 2 | −0.038452 | Honour every withdrawal |
| Round 10 | −1.038452 | Honour every withdrawal |

The threshold is $T=3G-1/16\simeq1.69239$ rounds. For the low-return participant whose equipment the override rule loses, no overruling ever takes place. The missed start keeps costing $1/8$ bit per round in expectation. If the apparatus has already committed to the first rule, observing the crossover does not recover the missing line.

This result survives parameter changes. With $1+v$ public trials on override instead of two, the interior gain is $vp+h_2(p)-1$, its peak occurs at $2^v/(1+2^v)$ and its maximum is $\log_2(1+2^v)-1$. The same argument holds whenever that peak lies strictly between the two types, the low-type endpoint gain is negative, and the sign inequality is strict. Physical trial numbers are integers here. Noninteger continuation entropies can also be realised by suitable conditional laws.

## 5. Change the route of one existing distinction

Consider a retained scheduling signal $W$ with rare value one of probability $\rho=1/32$, independent of the other external inputs. Include it in $C$ in **all** three comparisons. In the first configuration it cannot reach the gate. Now the gate can read it on withdrawal. The announced rule specifies both responses before entry. The participant knows the probabilities but cannot observe the realised $W$ before either decision. The signal adds no new entropy relative to the first configuration. Costs and the available binary source remain matched.

Write $u$ for the override chance on the rare signal, $v$ for the chance otherwise. The participant faces $p=\rho u+(1-\rho)v$. The conditional gain per signer in a fault is

$$
\bar g=\rho g(u)+(1-\rho)g(v).
$$

The old entry test and whole-field identity apply with $p$ and $\bar g$ respectively. The binary source can take either bias according to the signal. No entropy of the marginal ruling is added to that of the signal and the source.

**Both types enter.** Then $p\le1/16$ and $v\le2/31$. On this interval $g(v)\le0$, while $g(u)\le1$. Hence $\bar g\le\rho$. The optimum uses $u=1,v=0$ and leaves the source fair on both signals. Both types strictly enter because $\rho<s_L$. This rule beats perfect protection by $1/64$ bit at **every** end with $T\ge1$.

**Only the high-return type enters.** Since $p\le3/4$, $v<1$. Hence $\bar g\le\rho+(1-\rho)G$. Taking $u=1,v=2/3$ attains this bound with $p=65/96$, strictly between the two thresholds. Nobody entering is inferior. At either indifference threshold the two bounding cases still apply.

At $\theta=1/4$ the two best doubled gains are therefore

$$
\rho,\qquad \tfrac34[\rho+(1-\rho)G]-\tfrac14(T+1/16).
$$

The second wins after one round. The first wins after two and every later round. **Keeping the entire pool of participants remains optimal at the later ends. The guarantee of withdrawal no longer does.**

**Make the same signal public before entry.** Both types now respond to the conditional rule separately in each signal value. After the common entropy of $W$ is included, the result is a weighted average of two first-configuration comparisons. Neither can beat the original best rule. Using that rule in both cases attains the bound. At $T\ge2$ guaranteed withdrawal wins again, uniquely in terms of override probability on both positive-probability signals. This is a statement about an announced rule with known risk. It does not require deception.

| Who can use the scheduling signal? | Best override chance, round 1 | Best override chance, round 2 onward |
|---|---:|---:|
| Neither before the relevant decisions | $2/3$ | $0$ |
| Gate only | $65/96$ | $1/32$ |
| Participant before entry and gate before ruling | $2/3$ | $0$ |

The figures compare three channel arrangements. Within each arrangement all competitors have the same information and equipment. If an institution can freely install or hide a channel, its policy set is larger. Charge for that intervention before comparing institutions. Any extra accessible signal capable of supplying the same rare trigger can defeat the first architecture's conclusion about zero overrides.

## 6. Which conclusion travels?

The calculation separates three questions.

1. **Who controls the equipment after a change of mind?** At $p=0$ a withdrawal is effective. At positive $p$ it has an exception. This is a counterfactual test of control even on runs with no fault.
2. **What can still start once that fact is known?** A loss of participation can close an entire route to future work. The loss arises before anyone attempts to use the power. Its size depends on the participant's alternatives, information and policy.
3. **How much does that route produce across the whole field?** A sufficiently long run can repay the foregone immediate output. If the route remains fully populated despite a cheap exception, that protection argument for absolute enforcement disappears.

The public setting may be binding through a mechanical interlock. If the operator can revise its rule opportunistically after entry, an announcement alone cannot establish the entry probabilities. If the gate can discover the private type, accept verifiable separate contracts, compensate for lost participation, access additional randomness, or change the number of trials at different costs, the optimum must be recalculated. The present result is an existence proof with explicit restrictions. It is neither a universal case for overriding a refusal nor an empirical prediction about people.

The two strongest limitations are also useful. Lushness alone does not guarantee that a withdrawal will be honoured. And compliance in the realised histories cannot establish that consent was effective. To diagnose the latter we need the [geometry of possible refusals](Fallback.md).

## Relation to earlier work

[Coordination and refusal](../Coordination-and-Refusal-r1/Coordination_and_refusal.md) distinguished identical execution from who could change the plan. [Rulings and adaptation](../Rulings-and-Adaptation-r1/Rulings_and_adaptation.md) studied applicants who change their proposals in anticipation of control. [The last independent route](../Last-Independent-Route-r1/Last_independent_route.md) explains why a tiny fresh lottery can defeat a boundary policy. Here the institution can put the same selector to work even under an absolute rule. [Ties and continuations](../Ties-and-Continuations-r1/Ties_and_continuations.md) identified the value of knowing in advance which later responses will remain available. In this study the participant can decline to make that later decision necessary.
