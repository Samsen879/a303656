# Conditional whole-tower collision invoice for s=67

I obtained a **coupled upper invoice over the full \(5\)-adic tower**. At the tested \(s=67\) parameters, it allows **49,076,240 ticks of eventual conditional collision energy**, after reserving the literal-prefix error. This replaces the earlier 2,978,958-tick standalone mod-32 target. The invoice keeps the original adaptive weight and the other physical-window charges. I have not proved the remaining conditional energy bound, so there is no new onset claim.

### A conditional collision bound for the whole tower

Keep \(Z=19\cdot2^{61}\), the selected shares \((57500,52200)\), and the previous dyadic pair majorant
\[
F(h)=c_1+\sum_{m=4,8,16,32}\gamma_m\mathbf1_{m\mid h},
\qquad L_e(s,t)\le V F(s-t).
\]
Here \(L_e\) still uses the genuine \(a^2\) weight. Set \(\gamma_1=c_1\) for the constant term. Split the smooth high omitted conductors as \(5^j d\) with \(5\nmid d\). The main part has \(d\) itself omitted. Pay the towers with retained \(d\) separately. [Weighted pair decomposition](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_raw/WEIGHTED_RAW_BRIDGE_CANDIDATE.md)

If both actual \(5\)-exponents are at least \(j\), congruence modulo \(5^j\) of the two labels is exactly equality of their \(3\)-exponents modulo
\[
n_j=4\cdot5^{j-1}\quad(j\ge1),\qquad n_0=1.
\]
Thus the \(j\)-th tower term is bounded by the collision energy of the literal label with its two extra coordinates, namely its residue modulo \(m\) and its \(3\)-exponent modulo \(n_j\). The exceptional rows with a \(5\)-exponent below \(j\) are paid by \(2j/L_5\). Summing against \(5^{-j}\) gives the transient charge \(5G(c)/(8L_5)\), where \(G(c)\) bounds the reciprocal mass of all smooth divisors.

The phase support has size \(M_{m,j}\). It is \(1\) for \(m=1,j=0\), \(m/2\) for \(m\ge4,j=0\), \(n_j\) for \(m=1,j\ge1\), and \(n_jm/4\) otherwise. In the last case the \(3\)-exponent class specifies the label modulo \(4\). Orthogonal projection onto the uniform distribution on that support gives an exact base term \(\|\mu_d\|^2/M_{m,j}\) and a nonnegative conditional collision residual. Summing the base terms over the entire tower gives
\[
\Theta=\bar c+\frac5{96}(\bar c+\beta_2)
       =\frac{502294012804831}{768000000000000}.
\]
Write \(\mathcal D_X\) for the summed conditional residual, with weights \(5^{-j}\gamma_m/d\) on the original omitted cores. The smooth high invoice, before multiplying by \(V\), is at most
\[
\Theta U_{0,X}+\mathcal D_X+\frac{5G(c)}{8L_5}+D_{\rm retained},
\qquad
U_{0,X}=\sum_{\substack{d\ {\rm smooth,\ omitted}\\5\nmid d}}\frac{\|\mu_d\|^2}{d}.
\]
Including equal label values in the histogram upper bounds is conservative. For the retained cores, \(5^{29}\) is the first possible omitted depth. Fixing the other \(3\)-exponent bounds the collision proportion at depth \(j\ge29\) by \(1/n_j+1/L_3+2j/L_5\). This gives \(D_{\rm retained}\) by a geometric sum, with no assumption on the high phase distribution.

The complete \(5\)-free core tail gets an additional factor \(4/5\) on the two selected-order integral charges. The bounding Euler product for the cofactor contains \(5\) throughout their range. Excluding \(5\) removes exactly its Euler factor \(5/4\). I kept the old deep-power remainder, the \(3/Z\) term, and the charge for omitted powers of newly selected primes. The exact replay gives **714,049,643** ticks for the eventual \(5\)-free core envelope, and **730,476,211** for its literal smooth envelope. [Excluded-low cofactor proof](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/HIGH_COMPLEMENT_COFACTOR_TAIL.md)

The finite-to-eventual comparison works on the full phase state, including the exponent-class coordinate. Each single-axis state is a periodic orbit on a finite product, so the same prefix bound applies. Taking the weighted Hilbert sum and omitting the trivial \(m=1,j=0\) projection gives
\[
\sqrt{\mathcal D_X}\le
\sqrt{\mathcal D_\infty}+\sqrt{(5/4-c_1)E_H}.
\]
The factor \(5/4-c_1\) is the total weight of the nontrivial projections.

| Fixed charge | Upward ticks |
|---|---:|
| Other physical-window charges | 239,018,328 |
| Full rough high charge | 3,553,510 |
| Tower transient | 250,991 |
| Retained-core towers | 1 |
| Uniform-phase part \(\Theta U_{0,X}\) | 477,752,379 |
| Remaining allowance for \(10^{18}fV\mathcal D_X\) | **53,111,055** |
| Prefix term inside the square-root comparison | 79,686 |

Thus \(10^{18}fV\mathcal D_\infty\le49{,}076{,}240\) is sufficient.

### What the actual order flags pay

For a \(5\)-free core \(d\), write
\[
u=v_2(\operatorname{ord}_d3),\qquad
v=v_2(\operatorname{ord}_d5),\qquad
r=v_5(\operatorname{ord}_d3).
\]
Condition first on the two ordered eventual powers modulo \(d\). For \(j\ge1\), the exponent class modulo \(n_j\) is uniform on \(n_j/\gcd(n_j,\operatorname{ord}_d3)\) values. Given that class, the label modulo \(2^e\) is uniform on a coset of size
\[
2^{(e-2-\min(\max(u,2),v))_+}.
\]
For \(j=0\), the corresponding size is \(2^{(e-2-\min(u,v))_+}\) if \(u>0\), \(2^{e-1}\) if \(u=v=0\), and \(2^{\max(1,e-2)}\) if \(u=0<v\). These counts follow from the additive cosets generated by the \(2\)-primary power subgroups. In the last case the two base-3 classes modulo \(8\) give two disjoint cosets when \(e\ge3\).

Conditioning only on the **sum** modulo \(d\) takes a mixture of these laws. Convexity of the squared norm preserves their collision upper bounds. The exact geometric multiplier from the extra exponent coordinate is
\[
\sum_{j\ge1}\frac{\gcd(n_j,\operatorname{ord}_d3)}{5^j n_j}
=2^{\min(u,2)}\left(\frac1{16}-\frac1{96\cdot5^r}\right).
\]
This gives a pointwise upper coefficient \(\Omega(u,v,r)\) for the coupled eventual collision invoice, with \(\Omega(0,0,0)=\Theta\) and \(\Omega\le5/4\). Its contribution to the residual is at most \((\Omega-\Theta)\rho(d)/d\). The replay below implements the full coefficient.

In particular, **odd base-3 order is sufficient to use a coefficient at most \(22997825840451/32000000000000\)**, with arbitrary base-5 order and arbitrary \(r\). If all cores had odd base-3 order, the eventual residual ceiling would be **46,165,734 ticks**. A concrete sufficient input for the actual gate is that the scaled eventual collision energy on the **even-base-3** omitted cores is at most **5,477,880 ticks**. The full \(\Omega(u,v,r)\) sum can admit a larger even-order set if its flags carry smaller coefficients. I have no arithmetic estimate that pays either criterion.

The base coefficient \(\Theta\) is attained on a native eventual tower. Take the certified omitted prime \(43811017175060311549\) from the preceding control. Its two orders are odd and coprime to \(10\), so all the additional phase clocks in this decomposition factor exactly at that core. The \(5\)-divisible tower terms retain their forced exponent read, and the resulting uniform-phase invoice is exactly \(\Theta\rho(d)\) before reciprocal weighting. This identifies the base charge for this decomposition even on a core with complete mixing.


Run `python3 -I -B tower_phase_67.py` in this directory for exact budget arithmetic. The 49,076,240-tick effective eventual condition is **not proved**; confirmed effective onset remains s=68 in #2219. This is a new valid conditional target and scope, not a new bound on the physical exceptional count.
