# Exact short-window heights for native subpanels and a frozen-fibre obstruction

Fix a native phase (c,d) in {0,1} x {0,...,17}, fix arbitrary y>=1, and give every row an arbitrary independent forbidden value. Use the native moduli p for inert and p² for split rows. Two explicit subpanels of [#220](https://github.com/Samsen879/a303656/pull/220) have uniform short windows:
- 14 wing rows: every 35 consecutive nonnegative x contain a simultaneous survivor. The length is sharp.
- 746 rows: every 4620 consecutive nonnegative x contain at least 336 simultaneous survivors.

These give finite-panel, actual exponent-height bounds. For y=1, n>3^69+5^35 suffices for the first panel and n>3^9239+5^35 for the second to ensure the surviving exponent pair has positive remainder. They do not guarantee a two-square remainder or establish a height bound for the full 106,503-row panel.

## Short windows

A fixed y leaves 3^c 9^x plus a constant. An arbitrary row can forbid at most one residue of x modulo a_p=ord_(m_p)(9), and every such forbidden residue is attainable. At p=5 the y term is correctly zero modulo 25 when y>=1.

The small rows ordered (7,11,5,23,67,43) have periods (3,5,10,11,11,21). Exact mask enumeration finds they jointly cover at most 26 points in either a 34- or 35-interval. This is independent of the interval origin, because one may translate the arbitrary forbidden classes. The eight other rows in the 14-set all have period exceeding 35, permitting at most one more hit each. The listed 34-point witness in the replay comes from actual labels for phase (0,0), y=1, and covers everything except x=34 in the 35-point window.

For the larger panel, take the 13 old wings, the 41 wings of #220 assigned to q=193, and the 692 original complement rows for which either axis order is divisible by 193. For the six small periods above, CRT separately groups periods dividing 21,10,11; the groups leave at least 13,7,9 residues respectively. In every full period of length 2310 at least 819 points survive. For all remaining 740 rows, the sum over their individual upper bounds ceil(4620/a_p) is 1302. Subtract to get at least 2*819-1302=336 in any 4620 interval. This is a simple transferable small-period partition plus large-period capacity bound, not a random-target argument.

## Failure of preserving a complete coordinate in the full baseline

In the old 53,487-row baseline, row 1299079 has periods (649539,72171) and is the unique row reading the top x digit 3^10. With this row removed, the full axis periods D,E have 3906 and 3904 bits respectively; adding it back multiplies both periods by 3. On phase (0,0), forbid zero on every other row and 927327 on row 1299079. Freeze x=0 mod D and y=0 mod E. In the window 0<=x<D, 1<=y<=E the only candidate is (0,E), which passes the other rows but hits 927327. The next frozen-fibre choice (D,E) passes outside the window. Yet (1,E) passes inside it; its new label is 927335. Thus keeping an entire frozen residue fibre can obstruct a smaller window while the same target vector remains feasible by changing the fibre before restoration.

## A fixed-window genuine representation countercontrol

In any fixed native phase and any finite window of at most 53,474 distinct admissible exponent pairs, assign a different inert prime of the full complement #193 to each pair. Force the target n congruent to that label plus p modulo p², so the remainder at each assigned pair has exactly odd valuation one. By the #193 all-target existence theorem, choose a common exponent pair that avoids the assigned targets modulo every corresponding p; it is outside the failed window. The residual required of this pair is a unit at each assigned p. Each unit modulo p² is a norm of two coordinates: the finite-field norm is onto and a nonzero coordinate lifts by a unit derivative. Combine the two coordinates separately by CRT, and let one of them grow along the common progression. This gives infinitely many integer targets with a true representation at the outside pair, all failed window remainders positive for large targets, and none of these inside remainders a two-square sum. This applies, for instance, to a fixed 231x231 window, not a window growing with the target. There is a literal 2x2 witness in the replay.

Run `python3 verify.py` with assertions enabled for regenerated exact orders, masks, the fixed failure witness, and both bounds. The scale-5M timed run needs only Python's standard library.
