# A literal bounded-address exclusion for both H91 full-top blocks

### Full-top exclusion

Let \(h=221\), \(t_H=-D_{576}(38)\), and \(F(T)=T^2+356T+49284\). The shared controller is
\[
C=\left|\operatorname{Nm}_{\mathbb Z[T]/F}
  \bigl(D_{11h}(T)-D_h(t_H)\bigr)\right|.
\]
At any actual full-top \(p^k\), the stated class would give \(y^h=H^h\) on the assigned \(11\)-trace, hence \(p^k\mid C\). The controller has **1,335,826 bits**, and the exact modular gcd is \(\gcd(C,V)=1\). This excludes all 192 primitive \(b\)-labels in that class, for every \(a\), at all depths in both blocks.

The separate factor-free Fourier reader is outside this artifact's replay. The proof includes only the exact controller and its claimed common-address exclusion; the whole-stock rank remains unknown. Cold run: `c++ -O3 probe.cpp -lgmpxx -lgmp -o probe && python3 -B anchor.py | ./probe`; output `1`.
