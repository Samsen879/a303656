# Nearby prime orientation and exact form-class certificates for the original cofactor

**The literal \(C\) remains UNKNOWN.** The root at the nearby certified prime \(M=C-2370^2\) gives an exact form-class certificate for the original two-square problem. Its orientation transfers through every valid square removal. The unresolved information is which conductor primes must disappear and whether the resulting ideal class is a square. Raising the precision of the root at \(M\) supplies neither.

### What transfers

Write \(u=2370\) and take the verified root \(i_M^2\equiv-1\bmod M\). For any supplied \(b>0\) with \(b^2\mid C\), put
\[
n=C/b^2,\qquad r_b\equiv u i_M b^{-1}\pmod M,\qquad
I_b=(M,r_b+\sqrt{-n})\subseteq\mathbb Z[\sqrt{-n}].
\]
Since \(\sqrt{-C}=b\sqrt{-n}\) and \(b\) is invertible mod \(M\), extension to the overorder sends \(I_1\) to \(I_b\) with the stated orientation. This part requires no factorization. [Frozen primality certificate for \(M\)](https://raw.githubusercontent.com/Samsen879/a303656/be9f280ca12a218554c8fdfa7d69ccb66cf95207/analysis/rank7-prime-real-disc-2370/M_ecpp.json)

The form for \(I_b\) is
\[
\left[M,\ 2r_b,\ (r_b^2+n)/M\right].
\]
For each odd prime \(p\mid n\), its genus character is \((M/p)=(-1/p)\), since \(M\equiv-u^2\bmod p\). The dyadic character is \(+1\) because \(M\equiv1\bmod4\). Here \(n\equiv1\bmod4\), so these are the assigned characters for discriminant \(-4n\). The principal genus theorem then gives
\[
\boxed{
[I_b]\in\operatorname{Pic}(\mathbb Z[\sqrt{-n}])^2
\quad\Longleftrightarrow\quad
n\text{ is primitively represented by two squares}.
}
\]
In particular, \(C\) is an **ordinary** two-square norm exactly when some square removal \(b^2\mid C\) puts the transported class in the principal genus. An inert prime of even valuation can disappear under a suitable square removal. An inert prime of odd valuation survives every square removal. [Gauss’s principal genus theorem, Cox, Theorem 3.15](https://studylib.net/doc/26104041/primes-of-the-form-x2-ny2-fermat--class-field-theory--and...)

The root modulo \(M^j\) on the same Hensel branch gives \(I_b^j\). Thus **odd depths preserve the original genus obstruction, and even depths make the power a square automatically**. Even-depth success alone cannot certify the target norm.

### Factorization-free coordinate certificate

A square-class witness can be submitted as integers \(b,x,y,h\), with \(h>0\), satisfying
\[
b^2\mid C,\qquad
x\equiv r_b y\pmod M,\qquad
x^2+ny^2=Mh^2,\qquad
\gcd(h,n)=1.
\]
Then \(x/(uh)\bmod n\) is a root of \(-1\). Gaussian Euclid recovers coordinates of norm \(n\), which are multiplied by \(b\). Conversely, when \([I_b]\) is a square, choose an integral ideal \(J\) in its inverse square-root class with norm \(h\) coprime to \(2Mn\). A generator of \(I_bJ^2\) supplies \(x,y\). The certificate checker needs neither the factorization of \(C\) nor the ideal \(J\).

For the literal \(C\) at \(b=1\), exact Gauss reduction gives a lower bound on any such certificate:
\[
h\ge410731578101967604625698567468031403026386684349476700371183310
>2^{207}.
\]
Indeed \(h^2\) is represented by the displayed form, whose reduced leading coefficient is its minimum nonzero value. This is a size obstruction for the **untrimmed** certificate. It gives no bound for an unknown nontrivial \(b\).

The matched controls all use \(M=5,\ i_M=2,\ r_1=2\), and all have \(C\equiv17\bmod24\).

| \(u\) | \(C\) | Exact result |
|---:|---:|---|
| 6 | 41 | \(b=1\) works and decodes to \((4,5)\). |
| 66 | 4361 | The conductor prime \(7\) blocks the untrimmed genus. Removing \(7^2\) gives a certificate that decodes to \((35,56)\). |
| 186 | 34601 | \(v_7(C)=1\), so no square removal can erase the obstruction. |

Thus even identical nearby modulus, root, orientation, and target residue mod \(24\) can correspond to all three outcomes.

### Standalone replay


Root verified the three matched controls and the exact reduced-form bound with `python -I -B verify.py`. The original C remains unknown, and even Hensel depth does not constitute a certificate.
