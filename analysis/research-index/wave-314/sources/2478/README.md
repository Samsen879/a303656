# Joint two-clock cofactor capacity: certified onset through 1500

This certificate preserves the literal full moduli and endpoint convention from [#2471](https://github.com/Samsen879/a303656/pull/2471). Root replay independently reproduced both meshes and both scalers at every listed point, and reconstructed all 7,313,707 inert-prime orders through 2^28 in the direct block. No pointwise conjecture or zero-exception conclusion is asserted.

Each cap is a strict upper bound in ppm for the original A303656 exception count on \((X,2X]\), divided by \(\lfloor2X\rfloor-\lfloor X\rfloor\), for **every real** \(X\ge 2^{L\cdot2^{50}}\).

| \(L\) | Complete joint tail ceilings, atanh / power, in \(10^{-24}\) units | Safe \(K_{42}<2/3\) | Physical \(K_{42}<277/1000\) |
|---:|---:|---:|---:|
| 1700 | 2214451434 / 2209333824 | **224.202692724034** | **224.202475985529** |
| 1650 | 2537128996 / 2530939346 | 224.202747241310 | 224.202526961693 |
| 1550 | 2558731505 / 2552608255 | 224.202785922251 | 224.202557792269 |
| 1500 | 2618270991 / 2612014328 | 224.202812592282 | 224.202580241489 |

Each row keeps its original full \(Q\), full \(Q_I\), and onset. The paid joint tail is the larger directed ceiling plus one unit. The direct signed block, high bands, marked transients, and moment inputs retain their original payments.

### Why the product is valid

Partition the 11,472 marked primes into **1,249 primes whose joint order has no prime factor \(\ge37\)** and the **10,223 remaining primes**. Use linked LCMs on the first family and the quadratic-plus-capacity mask on the second.

Fix the actual first prime \(p\) and layer \(n\). For each marked \(r\mid m\), its two residual order fragments divide the two residual clocks of the full cofactor \(m\). This follows by projecting the orders at \(m\) to \(r\), then replacing the first-prime order by its guaranteed multiple, \(p-1\) or \((p-1)/2\). Thus the coordinatewise LCMs of the fragments of **all included** primes in the linked family must each be at most \(n\). The base-5 fragment at \(r=5\) is 1, and the base-3 fragment still constrains its presence.

In the reciprocal-divisor comparison, extending each allowed prime exponent to its full geometric series gives auxiliary presence mass \(1/r\) and absence mass \(1-1/r\). These auxiliary coordinates are independent across primes. The two necessary tests use disjoint coordinates, so their comparison masses multiply for the same \(p,n\). No independence of the actual exponent addresses enters. The linked dynamic program groups equal residual pairs. For a group with all-absent probability \(u\), it leaves the state unchanged with weight \(u\) or takes the coordinatewise LCM with weight \(1-u\). Both transitions are rounded upward. The capacity family continues to use the 14-group bound for \(p\le2^{74}\) and \(n\le32\).

A native strict control is \(p=19\), \(n=5\), with marks \(5,181\). Their residual pairs are \((2,1)\) and \((5,5)\). Both pass the individual tests, while joint presence gives \((10,5)\). The exact accepted auxiliary weight is \(904/905\). I also checked the broad linked panel by integer-numerator DP on four actual residue classes. At \((h,n)=(19,5)\), the linked mass divided by its individual-test mass is at most \(0.995697026292\), and the directed-grid result encloses the exact integer result within \(10^{-24}\).

For \(p>2^{74}\), both meshes retain the quadratic and linked restrictions and drop the capacity restriction. The far replay adds only the first four kernel ceilings. The fifth kernel and retained-power charge already cover the full prime range in the main replay. This preserves the complete tail used by the physical transfer. [Frozen subgroup, cofactor, and full-power inputs](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295)


## Inputs to the same-event proof

### Same-event audit

For an omitted conductor \(d\), take the least prime whose full power in \(d\) fails to divide \(Q\). A prime already dividing \(Q\) is covered by the retained-power payment. For a prime \(p\nmid Q\), write \(d=p^\nu m\), with \(p\nmid m\). The calculation may then enlarge the positive sum over \(m,\nu\) for each such \(p\). Full \(Q\) ensures \(\operatorname{ord}_p3>H_3\) and \(\operatorname{ord}_p5>H_5\), as required by the inherited five-kernel subgroup estimate.

Write \(a=\operatorname{ord}_p3,\ b=\operatorname{ord}_p5\), and let \(j_3,j_5\) be the residual clock lengths on \(m\) and \(m/5^{v_5(m)}\), respectively. Fix the four first-power exponent addresses giving a collision at \(p\). Releasing one full exponent address gives the bound \(\rho(d)\le\rho(p)/j_3\) or \(\rho(d)\le\rho(p)/j_5\), depending on the axis. Hence with \(G=1/\max(j_3,j_5)\),
\[
\rho(d)\le
G(q_0+q_1+q_2+q_3)+\min(q_4,1/k_3),
\qquad k_3=\operatorname{ord}_m3.
\]
This follows from \(\rho(d)\le\min(G\sum q_i,1/k_3)\). The order on the unit part of the base-5 axis is 1 when that part is trivial. The base-3 bound and fifth-kernel payment then cover the full cofactor, including its 5-power. The residue masks below are necessary conditions on this same cofactor in the first four terms. [Frozen subgroup and complete-power inputs](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295)

### New capacity bound

I used the **11,472 split primes through \(2^{18}\)**. Their orders give two kinds of exclusions.

- **Quadratic phases.** On \(h=p\bmod5040\), use \((p-1)/2\) for the base-3 clock if \(h\equiv\pm1\bmod12\), and for the base-5 clock if \(h\equiv\pm1\bmod5\). These are guaranteed quadratic-residue classes. For the order fragments dividing 5040, the divided representative is determined for the needed gcd when \(h\ne1\bmod16\). At \(h=1\bmod16\), using the undivided representative gives a safe bound. For \(p=19,r=13\) this raises the certified exclusion threshold from 2 to 4.
- **Large order factors.** Assign each marked prime \(r\) to the largest prime \(\ell\ge37\) dividing \(\operatorname{lcm}(\operatorname{ord}_r3,\operatorname{ord}_r5)\), when available. In a layer \(\max(j_3,j_5)\le n\le32\), membership of such an \(r\) forces \(\ell\mid p-1\). For \(p\le2^{74}\), at most 14 distinct assigned groups can occur, since \(37^{15}>2^{74}\). After the quadratic exclusions, form the Euler factor \(\prod_r(1-1/r)\) of each remaining group. The worst allowable weight keeps the 14 smallest factors out of the exclusion product and multiplies the rest. The groups are disjoint, so a prime removed by the quadratic rule is never charged a second time.

This capacity step gives strict reductions on actual residue classes. An independent exact-product check bounded the ratio of the capacity mask to the quadratic-only mask by \(0.976718765826\) at \((h,n)=(19,2)\) and \(0.848903738272\) at \((1,1)\). At \(p=19,r=149\), the modulo-5040 fragments allow layer 2, but the actual orders are 148 and 37. The required factor 37 is absent from \(p-1\).

The product of the adjoined primes has **213,993 bits**. At every new \(H_3\), its log plus 1 is below \(H_3/1000\), so the containing-integer bound and the layer-dependent log-log coefficient from the previous proof still apply. The implementation rounds mask factors upward and extends each positive superlevel set to the next multiple of eight residue classes. Each such extension is paid using a single pair of upper and lower AP slopes on the enlarged set.

For \(p>2^{74}\), both meshes replay the first four kernels with lower prime endpoint \(2^{74}\) and the quadratic masks. That endpoint is used in the counting integral. The reference modulus remains the full \(Q\) at the row’s original \(Z\). The fifth kernel and retained-power terms already cover the full prime range and are included once.


## Reproduction

Use the captured wave-309 and wave-311 tree under `analysis/research-index` from the [exact maintained index commit](https://github.com/Samsen879/a303656/tree/5ba0e1878c8a833a3d0cb76f2fbc301a4d1e35ec/analysis/research-index). The driver checks pinned SHA-256 inputs and the physical moment receipt. For each of 1700, 1650, 1550, 1500, run `python3 -B replay.py /path/to/analysis/research-index 1500 joint` with the corresponding multiplier. Optional stage arguments `guards`, `tail`, or `scalar` run only that stage. `capacity` omits the extra linked component. The tail printed alongside each cap includes all four power/atanh kernels; the far contribution deliberately does not count the retained-power/fifth component a second time. Each cap is transported only from its own certified onset. See `root-receipt.txt` for both exact meshes, moment/scaler controls, and the independent direct scan.
