# Proof interface for the fixed two-sevenths point

All dependency labels below resolve to the immutable files in PINS.json.
The inherited proofs supply analytic and selector bounds. Replay computes
the local constants, the hypotheses at the fixed tuple and the directed
payments. This note describes how their quantifiers compose.

## Physical cut and retained profiles

Set \(E_0=2^{78}/7\), \(Z=\lfloor E_0/2\rfloor\),
\(H_3=\lfloor Z^{1/4}\rfloor^2\), \(H_5=\lfloor(9Z/100)^{1/4}\rfloor^2\), and
\[
Q=\operatorname{lcm}\bigl(\operatorname{lcm}_{j\le Z}j,\
   \operatorname{lcm}_{j\le H_3}(3^j-1),\
   \operatorname{lcm}_{j\le H_5}(5^j-1)\bigr).
\]
Set \(A_Q=\{p\mid Q:p\ge7,\ p\equiv3\bmod4\}\),
\(Q_I=216\prod_{p\in A_Q}p\), and \(Q_I^+=680Q_I\).
The low history through 35801 has period
\(m_0=216\prod_{7\le p\le35801,\ p\equiv3(4)}p\).
The marked low period is \(M=680m_0\). All of these periods divide \(Q\).
The raw estimate uses full \(Q\). The signed filtration uses \(Q_I^+\).

At each real \(X\ge 2^{E_0}\), put \(C=\log X\), \(c=.99C\), and
\(L_b=\lfloor(c-\log4)/\log b\rfloor+1\). Use the multiset of
\(3^u+5^v\) with \(0\le u<L_3,\ 0\le v<L_5\), including repeated values.
For its normalized sum of translated \(r_2\), write \(Y_X\), where the
normalizer is \(\pi L_3L_5\). For the finite and eventual Gaussian
convolutions on full \(Q\), write \(J_Q\) and \(H_Q\). Both exponent axes
are shared across all target coordinates. Each shift \(\sigma\le X/2\)
uses the disk difference at \(X-\sigma\) and \(2X-\sigma\). Continuous
transport has length \(X\); its main term carries \(X/N_X\) with
\(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\). Every exception has \(Y_X=0\).

## Head and signed input

Keep the #2214 native eligible first-max phase, its tie rule, and its
\(\kappa\in\{1,2\}\). Let \(s=S_Y\) denote low survival, and \(S\)
survival on \(A_Q\), with the actual normalized phase laws. The inherited
conditional bounds are \(\mathbb E(S\mid Y)=s\) and
\(\mathbb E(S^2\mid Y)\le s(As+\beta)\). The constants \(A,\beta\) come
from the inherited exact \(10^{-24}\) continuation data in the scaler.
Use \(w=2/25,\ C_*=280271/50000,\ \lambda=(8/225)/C_*\),
\(t=w\lambda\), \(z=\max(w/\kappa,As+\beta)\), and \(a_0=1/(\lambda\kappa z)\).
With \(g_0=1-S/z\), the symbolic identity
\[
1-2s/z+s(As+\beta)/z^2 =
 1-s/(As+\beta)+s(z-(As+\beta))^2/((As+\beta)z^2)
\]
preserves the #3286 transport of the #2060 joint head, using the same
chooser, native selector and adaptive cone. The floor term is
\(\Delta=(1123/200)(4\cdot11^{11}/13^{13})(w-\beta)^{13}/(A^{12}w^2)\).
The inherited inverse moments at powers 2 and 3 bound the unclipped
unmarked test \(F_0=a_0g_0\) by
\[
\|F_0\|_2^2\le D_{\rm test}
 =\lambda^{-2}A^{-3}[(7/20)(A-1)+(31/100)\beta]+\Delta/t^2.
\]
For every old band \(B\), \(a_0,\kappa,\lambda\) are measurable in its
filtration, so its squared unmarked tail is exactly
\(\mathbb E[a_0^4\lambda^2\kappa^2\operatorname{Var}(S\mid\mathcal F_B)]\).
The #2219 conditional-variance bound applies to this same expression.
It supplies the unmarked tail at every cutoff and the full terminal
allocation, with the old prefix transients. The clipped pointwise
supremum plays no role in this step.

## The split marks and their two different uses

For a phase \((c_\phi,d_\phi)\), form the 64 literal addresses
\(s_{uv}=3^{c_\phi+2u}+5^{d_\phi+18v}\) with \(u,v\bmod8\).
At reads \(R\bmod64,x\bmod5\), give address \(u,v\) mass
\(\nu_{64}(R-s_{uv})(1+1_{x=3^{c_\phi+2u}\bmod5})\). Project this
normalized law to \(y=s_{uv}\bmod17\) to get \(\tau_y\).
The Wave 286 CRT and phase-clock lifting apply jointly to these very
addresses. They give
\(H_Q\ge\lambda\kappa S(1+\tau_y)/b_5\), with \(b_5=2/3\) on the two
marked mod-5 reads and 1 otherwise.

The replay computes \(m=\max_\tau17^{-1}\sum_y(1+\tau_y)^{-1}\)
and the unique least-variance \(b_{17}\) of mean \(m\) inside each
box \([(1+\tau_y)^{-1},\,1-\frac45\tau_y]\). Feasibility follows by
interpolating the two endpoints, whose upper mean is always \(81/85\).
Raising the smallest unsaturated entries implements the common clamp
level. The sign of the displacement from that level on each saturated
coordinate gives the quadratic optimality inequality under the
zero-sum variation constraint. In particular
\(a_0b_5 b_{17} H_Q\ge S/z\). Thus on \(Y_X=0\),
\([g_0-a_0b_5b_{17}(Y_X-H_Q)]^2\ge1\).

For the **signed** payment, split \(F=b_5b_{17}F_0=m b_5F_0+b_5(b_{17}-m)F_0\).
The centered multiplier has mean zero in \(y\) for every held \(R,x\).
It is measurable on every enlarged band. Conditional projection commutes
with that multiplication. The norm multiplier squared is at most
\(\Sigma=809680342/10^{12}\), computed by averaging over the eight
dyadic lifts, five mod-5 reads and seventeen mod-17 reads of each old
target cell. Only the centered term forces depth-one 17; the mean
term keeps the split-5 comparison and its extra preperiod.

The actual conductor mass ratio of that centered term is
\([(47/16)/(5/2)](6/5)/17=141/1700\). Compare the frozen \(16K\)
and \(2K\) clock envelopes. For
\(h(x)=\max(\min(x/4,.171573),1-1/x)\),
\(h(8x)\le8h(x)\) follows on the small branch from
\(1-1/(8x)\le2x\); on the other branch use \(h\le1\).
The branchwise logarithmic derivative gives \(h(rx)\le r^5h(x)\)
for \(r\ge1\). The shortened 5-axis prefix contributes a sixth
factor of \(r=L_5/(L_5-1)\), bounded by the frozen \(.6c\) guard.
The other cyclic branch (the Wave 292 \(7/5\) cap and positive
\(a^{-2}\) allowance) costs at most \(r\) times the mass ratio.
Thus the minimum in every bucket and the full terminal band still
use \(R_{17}=(282/425)(1+10^{-18})\). The old 3-transient and
the extra 5-transient of mass \(47/1700\) remain charged.
The split-5 branch uses \(B/A\ge35/24\) for the two nonnegative cyclic
envelopes before the \(a^{-2}\) term. This contract includes the
overflow and full terminal mass.

For the **raw** contraction, condition on the actual \(R,x\) before
integrating the retained 17-pair factor. Use the maximum individual
fibre variance \(V_{17}=104231618816/47170591567225\). This exceeds the
signed averaged constant. The pair kernel is at least \((16/17)^2\)
and its mean at most \(18/17\) at every retained depth, so the retained
17 factor contributes a contraction \(1-(128/153)(1-m^2-V_{17})\).
With retained 5 the contraction is
\(\Gamma=(119/135)(1-(128/153)(1-m^2-V_{17}))\).
The Wave 286 telescoping pays positive high charge with \(\Gamma\) and
both complete omitted marked towers with \(1-\Gamma\). This keeps
the low-depth, Hilbert, smooth, rough and mixed charges. At this
tuple the first omitted 5 and 17 powers are at depths 32 and 19; the
true lifted orders show that neither omitted power is restored by
the two order LCMs.

## Complete tail and endpoint reserve

The Wave 292 closed omitted-tail bound uses the actual conditional
clock of each anchor prime, with its mixed reciprocal cofactor
included. Its cofactor coefficient is
\(\alpha\log a+\beta_{\rm cf}\), with
\(\alpha=891/3700,\ \beta_{\rm cf}=21\alpha/10+133/7400\).
The same estimates apply at our fixed \(Z\). The only upper-domain
use is the ordinary prime-power log bound with
\(\log_2 Z<76\). The prime estimate is valid for every \(y\ge Z\) since
\(1/(420\cdot38)+2^{-55}<10^{-4}\), and the prime-power correction
leaves \(\psi(Z)<1.001Z\). The cofactor kernels
\((\alpha\log a+\beta_{\rm cf})a^{-e}\) decrease for \(a\ge H_3\)
and \(e=1,2/3\). Their normalized integral coefficients decrease as
\(\log Z\) increases beyond 38. The inherited charges
\(.369/Z,\ 2.082\,Z^{-7/9},\ 1.317/Z,\ 9/Z\) therefore still give
\(B_Q<(21/10)Z^{-7/9}+11/Z\). The directed ninth-root check encloses
that expression by \(558561/62500000000000000000000\).
The fixed reservoirs retain their complete prime powers and both
actual order cutoffs.

Use #3395 for the raw quadratic Gaussian endpoint term. For the
additional signed term, expand
\[
 F=a_0 b_5 b_{17}
    -\sum_\phi
       (a_0^2\lambda\kappa b_5 b_{17}1_\phi)S^\phi.
\]
Each low coefficient has period \(M\); their supremum sizes sum to
at most \(73t^{-2}\). In each of the at most 36 phases, the squarefree
inert survival kernel has primitive block Fourier mass at most one,
since each local nonzero multiplier has modulus \(1/(p-1)\).
The phase-label probability convolution preserves this bound. Applying
the published annulus inequality to each product character gives the
signed endpoint error at most
\[
1024 t^{-2}M(1+\log(MQ))\,\frac{\sqrt X}{N_X}
       \sum_{d\mid Q}\sqrt d .
\]
Here \(1024>(40/\pi)73\). No frequency cutoff is used. Positivity and
finite-period counting bound the periodic head by \(Q/N_X\) times
its mean. For the other periodic and normalization terms use
\(\mathbb E H_Q^2,\mathbb E J_Q^2\le2(1+\log Q)\) and
\(|F|\le t^{-1}+t^{-2}H_Q\). Both normalizations use
\(|N_X-X|\le1/2\). The #2214 weighted AP input keeps the actual
period \(M\), its exponent reserve, and the repeated-label diagonal.

The divisor sum is below \(2^{131072}Q^{1/2+1/2048}\) by reversing
divisors and multiplying geometric factors. For primes below \(2^{16}\)
each factor is less than 4; above that cutoff it is less than
\(p^{1/2048}\), using \(256^{128}<2\cdot255^{128}\).
The bounds \(t^{-1}<2^{20}, M<2^{26000},\log_2Q<2^{77}\) give a
sufficient complete endpoint gate \(X\ge2^{2^{30}}Q^{1025/1024}\).
At this gate the mixed, periodic and weighted AP error exponents are
at most \(157201-2^{29}\), \(122-2^{30}\) and \(104175-2^{17}\)
in base 2. The ledger retains the \(2^{-220}\) endpoint allowance.
With \(q_{\rm up}=1.001Z+.334H_3^2+.49H_5^2\), the directed margin at
\(C_0=.693147 E_0\) exceeds \(126277982939969673160\).
The old square-root modulus gate fails at the actual onset already
from \(\log Q\ge\psi(Z)>.9999Z>(\log 2)E_0/2\).

The tuple stays fixed as \(X\) grows. It satisfies the prefix domain
\(c>Z/2,\ c>2\log Z+140,\ c^2>9Z\) and its actual AP reserve at
\(c_0=.99C_0\). The raw positive envelopes decrease thereafter by the
#2214 logarithmic derivative estimates. The potentially mixed derivative
numerator is bounded by
\((891/1850)(1-\log c)+(89/375)\log Z<0\) on this domain.
The positive signed row envelopes decrease termwise in the lower
prefix lengths and increasing \(c\). Freeze the feasible pooled dual
at \(c_0\), including the terminal bucket. This bounds all later
prefixes even at jumps of their literal discrepancies. The endpoint
gate improves with \(X\). Finally the seven outward rational charges
are summed before their ceiling. The head and two additional
reserve ticks then give the strict numerator in README.md.
