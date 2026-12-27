# Which order describes the weight a finite carrier can preserve?

*Study 22 · [Block weights](Block.md) · [Local gains](Local.md) · [Reproduce the checks](verify.js)*

**A physical bottleneck can select an order above one even when the weights transported through the block are Born weights throughout.** The order tells us how rapidly the weight of the histories fitting through that bottleneck declines. The mechanism selects an exponent for a specific task with a specified source.

## 1. A single cut

Fix the common preparation, record and route across a causal cut. Let $\sigma$ be the density operator on a finite record carrier with eigenvalues $\lambda_j$ in descending order. Which fraction of its weight can lie in a subspace of dimension at most $K$?

$$
F(K)=\max_{\operatorname{rank}\Pi\le K}\operatorname{tr}(\Pi\sigma)
=\sum_{j\le K}\lambda_j.
$$

In an eigenbasis the diagonal entries of a projector lie in $[0,1]$ and sum to its rank. Assigning the available weight to the largest eigenvalues gives the upper bound, and the corresponding spectral projector attains it. For an orthogonal classical record this is the largest Born mass of labels that can be represented distinctly by $K$ labels. In a general quantum state it is a subspace weight. It is not in general the probability of correctly identifying nonorthogonal source labels. Retaining a separate failure flag can require an extra state.

Hölder's inequality gives, for every $q>1$,

$$
\boxed{F(K)\le\left(\frac{K}{D_q(\sigma)}\right)^{(q-1)/q}.}
$$

A restricted observer or an interaction deadline may further limit the admissible subspaces. Dimension is only the constraint considered here. A physical selector rejecting some labels does not remove those histories from the block. Their Born mass is counted as failure.

## 2. A rate selected by capacity

Take $n$ independent identical record events in one experiment. The law of their joint eigenvalue indices is $\lambda^{\otimes n}$. The carrier can retain at most $\lfloor 2^{nR}\rfloor$ orthogonal labels. Write $F_n$ for the largest captured weight. This is the spectral version of a standard [fixed-length source coding exponent](https://arxiv.org/pdf/quant-ph/0202002#page=3), applied here to the selected record. It assumes independent production. It does not require copies of an entire universe.

For $R\ge0$, put $H_q=\log_2D_q$. Then

$$
\boxed{\lim_{n\to\infty}-\frac1n\log_2 F_n
=\sup_{q>1}\frac{q-1}{q}(H_q(\lambda)-R).}
$$

Hölder and multiplicativity give the lower bound on the exponent. To see how the bound is attained, form the tilted law $w_j(q)=\lambda_j^q/\sum_k\lambda_k^q$ on positive eigenvalues. For nonuniform positive weights, its Shannon entropy decreases strictly with $q>0$, since the derivative in bits is $-q\,\operatorname{Var}_{w(q)}(\ln\lambda)/\ln2$. Differentiation of the expression being maximised gives

$$
\frac{d}{dq}\left[\frac{q-1}q(H_q-R)\right]
=\frac{H_1(w(q))-R}{q^2}.
$$

Thus for $\log_2 g<R<H_1(\lambda)$, where $g$ is the degeneracy of the largest eigenvalue, there is a unique selected order

$$
\boxed{H_1(w(q_*))=R.}
$$

The successful words at the exponential boundary have frequencies near $w(q_*)$. Indeed, a group with empirical frequencies $r$ has $2^{nH_1(r)+o(n)}$ equal-weight words by the multinomial formula, each of weight $2^{-n(H_1(r)+D(r\Vert\lambda))}$, where $D$ is ordinary relative entropy in bits. Use frequencies approaching $w(q_*)$ and retain up to the permitted number of these words. The captured exponent is at most $D(w(q_*)\Vert\lambda)$, equal by substitution to the expression being maximised. Polynomial factors do not affect the exponent.

If $R\le\log_2 g$, the largest $\lfloor2^{nR}\rfloor$ probabilities all equal $\lambda_{\max}^n$. The supremum is attained in the infinite-order limit. At and above $H_1(\lambda)$, use frequencies approaching $\lambda$ to obtain exponent zero. Strictly above it the captured weight tends to one by concentration of the sample mean of $-\log_2\lambda_j$. At equality zero exponent alone does not imply complete recovery.

For a uniform source, $F_n$ is simply the lesser of one and capacity divided by support size. Different orders cannot be inferred from comparing uniform counts alone.

## 3. Example and limitation

For independent 80/20 records the threshold rate is 0.721928 bits per event. The following rates are found by substituting the indicated orders into the equation for $R$.

| Available bits per event | Selected order | Decay exponent of captured weight |
|---:|---:|---:|
| 0.721928 (threshold) | 1 as a limit | 0 |
| 0.503258 | 1.5 | 0.040892 |
| 0.322757 | 2 | 0.116818 |
| 0.114676 | 3 | 0.238022 |
| 0 | infinity | 0.321928 |

Tighter capacity favours retaining the most heavily weighted histories. The same weights that describe a Hill count's response to further expansion now describe the frequencies at the edge of a successful subspace. For a single finite cut the bound need not be tight. A small exponent here means easier compression. It is not a direct reward for abundance.

A persistent flag can destroy the independent-source conclusion. Let half the Born weight produce no further records and half produce $n$ fair bits. The joint Shannon entropy is $1+n/2$ bits. At any fixed $0<R<1$ the best captured fraction tends to $1/2$, since the single heavy word is retained and the remaining carrier holds a vanishing fraction of the other sector. This remains true above the mean rate of one half. The one-cut spectral bound survives. A general block needs its actual record spectrum and correlations.
