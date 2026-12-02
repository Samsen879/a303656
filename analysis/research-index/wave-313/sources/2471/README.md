# Actual two-clock cofactor control: native whole-window onsets 1750 and 1700

The two-clock cofactor bound advances the whole-window onset from \(1850\cdot2^{50}\) to **\(1750\cdot2^{50}\)** in the exponent of 2, with a stricter cap under either moment input. The physical-moment bound also beats the old 1850 cap at **\(1700\cdot2^{50}\)**, by 39,251 units of \(10^{-18}\). The safe bound at 1700 is looser than the one at 1850.

Each entry is a strict upper bound in ppm for the original exception count on \((X,2X]\), divided by \(\lfloor2X\rfloor-\lfloor X\rfloor\), for **every real** \(X\ge 2^{L\cdot2^{50}}\).

| \(L\) | Safe \(K_{42}<2/3\) | Physical \(K_{42}<277/1000\) |
|---:|---:|---:|
| 2048, preserved | 224.202653674856 | 224.202458042366 |
| 1850, preserved | 224.202754653025 | 224.202547326727 |
| **1750** | **224.202741963693** | **224.202528760549** |
| **1700** | 224.202764025981 | **224.202547287476** |

The 2048 caps remain at their original onset.

### Two-clock cofactor bound

Let \(p>Z\) be an omitted prime, \(a=\operatorname{ord}_p3\), \(b=\operatorname{ord}_p5\), and \(p\nmid m\). For a cofactor \(m\) coprime to the frozen \(P_0\), define
\[
k_3=\operatorname{ord}_m3,\qquad
k_5=\operatorname{ord}_{m/5^{v_5(m)}}5,\qquad
j_3=\frac{k_3}{(a,k_3)},\quad j_5=\frac{k_5}{(b,k_5)}.
\]
Orders at modulus 1 are 1. For every \(\nu\ge1\), the actual eventual-orbit collision probability satisfies
\[
\boxed{\quad \rho(p^\nu m)\le\frac{\rho(p)}{\max(j_3,j_5)}.\quad}
\]

To get the \(j_5\) bound, retain the four first-power addresses giving a collision at \(p\). Fix the other three full exponent addresses. The remaining base-5 exponent, with its class modulo \(b\) fixed, reads \(j_5\) equally likely values on the unit part of \(m\). At most one value solves the collision there. Ignoring the additional conditions at \(5^{v_5(m)}\) and \(p^\nu\) gives an upper bound. Releasing the base-3 exponent instead gives the \(j_3\) bound. Taking the minimum uses both bounds on the same event and requires no independence of prime coordinates.

The layer \(\max(j_3,j_5)\le n\) still puts every full \(m\) into \(L_{3^a}(n)\). It can now exclude a marked prime \(r\) using **either** clock. Use every split prime \(5\le r\le1200\), and set \(d_{3,r}=(5040,\operatorname{ord}_r3)\), \(d_{5,r}=(5040,\operatorname{ord}_r5)\), with \(d_{5,5}=1\). On the actual reduced class \(h=p\bmod5040\), exclude \(r\) when
\[
 n<\max\!\left(\frac{d_{3,r}}{(d_{3,r},h-1)},
              \frac{d_{5,r}}{(d_{5,r},h-1)}\right).
\]
This leaves the AP modulus at 5040. The replay multiplies the Euler deductions on each class before forming positive superlevel sets. One native control is \(p=19,m=13\), where \((j_3,j_5)=(1,4)\) and \(\rho(247)=41/5832<\rho(19)/4=77/5832\). For \(m=25\), the base-5 clock is trivial and the base-3 bound still pays the full cofactor. The exact value is \(\rho(475)=41/14580\).

The smaller reservoirs also need a new log-log guard. The product of all adjoined low primes and the 95 marks has 26,619 bits. With \(S(n)=\sum_{i\le n}\varphi(i)\), the containing integer \(M\) satisfies
\[
\log M\le a\log3\,S(n)+n+27000\log2<1.1aS(n).
\]
Because \(M\) contains \(3^{an}-1\), it also satisfies \(\log M>(2197/2000)H_3n\) for \(a>H_3\). Thus the reciprocal-divisor coefficient at layer \(n\), before its exact Euler deductions, is bounded by
\[
\alpha(\log a+\log S(n)+1/10)
+\frac{251/100}{E_0\log((2197/2000)H_3n)},
\qquad
E_0=\frac{7453457874}{10^9},\quad
\alpha=\frac{891}{500E_0}.
\]
Here \(E_0\) is a strict rational lower bound for the actual low Euler product. The infinite layer tail uses the error at its first layer and \(S(n)\le n^2\). The four integrated kernels use this coefficient. The fifth kernel and the retained-prime higher-power union keep their previous complete payments. [Frozen marked-clock and full-power proof](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295)

### Complete payments and physical guards

All four points use the full \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\) and full inert \(Q_I\). The two new points use \(H_3=17500^2\), \(H_5=12500^2\). Directed tail numbers are ceilings in units of \(10^{-24}\). Signed and total payments are in units of \(10^{-18}\).

| \(L\) | \(Z\) | Complete tail ceilings, atanh / power | Tail charged | Direct signed, safe / physical | Total payment, safe / physical |
|---:|---:|---:|---:|---:|---:|
| 2048 | \(2^{59}\) | 2618767959 / 2612952226 | 2620000000 | 141307973 / 91088933 | 1068668446 / 873035956 |
| 1850 | \(28\cdot2^{54}\) | 3004924012 / 2998153993 | 3020000000 | 150690910 / 97137310 | 1169646615 / 962320317 |
| 1750 | \(35\cdot2^{54}\) | 2749764897 / 2743222589 | 2750000000 | 156131797 / 100644586 | 1156957283 / 943754139 |
| 1700 | \(34\cdot2^{54}\) | 2792953735 / 2800411762 | 2800411763 | 159062551 / 102533793 | 1179019571 / 962281066 |

Both scalers agree on every rounded row and the once-rounded totals. The final numerator over \(10^{18}\) is \(224201585006408+\text{total payment}+2\).

The directed lattice slack exceeds **8439485607512291** at 1750 and **6961544947297650** at 1700. Both checks include the \(230\log 2\) reserve. The retained \(5,17\) depths are exactly \(25,14\), verified by the lifted orders at the first omitted powers. The terminal squared-norm reduction remains valid since
\[
\tfrac12\log(60/50)+0.00004+
 \frac{.334H_3^2+.49H_5^2}{Z\log Z}<47/500.
\]
The larger reservoir anchors use the frozen \(s=62\) table. The exact anchor tags at 1750 and 1700 are 1860 and 1858, below 1887, and the base-5 tag is 871, below 904. Both scalers also check that the new \(c_\star\) is at most the \(s=61\) constant used for the direct block.

The low switch and its marked weights are the ones from the previous proof. The direct scan still ends at \(2^{28}\), and the high bands start strictly above it. Each integral label \(\sigma\) retains both physical endpoints \(X-\sigma,2X-\sigma\) and its multiplicity in the literal rectangle at \(X\). Their floor difference is exactly the stated denominator. All endpoint envelopes are frozen at the new left endpoints and remain valid on the corresponding real half-lines. [Frozen physical transfer and signed-band source](https://github.com/Samsen879/a303656/tree/b47e67001f17c4e5400e8b85d1ca285d15ec04dc/analysis/native-whole-window-s61-raw-and-terminal-refinement)


## Reproduction

Use Python 3.10+ with the pinned Wave 309 archive at index commit `3e6806bbb1e4439e00f007d05ef9d2c1d31435e4`. For the tail driver give the Wave 309 directory as its optional third argument.
```sh
python3 -I -B guards.py
python3 -I -B low_degree.py
python3 -I -B invoice.py "$W309"
for l in 1750 1700; do
  for mode in a p; do python3 -I -B two_clock_tail.py "$mode" "$l" "$W309"; done
done
```
The two-clock conditioning prescribes the same four exponent addresses at the first prime, and then bounds the single event twice; the maximum does not assume independence. The base-5 read only decreases an upper bound by using the unit part of the cofactor. The full cofactor remains in the layer bound through the base-3 clock, and the omitted higher powers and fifth kernel keep their independent complete treatment. The guard uses directed logs and exact retained lifted orders at both moduli. The independent scans and all four directed tail receipts are included. No cap is transferred to a later or earlier onset by reusing the wrong modulus, and there is no s=60 or pointwise claim.
