# How much can a centre do by correcting exceptions?

*Companion to [compulsion](Compulsion.md) and [the signal test](Leaks.md).*

**A channel too weak to justify changing a single local choice can carry enough information to correct almost every mistake in many choices together.** The same channel can still be too weak to replace the sources of those choices.

Take $n$ independent copies of the workshop. All work is compulsory. Each local project $L_i$ is a fair bit. Its counterpart $T_i$ differs with probability $p$, independently of $L_i$. Write $E_i=L_i\oplus T_i$ for the need to change. The centre learns the vectors $L,T$ before sending $n$ binary signals, each independently reversed in transmission with probability $\eta$. Assume $0<p,\eta<1/2$.

The centre can encode any joint message. A common receiver can use all its connected project inputs and all the received signals before installing the final projects $G$. No other input conveys fresh information. All codes are fixed in advance. Every fitting pair gives eight independent fair trials. The objective is to minimise the expected fraction of mismatches. This grants enough time, contact between sites and storage for joint operation. The number of noisy signals is unchanged. A physical comparison must charge any extra facilities needed to pool them.

## 1. The exact point at which pooling starts to help

First keep every local input connected. For one signal the largest likelihood ratio between any two commands at any received value is $(1-\eta)/\eta$. For $n$ signals the largest ratio is

$$
\Lambda_n=\left(\frac{1-\eta}{\eta}\right)^n.
$$

Fix all proposals $L$. For any site $i$ the distributions of the entire received word given $E_i=0$ and $E_i=1$ are mixtures of channel rows. Their ratio at any word is still at most $\Lambda_n$. Thus the [signal test](Leaks.md) rules out any strict gain from changing any subset of projects if $\Lambda_n\le(1-p)/p$. At strict inequality every optimum keeps all proposals against every command.

Conversely, use every signal to send one selected site's need to change. Reverse that proposal only if every received bit calls for reversal. The gain in expected fits is $p(1-\eta)^n-(1-p)\eta^n$. Hence, even allowing arbitrary joint rules,

$$
\boxed{\text{Some correction improves the whole}\quad\Longleftrightarrow\quad
\Lambda_n>(1-p)/p.}
$$

At $p=1/20,\ \eta=1/10$ the required odds are 19. One signal supplies at most 9. Two can supply 81. The two-site gain is $0.05(0.9)^2-0.95(0.1)^2=0.031$ fits, or **0.248 additional whole bits**. The second site is left protected.

For these numbers that construction is optimal for two sites. Conditional on $L$, there are four error patterns and four messages. For each of the $4^4=256$ encoders, choose the more probable value of each error bit after each received word. [Exact enumeration](verify.py) finds eight maximising encoders. Each sends one site's need using opposite two-bit words and ignores the other need. There are no ties in their optimal decodings. Randomisation cannot improve the result. Which site is protected can depend on the proposals if the encoder and decoder both see them.

## 2. How many local inputs must survive?

Let a fixed subset $A$ of $m$ original local inputs reach the receiver. The rest are disconnected. Select the connections before the proposals arise. The centre still knows everything. Write $a=m/n$, let $d$ be the expected fraction of final projects that fail to fit, and let

$$
h(u)=-u\log_2 u-(1-u)\log_2(1-u)
$$

be binary entropy in bits, with zero terms taken by continuity.

**A bound for every finite block.** Given the surviving inputs, the uncertainty about the $m$ corresponding targets is $m h(p)$. The remaining targets are independent fair bits. If $Y$ is the received word, it supplies at most $n[1-h(\eta)]$ bits about the targets. Indeed its conditional entropy is at most $n$, and given the sent word the independent noise still contributes $n h(\eta)$. Independent common tapes may be conditioned on throughout. Thus

$$
H(T\mid L_A,Y)\ge n-m[1-h(p)]-n[1-h(\eta)].
$$

The error vector $T\oplus G$ together with the receiver's information determines $T$. The sum of the error bits' individual entropies is at most $n h(d)$ by concavity. Consequently

$$
\boxed{h(d)\ge h(\eta)-a[1-h(p)].}
$$

With no local input, $d\ge\eta$ is sharp. Send the targets directly. Even after arbitrary pooling the centre cannot improve on **7.2 bits per site** if it has to supply all the direction itself. The same lower bound applies to imposing a fresh independent fair vector of commands even when every local input remains connected.

For vanishing average error the fraction connected must satisfy

$$
\boxed{\liminf_{n\to\infty}\frac mn\ \ge\ a_{\min}=\frac{h(\eta)}{1-h(p)}.}
$$

Here the box gives the threshold. If it exceeds one, vanishing error is impossible with these channels. At $p=1/20,\ \eta=1/10$ it is **0.657222**. A little over 65.72 percent of the original project inputs suffice in the limit. With all of them present the centre can approach **eight bits per site**. The next section proves attainability.

This is a count of preselected individual lines. If the receiver has an arbitrary substitute record $Z$ in their place, the general necessity is $I(T;Z)\ge n[h(\eta)-h(d)]$ for the same independent channel. The translation into a percentage of people or wires then requires a new argument.

## 3. A direct construction for large groups

Where the local proposal is available, describe only whether it needs changing. Elsewhere describe the target itself. These data have

$$
n-m+m h(p)
$$

bits of entropy. If $a>a_{\min}$, this is strictly less than $n[1-h(\eta)]$. The gap permits both description and protection against channel errors.

Here is a finite counting proof of the limit. Keep the correction words whose fraction of ones is at most $p+\delta<1/2$. Their probability tends to one by the variance bound for independent bits. There are at most $(m+1)2^{m h(p+\delta)}$ such words, since $\binom mj\le2^{m h(j/m)}$ by the binomial expansion at probability $j/m$. Include all $2^{n-m}$ possibilities at the disconnected sites.

Assign each retained description an independent uniformly random $n$-bit word during design. On reception accept a unique assigned word within distance $n(\eta+\delta)$, where $\eta+\delta<1/2$. The probability that the transmitted word is farther away tends to zero by the same variance bound. Every other assigned word is independent of this received word. By counting the possible error patterns the average chance of any false candidate is at most

$$
(m+1)(n+1)\,2^{\,n-m+m h(p+\delta)+n h(\eta+\delta)-n}.
$$

For sufficiently small $\delta>0$ and a strict rate gap this tends to zero. Some fixed code does at least as well as the average. The operating apparatus needs no random code selection. This establishes vanishing probability of any error with a strict gap.

At the threshold, omit a small fraction of the target positions from the description, leaving all $n$ signal uses available. The omitted positions may all fail. The reduction in required bits is at least $h(p)$ per omitted position. Apply the strict-gap construction to the rest and let the fraction omitted tend to zero along a sequence of increasing blocks. This proves vanishing **average** error at the boundary. It does not guarantee exact delivery of every position.

## 4. How faithful must a replacement be?

Disconnect **all** original end setters. In their place, give the receiver and the centre a proxy $Z_i=L_i\oplus R_i$ at each site, where the $R_i$ are independent errors with probability $r\le1/2$, independent of all other inputs. Assume equal costs and the same remaining records. This is a test of a particular kind of copy. It need not have goals of its own.

The chance the proxy disagrees with the counterpart is

$$
p'=p+(1-2p)r.
$$

For one isolated site the best mismatch probability is $\min(p',\eta)$ by [the same four responses](Compulsion.md). At $p=0.05$ and $\eta=0.10$, any positive copying error costs something. The loss is $8\min(0.9r,0.05)$ whole bits. A perfect copy removes this advantage of the original source entirely.

For large groups use the preceding proofs with $p'$ replacing $p$ and $m=n$. Vanishing mean error is possible exactly when

$$
\boxed{h\big(p+(1-2p)r\big)+h(\eta)\le1.}
$$

With the same numbers the threshold is $r=0.07841394\ldots$. Even a substitute that differs from the original on seven percent of decisions can attain the same limiting eight bits per site. At eight percent the residual error is bounded away from zero. For example, the bound in §2 gives $h(d)\ge h(0.122)+h(0.10)-1>0$.

This is equality of limiting production rates under the stated cost and record assumptions. A finite loss can remain, and the replacement need not respond to subsequent independent revisions. We have granted the substitute a specific correlation with the earlier source. Actually constructing it after eliminating the source is a separate [replacement problem](../Branch-Point-r1/Universality.md). A sensor that can directly read the target would do better still.

## 5. What the centre obtained

In the many-site limit the institution can recognise and correct rare disagreements while depending on the work already done by the local sources. Directing an arbitrary independent collection of ends requires more information than correcting an existing pattern. A centre judged only on ordinary performance can therefore look fully in command even when it could not impose a different programme.

Information can survive in a sensor, a copy or another controller. The percentage above measures the requirement under the stated connections. It gives no percentage of people who must have unconditional authority. The one-site protection result depends on the deadline that prevents pooling. The large-group result depends on sufficient time to pool. Both calculations use the same objective.

[Finite checks](checks.txt) · [Source](verify.py)
