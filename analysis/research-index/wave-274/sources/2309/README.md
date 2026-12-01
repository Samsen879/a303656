**For the fixed-\(d\) middle \(D=13\) pair, a common-order condition gives a full-height obstruction even with denominator orders unrestricted.** Let \(B_n\) be the entire part of the source \(b\) supported on eligible primes of exact order \(n\) for base 3. Set \(K=B_{612}\).

Take any numerator order set \(\mathcal J\) in which all orders are divisible by 17, or all are divisible by 19. Write \(B_{\mathcal J}=\prod_{n\in\mathcal J}B_n\). For every genuine exchange \(a'=au/v,\ b'=bv/u\) with \(u\mid B_{\mathcal J}\), \(v\mid a\), and the original marker valuations fixed:

- If \(B_{\mathcal J}<K\), **neither large row can pass** at ordinary height with the original orientation and both heads.
- If \(B_{\mathcal J}\le K\), **the two large rows cannot pass together**.

These statements allow arbitrary partial transfers within the selected orders. The bound concerns the *available* numerator cofactor \(B_{\mathcal J}\), so partial transfers from an order set whose available cofactor exceeds \(K\) remain outside the result.

### Why seven bounds cover the two families

The exact order supports come from the earlier cyclotomic gcd formula. Since their prime supports are disjoint, product inequalities suffice to cover the admissible order sets.

- **Common divisor 17.** Below \(K\), the only nontrivial numerator orders are \(17,34,102,306,323,408\). Orders \(306\) and \(408\) cannot coexist under the cap. Without \(408\), the entire available numerator is too small to reach height. With \(408\), one cofactor covers every choice of the remaining small orders. At the boundary, order \(612\) can appear alone.
- **Common divisor 19.** The small orders are \(19,38,114,323\) and the heavy orders are \(152,342,456\). Without \(342\) or \(456\), the entire available numerator is too small. Order \(342\) alone can take all small orders. Together, \(152,342\) can take at most order \(323\). Order \(456\) excludes both other heavy orders and can take at most two of \(19,38,114\), with \(323\) optional.

This is a cover by inclusion, so there is no need to enumerate the individual order sets.

### Exact height and residue test

For a covering cofactor \(B_0\), use \(T=aB_0,\ J=b/B_0\). Every correction with numerator dividing \(B_0\) gives
\[
D=B_0v/u,\qquad D\mid T,\qquad a'=T/D,\qquad b'=JD.
\]
Thus the height test is the exact integer interval \(\lceil T/H\rceil\le D\le\lfloor T/L\rfloor\). The original orientation and heads give residues modulo 13 and 32, with the mod-3 head constant. Each large row gives four base residues of \(D\) modulo its prime. The verifier clips these CRT progressions to the height interval and tests divisibility.

| Orders in the covering cofactor | Height and base hits at \(P\) | At \(Q\) | At both |
|---|---:|---:|---:|
| \(17,34,102,323,408\) | 9,599,883 | 1,731,741 | 8 |
| \(19,38,114,323,342\) | 0 | 0 | 0 |
| \(152,323,342\) | 20,013 | 3,609 | 0 |
| \(19,38,323,456\) | 422,768 | 76,264 | 0 |
| \(19,114,323,456\) | 241,571 | 43,576 | 1 |
| \(38,114,323,456\) | 120,786 | 21,788 | 0 |
| \(612\) | — | — | 231 |

Every candidate in the single-marker columns fails \(D\mid 3^{69768}-1\), a necessary condition for \(D\mid T\). Every joint candidate fails the direct gcd test with \(T\). These vetoes occur before the square-level tests, so they exclude the corresponding exact rows at the original \(P^2,Q^2\) precision.

A literal integer control in the order-17 family has \(D=186898450949035\), reduced denominator \(27265=5\cdot7\cdot19\cdot41\), and tag \(U\bmod2^{32}=270373595\). It passes ordinary height, both heads, original orientation, the Gaussian identities, all 42 inert checks, and exactly rows \(29,53\). The denominator factor \(5\) has exact order 4, illustrating the unrestricted denominator side.


### Independent replay and scope

Run `python3 -B verify.py /path/to/stock13.py` using the [pinned stock source](https://github.com/Samsen879/a303656/blob/aa6ff97cfbcd38d69c8ccca520ca096c3e8cf1ad/analysis/r5-d13-forced-68477-sparse-rows/stock13.py). Full replay verifies all six single-row scans, seven joint cases and the physical two-row control. The cap is on the available numerator support, not merely the amount transferred; denominator orders are unrestricted under the original marker constraints.
