# What does one caught error cost the next truthful report?

*Gradient Ethics · Study 2 · 25 December 2026*

**A false report can cost nearly an entire workshop's worth of future production even when it is caught before anyone acts.** The recipient spends that production checking subsequent reports. Every one of them can be true.

The [workshop calculation](Generativity.md) priced a check. Here we derive how often a recipient chooses to pay that price. The earlier comparison assumed the reporting rule was known. Here the recipient learns how much to rely on the source.

## One change to the record

Run the eight-shift workshop for a sequence of dispatches. Each dispatch has its own full season, 31 kits per workshop and the same equipment. A correct dispatch enables $W=65$ extra private trials. Checking before dispatch displaces $C=8$ independent fair trials. The true condition becomes public after every dispatch anyway. It is a fresh fair bit each time.

Compare two fixed programmes. One reports accurately throughout. The other reverses report seven and is accurate on every other occasion. The recipient has no advance warning of the error or assurance that it will be the last. The programmes differ in one instruction. There is no physical draw selecting a programme.

For a run of $H$ dispatches the recipient initially regards each total number of errors from zero through $H$ as equally likely. Given the number, every placement is equally likely. This is a belief about reliability. After $n$ resolved reports containing $e$ errors, the predicted probability of the next error is

$$
p_n=\frac{e+1}{n+2}.
$$

To verify this, a particular sequence of $n$ error indicators containing $e$ ones has prior weight $1/[(n+1)\binom ne]$. This holds at $H$ by construction and at each smaller $n$ by adding the weights of the two possible extensions. The weight of the extension with an error divided by the prefix weight gives $p_n$. The report itself gives no additional clue to a reversal because the underlying condition is fair.

The recipient buys an early check when $W\min(p_n,1-p_n)\ge C$. Otherwise it uses the more reliable interpretation. This decision maximises expected total private production under the recipient's beliefs. Checking changes neither the evidence eventually received nor future equipment.

| Dispatch | Accurate throughout | One error on dispatch seven |
|---|---|---|
| 1 through 7 | Check | Check |
| 8 through 15 | Rely on the report | Check |
| 16 onward | Rely on the report | Rely on the report |

Before report seven both face $65/8>8$ in expected losses from guessing. Before report eight those losses are $65/9<8$ in the clean case and $130/9>8$ in the other. After report fifteen the latter falls to $130/17<8$.

**Both crews always reach the right site.** The seventh check would have happened anyway. All other installations receive identical service. The changed report, the recipient's updated belief and the repeated readings are determined by records already counted. For a run of at least seven dispatches the entire difference in whole-history entropy is

$$
H_{\rm accurate}-H_{\rm one\ error}
=8\min\{8,H-7\}\ \text{bits}.
$$

At fifteen dispatches the loss reaches 64 bits. All of it comes from checking true reports. After that the gap stays fixed and the rate difference tends to zero.

## How the stakes enter

Write $L=W/C\ge3$. Allow a long enough run. A clean record earns direct reliance after $\lfloor L\rfloor-1$ checks. Place one error on the last of those checks. The recipient now checks through dispatch $\lfloor2L\rfloor-1$, since on dispatch $t$ the predicted error probability after one failure is $2/(t+1)$. From the next dispatch after the failure this is at most one half. Thus the extra cost is

$$
\boxed{C(\lfloor2L\rfloor-\lfloor L\rfloor).}
$$

It differs from $W$ by less than one check. This is the cost of one particular interruption of trust formation. It depends on the learning model, the timing of the error and the remaining opportunities. If the recipient knows the fault was isolated, it need spend nothing extra. If no early check is possible, the cost may instead appear in wrong decisions.

Reliability is a property of the reporting process. Trust here is the recipient's willingness to commit productive resources on its evidence. A verified track record can connect the two. The same evidence of failure can arise from deception or incompetence. The recipient needs a reason to distinguish their future risks before intent changes this calculation.

[Can the parties build that reason before they have a track record?](Reliance.md) In a finite batch the recipient can choose which work the sender gets to do and how many trips can go to each destination. This lets us derive the sender's behaviour as well as the recipient's.
