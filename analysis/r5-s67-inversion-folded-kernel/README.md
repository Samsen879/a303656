The quotient operator has an exact inversion symmetry. On a native low-image conductor, it produces **4,050,708,480 ordered off-diagonal entries** equal to their corresponding diagonal entries, even after removing the principal character at the omitted prime. Thus deleting just the same-address diagonal cannot yield a uniform large-sieve saving. The operator can instead be folded by inversion before estimating the remaining correlations.

This is an obstruction to a specific norm estimate. The certified family has very small reciprocal weight and gives no new tick deduction. **The allowance remains 125,842,296 ticks. The \(s=67\) gate remains open.**

### The quotient operator and its off-diagonal spectrum

Let \(d=pr\) be a squarefree core, \(G=\langle3,5\rangle\bmod d\), and \(H=\ker(G\to\Gamma_r)\), viewed inside \(\mathbb F_p^\times\). For an active shift \((h,-k)\), let
\[
t(h,k)=-\frac{5^{-k}-1}{3^h-1}\pmod d .
\]
Averaging over the initial exponent pair makes the ratio \(v=3^c5^{-e}\) uniform in \(G\). The part of the normalized primitive kernel with the principal multiplicative character at \(p\) removed is
\[
\mathbb E_{v\in G}
\left(\mathbf1_{v_p=t_p}-\frac1{p-1}\right)
\prod_{q\mid r}\left(\mathbf1_{v_q=t_q}-\frac1q\right).
\]
Here \(1/(p-1)\) removes the principal character from the original \(p\)-factor \(\mathbf1_{v_p=t_p}-1/p\). All primitive subtractions at the cofactor primes remain.

If \(-1\in G\), then reversing either shift multiplies the ratio target by an element of \(G\). In particular,
\[
t(h,-k)=-5^k t(h,k),\qquad t(-h,k)=-3^h t(h,k).
\]
Translation of the single joint ratio \(v\) proves invariance under either reversal. 

Index the native coset blocks by \(t\) and let \(Jt=-t\) denote inversion. Write \(T_{ts}\) for the signed primitive kernel on the two independently lifted increments from blocks \(t,s\). The symmetry holds for **every pair of blocks**:
\[
T_{ts}=T_{Jt,s}=T_{t,Js}.
\]
With \(m_t=T_{tt}\) and \(D=\operatorname{diag}(m_t)\), this gives
\[
T_{t,Jt}=m_t,\qquad
(T-D)(e_t-e_{Jt})=-m_t(e_t-e_{Jt}) .
\]
Thus the ordinary off-diagonal operator has eigenvalues of magnitude \(m_t\) even on zero-mean vectors. For the nonnegative test \(e_t+e_{Jt}\), its off-diagonal quadratic form equals the diagonal quadratic form. These are statements about the signed kernel itself, with the cofactor clocks shared.

For the full operator, folding is exact. In a bilinear sum, replace the two weights by their respective sums on each inversion orbit and retain one kernel entry per orbit pair. This handles the forced inverse pairs before any large-sieve estimate. The remaining estimate must address correlations between distinct inversion orbits.

### Native family and exact size

Take
\[
p=2326865915271369193723,\qquad
r=6477847\cdot2248861\cdot2702803\cdot8111263\cdot13493983\cdot4231309 .
\]
Both bases have order \(p-1\) at \(p\). At all seven primes, both base orders have \(2\)-adic valuation \(1\), so a common power of either base is \(-1\bmod pr\). The cofactor primes read the common parity and six distinct aligned odd clocks
\[
M=29\cdot37\cdot41\cdot43\cdot47\cdot53=4712222209.
\]
The private image has size \(u=(p-1)/(2M)=246896879229\). Both prior product tests miss, \(2^{16}u<p\), and the shared clocks are smooth. The core is \(5\)- and \(17\)-free. The matched shifts constructed in the replay give an order-\(M\) subgroup in the quotient. Its \(\varphi(M)=4050708480\) primitive elements index distinct blocks with no fixed point under inversion.

For clarity, the magnitude \(m_t>0\) can be certified without relying on a sign inference from raw hits. Put \(R=V_r(1)\) for the cofactor coefficient from the primitive product. For all nonprincipal \(\chi\) trivial on \(H\),
\[
V_r(\chi)\ge V_*=R-\frac1r .
\]
Indeed, a character with an odd clock requires the corresponding cofactor primes in the signed divisor sum. This replaces their factors \(\mathbf1_{v_q=1}-1/q\) by \(\mathbf1_{v_q=1}\), and the multiplicative Fourier coefficients are nonnegative. The quadratic character requires a nonempty cofactor divisor and drops just the \(+1/r\) term. The replay gives \(V_*|\Gamma_r|>0.40522\).

In each matched block, the \(u\) values of \(x-1\) occupy \(2M\) multiplicative bins. Their squared occupancies are bounded below by the balanced integer allocation, with \(u=26(2M)+1861324361\). After subtracting the principal character, the resulting gap is
\[
\frac{(2M-1861324361)26^2+1861324361\cdot27^2}{u^3}
-\frac1{p-1}>\frac{0.00023093}{p}.
\]

### Independent replay and scope

`python3 -B verify.py` checks the exact matched clocks, low-image gate, primitive Fourier floor and literal count. The stated obstruction is a uniform one for the primitive kernel; the separate phase-multiplier extension and tiny weighted accounting are not certified in this draft. Neither another paid conductor class nor a tick deduction is claimed. Fold inverse orbits before attempting any weighted operator bound.
