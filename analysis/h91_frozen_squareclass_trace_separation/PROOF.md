# Fixed finite Gaussian-factor stocks cannot cover the frozen H91 Pell orbit

On the original literal n=E+St, take integers t≥1 and 1≤d≤t and put h=Sd. Then W_(n+h)/W_n is not a rational square. Here W_n=100Z_n^4+36Z_n^2+5 and gamma^n=X_n+Z_n sqrt(250) on the norm-one Pell group.

Put Y=gamma^(2n), V=gamma^(2h), A=Y+178+1/Y, B=VY+178+1/(VY), and s=17600. Both A and B are integers because they are Pell traces plus 178. The exact identity 10000 W_n=A²+s follows from X_(2n)=1+500 Z_n²; the same identity applies to B. Consequently the square of 10000 sqrt(W_n W_(n+h)) is G=(A²+s)(B²+s).

Let u=B/A. Since 1<u<V, the intermediate real value M=AB+(s/2)(u+1/u) is larger than sqrt(G), as M²−G=(s²/4)(u−1/u)². The integer I=AB+(s/2)(V+1/V) exceeds M. More precisely:

- From VA−B=178(V−1)+(V−1/V)/Y and A≥Y, we have 0<V−u<179 V/Y. Monotonicity of x+1/x and its derivative <1 for x>1 give I−M<1,575,200 V/Y.
- Rationalizing M−sqrt(G) and using M+sqrt(G)≥2AB≥2VY² gives M−sqrt(G)<38,720,000 V/Y².

Together, 0<I−sqrt(G)<2²⁶ V/Y<1 because n>h and gamma>2²⁶. Thus sqrt(G) lies strictly between two integers. If the ratio of the positive integer W values were a rational square, their product and hence G would be an integer square, a contradiction. The identity N(t)+25=5W_n gives the same ratio for the original target.

For T≥1 an integer, all T+1 values at t in [T,2T] have distinct rational square classes, because the gap between any pair is at most the smaller index. More generally any infinite ordinary arithmetic progression of nonnegative t contains arbitrarily many indices in sufficiently large intervals [T,2T]. A fixed finite stock of Gaussian factors gives only finitely many rational square classes of their norms, even allowing products, arbitrary integer powers and rational-square rescaling. Such a stock therefore cannot cover a whole infinite progression. This does not rule out factors varying with t, nor prove that individual target values fail to be Gaussian norms.

The cold replay retains all nine positive formulas, 47 negative gates and exact e=73. One unfrozen control starts from a genuine Gaussian norm and rules out square transport to the next Pell value. The literal retained ladder at t=1358125,2672756,3987387 retains the true 1621 valuation. Its first adjacent cofactor pair fails a split-prime square test at 1153, while the second passes it; the trace argument still rules out both global rational ratios.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_squareclass_transport.py | cmp ROOT_REPLAY.txt -
```
