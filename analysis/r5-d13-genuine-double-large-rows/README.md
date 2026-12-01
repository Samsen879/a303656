**Found a genuine fixed-\(d\), \(D=13\) integer point passing both large rows \(956353\) and \(5301533\) at the original square-level precision.** Its tag is \(U\bmod2^{32}=3790546779\). It passes ordinary height, both heads, the original \(3-2i\) orientation, the Gaussian identities, and all 42 inert checks. Its exact row set is \(\{956353,5301533\}\).

Relative to the fixed middle source pair, the reduced exchange \(a'=au/v,\ b'=bv/u\) is
\[
\begin{aligned}
u={}&28729\cdot87211\cdot1116289\cdot15121\cdot101917
 \cdot17443\cdot13339\cdot757\cdot2440513\cdot12283273\\
 &{}\cdot10512289\cdot27361\cdot19441\cdot2851\cdot53923
 \cdot68477\cdot307\cdot1871\cdot363889,\\
v={}&7\cdot41\cdot109\cdot137\cdot2281\cdot3673
   =35906673730123 .
\end{aligned}
\]
The replay checks \(u\mid b\), \(v\mid a\), \(\gcd(u,v)=1\), and \(u<B_{612}\). This numerator omits \(647\), which was common to the opposing seeds. It uses mixed orders, and the factor \(17443\) has exact order \(17442\), whose full available cofactor exceeds \(B_{612}\).

| Gate | Exact reading |
|---|---:|
| \(U\bmod P^2\) | \(800520060416\) |
| \(U\bmod Q^2\) | \(2576985065238\) |
| \(U\bmod13^4\) | \(3774\) |
| \((U\bmod64,U\bmod3,b'\bmod13)\) | \((27,2,3)\) |
| \(\left\lfloor10^4(U^2+25)/(B^2+25)\right\rfloor\) | \(16969\) |

For this numerator, the height interval and 64 joint base addresses leave just two denominators, \(35906673730123\) and \(77680800871259\). The second is coprime to the source \(a\), so the displayed denominator is unique for this numerator.

I found the point by splitting authentic numerator and denominator factors into four banks. For \(r=v/u\), the coordinates \((r^2\bmod P,r^2\bmod Q,r\bmod13,r^2\bmod32)\) multiply across banks. I matched partial products on the \(P\) coordinate first, then joined the remaining coordinates and applied exact height and original-row checks. The replay below verifies the point directly without repeating the search.


### Independent replay

Run `python3 -B verify.py /path/to/stock13.py` with [the pinned native stock source](https://github.com/Samsen879/a303656/blob/aa6ff97cfbcd38d69c8ccca520ca096c3e8cf1ad/analysis/r5-d13-forced-68477-sparse-rows/stock13.py). In a fresh process, I independently constructed the two original Gaussian products and checked exact `n = 3^184756 + 5² + x₁² + y₁² = 3^45220 + 5² + x₂² + y₂²`, the exact original height and all 49 marked and 42 inert reads. The row set here has exactly two elements, the two difficult large rows. It does not supersede the count-five distinct witness, settle six/seven rows or the conjecture.
