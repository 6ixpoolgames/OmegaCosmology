# How many attempts can use one route?

*Study 20 · [Order from production](Orders.md) · [Random growth](Growth.md) · [Reproduce the checks](verify.js)*

**The first attempt that can lose production by landing on an already occupied route determines the first order of diversity that matters in this apparatus.** With identical sites and capacity $K$ it is order $K+1$. When many attempts can interact, several orders can matter at once.

## 1. A finite experiment

From one present, a router sends each of $n$ starters to a site. Each starter connects with probability $s$ and, conditional on connection, chooses site $i$ with probability $p_i$. Draws are independent. The routing policy is chosen before the draws. Each site has $K$ available sockets. A starter plugged into a free socket powers a machine that can generate one fresh fair bit. Two starters cannot occupy a single socket. The apparatus has enough power for all $n$ successes. Hold the physical budget and any costs of routing fixed.

All starters in this experiment are present in one run. The repeated trials do not require physically repeating the universe. A large number of complete possible histories gives no guarantee of many actual starters.

Let $Y$ count powered machines and $P_j=\sum_i p_i^j$. For $n\le K$ the mean is $ns$ under every routing law. For $n=K+1$ exactly one machine is lost if all attempts connect to the same site. Thus

$$
\boxed{\mathbb E Y=(K+1)s-s^{K+1}P_{K+1}
=(K+1)s-s^{K+1}D_{K+1}^{-K}.}
$$

The first loss follows from the number of sockets. There is no preference for diversity in the production rule. The probability of each joint collision follows from independence. Perfect synchronisation of destinations would remove this mechanism even with the same one-attempt probabilities.

## 2. A physical response can involve several orders

Let $h(j)$ be the output at a site that receives $j$ starters, with $h(0)=0$. Define $\Delta h(j)=h(j+1)-h(j)$. By finite binomial inversion $h(m)=\sum_{j=1}^m\binom mj\Delta^j h(0)$. The expected number of $j$-subsets landing at site $i$ is $\binom nj(sp_i)^j$. Summing over sites gives

$$
\boxed{G_s(p)=\mathbb E Y=\sum_{j=1}^n
\binom nj s^j\Delta^j h(0) P_j.}
$$

Here the $j=1$ term uses $P_1=1$. The apparatus fixes the coefficients. Differences between repeated uses express physical complementarity or interference. For $h(m)=\min(m,K)$ the first nonlinear difference is $\Delta^{K+1}h(0)=-1$. With one socket the formula becomes $\sum_i[1-(1-sp_i)^n]$. This is an [occupancy calculation](https://homepages.cwi.nl/~sindo/QueueingColloquium/QueueingColloquiumFridayApril25_2008_slides/AlexanderGnedin.pdf).

With three certain attempts and one socket per site,

$$
G_1=3-3P_2+P_3.
$$

For example, the laws $(1/2,1/2,0)$ and $(2/3,1/6,1/6)$ have the same $P_2=1/2$. Their $P_3$ values differ, so their outputs differ. The positive third term corrects for counting a triple collision as three pair losses when only two starters are lost.

In fact no fixed positive Hill order ranks this three-attempt output on all finite laws. Otherwise, at every interior law with four or more distinct entries, the derivatives $3(1-x)^2$ evaluated at those probabilities would be affine in $x^{q-1}$, or in $\log x$ at one. This follows because output would be constant on each regular level surface of the power sum or Shannon score with total probability fixed. Hence every triple of distinct arguments summing to less than one must give collinear pairs. Fixing two small arguments makes the relation hold on an interval. Differentiating the putative affine relation gives $-6(1-x)$ proportional to $x^{q-2}$, or $1/x$ at one, which is impossible on an interval. Order zero ties all full-support laws and order infinity ignores changes fixing the largest component. Neither suffices.

## 3. A sign change that can be checked on complete histories

Use an independent fair hundred-way ticket for each attempt. Retain the ticket in the physical history. A fixed allocation partitions each ticket according to the chosen policy. All other apparatus records are deterministic given the tickets and policy, apart from the fresh generator bits. There are three sites, $K=1$, $s=1$.

| Allocation | $P_2$ | $P_3$ | Mean new bits with two attempts | Mean new bits with three |
|---|---:|---:|---:|---:|
| A, $(.49,.49,.02)$ | .480600 | .235306 | **1.519400** | 1.793506 |
| B, $(.66,.17,.17)$ | .493400 | .297322 | 1.506600 | **1.817122** |

The two columns compare policies separately for each budget. With three attempts B brings the third site into use more often. It also produces more single-site failures. Every row uses the same number of tickets as its competitor.

Let $r$ denote the order used on **complete histories**. Each of the $100^n$ ticket sequences with $Y$ active machines has $2^Y$ equiprobable continuations. The gain in log breadth over the common ticket record is

$$
J_r=\frac{\log_2\mathbb E[2^{(1-r)Y}]}{1-r}, \qquad J_1=\mathbb E Y.
$$

With $n=K+1$, $s=1$, only $K$ and $K+1$ active machines are possible. Lowering the chance of the lower count increases $J_r$ at **every finite nonnegative** $r$. The local order $K+1$ ranks this choice for all of them. With common $s<1$ the change transfers mass only from $K$ to $K+1$ and the same conclusion holds for $s>0$.

For three attempts with $K=1$, put $z=2^{1-r}$. The probabilities of one, two and three active machines are $P_3$, $3(P_2-P_3)$ and $1-3P_2+2P_3$. Therefore

$$
\mathbb E z^Y=z^3+3z^2(1-z)P_2+z(1-z)(1-2z)P_3.
$$

At $r=2$ the third-order coefficient vanishes. A wins with a gain of $1.712055$ bits against $1.689544$. Shannon favours B. Writing $\delta_j=P_j(B)-P_j(A)$, equality away from the removable singularity at one occurs at

$$
r_*=1-\log_2\frac{\delta_3}{2\delta_3-3\delta_2}\simeq 1.465510.
$$

Thus the generative mechanism can identify a useful order locally while leaving a real disagreement about full histories elsewhere. If the tickets are omitted and only the destinations are recorded, the full calculation changes. If admission to a site changes a later generator's rate or access to other sites, the output calculation must change as well.

## 4. What needs measuring

- The adapter determines the possible transitions, retained records, probabilities and which apparent alternatives share hardware.
- The number and dependence of attempts determine which combinations actually occur. If routes have different downstream yields, each $P_j$ in the general formula acquires site-specific coefficients.
- Capacity, complementary inputs and recovery determine the finite differences of the response. When more than one site must act together, products involving different sites can enter.
- The horizon and fuel supply determine how many attempts and further rounds of production can fit. A policy-dependent change to these quantities must be included before comparing its output.

For example, reconnecting an independent starter to an unused second socket increases physical production. Merely giving the first occupied socket a second label leaves production unchanged. The physical question concerns where the second starter can do additional work.
