# The exit nobody uses

*Companion to [the justice study](Justice.md) and [the power to refuse](../Withdrawal-r1/Fallback.md)*

**Keeping a way out can make both partners more productive even when nobody leaves.** It changes what the party setting the terms tomorrow will have to offer. That can change what the other party is willing to build today.

The bargaining problem is known as hold-up. In this example we can also make cooperation possible by disconnecting an alternative. A different use of the same equipment lets the partners keep that alternative and produce more.

## 1. The order of decisions

A brings a removable measuring head. B has a calibration rig and a production plant. Each party wants to complete its own experiments. Every completed trial yields one fresh independent fair bit. Idle positions remain blank.

1. B proposes a booking or declines. A accepts or declines a proposal. If either declines, A runs three private trials plus one ordinary trial on the head. B runs seven trials. The outside jobs expire when the plant is booked.
2. Once booked, A can run those three private trials or use the same window to calibrate the head on B's rig. Only A controls this step. Calibration is unavailable outside the booking. Both can observe whether it succeeded, and in this apparatus it always succeeds when attempted.
3. The plant has five trays of two positions each. Calibration enables four more trays, raising joint output from ten to eighteen. **Only now** does B assign whole trays to A or B. The loaded trays cannot be reassigned after acceptance. No prior promise about this division binds B.
4. A can accept or take the head away. If A leaves, B has time for three salvage trials. A can run one ordinary trial on the head. With the exit connector in place a calibrated head can also run $L$ further trials on A's own equipment. Disconnecting it removes those trials. The head can still be withdrawn. A keeps any private trials already run.

The connector setting is visible and locked before booking. Neither party can disable it later. Any extra cost of a setting is incurred on booking and charged to the work it displaces. All comparisons reserve the same time, positions and controls. Decisions and tray settings are deterministic and use no trial results, so whole-history entropy in bits is the number of completed trials. There is no payment for cooperation, departure or keeping an option open.

## 2. Why a stronger alternative changes today's work

First take $L=4$. Without calibration A can secure one trial after leaving, so B offers two. Offering zero induces departure and leaves B with three instead of eight. Giving an extra tray away would reduce B's output.

With calibration and a working connector, A can secure five. B offers six and keeps twelve. With the connector disconnected, A could still secure only one. B would offer two and keep sixteen. Every comparison is strict because offers are even and the outside counts are odd.

| Setting | A skips calibration | A calibrates | Chosen output for A and B | Whole |
|---|---:|---:|---:|---:|
| Connector disconnected | $3+2=5$ | $2$ | $(5,8)$ | 13 |
| Connector available | $3+2=5$ | $6$ | $(6,12)$ | 18 |

Both arrangements beat separate work for each party. Both lead to agreement, and neither produces a single trial on the exit equipment. Keeping the connector raises A's return from calibrating by four positions, enough to justify giving up three. The whole gain is the eight newly enabled positions less those three.

If maintaining the connector costs B $c$ otherwise productive positions, B prefers to keep it before booking for $c<4$. The whole production advantage of the operating arrangement is $5-c$. At a cost of four B is indifferent even though one whole bit is still available. The cost must actually be incurred before B sets terms. If B can unplug the connector after A has calibrated, a promise to preserve it does not secure this result.

## 3. A general condition

Let $i=0,1$ denote ordinary and improved operation. Write $Q_i$ for joint capacity and $r_i$ for the output A can secure on leaving at that stage, excluding earlier work. For tray size $d$ and $r_i$ strictly between tray multiples, the cheapest acceptable offer is

$$
w_i=d\big(\lfloor r_i/d\rfloor+1\big).
$$

Assume B can afford each offer and strictly prefers $Q_i-w_i$ to its salvage output. Then B makes that offer in each case. If improving costs A $k$ private trials, A invests exactly when $w_1-w_0>k$, with indifference at equality. Participation additionally requires each party's anticipated net output to meet its opportunity before booking.

For two settings that both secure entry and switch the decision from skipping to investing, the difference in whole bits is

$$
(Q_1-Q_0)-k-\text{additional setup cost},
$$

where the capacities refer to the respective operating arrangements. A higher fallback that raises both offers equally has no effect on the investment decision. The difference between the two offers is what matters.

## 4. When disconnecting really does open the plant

Take a second apparatus with more productive outside equipment, $L=10$. A calibrated head can now secure eleven trials on departure. B would offer twelve and keep six, still better than three after booking. A would calibrate. Anticipating this, B declines the booking since it can earn seven elsewhere.

Consider two changes available before booking on this apparatus. One disconnects the exit connector. The other connects an auxiliary bank to the calibrated plant. Preparing the bank occupies a reserve instrument that could otherwise run one trial for B. It adds two trays only when the head is calibrated. The bank and reserve instrument are available throughout. Subtract the common one-trial reserve baseline in every row and charge its loss on activation.

| Arrangement | Outcome | A | B, net | Whole, net |
|---|---|---:|---:|---:|
| Keep exit, ordinary plant | Work separately | 4 | 7 | 11 |
| Disconnect exit, ordinary plant | Book, skip calibration | 5 | 8 | 13 |
| Keep exit, connect auxiliary bank | Book, calibrate | 12 | 9 | 21 |

The second row is a real gain over refusal. In the third row B still offers twelve after calibration and keeps $22-12-1=9$ net. Both parties prefer it to disconnection. The whole advantage over disconnection is eight bits. With the bank connected and exit disconnected, A would skip calibration if booked. B would then earn seven net, exactly its separate return.

The menu matters. The connector is either usable or disconnected. The plant cannot bar calibration once booked, ration the head's outside use, or bind a division in advance. Giving either party one of those powers changes the bargaining problem.

## 5. A substitute for exit

Return to the ordinary head with $L=4$. Suppose an extra setting lets A physically key one base tray and two of the expansion trays to its own experiments at booking. B can allocate the remaining trays later. With exit disconnected, the keyed trays guarantee A two positions without calibration and six with it. B offers nothing further. A calibrates, both accept, and the plant produces eighteen trials.

This reproduces the investment result exactly before any difference in the cost of the two safeguards. A fixed advance payment independent of calibration would leave the return to improving unchanged. A binding claim on the additional work can replace the lost bargaining power for this decision.

The two arrangements still differ on a refusal. A keyed tray at this plant cannot operate the head elsewhere. Matching one investment decision does not restore every [fallback](../Withdrawal-r1/Fallback.md) or establish who is entitled to control the equipment.

## 6. Make the expansion itself a net loss

One could object that the auxiliary bank in §4 is already more productive than the equipment it displaces. Keep the $L=10$ setup but supply four of the bank's pulses from an automatic line that would otherwise perform four independent trials for other work. Neither partner can claim them. The instrument still costs B one trial. Both costs are incurred on booking with the bank enabled. Both institutions have exactly these controls and the same five reserve trials when the bank is idle.

The bank now adds four calibrated positions at a total cost of five. **Holding the partners' behaviour fixed, it destroys one bit if they calibrate and five if they do not.** Neither party's decision changes from §4. The four newly charged trials belong to neither of them.

| Setting in this apparatus | A and B, relative to B's usual reserve | Other work lost | Whole bits above the five-trial reserve baseline |
|---|---:|---:|---:|
| Full exit, ordinary plant | 4, 7 | 0 | 11 |
| Disconnect, ordinary plant | 5, 8 | 0 | 13 |
| Full exit, auxiliary bank | 12, 9 | 4 | 17 |

The first setting yields separate work. Both remaining settings lead to a booking and **nobody exercises the exit**. Disconnecting and enabling the bank together cannot improve on 13. A skips calibration, so if the partners book they only destroy five reserve trials.

The difference between the two successful repairs can be reconstructed without referring to the exit in the score. Calibration enables eight positions at the cost of three. The bank loses one more on balance. That leaves $8-3-1=4$ additional bits. If the bank costs B one and displaces $m$ further trials elsewhere, the advantage is $8-m$ for this unchanged decision process. At $m>8$ the partners still prefer the expanded operation and the whole ranking reverses.

**Give restriction a finer control.** Let the institution limit the extra outside trials to eight instead of ten. The head can then secure nine. B offers ten, keeps eight from the calibrated ordinary plant and prefers booking to seven. A prefers ten to five and calibrates. This restriction obtains 18 whole bits above the common reserve baseline, one more than full exit with the costly bank. Indeed every even limit of four, six or eight induces investment and entry without the bank. The intervention preserves enough of the alternative to support investment while leaving B enough to enter.

The binary apparatus and the one with finer controls answer different comparisons. In the first, a net costly expansion beats every available disconnection. In the second, a partial restriction can remove the need for expansion. The exact threshold depends on what the partners can credibly commit to before A acts.

[Verification code](verify.py) · [Results](checks.txt)
