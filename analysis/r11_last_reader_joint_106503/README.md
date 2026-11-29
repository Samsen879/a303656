# Last-reader CRT extension: 106,503 simultaneous native rows

For each fixed phase (c,d) in {0,1} x {0,...,17} and independently arbitrary forbidden values nu_p, there is a **single** pair x>=0, y>=1 with
```
3^(c+2x) + 5^(d+18y) != nu_p mod m_p
```
on every selected row. Use m_p=p for inert primes and p² for split primes. The panel comprises the 53,474 actual rows of [#193](https://github.com/Samsen879/a303656/pull/193), the 13 fixed anchors/additions in W13, and an explicitly regenerated 53,016 extra rows up to five million. It includes p=193 at its real modulus 193². This proves neither survival on all primes up to five million nor an exponent bound for a specified integer nor a pointwise representation. All row targets can be realized by CRT, but that CRT does not control the height of the resulting exponents.

## Certified base reconstruction

The finite-order classifier uses the largest prime divisor L(p) of the joint order (of 9 and 5^18), putting p>=L(p)² in the original complement and the other primes in the candidate wing. At 5 use the eventual constant y-term. The executable certificate rebuilds the exact 53,474-row complement, descends by the original one-axis peeling to the 23,793-row core, and then by 42 higher-dimensional block restorations in reverse to 10,094 and 9,812 rows. During each descent it budgets the worst-case point removals in that block, with proper square-modulus periods, zero-line controls, and separately treated one-axis strips. The reverse trace checks which digits previous rows do not read and records the guaranteed surviving points per old point. A different deterministic ordering generates 404 one-axis restoration groups.

At the 9,812-row base, add the seven inert anchors (7,11,23,43,67,79,131). The four disjoint prime-primary anchor supports 3,5,11,17 supply lower surviving masses beta_j. A remaining row gets an upper hit probability alpha_p times the product of anchor masses for supports it does not read. For actual anchor masses a_j the union comparison is prod(a_j)[1-sum_p alpha_p/prod_{j read by p}(a_j)]; positive at the lower beta_j ensures the bound remains positive with actual masses. The exact ledger executes this for 28 direct phases and 152 conditional domains for the other eight phases. These use physical mod-9 domains determined by targets at 7 and 19; all 1,064 target pairs are checked. The strengthened base lower mass is 5990395697/2250000000000.

For 5 and 29, one new binary sign toggles the first term on both rows. A forbidden value at 5 rules out one sign on at most one residue class of the old x coordinate mod 5. Within that class, the other sign can fail at 29 only on at most one old y position mod 203, because it gives 203 distinct second-term values. Thus the bad old mass is at most 1/1015, strictly smaller than the strengthened base mass, without an independence assumption about other rows. Rows 13,73,17,97 can then each use a distinct fresh binary digit, with two different unit outputs and at most one covered value. Restore the old blocks while preserving the selected shared old digits. This establishes the 53,487-row baseline.

## Last-reader capacity lemma

Mark the actual digits chosen by the 42 plus 404 restoration steps. Fix all other still-unused digits arbitrarily before selecting any marked digits; make sure to retain the original base solution and original seven/six additions. Each extra row is assigned to the **last** restoration step at which it reads a marked digit. It can then be enforced permanently, because it has no further marked reads. At step i a q_i-primary grid has r_i=1 or 2 selectable digits and at least s_i points survive its old rows for every old point and every choice of the old targets. One assigned new row reads a selected digit. Varying that digit alone among q_i choices gives q_i different values of the corresponding nonzero power term: the exponent difference has q_i-valuation exactly one less than the depth of that digit, and the actual multiplicative order is divisible by that power. Thus, irrespective of all other choices and the forbidden target, it kills at most q_i^(r_i-1) grid points. With k_i new rows, the simple exact capacity criterion is
```
s_i - k_i*q_i^(r_i-1) > 0.
```
No independence of new constraints or of targets is used. A fixed late y>=1 representative can always be chosen, including at the nonunit row 5.

The deterministic greedy assignment checks each admitted row's true periods, last-reader status, and positive remaining capacity. At the q=193 step, 41 newly assigned rows use real moduli (including 193²), leave 8079-41*193=166 survivors even when the added y binary digit is fixed at the outset, and never need later adjustments. A countercontrol is p=37: its periods (333,74) already live in frozen coordinates; fixing the old x=0 fibre with positive period-multiple y makes its label 2 everywhere, so forbidden value 2 cannot be handled by later restorations in that fibre. An alternative x=1 has label 10 and passes the displayed controls. This is failure of that extension strategy on a fixed fibre, not a global obstruction.

## Replay

With standard-library Python 3.9+ and a C++17 compiler:
```sh
python3 -u run.py --base
python3 -u run.py --193-only
python3 -u run.py
```
Run with assertions enabled, in a writable directory. The full independent replay prints `JOINT PASS: 106503 rows`. The additional-wing sorted TSV hash (columns p,m,a,b,step) is `99894d3441270b3359e636765f1d7800d2b0b577439eec092110c7d04ec43864`. The programs build all inputs locally; neither a ZIP nor network access is needed.
