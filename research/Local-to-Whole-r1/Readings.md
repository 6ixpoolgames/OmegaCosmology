# What a local reader can recover

*Companion to [Can the local relations determine the whole?](Local_to_whole.md) · Developed with Sol*

**With a neutral assignment of questions, a strict finite lushness lead appears in every reader's information about the field before the questions are assigned.** This is an exact measurement statement. It explains both the attraction and the limit of an argument from unanimity.

## 1. Why inspecting individual parts can miss the difference

Compare $n$ independent fair bits with $n-1$ independent fair bits followed by their parity. Every proper subset of coordinates has the same law in both records. For the parity law each assignment on $k<n$ coordinates has $2^{n-k-1}$ completions. The final records have $n$ and $n-1$ bits respectively. In particular no list of relations involving at most $n-1$ of these fixed coordinates at a time can distinguish them. This concerns the specified records. Any other physical differences between implementations belong in a policy comparison.

## 2. A complete set of questions

Let $X$ be a finite complete record. Choose any binary tree separating its possible values. The two policies can use the same tree on the union of their supports. At each internal node $v$ let $q_v$ be the conditional probability of the right turn given that the node is reached. At a null node use any fixed convention. Supply a bit $Y_v$ as follows.

* If the history passes through the node, return its actual turn.
* Otherwise return an independent bit with the same probability $q_v$ of a right turn. Keep the activation flag hidden.

One way to check the joint law is to draw all the node bits independently first, then follow the resulting path to a leaf. The probability of each leaf is exactly its prescribed mass. Given a leaf, the path bits are fixed and all other bits remain independent. Reading this construction backwards gives the stated measurement of an existing record. No unused physical futures have to exist.

The bits are independent both unconditionally and conditional on $X$. All of them together determine $X$. For any set of nodes $D$ this gives

$$
I(X;Y_D)=\sum_{v\in D} I(X;Y_v),\qquad
I(X;Y_v)=P(v\text{ reached})\,h_2(q_v)
$$

by subtracting the two product entropies. Here $h_2$ is binary entropy. Summed over all nodes the amounts give $H(X)$ by complete recovery. The test for a complete resolution can thus be stated using independence and decoding alone.

## 3. One common schedule

Pad both lists with independent dummy bits to the same length $m$. Draw a single uniform cyclic shift $J$ independent of the record. Reader $j$ receives $J$ and just the answer in position $j+J$ modulo $m$. All readers know the question assigned to them. The schedule conveys nothing by itself.

For any coalition $C$ of readers, condition on the shift. Information adds for the selected nodes. Each node is selected with probability $|C|/m$. Therefore

$$
\boxed{I(X;J,(Y_{j+J})_{j\in C})=\frac{|C|}{m}H(X).}
$$

No schedule choice depends on knowing the winning policy. Every nonempty coalition ranks the two fields in the same order under [the previous ordering of informational relations](../Relation-and-Observer-r1/Relation_and_observer.md). One reader receives only one substantive binary answer. Each reader's share can be made arbitrarily small. For a chronological tree through a finite end, retain only questions on the tree truncated at an earlier cut, keeping the original schedule and making later answers silent. The same formula gives the corresponding share of the earlier entropy.

## 4. What the theorem does and does not buy

The comparison is **before** the assignment. A particular assigned question can be more informative under the other policy. Readers are analytical probes. A predicate about a full history may require access to many physical sites. These readers do not stand for all actual agents or for observers limited by locality. If the auxiliary bank of random bits were implemented physically, its own costs and retained records would have to be counted. As an analytical measurement it has no standing as a new policy.

Randomisation matters. For deterministic binary readings of $X$, complete recovery and additive information require the sum of the individual entropies to equal their joint entropy. That requires mutual independence. Two nonconstant independent binary answers already require four distinct joint values, so a three-outcome law cannot be resolved this way by deterministic questions alone.

Finally, requiring the ethical order always to follow these readers' unanimous ex ante ranking would be equivalent on this domain to requiring every strict entropy comparison. The construction gives a way to **measure** the order by local questions. It cannot establish priority by counting those questions as votes. That is why the main proof tests a narrower local change instead.
