# A smaller finite signed-tail surcharge for A303656 class 8 modulo 60

The published rational score, prefix cutoff \(R=4096\), limiting order envelopes and high-divisor charge are fixed. A sharper finite collision inequality lowers the surcharge by more than \(4700\) times on each physical cut at \(X=2^{2048}+3/4\). The argument uses the two largest adverse tag weights and a shared cap on total mass, then charges the harmonic part on its actual divisor progressions.

## Physical normalization and the fixed loss

For real \(X\) use \((L,U]=(0,\lfloor X\rfloor]\) or \((\lfloor X\rfloor,\lfloor2X\rfloor]\), with \(W=U-L\). The original labels are \(\lambda=(c,d)\ge0\) with \(s_\lambda=3^c+5^d\le U\), and \(N\) is their number. Let \(J=8\bmod60\). The tag \(x\) is assigned by \(c\bmod4,d\bmod2\), named by the eventual shift residue modulo \(120\). For \(c,d\ge1\) that residue is the actual one. The labels \((1,2),(3,0)\) of shift \(28\) have separate tags \(28,52\). The witness count remains the one with sorted nonnegative squares. [Public witness definition](https://raw.githubusercontent.com/oeisdata/main/seq/A303/A303656.seq)

The fixed weights \(v_x>0\) are exactly those in the pinned plane proof. The replay reads the earlier active branch at \((-3/20,9/20)\) and solves its published stationary-point equations for the rational weights. Put \(S_{xy}=1-v_xv_y\), \(B=\max |S_{xy}|\). For an allowed divisor modulus \(r\), its type \(\tau=(b,i,k)\) has \(b=0\) or deep \(2\) with \(v_2(r)\ge4\), \(i=0\) or deep \(3\) with \(v_3(r)\ge2\), and \(k=0\) or deep \(5\) with \(v_5(r)\ge2\). The coefficient \(a_r\) in the pinned expansion is \(1/(16r)\) when \(b=0\) and \(3/(8r)\) otherwise. The compatible kernel \(K_\tau(s,t)\) uses the actual shift residues for \(J\), with \(0\le K_\tau\le2\).

For a tag-residue endpoint \(z=(x,s\bmod120)\), let \(\bar z=(y,t\bmod120)\) be a second endpoint. Its adverse weight is
\[
 L_\tau(z,\bar z)=(-S_{xy}K_\tau(s,t))_+.
\]
Keep the compatibility restrictions for that type, placing zero at impossible entries. For unequal shifts the normalized main-term tail loss at modulus \(r\) is the sum of
\[
 \frac{a_r}{N^2} L_\tau(z_\lambda,z_\nu)
 \mathbf1_{r\mid s_\lambda-s_\nu}
 \frac{(U-q+1)_+-(L-q+1)_+}{W},
 \qquad q=\max(s_\lambda,s_\nu).
\]
Dropping the last factor gives an upper bound because it lies in \([0,1]\). Every count still uses the physical \(W\). This charge concerns the main-term tail. The finite prefix, coincident-shift correlations, and unequal-shift analytic residual from the preceding interface are separate.

## The active-row inequality

Let \(q_a\ge0\) denote the masses in a collision residue, with \(\sum q_a\le Q\), \(q_a\le C_a\). For a nonnegative loss profile \(L_a\), index its top three entries by \(a_1,a_2,a_3\) and write \(L_1,L_2,L_3\) for their values. A shared-cap bound is
\[
 \sum_a L_a q_a
 \le L_3 Q+(L_1-L_3)C_{a_1}+(L_2-L_3)C_{a_2}.
\]
Indeed split each coefficient at threshold \(L_3\). The common portion can charge the total mass once. Only the top two coefficients have a further excess. More generally any nonnegative threshold \(\lambda\) gives \(\lambda Q+\sum_a(L_a-\lambda)_+C_a\). Its minimum is exact for the cap problem, by filling the capacities in descending loss order until the total cap is reached. The particular \(L_3\) threshold gives precisely the previous partition into the two largest losses when \(Q=1/\ell\) and \(C_a=1/(2\ell)\). It avoids summing the finite excesses of every individual tag.

There is a sharp synthetic check. With losses \((5,3,2,0)\), total cap \(13/50\) and component caps \((3/25,11/100,1/10,1/10)\), the maximum \(99/100\) is realized at masses \((3/25,11/100,3/100,0)\). The ideal total and component caps \(1/5,1/10\) would give \(4/5\). Charging the two larger component caps while leaving the common total term at \(1/5\) gives \(87/100\), below the feasible loss.

## Fiber caps with exact eligible rows

Let \(d_*\) be the number of possible \(d\)'s with \(c=0\) eligible, divided by \(N\). Let \(c_*\) be the analogous number of possible \(c\)'s with \(d=0\), divided by \(N\). These count all nonempty rows or columns of the label grid, respectively. Write \(f_a\) for the full mass of the nontransient tag \(a\) and \(d_a,c_a\) for the numbers of its nonempty nontransient \(d\)-rows and \(c\)-columns, divided by \(N\). The minimal positive exponent representative of the other tag coordinate tests whether such a row or column is nonempty. All these quantities are computed from the two power lists, with no scan over represented integers.

For modulus \(r\), write \(\ell_3=\operatorname{ord}_{r/3^{v_3(r)}}(3)\) and \(\ell_5=\operatorname{ord}_{r/5^{v_5(r)}}(5)\), using order \(1\) at modulus \(1\). Fixing \(d\) in an eligible row, a collision restricts \(c\) to at most one residue class modulo \(\ell_3\). The admissible \(c\)'s are an initial interval. In tag \(a\), their progression has step four, so the effective period along it is \(\ell_3/\gcd(\ell_3,4)\). The symmetric argument for fixed \(c\) uses step two in \(d\). Both bounds hold for the same residue masses. Thus one may use
\[
 Q\le\min(1/\ell_3+d_*,1/\ell_5+c_*),\qquad
 C_a\le \min\left(\frac{\gcd(4,\ell_3) f_a}{\ell_3}+d_a,
                 \frac{\gcd(2,\ell_5) f_a}{\ell_5}+c_a\right).
\]
These comparisons do not treat the two restrictions as independent. The replay checks both against the actual joint residue masses modulo \(13\).

For the uniform sum of moduli it suffices to keep only the \(3\)-axis order, since that is the order in the pinned envelopes. Put \(\delta_a=(f_a-1/8)_+\). Then \(Q\le1/\ell_3+d_*\) and \(C_a\le1/(2\ell_3)+4\delta_a/\ell_3+d_a\). These last inequalities also allow the all-label total cap when we restrict the component masses to nontransient labels.

## Summing the actual signed corrections

For each nontransient second tag \(y\), take its top-three row of adverse losses against nontransient first tags. Denote its top two indices by \(a_1,a_2\), let \(L_{j,y}\) be its sorted values and \(\Delta_{j,y}=L_{j,y}-L_{3,y}\) for \(j=1,2\). The resulting good-pair loss at a modulus of type \(\tau\), before multiplying by \(a_r\), is bounded by \(P_\tau/\ell_3+O_\tau/\ell_3+H_\tau\), with
\[
\begin{split}
 P_\tau&=\sum_y(L_{1,y}+L_{2,y})/16,\\
 O_\tau&=\sum_y\left(\delta_y(L_{1,y}+L_{2,y})/2
                    +4 f_y\sum_{j=1}^2\Delta_{j,y}\delta_{a_j}\right),\\
 H_\tau&=\sum_y f_y\left(L_{3,y}d_*+
                                \sum_{j=1}^2\Delta_{j,y}d_{a_j}\right).
\end{split}
\]
For example, the ideal top-two bound in one row is \((L_{1,y}+L_{2,y})/(2\ell_3)\); averaging it against \(f_y\le1/8+\delta_y\) gives the first two corresponding terms. Thus \(P_\tau\) reproduces the previous limiting loss. No incomplete periods are charged to a tag whose loss lies below the shared threshold.

For the transient endpoints, let \(m_z\) be their actual mass for feature \(z=(x,s\bmod120)\). These are counted on the two axes \(c=0\) or \(d=0\), counting the corner once. Form
\[
 V_\tau=\sum_{z\ \mathrm{transient}}m_z
     \left(\max_{w\ \mathrm{eligible\ feature}}L_\tau(z,w)
           +\max_{w\ \mathrm{eligible\ feature}}L_\tau(w,z)\right).
\]
Fixing the transient label and bounding the remaining collision mass by \(1/\ell_3+d_*\) gives a cost at most \(V_\tau(1/\ell_3+d_*)\). This covers both orders and can count a doubly transient pair twice. The features have actual residues, which may differ from their eventual tags. In particular the replay verifies that every endpoint with even-even exponents has zero adverse loss for the frozen score. Its potential adverse partner is even-odd, where the dyadic block forces zero. Only features with admissible adverse partners enter the maxima.

Thus the excess, beyond the pinned per-modulus limiting allowance, is
\[
 \frac{O_\tau+V_\tau}{\ell_3}+H_\tau+d_*V_\tau .
\]
As before the available order-envelope caps \(E_{b,i}\) bound the sums of \(a_r/\ell_3\) for \(r>R\). For the excess order term use \(\sum_{b,i}E_{b,i}\max_k(O_\tau+V_\tau)\). The pinned loss based on \(P_\tau\) is unchanged.

For the harmonic part, a modulus of type \(\tau\) is divisible by
\[
 d_\tau=16^{[b\ {\rm deep}]}9^{[i\ {\rm deep}]}25^{[k\ {\rm deep}]}.
\]
Dropping the other exclusions, the sum of the weights for \(R<r\le T\) in this type is at most
\[
 \frac{\omega_b}{d_\tau}
 \left(H_{\lfloor T/d_\tau\rfloor}-H_{\lfloor R/d_\tau\rfloor}\right),
 \qquad \omega_b=1/16\ \text{or}\ 3/8 .
\]
All \(d_\tau\le3600<R+1\). For integer \(m\ge n\ge1\), the harmonic difference \(H_m-H_n\) is at most \(\lceil\log_2(m/n)\rceil\), by the blocks \((n,2n],(2n,4n],\ldots\). This gives an exact computable integer upper bound on the cost without enumerating a tail range. Multiply the type bound by \(H_\tau+d_*V_\tau\) and sum the eight types. The far-divisor bound beyond \(T\) is exactly the old \(2B\cdot3(2j)^{2^j}\lceil U^{1/j}\rceil/(8T)\) for \(j\ge2\) and \(T<U\), zero otherwise. These three pieces give the new surcharge.

## Numerical scope and controls

Take \(X=2^{2048}+3/4\), and in each cut keep \(R=4096\), \(T=\lfloor\sqrt U\rfloor+1\), and \(j=4\) exactly as in the earlier example. The full denominators are \(2^{2048}\) and \(2^{2048}+1\). The exact total surcharge, using the same frozen score in both columns, has these outward enclosures:

| Physical cut | Old | New |
|---|---:|---:|
| \([1,X]\) | \([3.775101546976,3.775101546977]\) | \([0.000797406969,0.000797406970]\) |
| \((X,2X]\) | \([3.775088310879,3.775088310880]\) | \([0.000797532159,0.000797532160]\) |

The new harmonic pieces alone are bounded by \(0.000797124885\) and \(0.000797250075\), respectively. The small order-overflow terms are also accounted for. This is a comparison of upper bounds at both actual cuts with unchanged cutoffs.

A native negative control bounds the scope of any attempt to remove finite costs entirely. The shifts \(s=8\) and \(t=567772=3^{11}+5^8\) are distinct nontransient original labels, with \(t-s=4\cdot141941\) and \(\ell_3(141941)=141940\). Their joint loss is positive in this class. At \(X=2t+3/4\), their two ordered contributions alone, with the exact availability and the full \(WN^2\) normalization and before the common \(a_r\) factor, exceed four times the larger of the two limiting per-modulus \(5\)-type row allowances. The replay checks the entire finite contraction at this modulus against the new bound, retains the two labels of \(28\), and tests the improvement of the simultaneous two-fiber cap modulo \(13\). The negative control concerns a uniform per-modulus bound.

The improved surcharge at the displayed large cuts still exceeds the published square-drop margin. The unequal-shift analytic error remains the separate \(C_\epsilon(1+U)^{15/16+\epsilon}/W\) parameter. The result gives an explicit smaller arithmetic cost for the frozen score on the original cuts. A concrete onset remains open.

## Offline replay

The archive includes the fixed score reconstruction, signed loss calculator, exact positive and negative controls, and the pinned proofs and source hashes.

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    python3 -B verify.py --recheck-order | diff -u ORDER_REPLAY.txt -
    sha256sum -c SHA256SUMS
