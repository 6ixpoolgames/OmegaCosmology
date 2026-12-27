# What can a refusal still accomplish?

*Gradient Ethics · Working study 1 · 23 December 2026*

**The power to stop a project and the power to keep an alternative are different.** An arrangement can honour every refusal and still induce agreement by closing paths previously available to the person asked. In a finite model we can measure the largest effect this can have on any bounded local aim before specifying the content of that aim.

[Programme](Programme.md) · [Participation and withdrawal](Withdrawal.md) · [Response histories](../Ties-and-Continuations-r1/Response.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. The first distinction is control

Use one present with two physically feasible arrangements. In the first, a joint project is absent and each side can pursue its other work. In the second, a project is proposed. A participant has a channel on which to answer and possibly a later channel on which to withdraw. The project crosses a point after which its execution cannot be stopped. Hold the other side's relevant conduct fixed when checking whether a changed answer can reach that point in time.

For two binary permission signals $a,b$ that can be varied independently, require that either refusal alone prevents execution and joint permission suffices with the rest of the equipment ready. Exactly one deterministic execution rule meets those requirements, $Y=ab$. This truth table describes a particular distribution of control. It is a definition of the powers being tested. It proves no obligation to allocate them this way.

A project that is disabled independently of all messages has no effective assent channel. A project that always goes ahead has no effective refusal channel. An interlock testing only the original message can honour an initial refusal while ignoring a later withdrawal. The three arrangements can yield the very same record of agreement and execution when nobody changes their mind.

If an action takes place before the last signal can reach it, no policy relying only on that signal can stop it. A later intervention might reverse an effect, repair damage or open a substitute route. Those are different historical consequences. A control that can restore a state need not be able to prevent the original act.

## 2. The second distinction is what survives refusal

Let $X$ be a finite exogenous record with a fixed distribution. In the reference arrangement a nonempty finite set $F$ of feasible policies yields outcomes $f(X)$, each recording that the project did not run and describing what other capability remains. A policy can prescribe different responses to future discoveries. It can use only the information available by its deadlines.

In the proposed arrangement let $R$ be the nonempty set of feasible refusal strategies and $S$ the nonempty set of feasible opposing strategies. Both are finite. Include any adaptive responses and credible enforcement available within the model. Let $Z_{rs}$ denote the resulting outcome on the same interface, allowing additional noise. The opponent cannot read private information for free. One strategy must handle all the contingencies in which it may have to operate.

Define the worst chance of execution against the best refusal by

$$
a=\min_{r\in R}\max_{s\in S}P(\text{project runs under }r,s).
$$

Define the largest failure to reproduce an old course by

$$
d=\max_{f\in F}\min_{r\in R}\max_{s\in S}P[Z_{rs}\ne f(X)].
$$

Then $0\le a\le d\le1$, since execution itself rules out an exact match on this interface. An effective veto has $a=0$. Preserving every old course against opposition gives $d=0$. For that stronger property the participant can choose which old course to protect, but must then have one executable strategy that works against every allowed response. A different hypothetical rescue for every possible adversary is insufficient.

The interface must describe substantive consequences that could have been preserved. A new label saying that a proposal was made would trivially separate the histories. Count the proposal in the whole history. Do not require a refusal to make the past never have happened.

### An exact result without a preferred end

For any local test $0\le u(x,z)\le1$, put

$$
V_0(u)=\max_{f\in F} E\,u(X,f(X)),\qquad
V_R(u)=\max_{r\in R}\min_{s\in S} E\,u(X,Z_{rs}).
$$

The second expression evaluates what the participant can secure under opposition. It is a test of enforceability. It assumes no probability distribution over adversaries and makes no prediction about their behaviour.

Then

$$
\boxed{\max_{0\le u\le1}[V_0(u)-V_R(u)]=d.}
$$

**Proof.** Choose an old policy attaining $V_0$ and a refusal strategy best at reproducing it against opposition. On every match the value is identical. The largest loss on a mismatch is one. Thus the shortfall is at most $d$. Conversely choose a maximally difficult old policy $f$ and use the test $u(x,z)=1$ precisely when $z=f(x)$. The old course always succeeds. The highest success probability that can be secured by refusing is $1-d$. This attains the bound. The lower bound needs only a yes-or-no test.

This extends the [response comparison](../Ties-and-Continuations-r1/Response.md) to a contest over a fallback. No enumeration or average of possible purposes enters. If a physical mechanism can append $B$ fresh binary trials exactly when a test passes, the largest guaranteed loss in **additional** expected log breadth for these tests is $Bd$. The apparatus must actually be able to check the relevant facts. Include any changes to the initial record, costs and other outputs separately. The opposing rule that minimises private success need not minimise whole-field lushness.

## 3. How agreement can be produced by subtraction

Take the important special case where every refusal strategy under consideration stops execution under every allowed response. All feasible ways of declining are represented. Let an unchanged offer, if accepted, give a sure local score $t\in[0,1]$. Compare a version that leaves the reference fallback available with a version that changes only the consequences of declining. Use the same local criterion in both. Suppose the participant chooses the greater secured value.

**There exists a bounded end and an unchanged offer for which the participant switches from strict refusal to strict acceptance if and only if $d>0$. The supremum width of the interval of offer scores that can produce the switch is $d$.**

Indeed, for a fixed end that interval is

$$
V_R(u)<t<V_0(u).
$$

Its length, if positive, is the loss on declining. Section 2 supplies an attaining end with interval $(1-d,1)$. One can realise $t$ as the expected completion of a private trial with a fixed success probability, or choose a fixed payoff on the disjoint execution outcome. With a restricted class of attainable offers the interval must contain an available one.

The end used for the lower bound can be quite specific. It proves **existence** of someone vulnerable to the change, not that anyone who actually agreed was induced to do so. A particular participant's reasons and information require a separate account. Agreement produced by worsening an alternative also need not be a deliberate threat. Establish who changed the fallback and which alternatives were physically available.

### An example with a future purpose

An independent workshop can keep two tools ready until a fair late diagnostic reveals which will be needed. Under the original procedure it uses the indicated tool and finishes its own job with certainty. The proposed joint job offers the workshop a fixed $3/4$ chance of completing a job. The workshop cares only about completion.

* In the first arrangement declining keeps both tools available. The participant strictly declines.
* In the second arrangement the participant can still stop the joint job with certainty. But on declining, the booking system requires it to release one tool before the diagnostic arrives. Either tool may be kept. No advance selection can beat $1/2$. The participant strictly agrees.

Here the interface records whether the joint job ran and which tool the workshop could supply when needed. The old rule could supply either tool in response to the diagnostic. Fixed choices of each tool are still available. The contingent response has been lost, giving $a=0$ and $d=1/2$. Both the early and the late decision face two named options. Their timing determines which policies exist.

If both procedures are run only with participants who agree, the project operator can observe identical executions. The missing alternative is revealed by an intervention on refusal. That is why actual agreement by itself tells us so little.

## 4. Where the argument stops

The same numbers can describe a booking deliberately withdrawn to secure agreement or a tool genuinely needed elsewhere. The structural test identifies the contraction, its timing and who can impose or resist it. An attribution of wrongdoing requires the counterfactual alternatives, their other consequences and a reason for evaluating them. Whole-field accounting includes the work made possible by the released tool.

The comparison assumes a physically specified reference course and a common outcome interface. It does not select an entitlement from all possible baselines. The assumption that each old course yields a definite result given the common conditions also matters. When only random outcomes are available, matching one particular unobservable random seed may overstate loss. Compare accessible outcome laws instead.

This is a result about effective control and the opportunity to refuse. It is not a complete definition of informed consent, coercion or legitimacy. The separate [participation experiment](Withdrawal.md) asks when retaining such control changes the sign of a whole-field comparison.
