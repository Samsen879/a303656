# R8-02 Taylor divisor extension

This pack adds two signed integer exclusions for receiver tag 1694572635. All ranges are inclusive.

| Stock | Excluded depth r | Excluded phase τ | Root precision K | Forced divisor | Exact strict height margin |
|---|---:|---:|---:|---:|---:|
| F = f[34] | 3571–3679 | 3571–3679 | 35712 | 3^107187 | 27 binary factors |
| G = f[36] | 3568–3679 | 18931–19042 | 35682 | 3^107121 | 11 binary factors |

Together with the archived upper-band chain, this gives F \(r=\tau\le3570\) and G \(r=22610-\tau\le3567\), or \(\tau\ge19043\) on G. Depth zero remains open on both branches. The replay establishes the two new intervals directly. The combined bounds also use the original certificates above them.

## Cold replay

Run with Python 3.10 or later using the three files in this pack and the original ZIP.

~~~sh
python3 -I -B verify.py /path/to/A303656_R8_02_research_bundle.zip > actual.json
diff -u expected.json actual.json
~~~

The original ZIP has SHA-256
`818e3b9b8f7ca6e6606463c6e80d1e4f8f5087db88471a0c360c0ff8f04cb13f`.
The script authenticates the full ZIP before reading the three pinned source members and the two pinned final row members. Their individual digests are in the script and receipt. It uses the Python standard library and neither extracts the ZIP nor runs code from it. The underlying fixed-stock inputs were published in the [pinned parent source](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/pinned-parent.json), Git blob `5a541a3eee71498db73adc02ffbef07018fcbc32`.

## Proof

Put \(m=22610\), \(g=3^m\), \(B=3^{92378}\), \(A=(B-g)/2\), \(S=(B+g)/2\), \(\alpha=52A\), and \(\beta=26(U-B)\). The original gates give positive integers \(ab=A,\ dt=S\), with \(L=b-13a<0,\ M=b+13a>0,\ T=t-13d>0,\ V=t+13d>0\) and \(L^2=\beta-T^2,\ M^2=L^2+\alpha\). The stock is \(d=3^{m-\tau}Je,\ t=3^\tau(FG/J)k,\ ek=N=S/(gFG)\) with \(J=F,G\). Every original allocation with \(Eu\mid N\) and the Gaussian direction and inverse-integrality conditions satisfies these premises.

The script reconstructs \(t_0,t_1\) by taking the ceiling at \(L_0\) and the floor at \(L_1\) of
\[
t(L)=\tfrac12\bigl(\sqrt{\beta-L^2}+\sqrt{\beta-L^2+52S}\bigr).
\]
This function increases on the negative \(L\)-interval, because \(\beta-L^2\) does. The cuts imply \(\tau\le4732\) on F and \(\tau\ge17881\) on G, and \(r=v_3(T)=\tau\) on F and \(r=m-\tau\) on G. For the new base depth \(r_0\), put \(b_0=3^{r_0}G\). On F use \(w=t/b_0,\ c=b_0\), with integer cuts \(\lceil t_0/b_0\rceil,\lfloor t_1/b_0\rfloor\). On G use \(w=d/b_0,\ c=13b_0\), with cuts \(\lceil S/(t_1b_0)\rceil,\lfloor S/(t_0b_0)\rfloor\). The actual \(w\) is odd because \(ek=N\) is odd.

For \(r>0\), choose the two auxiliary signed roots \(\ell,\mu\) of \(L^2,M^2\) congruent to \(1\bmod3\). With \(a_0=\alpha/g\), the identities \((\mu-\ell)(\mu+\ell)=ga_0\) and \(\mu+\ell\equiv2\bmod3\) yield \(q=(\mu-\ell)/g\in\mathbf Z\), \(q\equiv2\bmod3\), and
\[
|q|\le Q_b=\left\lfloor\frac{\lfloor\sqrt{L_0^2+\alpha}\rfloor-L_0}{g}\right\rfloor.
\]
Since \(L^2+M^2=52U-2t^2-338d^2\), the sum and difference of the signed roots give
\[
g^2q^4-(104U-4t^2-676d^2)q^2+a_0^2=0.
\]
For \(Q=3^K\), the bounds \(K\le 2m\) and \(K\le2(m-3679)\) kill the \(g^2\) term and the reverse-axis square modulo \(Q\). Thus \((104U-4c^2w^2)q^2\equiv a_0^2\bmod Q\).

Pull the archived \(P\) and \(R\) back by dividing each \(z^j\) coefficient by \(3^{2\delta j}\), with \(\delta=2\) on F and \(3\) on G. The script checks every division and the polynomial identity \(P(z)^2(104U-4c^2z)\equiv a_0^2\bmod Q\). Since \(P(z)\equiv q\equiv2\bmod3\) and \(104U-4c^2w^2\) is a 3-unit, subtraction and factorization give \(q=P(w^2)+Qh\) with \(h\in\mathbf Z\).

The script expands all coefficients of \(R(P(z)+Qh,z)\) as exact integers. The four layer valuations are \((107187,107189,107190,135760)\) on F and \((107121,107123,107124,135670)\) on G. Their minimum \(E\) gives \(3^E\mid R(q,w^2)\). With \(W\) the branch’s actual upper cut for \(w\), the script checks
\[
2^{\text{margin}}\sum_{i,j}|R_{ij}|Q_b^iW^{2j}<3^E.
\]
Thus \(R(q,w^2)=0\). Both rows satisfy \(R(q,1)\equiv 1+q^2+q^3\equiv1\bmod2\) for both residues of \(q\). As \(w\) is odd, this contradicts the integer zero and proves the two stated exclusions.
