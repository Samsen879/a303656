# Gap-24 fixed-13 critical primitive-row dyad

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The literal physical kernel, finite words and coefficient formula are from [#3539 at 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md). The new arithmetic input is the [prime-field Weil bound for rational additive phases](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf) with simple poles. The exceptional-modulus estimate uses the [composite-modulus Weil bound for Kloosterman sums](https://link.springer.com/article/10.1007/s40687-025-00544-4), Lemma 4.13 there. The treatment of the floors uses the [Erdős–Turán interval discrepancy inequality](https://users.renyi.hu/~p_erdos/1948-02.pdf).

## Result

Fix \(C>0\), \(0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(\delta=\epsilon H/X\). Retain the original fixed-\(13\) residual selection with one positive prime in box 2 at least, no positive prime in \((v/4,v]\), and all other originally allowed positive choices. In the critical dyad \(B\asymp X^{3/8}\) of primitive bottom-row lengths, uniformly for all sufficiently large real \(X\), each real \(Z\in[X/3,X]\), and both original phases \(73,181\bmod216\), the geometric contribution satisfies
\[
 \boxed{\displaystyle
 |\mathcal G_{13,\alpha,\mathrm{critical}}(X,Z)|
   \ll_{C,\epsilon,\xi} Ha_v X^{-1/216+\xi}\quad(\xi>0).
 }
\]
This is a new estimate at the critical dyad itself. The argument uses \(O(1)\) derivatives of the same physical endpoint functions and no shifted window in the claimed geometric sum. The original CRT positive means, full negative direction, all gcd fibres and literal kernel endpoints are retained. The proof gives a positive physical-support bound for the weighted remainder from a signed difference of the two exact endpoint floors. The improvement comes from short-lag differencing on predominantly squarefree moduli and a separate sparse bound for the remaining moduli. There is no claim of a spectral projector associated with the row cut.

## 1. Literal boundary pair and local frequencies

The exact physical kernel is nonnegative, bounded by one, and supported in an interval of length \(O_{C,\epsilon}(H)\) in \(m\asymp X\). Its two defining radii remain \(R(Z)\) and \(R(Z+H)\), \(R(x)=\operatorname{arcosh}(1+x/12)\). The hard count below applies to any containing interval with literal real endpoints. It is an upper bound on the physical support, used only after extracting the exact signed local means.

Partition the primitive rows by a determinant-one signed rotation of the columns, so the bottom row is \(d(c,q)\), with \(d\mid24\), \(q\asymp B\), \(|c|\le q\), \((c,q)=1\). This rotation is only used in the unweighted support count. For top row \((A,b)\) and \(k=24/d\), the exact condition is \(Aq-bc=k\), so \(b\equiv-k\bar c\bmod q\). The positive and negative branches of the two physical boundaries are
\[
 F_\pm(c;m)=-\frac{kc}{q^2+c^2}
  \pm\frac{q}{\sqrt{q^2+c^2}}
    \sqrt{4m+48-d^2(q^2+c^2)-\frac{k^2}{q^2+c^2}} .
\]
This follows by completing the square in \(A^2+b^2+d^2(c^2+q^2)=4m+48\). The last root is uniformly \(\asymp\sqrt X\). On either branch write \(F_1(c)\le F_2(c)\) for the endpoints from the actual two \(m\)-levels. Their order is swapped for the negative branch. With \(Y=\sqrt X,\ W=H/\sqrt X\), the derivatives for \(|c|\le q\) and \(m\asymp X\) satisfy
\[
 |F_2-F_1|\ll W,\qquad
 |\partial_c^2 F_\pm|\ll Y/B^2,\qquad
 |\partial_c^3 F_\pm|\ll Y/B^3,\qquad
 \|\partial_mF_\pm\|_\infty+\operatorname{TV}_c(\partial_mF_\pm)\ll X^{-1/2}.
\]
These follow by differentiating in \(c/q\), since \(B^2\asymp X^{3/4}=o(X)\).

For an integer interval \(I\subset[-q,q]\) with \(|I|\le q\), set \(x_i(c)=(F_i(c)+k\bar c)/q\) for \((c,q)=1\). The half-open count in the two endpoints is exactly
\[
 \sum_c\{\lfloor x_2(c)\rfloor-\lfloor x_1(c)\rfloor\}
 =\sum_c\frac{F_2(c)-F_1(c)}q
   +\sum_c\bigl(\{x_1(c)\}-\{x_2(c)\}\bigr).
\]
A closed lower boundary adds exactly its integer atoms. The mean has size \(O(W)\) per \(q\). For the signed boundary discrepancy, the sum of \(\{x_i\}-1/2\) is bounded by its unnormalized interval discrepancy, by integrating the interval test over the circle coordinate. Atoms are bounded by the same discrepancy using arbitrarily small enclosing arcs. Erdős–Turán at cutoff \(K\) bounds the paired error by
\[
 O\left(q/K+\sum_{1\le h\le K}h^{-1}
                (|S_h(F_1)|+|S_h(F_2)|)\right),\qquad
 S_h(F)=\sum_{c\in I,(c,q)=1}e_q(-hk\bar c-hF(c)).
 \tag{1}
\]
Here \(e_q(u)=\exp(2\pi i u/q)\); conjugating the Fourier sum does not affect the bound. This retains the two literal endpoint contributions. Split the full \([-q,q]\) into at most three blocks of length \(q\).

## 2. New short-lag bound on the good moduli

Write \(q=q_1q_2\) where \(q_1\) is the product of prime factors occurring to exponent one, and \(q_2\) is the product of the remaining prime powers. For \(1\le s\le S\), the shifted inverse identity is exact:
\[
 e_q(-hk(\overline{c+s}-\bar c))
    =e_q\bigl(hks\,\overline{c(c+s)}\bigr),\qquad (c(c+s),q)=1.
\]
For integral linear twist \(j\), the completed sum with phase \(hks/[c(c+s)]+jc\) is bounded by
\[
 \ll_\xi q^{1/2+\xi}q_2^{1/2}
       (h,q_1)^{1/2}(s,q_1)^{1/2}.
 \tag{2}
\]
Indeed the sum factors by CRT. Over a prime \(p\mid q_1\) with \(p\nmid hks\), the rational part has two simple poles and therefore satisfies the rational Weil bound, uniformly in the linear term. It cannot be an Artin–Schreier difference, whose poles would have orders divisible by \(p\). Use the trivial modulus bound at the primes dividing \(hks\), including small primes if needed, and on \(q_2\). The factor from the fixed \(k\mid24\) is bounded. The bounded-per-prime constants are absorbed in \(q^\xi\).

Completion of an incomplete interval with a **real linear twist** has normalized Fourier \(\ell^1\) norm \(O(1+\log q)\), by the geometric series bound in the cyclic distance of its frequency to the real twist. A phase with second derivative bounded by \(\Omega\) is handled by partitioning into \(O(1+B\sqrt\Omega)\) tangent blocks. On each block the residual after the linear term has bounded variation, so Abel summation applies to the uniform incomplete completion bound. Here the differenced endpoint has
\[
 \left|\partial_c^2\left[\frac hq(F(c+s)-F(c))\right]\right|
      \ll \frac{hYs}{B^4}.
\]
Its interval is the original intersection of the interval in \(c\) with its translate by \(-s\), and remains of length at most \(q\). Thus (2) bounds the correlation by
\[
 \ll_\xi B^{1/2+\xi}q_2^{1/2}
   (h,q_1)^{1/2}(s,q_1)^{1/2}
   \bigl(1+(hYs/B^2)^{1/2}\bigr).
 \tag{3}
\]

Apply van der Corput differencing to the original \(S_h(F)\), with zeros for the nonunits and outside \(I\). Shift averaging and Cauchy–Schwarz give
\(|S_h|^2\ll B^2/S+(B/S)\sum_{1\le s\le S}|C(h,s)|\), where \(C(h,s)\) is the correlation in (3). The shift average obeys
\[
 \sum_{s\le S}(s,q_1)^{1/2}
 \le \sum_{\substack{d\mid q_1\\d\le S}}\sqrt d\,\lfloor S/d\rfloor
 \ll_\xi S B^\xi .
\]
After taking square roots and absorbing log and divisor powers into \(\xi\), this gives the uniform incomplete bound
\[
 |S_h(F)|\ll_\xi \frac{B}{\sqrt S}
     +B^{3/4+\xi}q_2^{1/4}(h,q_1)^{1/4}
          \bigl(1+(hYS/B^2)^{1/4}\bigr).
 \tag{4}
\]
Only the prime-field Weil input is used for this differenced phase; no claim about its prime-power stationary points is needed.

### The signed endpoint pair

Formula (4) holds on every partial \(c\)-interval. Differentiating the original \(S_h(F_\pm(\cdot;m))\) in \(m\), then using partial summation with the total variation bound for \(\partial_mF_\pm\), shows that its difference between the literal endpoints is bounded by the right side of (4) times \(O(hW/q)\). Thus the signed principal Fourier modes really do save a factor from using the two levels together. At the cutoff below this factor is \(O(X^{-13/108})\). The nonnegative endpoint remainders and any equality atoms are paid separately by (1) and (4); they are not assigned the paired factor.

## 3. Critical parameter choice and exceptional moduli

Take
\[
 K=\lfloor X^{19/216}\rfloor,\qquad S=\lfloor X^{19/108}\rfloor,\qquad
 Q_* = X^{1/108}.
\]
For good \(q\) with \(q_2\le Q_*\), the weighted gcd sum
\(\sum_{h\le K}(h,q_1)^{1/4}/h\ll_\xi B^\xi\) follows by the divisor bound as in the shift average. Combining (1) and (4) over all \(q\asymp B\) gives total discrepancy
\[
 \ll_\xi X^\xi\left(
 \frac{B^2}{K}+\frac{B^2}{\sqrt S}
 +B^{7/4}Q_*^{1/4}\bigl(1+(KYS/B^2)^{1/4}\bigr)\right).
\]
For \(B\asymp X^{3/8}\) every displayed term is at most \(X^{2/3-1/216}\) before \(X^\xi\). Indeed \(KYS/B^2\asymp X^{1/72}\); the last exponent is \(21/32+1/432+1/288=2/3-1/216\). Also \(KW/q\ll X^{-13/108}\), as used for the principal paired term.

If \(q_2>Q_*\), the modulus is a multiple of a powerful integer \(u>Q_*\). Every powerful integer is \(a^2b^3\) with \(b\) squarefree, so their counting function is \(O(\sqrt t)\) and \(\sum_{u>Q_*,\ {\rm powerful}}1/u\ll Q_*^{-1/2}\). There are \(O(BQ_*^{-1/2})\) exceptional moduli. On each such \(q\) the preceding tangent-strip bound gives
\[
 N_q\ll_\xi X^\xi(W+X^{1/6}B^{1/3}).
\]
In brief, on a \(c\)-block of length \(T\) the strip has width \(O(W+YT^2/B^2)\). Linear completion followed by the composite-modulus Kloosterman Weil bound gives error \(O_\xi(B^{1/2+\xi})\) per block. The choice \(T\asymp B^{7/6}X^{-1/6}\) gives the displayed per-modulus bound with the literal ends. Multiplying by \(BQ_*^{-1/2}\) gives \(O_\xi(X^{2/3-1/216+\xi})\) at the critical dyad. The ordinary width main term over all moduli is only \(O(WB)=O(HX^{-1/8})\). This proves the stated power saving for the physical support count, with every gcd fibre \(k=24/d\) and both physical branches included.


Writing the cutoff exponent as \(1/12+u\), the lag exponent as \(1/6+w\), and the powerful-part cutoff as \(X^d\), the four savings of this proof are \(u,w/2,d/2,1/96-(u+w+d)/4\). Balancing them gives \(u=1/216,\ w=d=1/108\), which explains the selected parameters.

## 4. Transfer to the original geometric sum

The exact four-disk convolution also admits the paired comparison directly. Fix a point \(u\) of the probability smoothing kernel at distance at most \(\delta\) from \(i\), and evaluate on a fixed radial geodesic from \(i\). Each literal disk around \(u\) contains \(i\), so its intersection with that ray is an initial interval. Its final radius differs from the corresponding literal radius by at most \(\delta\). Thus the smoothed kernel is exactly an average of two-endpoint indicators with physical levels \(m_\pm(u)=Z_\pm+O_{C,\epsilon}(H)\), \(Z_-=Z,\ Z_+=Z+H\). The paired bounds above are uniform for those levels, so they also apply inside this average. The containing support interval is convenient for the final nonnegative envelope.

Use the exact fixed-row CRT mean and the literal orbital volume before taking absolute values. The positive mean at \(p\mid a\) is the actual \(\beta_p=p^{-1}\sum_{t\bmod p}k_p^+(M(t))\), counting the true \(S=2\) state, and the negative mean is the original conditional fixed-13 row drift where present. Thus the exact mean contribution on the dyad is bounded by
\[
 O\left(\frac{HB}{\sqrt X}
             \sum_a |B_{13a}|8^{\omega(a)}/a\right)
 \ll \frac{HB}{\sqrt X}(1+\log v)^4 .
\]
The earlier row-block cancellation can be retained there as well; the radial volume derivatives are valid since \(B^2=o(X)\). The discrepancy from this same mean is at most its absolute envelope plus the absolute mass on actual physical matrices. For each supported matrix the literal Brun expansion gives
\[
 \sum_a |B_{13a}|\prod_{p\mid a}|k_p^+(M)|
 \ll \prod_{p\le v,\ {\rm split}}(1+2/p+y_p|k_p^+|)
 \ll_\xi X^\xi
\]
using \(y_p|k_p^+|\le2/p+1_{p\mid m(m+24)}\). The full fixed negative kernel is bounded. Applying the critical support count therefore bounds the discrepancy and the signed geometric contribution. This argument preserves the original signed sum and exact means, with a positive upper bound for the residual after pairing. It drops the phase and local weights only to bound the size of the supporting set. Since \(a_v\gg(1+\log v)^{-1}\), all logarithmic losses are included in \(X^\xi\). Both literal radii remain in the physical kernel. No spectral cut is inferred from this geometric result.

## Exact replay

Run python3 -I -B replay.py. It tests the shifted inverse equation on composite moduli with shared primes and powers, the paired floors including literal endpoint atoms, and genuine critical-dyad determinant-24 matrices with both squarefree and squarefull primitive moduli. Both phases, both curve branches and gcds \(1,3,4\) are checked, along with the exact exponent budget. The uniform theorem treats all divisors of 24. The Weil, differencing and endpoint discrepancy estimates are proved above rather than inferred from the replay.


Prior sharp tangent-strip comparison: [#3623](https://github.com/Samsen879/a303656/blob/4a10abaa266bf178212c338a1a944fb80534784b/analysis/gap24-fixed13-longer-tangent-shells/README.md).
