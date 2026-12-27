# How much authority must operate locally?

*A rate bound for [two receding workshops](Branch_rate.md)*

**If waiting for fresh joint control costs more production than it enables, an institution sustaining the maximum rate must let almost all new installations proceed without that control.** It can change tactics every round and condition its choices on everything it has learned. The conclusion concerns where time-sensitive decisions can be made. Their ultimate purpose can still be common.

## 1. Allow the institution to choose

At each workshop one kit becomes available in each round $j=1,2,\ldots$. The two sites recede from the origin at speed $\beta c$ each. One round is one time unit in that frame. Define

$$
q=\frac{1-\beta}{1+\beta}.
$$

The institution can use its kits in any mixture of two ways.

* **Local installation.** It can release $a>0$ fresh bits of work immediately using any programme and information already present. Earlier agreements or earlier instructions from elsewhere are allowed.
* **Fresh joint installation.** It can release $b>0$ fresh bits of work, but the choice of installation must remain responsive to the opposite site's input from the **same** round. For every admitted local history there are two possible values of that fresh input requiring different irreversible settings. By the [light-path calculation](Branch_rate.md), this cannot finish before time $j/q$. A direct signal sent at creation attains the earliest time in the ideal model.

The kit has one socket. It cannot pay out both banks or run its bank before installation. A kit can wait, including while its owner considers which form of authority to retain. The local input and hardware are assumed ready. Allow independent installations to proceed together, including delayed work alongside current releases. Compare incremental log lushness after common input entropy. All results are conditional on the stated net yields, equal other costs, and no additional entropy from selecting the mode. In particular, the argument does not assign extra value to an authorisation or to its absence.

The case $a=b$ needs no technological productivity advantage on either side. The two candidate instruments each support the same number of trials. The question is how much final choice can remain open to both sites while operating that stock.

## 2. The optimal sustained rate

Take a single ongoing programme. Let $W(n)$ be the expected number of the first $n$ kits per site that are **eventually** assigned to fresh joint installation, averaging across sites. A kit never used may be assigned either label for the bound. This retrospective accounting does not let the programme see future inputs. Write $H(n)$ for the expected additional whole bits by round $n$. The time bound and the single socket give

$$
\frac{H(n)}2\le a[n-W(n)]+bW(\lfloor qn\rfloor).
$$

The first term generously credits every local job immediately. In the second term even an arbitrarily clever policy can finish only those jobs whose remote inputs can have arrived. This covers correlated choices, random schedules with common counted draws, delayed decisions and any number of prepositioned controllers.

Let $\rho=\limsup W(n)/n$. Along a sequence of horizons where $W(n)/n$ approaches $\rho$, the upper limit of $W(\lfloor qn\rfloor)/n$ is at most $q\rho$. Thus

$$
\boxed{\liminf_{n\to\infty}\frac{H(n)}{2n}
\le a+(qb-a)\rho\le\max\{a,qb\}.}
$$

Local operation throughout attains $a$. Joint operation throughout with ideal signalling attains $qb$. Hence the last upper bound is exact for the best sustained rate per site. This is a statement about a fixed programme's lower limiting rate. It makes no additional choice of ethical ordering between profiles that cross forever.

## 3. A necessary share of local decisions

Suppose $a>qb$. To sustain at least $r$ bits per site per round, with $qb<r\le a$, the lower limiting expected share of kits committed locally must satisfy

$$
\boxed{\text{local share}\ \ge\ \frac{r-qb}{a-qb}.}
$$

To count only actual local commitments, assign every never-completed kit to the joint class in the proof. Every desired fraction is attainable in the ideal model by a predetermined schedule of the corresponding density, operating each chosen mode at its earliest time. The inequality prices a fraction of **these consequential choices**, not a fraction of the authority's employees, resources, beliefs or values.

At $\beta=0.1$, $q=9/11$. With equal yields, keeping at least 95% of the maximum sustained output requires at least $29/40$, or **72.5%**, of these installations to proceed without waiting for the opposite site's fresh input. To sustain 100%, only a share tending to zero can wait. Complete reports can still follow later.

The conclusion reverses if $b/a>11/9$ at that speed. Cross-site control is then productive enough to justify its delay and the all-joint rule attains the highest rate. At equality any mixture with a limiting density and earliest operation ties on rate.

## 4. Why checking one horizon can mislead

With a known last round $n$ and $b>a$, finish the first $\lfloor qn\rfloor$ kits jointly and the remainder locally. No different allocation can do better by that deadline. The per-site total is

$$
b\lfloor qn\rfloor+a(n-\lfloor qn\rfloor).
$$

For $0<q<1$ its rate tends to $qb+(1-q)a$, strictly above both $a$ and $qb$ when $b>a$. A different programme has been chosen for each end. The terminal switch to local work collects output that would be waiting in the ongoing programme.

For example with $a=10$, $b=11$, $q=9/11$ and $n=110$, the best known-end plan earns $90(11)+20(10)=1190$ bits per site. All-local earns 1100 and all-joint earns 990. No ongoing plan can sustain more than ten per round per site in the lower-limit sense. This is why the distinction between cumulative comparisons, eventual rates and deadline-specific optima matters here.

## 5. Which power is surrendered?

The price attaches to a live response to a specific fresh event. A trusted rule fixed yesterday can settle every installation today. A remote principal can also issue a standing prohibition, cancel a project sufficiently early, or change later projects upon learning the outcome. None of those powers supplies today's missing input. A conditional rule that can settle the result from the local facts alone on some branches belongs to the local class on those branches. It would be wrong to charge it the delay on every branch.

The result is compatible with one distributed agent. It also explains why preserving a power of genuine local revision can matter when a weaker party's willingness to contribute depends on it. The [stewardship experiment](../Asymmetry-r1/Stewardship.md) supplies one such incentive. The rate bound alone does not supply that dependence.

[Verification](verify.py) · [Results](checks.txt)
