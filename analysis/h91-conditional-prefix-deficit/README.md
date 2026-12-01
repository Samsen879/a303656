**A fixed target hit admits a lower bound that charges only the free digits its effective ancestor core actually reads.** The bound is exact in two frozen controls below. It uses neither a harmonic-sum assumption nor independence between row failures.

### Conditional survival bound

Fix a frozen class \(t=b\bmod B\) carrying the ladder, the target hit, and any retained reads. For a parity row \(r\), let \(d_r\) be its phase period and \(h_r\) its first lift depth. Put \(J_r=h_r+v_r(B)\). On each compatible phase modulo \(d_r\), the exact read \(W\bmod r^{J_r}\) determines one of three cases: a fixed even valuation, a **fatal** fixed odd valuation, or a **live** zero residue with further digits free. In a live phase the even-valuation probability is
\[
c_r=\begin{cases}
1/(r+1),&J_r\text{ odd},\\
r/(r+1),&J_r\text{ even}.
\end{cases}
\]
Set \(c_r=1\) if the row has no live phase.

Draw the free prime-adic coordinates in increasing prime order. At a live row, condition its own tail on even valuation. At a fixed row, leave its distribution unchanged. For a particular free prefix \(x\) of length \(k\) at \(\ell\), let \(\rho_{\ell,k}(x)\) be the maximum ratio of its repaired probability to its uniform probability, over compatible phases of row \(\ell\). This is an exact local calculation: in a live phase it is the even-valuation probability on that prefix divided by \(c_\ell\).

For each fatal phase of \(r\), multiply the prefix ratios only over the earlier rows whose **free** digits that phase reads. Average those products over all compatible phases of \(r\), assigning zero to phases that are not fatal. Call the resulting deficit \(\Delta_r\). If \(K\) is the ancestor closure of the fatal rows, then
\[
\Pr(\text{all rows in }K\text{ pass}\mid B)
\ \ge\
\left(\prod_{r\in K}c_r\right)
\left[1-\sum_{r\in K}\Delta_r\right]_+ .
\]
For the full finite panel, multiply this bound by the \(c_r\) factors of the discarded rows.

The prefix bound holds even when repairs are dependent: conditional on the previously selected prefixes, the next prefix law is a mixture of kernels satisfying the same bound. Multiplying bounds the selected marginal. The union bound then controls fatal phases under the repair law. On the event that none occurs, all repairs pass, and the repair law has density at most \(\prod c_r^{-1}\) relative to the original CRT law. Outside the core, an earlier row cannot read a discarded row’s free digit, so the remaining factors follow by ascending restoration.

### Exact frozen controls

**Positive and zero survival for the same target.** Fix the depth-one ladder and \(t\equiv3013\bmod10079\cdot161263\), giving \(v_{161263}(W)=1\). The anchored first digit at \(10079\) makes its two hit phases \(3043,3975\bmod5039\) fatal. Every other phase is a unit. The core survival is therefore exactly **\(5037/5039\)**. Adding the complete read at \(5039^2\) from \(t=3043\) pins a fatal phase and gives exact survival **zero**.

**A dependency deficit that vanishes after repair.** Fix the same ladder and \(t\equiv62821\bmod143081\cdot286163\), giving \(v_{286163}(W)=1\). Retain the complete read \(t\equiv3043\bmod229\cdot5039\) and pin \(t\equiv0\bmod161263\). In the parity panel \(\{10079,161263\}\):

- The \(10079\) row is live throughout. Its even repair has probability \(1/10080\) and forces \(t\equiv7390\bmod10079\).
- The \(161263\) row is fatal only at \(3013,5656\bmod10079\). Both prefixes have repaired probability zero.

The conditional survival is exactly **\(1/10080\)**. The plain union bound gives zero, and the worst-case scalar prefix inflation also gives zero. Keeping the actual dependency prefixes recovers the full surviving mass.

For ordinary rows and a fixed anchor, the effective core stays finite as the panel grows: fatal rows must divide \(B\), and each ancestor is smaller than its descendant. That structural bound leaves the accumulated spectator repair costs to be controlled before drawing any infinite-panel density conclusion.


The standalone `check.py` independently checks all the literal order and phase constants. The product/loss estimate is only for finite panels; independence of row failures was not assumed.
