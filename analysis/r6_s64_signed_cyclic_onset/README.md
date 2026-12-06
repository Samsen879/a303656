# A303656: s=64 whole-window bound with a per-bucket signed cyclic cap

For every real X ≥ 2^(2^64), the original obstruction density in (X,2X] with exact denominator floor(2X)-floor(X) is strictly below **224.202489201373 ppm**. This is an earlier sufficient onset at a **looser** cap than #2384. The stronger #2384 cap remains independently certified at s=65; obtaining the same cap earlier remains open. This does not settle the pointwise conjecture.

### Feasible whole-window parameters

Take \(Z=20\cdot2^{58}\), \(H_3=36000^2\), and \(H_5=1000^2\). More generally, the inherited transfer guards hold throughout \(5.70\cdot10^{18}\le Z\le5.80\cdot10^{18}\), \(35000^2\le H_3\le36000^2\), \(1000^2\le H_5\le2000^2\), with integer parameters. Keep the complete
\[
Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5)),
\qquad
Q_I=216\prod_{\substack{p\mid Q\\p\ge7,\ p\equiv3\ (4)}}p .
\]
Writing \(C_0=(693147/10^6)2^{64}\) and \(K=(167/500)H_3^2+(49/100)H_5^2\), the upper estimates for \(\psi(Z)\) and the two order LCMs give
\[
\log Q+230\log2 < 1.001Z+K+230\log2<C_0/2 .
\]
The last inequality has slack exceeding \(26{,}353{,}073{,}229{,}777{,}127\) throughout the box and \(61{,}788{,}292{,}672{,}508{,}012\) at the replay point. Conversely, \(\log Q\ge\psi(Z)>.9999Z\) gives the necessary \(Z<6.394\cdot10^{18}\) for the same square-root lattice requirement at onset. [Frozen full-modulus transfer](https://github.com/Samsen879/a303656/tree/44805280456228a4caa32824da7bd8452514b7ab) · [Explicit theta estimates](https://arxiv.org/pdf/1802.00085)

Here \(c=.99\log X\) satisfies \(c>2\log Z+140\), \(c^2>9Z\), and the Euler inflation \(K/((Z-1)\log Z)\) is below \(1/100\). The retained depths are \(v_5(Q)=26\) and \(v_{17}(Q)=15\). The split-mark charges therefore start at depths **27 and 16**. The \(680m_0\) weighted AP reserve holds since \(2^{51}>4\cdot60011+400\). The finite signed bands still run from \(2^{20}\) through \(2^{50}\), including their overflow and full terminal mass.

### The signed improvement

For two literal uniform cyclic prefixes, let \(D_i\) be the squared error from the uniform law on the corresponding cycle. Suppose the reciprocals of the prefix lengths are bounded by \(r\lambda,\lambda\), with \(r\le137/200\). Then the squared convolution error is at most **\(7\lambda/5\)**.

To prove it, let \(k\) be the larger cycle size and \(T=k\lambda\). The frozen one-axis envelope is
\[
D_i\le \lambda_i h(k_i\lambda_i),\qquad
h(x)=\max\{\min(x/4,171573/10^6),\,1-1/x\}.
\]
If \(T\le13/5\), use the conditional-Jensen bound \(D_{\rm out}\le D_1+D_2+kD_1D_2\). Substitution of the two envelopes at \(T_*=13/5\) and \(r_*=137/200\) gives \((r_*T_*-1/T_*)\lambda<7\lambda/5\). If \(T\ge13/5\), use positivity and Young’s inequality with the larger cycle. Its prefix law has squared norm at most \(\lambda\) when its length is below \(k\), and at most \(5/(4k)\) otherwise. The eventual convolution has squared norm at most \(1/k\). Both give the claimed bound. [Inherited Jensen and positivity bounds](https://github.com/Samsen879/a303656/tree/2652960b5d2ea8c730a7632e836ae50dcace2c75)

For the actual exponent lengths one can use \(a=.91c\), \(b=.621c\), because
\[
L_j=\left\lfloor\frac{c-\log4}{\log j}\right\rfloor+1 .
\]
On a signed conductor the cycling lengths are at least \(a-3,b-1\), so the lemma applies. **Take the minimum in each order bucket before summing the band.** The old cyclic bound remains available in every bucket, and the new bound is \(7/(5b)\) times its Gaussian mass. The bucket coefficients remain nonnegative and nondecreasing in the order envelope, so the published positive band packing still applies.

This minimum also transports through the two actual marked bands. For split 5 the old \(9/20\) cyclic comparison still holds since \((a-3)/b>35/24\), which suffices for \((4A+(21/20)B)/5\le(9/20)(A+B)\). The new cap scales by the smaller mass ratio \(1/5\), with the length adjustment \(b/(b-1)\). For split 17 the old \(27/40\) comparison holds and the new cap scales by \(141/1700\), with the same length adjustment. Thus both comparisons hold for the minimum. The base-3 and base-5 transient payments remain in the ledger. The terminal bucket uses the full \(W_I\) and the same cyclic cap. [Wave 286 split-5/17 proof](https://github.com/Samsen879/a303656/tree/2977099a04aeffd9f1fb813377af2a198cb18408/analysis/research-index/wave-286)

### Exact results and remaining bottleneck

Two directed grids give ten-mark complete-tail ceilings of \(2{,}767{,}992{,}875\) and \(2{,}766{,}987{,}161\) at scale \(10^{24}\). I used the first in the two window replays. Maximum-slope and adjacent-pooling give the same row ceilings
\[
(3690276,\ 367671037,\ 1,\ 49954778,\ 28339073,\ 454539801,\ 1).
\]
The ceiling of the **unrounded sum** is \(904{,}194{,}963\). Adding the frozen head and two reserve ticks gives \(224202489201373/10^{18}\). The signed charge falls from \(587{,}546{,}941\) to \(454{,}539{,}801\) ticks at this point.

Both replays also agree on the exact boundary for matching #2384 with this ledger. A complete tail of \(743{,}408{,}440/10^{24}\) gives \(657{,}741{,}832\) ticks. Raising the tail by \(1/10^{24}\) gives \(657{,}741{,}833\). Matching the independently audited split-5 cap requires \(B_Q\le1{,}047{,}878{,}802/10^{24}\) on the same grid.


## Explicit length, marked minima and endpoints

At the onset let c=(99/100)(693147/10^6)2^64, a=.91c, b=.621c. Direct rational log upper guards give (c−log 4)/log 3>a+4 and (c−log 4)/log 5>b+4. Thus the few noncycling addresses do not force using denominators smaller than a and b in the uniform cap. These inequalities only improve with c. In the marked comparison, use b/(b−1) as a conservative length allowance. A common bound for each of two components (old cyclic bound and new direct cap) controls their minimum with the same factor; the transient terms are kept separate, with the inherited marked factors and full terminal mass. No unretained local mark is treated as retained.

Both physical endpoints are X−σ, 2X−σ for each actual larger shift σ; neither is rounded before bounding. Finite exponent labels, the physical floor denominator and reserve ticks are unchanged. The full transport sources and both rational calculation methods are pinned and bundled.

## Reproduce

Run `python3 tail.py` and `python3 window.py` in this directory. The two tail grids and two independent scalar methods were rerun; see the receipts. The exact nearby threshold 743408440/10^24 for matching #2384 is a **conditional diagnostic**, not a proved tail of that size. Its successor at one larger unit fails that same scalar test.
