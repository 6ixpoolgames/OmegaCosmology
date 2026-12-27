# When does recovery have a sharp threshold?

*Companion to [the cost of instantiation](Instantiation.md).*

Two installations require exactly the same information from the active participant. One runs only if every setting is right. The other runs each correctly set part independently. This difference alone can change a sharp threshold into a continuous curve.

## 1. A deadline for the complete response

After the archive is made, the active participant learns $n$ independent fair bits $X$ that specify the required settings. Give the participant an opportunity to send the archive any $b$ bits before contact ends. By the deadline, at most $K$ proposals can be tested, each specifying a complete response. The apparatus can recognise a correct response among them. There is no other timely source of information or feedback. Use $K=1$ for a single irreversible submission.

Hold the communication and testing resources fixed in comparing recovery rules. Include the original draws in both histories. A successful installation runs $n$ additional fresh fair trials. Every setting and message is a function of the common draws and the agreed rule. The difference in whole-history entropy comes from the extra trials. Independent random tapes, if used, are present on both sides. The [price calculation](Instantiation.md) separately asks whether to pay for these resources.

For each of the $2^b$ possible updates there are at most $K$ proposed answers. Across all updates at most $2^bK$ different answers can succeed. Conversely divide that many answers, or all of them if fewer, into lists of size at most $K$. Send the index of the list containing the right answer when covered. This attains

$$
\boxed{P_{\rm all}=\min(1,2^{b-n}K).}
$$

For an arbitrary prior, cover the most probable $2^bK$ answers first, or the entire support if smaller. Conditioning on independent randomisation gives the same bound for every fixed rule, so mixing rules cannot improve it. This counts response opportunities. A thousand identical instances sending the same answer supply one opportunity.

**The boundary concerns a rate.** Let $n/t\to g$, $b/t\to u$ and $(\log_2 K)/t\to a$ as the time $t$ since the snapshot grows. If $g>u+a$, complete recovery becomes exponentially unlikely. If $g<u+a$, complete recovery becomes certain for all sufficiently large $t$. At equality the backlog $n-b-\log_2 K$ decides. A constant backlog of two bits leaves one chance in four. A fixed supply of extra copies buys time but has $a=0$.

The conclusion extends beyond uniform answers under a specific concentration condition. Write $p_t(x)$ for the probability of the required answer. Suppose $-\log_2 p_t(X_t)/t$ converges in probability to $h$, and $\log_2(2^bK)/t\to R$. For any $\epsilon>0$, except on a set of vanishing mass, individual answers have probability between $2^{-t(h+\epsilon)}$ and $2^{-t(h-\epsilon)}$. If $R<h$, choose $\epsilon<h-R$. Even the best list covers at most $2^bK\,2^{-t(h-\epsilon)}$ of this mass, tending to zero. If $R>h$, choose $\epsilon<R-h$. There are at most $2^{t(h+\epsilon)}$ answers in that set, so all fit for sufficiently large $t$. The covered mass tends to one. A mere average information rate does not guarantee concentration.

## 2. The same facts, with separately useful answers

Fix $K=1$ in **both** installations. The second produces one fresh fair trial per correct setting. It has the same maximum output of $n$ trials. Allow arbitrary compression into $b$ bits. For $b/n\to R$ in $[0,1]$, the limiting optimal fraction of trials recovered is

$$
\boxed{1-h_2^{-1}(1-R),\qquad
h_2(q)=-q\log_2 q-(1-q)\log_2(1-q).}
$$

Take the inverse on $[0,1/2]$ and use the continuous values at the endpoints.

**Bound.** For a fixed rule let $Y$ be the message and $E$ the vector of errors in the proposed settings. Given $Y$ and $E$ the true settings can be recovered exactly. If $d$ is the mean fraction in error, entropy subadditivity and concavity give

$$
n=H(X)\le H(Y)+H(E)\le b+\sum_i h_2(\Pr(E_i=1))\le b+nh_2(d).
$$

Blind guessing already gives $d=1/2$, so the best error is on the lower half of the curve.

**Attainment in the limit.** Agree in advance on $2^b$ candidate vectors drawn independently and uniformly. Transmit the index of the nearest vector. For any given input, a random candidate differs in at most $m=\lfloor qn\rfloor$ places with probability at least

$$
2^{-n}\binom{n}{m}\ge \frac{2^{-n(1-h_2(m/n))}}{n+1}.
$$

The inequality follows because $m$ is a mode of the binomial distribution with parameters $n,m/n$, and its largest probability is at least $1/(n+1)$. Call the lower bound $v_n$. The probability that every candidate misses is at most $\exp(-2^b v_n)$. For $0<R<1$ and $h_2^{-1}(1-R)<q<1/2$ this tends to zero. Averaging over designs proves that a fixed design can attain mean error at most $q+o(1)$. Take $q$ down to the lower bound. Guessing and sending as many raw bits as possible settle the two endpoints. This is an information bound with unrestricted encoding and decoding, which can themselves cost too much for a physical deadline.

At half the update rate, the best fraction of independently working parts approaches **89.0%**. Complete recovery at that same rate has probability $2^{-n/2}$ for even $n$. Even a simple finite scheme that transmits half the settings verbatim gets **75%** of the parts right on average.

The difference arises from what can still be done with an imperfect response. Neither calculation uses a percentage of shared memories as a criterion for personal identity.
