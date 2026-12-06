# Literal finite-window valuation parity for the frozen H91 prime panel

Exactly **586,413,615 of the 665,920,626 indices** in \([-332904757,333015868]\) pass literal valuation parity at every prime in the frozen #1434 panel. The higher lifts leave **zero unresolved indices**. The literal count exceeds the integrated weighted sum on this window by an amount in \([0.853087515893473,\,0.853087515893474)\). [Frozen prime panel](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/verify.py)

### Finite parity certificate

Write \(C_{p,e}(k)=[p^e\mid W(Z(k))]\), using the literal Pell orbit and \(W(z)=100z^4+36z^2+5\). The optimistic depth-two pass indicator is
\[
1-C_{p,1}(k)+C_{p,2}(k).
\]
Signed sparse CRT counts the product of these indicators as **586,413,643**. The factor tables use the frozen root classes modulo \(T_p\) and the absolute first-lift classes modulo \(pT_p\). Adding those lift moduli leaves the same 92 dependency components.

For a live depth-\(e\) class \(a\bmod m\), with \(m=T_pp^{e-1}\), the Pell step is \(1\bmod p^e\). Its \(t\)-th power is affine in \(t\bmod p\) at precision \(p^{e+1}\), including for negative \(t\). Two modular evaluations therefore give the unique next residue. The replay checks the slope is a unit and replays the chosen lift directly. It discards a class once its exact signed-window count is zero.

Ten depth-three classes meet the window. They account for **30 distinct indices**. Their counts by prime are \(823:19\), \(839:5\), \(1439:2\), \(2203:1\), \(3547:2\), and \(3947:1\). Every corresponding depth-four class misses the window. Before checking the 30 indices individually, this gives the certified interval \([586413613,586413643]\).

Two of the 30 indices already fail at depth one. Index \(324444950\) fails at \(6163\), and index \(-2165118\) fails at \(2203\). The other 28 must be removed from the optimistic count, giving \(586413643-28=586413615\).

### The adverse endpoint from #3082

| Inclusive window | Literal survivors | Literal count minus the integrated complete-period comparator |
|---|---:|---:|
| \([-335174675,330745950]\) | 586,413,690 | \([-6.162928615570389,-6.162928615570388)\) |
| \([-335174676,330745949]\) | 586,413,691 | \([-5.162928615570389,-5.162928615570388)\) |

The added index \(-335174676\) has no panel roots. At the removed index \(330745950\), the sole root is at \(15139\), and the literal modular evaluation gives
\[
W(Z(330745950))\equiv4491\cdot15139\pmod{15139^2}.
\]
The removed index fails literal parity, so the count increases by exactly one. **Both literal counts stay below the comparator**, across the adjacent windows where the integrated weighted discrepancy reverses sign. [Pinned #3082 endpoint certificate](https://github.com/Samsen879/a303656/tree/7726d2e0f7a9b1063236f0d68c1e50fb6ed82fcb/analysis/h91_frozen_signed_boundary_shifts)

## Exact replay
Supply the two pinned #1434 Python files and the exact #3074 replay:
`python3 -I -B replay.py SOURCE_1434_DIR SOURCE_3074_REPLAY`.
The #3074 source is hashed before being loaded; its own input hashes are also enforced. This certificate says nothing about primes outside the panel or about natural density.
