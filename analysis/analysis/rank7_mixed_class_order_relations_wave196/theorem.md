**I ruled out 3-torsion for 41 mixed-support ideals on the literal donor, and for their conjugates.** The family includes the proper odd cofactor by itself and the orientation obtained by flipping the extracted prime inside the old block. A shared table certified the entire family with 14 form reductions, and an independent direct check agreed. **The literal \(C\) and original genus-16 class \(T\) remain UNKNOWN.**

### Exact family and criterion

Keep \(s=\lfloor\sqrt C\rfloor+452\), the certified prime \(P=s^2-C\), and \(\omega=(1+\sqrt{-P})/2\). Use the previously verified depth-214 even root \(r\) of \(F(Z)=Z^2-Z+(P+1)/4\). The old odd block splits as
\[
F(r)=2^{214}B_1,\qquad B_1=7673\,R,\qquad \gcd(7673,R)=1.
\]
Let \(\mathfrak q=(2,\omega)\), \(\mathfrak p=(7673,\omega-r)\), and \(\mathfrak R=(R,\omega-r)\). Exact norm and orientation give
\[
(\omega-r)=\mathfrak q^{214}\mathfrak p\mathfrak R.
\]
In particular this certifies the class of the whole cofactor \(\mathfrak R\) without factoring \(R\).

Consider \(I(e,b)=\mathfrak q^{\langle e\rangle}\mathfrak p^{\langle b\rangle}\mathfrak R\), where a negative signed exponent means a positive power of the conjugate ideal. The norm cap \(N(I)\le\lfloor\sqrt{P/3}\rfloor\) leaves exactly these rows:

| \(b\) | Allowed \(e\) | Count |
|---:|---:|---:|
| \(-1\) | \(-2\le e\le2\) | 5 |
| \(0\) | \(-15\le e\le15\) | 31 |
| \(1\) | \(-2\le e\le2\) | 5 |

The principal relation gives an **exact** test:
\[
[I(e,b)]^3=1
\quad\Longleftrightarrow\quad
[\mathfrak q]^{3(e-214)}[\mathfrak p]^{3(b-1)}=1.
\]
For a row \(|e|\le w\), write \(e=-w+6j+i\), \(0\le i<6\). The test becomes a comparison of \([\mathfrak q]^{3i}\) with \([\mathfrak q]^{3(214+w-6j)}[\mathfrak p]^{3(1-b)}\). Hensel lifting and CRT construct a form for each side. Equality of their canonical reduced forms tests equality of the classes. The six forms on the left serve all three rows. The eight forms on the right give **no meeting**. This method uses the explicit principal relation and does not require the class number or a complete relation lattice. [Background on the ideal-class and quadratic-form correspondence](https://math.mit.edu/classes/18.783/2025/lectures.html)

For a strict orientation control, the same calculation at \(P=199\) uses \(F(10)=2^2\cdot5\cdot7\). It finds \((e,b)=(1,-1)\) in 3-torsion and rejects \((1,1)\), although both ideals have norm \(70\). It also finds \((0,0)\), the order-three ideal of norm \(7\) behind the verified primitive cube witness for \(1097=16^2+29^2\). The true negative \(869\) still has \(v_{11}=1\).

The literal exclusion fixes the orientation of **all of \(\mathfrak R\)**, or conjugates the whole calculation. Independent flips at primes inside \(R\) remain open. Neither \(7673\) nor \(R\) divides the literal \(C\).

### Standalone replay

Run `python3 -I -B check.py`. Root replay passed. Source donor #1903 and the odd block in #1921; independent proof audit pending.
