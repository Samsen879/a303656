# Simultaneous frozen j=1 and j=2 trace veto

On the original #213 Pell-250 progression, every index
\[
\boxed{k\equiv18\pmod{75\,688\,829}}
\]
has \(v_{83}(6Z^2+1)=1\) and \(v_{17923}(16Z^2+5)=1\) at the **same** \(Z\). Both Gram traces are therefore excluded. If that target has an actual \(t+25\) two-square representation, it admits a primitive square direction of height
\[
\boxed{H\le10Z^2+7-\left\lceil\sqrt{52Z^2+22}\right\rceil}.
\]
The original nine positive identities and all 47 negative gates remain valid on this subprogression. In particular, \(2t+73\equiv4259\cdot4017\bmod4259^2\). Whether \(t+25\) is a two-square norm remains open. [Original frozen progression #213](https://github.com/Samsen879/a303656/pull/213)

### Joint certificate

Write \(m=R+Mk\), \(Y+Z\sqrt{250}=\beta^{2m}\) with \(\beta=39480499+2496966\sqrt{250}\). Then \(\operatorname{Re}(\beta^{4m})=1+500Z^2\). This trace gives periods for both quantities directly.

| Gram term | Inert prime \(p\) | Exact index period of \(\beta^{4Mk}\) mod \(p\) | Index classes giving a root mod \(p\) | Value at \(k=18\bmod p^2\) |
|---|---:|---:|---|---:|
| \(6Z^2+1\) | 83 | 41 | \(16,18\bmod41\) | \(83\cdot57\) |
| \(16Z^2+5\) | 17923 | 103 | \(18\bmod103\) | \(17923\cdot14280\) |

The trace step \(\beta^{4M\cdot41}\) is the identity mod \(83^2\). At 17923 the step of length 103 is the identity mod \(17923\), so its \(17923\)-th power is the identity mod \(17923^2\). The two depth-two periods \(41\) and \(103\cdot17923\) are coprime and share the representative \(18\). The replay checks the resulting joint period directly.

Using the four primes from #1423 for \(j=1\) and \(83,17923,18127\) for \(j=2\), the exact natural density of indices with a **valuation-one certificate for each term** is
\[
\frac{686862160187512785917632433756}
{160931048078082723667808539435253},
\]
about \(0.4268\%\). The two uses of 83 occupy disjoint classes mod 41. The 17923 and 18127 classes likewise occupy disjoint classes mod 103. The other period blocks are coprime. The entire progression \(k\equiv0\bmod 8\,730\,769\,559\) escapes this panel already mod \(p\). [Four-prime \(j=1\) baseline #1423](https://github.com/Samsen879/a303656/pull/1423)

### Height proof

Set \(S=10Z^2+1\) and \(W=(t+25)/5=100Z^4+36Z^2+5\). Use #1419’s Gauss-reduced integral Gram matrix with diagonals \(A,B\), off-diagonal \(C\), and determinant \(W\). Let \(h_*\) be the least of its four reflection heights before dividing out content. Suppose \(h_*\) exceeds the claimed bound. Since \(Z\ge4\), \(\lceil\sqrt{52Z^2+22}\rceil\le8Z\), and
\[
3(10Z^2-8Z+7)^2-2W
=100s^4+1120s^3+4380s^2+6544s+2313>0,\qquad s=Z-4 .
\]
Thus \(W<3h_*^2/2\). Gauss reduction gives \(W\ge3AB/4\), so an even diagonal would contradict the height rule that halves its candidate. [Four-vector height rule #1419](https://github.com/Samsen879/a303656/pull/1419/files)

Both diagonals are odd. Put \(U=(A+B)/2\), \(V=(B-A)/2\). The four heights are \(A,B,U+C,U-C\). From \(W=U^2-V^2-C^2\equiv5\bmod8\), \(U\) is odd and \(V,C\) are even. As \(W>S^2\), write \(U=S+2j\), \(j\ge1\). Then
\[
(V/2)^2+(C/2)^2=\frac{(S+2j)^2-W}{4}
=(10j-4)Z^2+j^2+j-1.
\]
This gives \(16Z^2+5\) at \(j=2\). On the certified class the two odd inert valuations force \(j\ge3\), hence \(U\ge U_0=S+6\).

Finally \(V,|C|\le U-h_*\) and \(U\le B\le4W/(3h_*)<2h_*\). The function \(u^2-2(u-h_*)^2\) increases on \([h_*,U]\). Evaluating first at \(h_*\) gives \(W\ge h_*^2\), so \(h_*<U_0\). Evaluating at \(U_0\) then gives \(W\ge U_0^2-2(U_0-h_*)^2\), which yields the stated bound. Dividing the chosen direction by its content can only decrease the height.

### Standalone replay




For each nonconstant depth-two row the affine step leaves exactly one digit mod \(p\) with valuation greater than one, so its contribution is \((p-1)/(Lp)\) per address. The replay also independently checks the frozen \(e=73\) residue. I ran the existing #213 verifier separately and it passed the nine identities and all 47 negative blocks.
`verify.py` gives the exact finite arithmetic replay. The reference restrictions remain in force.
