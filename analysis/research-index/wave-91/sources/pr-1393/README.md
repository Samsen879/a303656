# Exact two-prime fibers in the positive rough sector

### 固定子盒与真实素数方程

沿用原 \(X<n\le2X\)、模 \(216/7\) 单元及完整两组 \(3/5\) 标签。记 \(L=\log X\)，\(h=(s-t)/9\)。在 #1388 的粗二素数扇区取小惰性平方 \(D=1\)，并限制
\[
\frac1L(\log A,\log q,\log S,\log r_1)
\in[.130,.135]\times[.055,.060]\times[.22,.23]\times[.33,.34].
\]
\(A,S\) 都要求只有分裂素因子，因此 \(b(A)=1\)。\(q,r_1\) 仍须为实际惰性素数。置 \(C=Aq,\ R=Sr_1\)，先取干净分支
\[
(C,R)=1,\qquad (CR,h)=1.
\]
真实方程为 \(Rr_2-Cp=h\)。由实际目标窗，\(p\) 的指数在 \([.805,.815]+O(L^{-1})\)，\(r_2\) 的指数在 \([.43,.45]+O(L^{-1})\)。原正区门和粗核门对这个子盒均有固定裕量，且 \(r_1<r_2\)。若两枚读数都是素数，该行的粗核权恰为 \(+1\)。

原 \(p\) 地址为一个确定的 \(p_\star\bmod168\)。选 \(r_{20}\) 满足
\[
Rr_{20}\equiv h+Cp_\star\pmod{168C},\qquad
p_0=(Rr_{20}-h)/C.
\]
那么实际命中恰是
\[
p=p_0+168Rj,\qquad r_2=r_{20}+168Cj
\]
同时为素数，且 \(j\) 落在由两个真实目标端点确定的区间 \(J_X\)。区间长度为 \(X/(1512CR)\)。原标签门保证两读数在 \(2,3,7\) 均为单位，且都是 \(3\bmod4\)。这里每个 \(j\) 只数一次。


## Local roots and the analytic question

令 \(\nu_\ell\) 为模 \(\ell\) 上至少一条线性式为零的地址数。在干净分支，\(\ell\mid168\) 时 \(\nu_\ell=0\)。其余素数若整除 \(CRh\)，则 \(\nu_\ell=1\)，否则 \(\nu_\ell=2\)。所以局部参考因子
\[
\mathfrak S=\prod_\ell
 \frac{1-\nu_\ell/\ell}{(1-1/\ell)^2}
\]
有一致正下界。
In this specific moving fixed subbox, the exact event is that both displayed affine forms are prime in the same interval. A prime asymptotic for each form separately does not estimate their joint count. Pointwise positivity of the local singular factor is not a positive lower bound for the actual weighted sum. No claimed label-count normalization or signed main term.

### 原生局部控制

第一行实际命中。第二行用同一标签差，将分裂部分换成含 \(13\) 的真分裂部分。它有真实整数窗地址，但 \(13\mid R,h\)、\(13\nmid C\)，故整条 \(p\) 进程都被 \(13\) 禁阻。有限控制允许 \(D=121\)，仅复验相同的线性化及局部门。


The included controls exercise the affine identity and local root test; they are not asymptotic data for the fixed macro-box.
