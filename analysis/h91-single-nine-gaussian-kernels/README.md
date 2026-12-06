**Shift \(9\) alone has an exact integer criterion with Gaussian witness recovery.** On the literal progression it forces a product kernel \(D\equiv2\bmod24\), and every prime shared by the displacement and its complement must be \(1\bmod8\). The fixed residues at \(7\) and \(17\) exclude two unbounded Pell families for this single shift. No assumption about shift \(25\) enters the proof.

### Scalar criterion for \(t+9\)

Write \(u=Z/3\), which is integral on the fixed \(R+Mk\) progression of [#469](https://github.com/Samsen879/a303656/pull/469), and put
\[
A=1+30u^2,\qquad B=1+150u^2,\qquad S=3+150u^2.
\]
Then \(t+9=9AB\) and \(\gcd(A,B)=1\), since \(B-5A=-4\) and both factors are odd. Thus \(t+9\) is a norm exactly when \(A,B\) both are.

If they are norms, choose Gaussian integers \(\gamma,\eta\) of norms \(5A=S+2\) and \(B=S-2\). Align their coordinate parities and set \(w=(\gamma+\eta)/2\), \(v=(\gamma-\eta)/2\). Then \(w\bar v=1+iJ\). This gives the criterion
\[
\boxed{\quad 0<q<S,\qquad J^2+1=q(S-q),\qquad q,J\in\mathbb Z.\quad}
\]
For the converse, take \(g=\gcd_{\mathbb Z[i]}(q,1+iJ)\). Every odd prime dividing \(J^2+1\) is split and occurs on only one Gaussian side, since a common rational prime would divide \(2\). At \(2\) the norm has valuation one, since \(S\) is odd and \(J\) must be odd. Hence \(N(g)=q\). Set \(v=\bar g\), \(w=(1+iJ)/g\), and recover \(\gamma=w+v,\ \eta=w-v\). Dividing \(\gamma\) by the Gaussian prime above \(5\) that divides it gives \(a\) of norm \(A\). Then \(3a\eta\) is an integer witness for \(t+9\).

With \(C=S-q\), the product \(qC=J^2+1\) is \(2\bmod8\). Also \(3\mid S\), and \(3\nmid qC\), so \(qC\equiv-q^2\equiv2\bmod3\). Its squarefree kernel is therefore \(2\bmod24\). An odd prime shared by \(q,C\) must be split and divide \(1+50u^2\). At such a prime \(2(5u)^2\equiv-1\), forcing \(2\) to be a square and the prime to be \(1\bmod8\).

### Two exclusions on the literal progression

The replay gives \(S\equiv1\bmod7\) and \(S\equiv8\bmod17\) for every literal index. Suppose
\[
qC=(a^2+1)h^2,\qquad a>0\text{ odd}.
\]
Put \(D=a^2+1\) and \(\epsilon=a+\sqrt D\). For this reduction, \(D=a^2+1\) need not be squarefree: it works directly in \(\mathbb Z[\sqrt D]\). Every solution of \(J^2-Dh^2=-1\) with \(J\ge0,\ h>0\) is \(J+h\sqrt D=\epsilon^{2n+1}\). To see this, reduce the positive element by \(\epsilon^2\) into \([\epsilon^{-1},\epsilon)\). Its \(\sqrt D\)-coefficient is positive and at most \((\epsilon+\epsilon^{-1})/(2\sqrt D)=1\). Equality occurs at the lower endpoint.

The necessary discriminant square \(S^2-4Dh^2\) then gives:

- If \(a\equiv\pm5\bmod17\), every orbit phase gives the nonsquare \(11\bmod17\).
- If \(a\equiv\pm3\bmod7\) and \(a\equiv\pm7\bmod17\), the orbit tests allow \(n\bmod8\in\{1,2,5,6\}\) at \(7\) and \(n\bmod8\in\{0,3,4,7\}\) at \(17\). They cannot hold together.

This excludes the unbounded parameter families \(a=5+102j\) and \(a=109+714j\), including the entire squarefree kernels \(26\) and \(11882\).

**Sharp controls.** The assignment \(q=x^2,\ C=11882y^2\) passes over \(\mathbb Z_p\) at \(2,3,7,17\) on every literal target. At \(7,17\) choose \(q=2,4\), respectively, with all three square tests on units. At \(2\) choose \(q=9\), using \(S\equiv3\bmod32\), and at \(3\) choose \(q=1\). Thus the kernel-\(11882\) obstruction really requires synchronization. Separately, at the off-progression polynomial point \(Z=24\), the scalar criterion recovers \((2892,12555)\) for \(t+9\), while \(t+25\equiv33\bmod121\) fails. No new literal integer representation is certified. The existing eight positives, 47 negatives, and \(e=73\) are unchanged.



## Replay

Run `python single9.py`.
