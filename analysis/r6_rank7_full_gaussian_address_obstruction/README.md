**Literal \(C\) remains UNKNOWN.** The new result is a coverage lower bound for fast gcd products built from the native Gaussian seed. It applies across the entire inert-prime interval \((2^{400},2^{401}]\). Keeping both the Gaussian norm and its norm-one projection gives a substantially stronger bound than using the projection alone.

## Coverage theorem

Set \(\alpha=3^{270}+i5^{135}\), \(W=\alpha\bar\alpha\), and \(\rho=\alpha/\bar\alpha\). At an inert prime \(p\), let \(d=\operatorname{ord}(\rho\bmod p)\) and \(u=\operatorname{ord}(W\bmod p)\). Both orders exist because \(3^{270}\) and \(5^{135}\) are coprime. Frobenius gives \(d\mid p+1\), \(u\mid p-1\), and \(\gcd(d,u)\le2\).

Call a test an *address* if it uses one exponent \(0\le e\le C\) in one of the following equations. At an actual inert divisor \(p\mid C\), the direct equation holds at \(e=p\), and the cofactor equation holds at \(e=C/p\).

| Address | Direct equation | Cofactor equation |
|---|---|---|
| Projected | \(\rho^e=\bar\rho\) | \(\rho^C=\bar\rho^e\) |
| Full Gaussian | \(\alpha^e=\bar\alpha\) | \(\alpha^C=\bar\alpha^e\) |

The projected equations hold exactly when \(d\mid e+1\) or \(d\mid C+e\), respectively. A full Gaussian hit also requires \(u\mid e-1\) or \(u\mid C-e\), by taking norms. Thus each possible divisor pair \((d,u)\) places \(p\) in the single CRT class \(p\equiv-1\pmod d,\ p\equiv1\pmod u\), if compatible. Any additional targeting congruence can be intersected with that class. The full direct address \(e=1\) has no hits in the stated interval. Count the full cofactor address \(e=C\) as projected, since its norm equation imposes no condition.

Suppose a product panel aims to cover **every** inert prime in \((2^{400},2^{401}]\) outside the previously excluded class \(-1\bmod 2^{383}\). If it contains \(A\) nonzero scalar terms of absolute value below \(2^{833}\), \(F_\rho\) projected addresses, and \(F_\alpha\) full Gaussian addresses, then it must satisfy
\[
\boxed{2A+2^{322}F_\rho+2^{246}F_\alpha>2^{389}.}
\]
Products can batch the addresses. This bound counts the addresses they contain and makes no claim about the time needed to evaluate a batch. It also leaves room for a literal-\(C\) argument that excludes primes without covering the interval one address at a time.

**Proof.** Put \(Y=2^{400}\), \(H=2^{194}\), and \(J=2^{193}\).

- The primes with \(d\le H\) divide some nonzero \(\operatorname{Im}(\alpha^j)\) for \(1\le j\le H\). These integers are nonzero because \(\rho\) is none of the four roots of unity in \(\mathbb Q(i)\), and their absolute values are below \(2^{428j}\). Likewise, primes with \(u\le J\) divide some \(W^j-1<2^{856j}\). Charging more than 400 bits for each distinct prime in the interval bounds the combined exceptional set by
  \[
  \frac{428H(H+1)+856J(J+1)}{800}<2^{388}.
  \]
- For each remaining prime, a projected address restricts \(d\) to the divisors of one nonzero integer below \(2^{833}\). Such an integer has fewer than \(2^{116}\) divisors. Each \(d>H\) permits at most \(2^{206}\) integers in the interval. A full address permits fewer than \(2^{232}\) divisor pairs. Each pair gives a CRT modulus \(\operatorname{lcm}(d,u)>HJ/2=2^{386}\), so it permits at most \(2^{14}\) integers. A scalar term can contain at most two distinct primes from the interval.
- The explicit prime-in-progression bound gives \(\vartheta(2Y;4,3)-\vartheta(Y;4,3)>Y/3\), hence more than \(2^{390}\) inert primes in the interval. The previously excluded dyadic class occupies at most \(2^{17}\) integer positions. Subtracting that class and the small-order exceptions leaves more than \(2^{389}\) primes. [Bennett, Martin, O’Bryant and Rechnitzer, *Explicit bounds for primes in arithmetic progressions*](https://arxiv.org/abs/1802.00085)

The divisor bound follows from \(\tau(n)^9\le nK\), where \(K=\prod_{\ell<512,\ \ell\ {\rm prime}}\max_{j\ge0}(j+1)^9/\ell^j<2^{209}\). For \(\ell\ge512\), the corresponding maximum is \(1\).

## Exact replay

The native control at \(p=23\) has orders \(d=24\), \(u=22\), and \(\operatorname{ord}(\alpha)=528\). Shifting the true cofactor by 24 passes the projected equation and fails the full equation. Shifting it by 528 passes both. The code checks those distinctions on both \(23\cdot19\) and the true two-square integer \(5\cdot23^2\).
