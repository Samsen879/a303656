# A precise native Brauer branch test and same-squareclass barrier

**字面 \(C\) 仍为 UNKNOWN。** 我得到了字面素数 \(M\) 处两个分支同号的完整判据，并证明了一个结构性限制：如果两个参数的 \(M(t^2-C)\) 属于同一有理平方类，它们的 Brauer 类只差一个常数类。特别是，一整个可参数化的平方类 \([-1]\) 族都无法给出障碍。这个族包含一个明确的字面 \(t\ne\pm u\)，其局部和无需分解即可算完。\(M\) 的证书也已定位到固定公开提交并重新验证。

### 两个 \(M\)-进分支何时同号

保留 \(u=2370,\ M=C-u^2,\ a=u^2+1\)，并记
\[
X=Y^2+a,\qquad D_t=M(t^2-C),\qquad h_t=X-2t,\qquad
\chi(z)=\left(\frac zM\right).
\]
这里允许有理 \(t\)，要求 \(t^2\ne C\)。字面 \(M\) 是素数且 \(M\equiv5\bmod8\)。覆盖 \(MB^2=X^2-4C\) 在 \(M\) 处迫使 \(Y,B\) 整，两个分支 \(X\equiv\pm2u\bmod M\) 都可在 \(B=0\) 提升。非整 \(Y\) 会使 \(X^2-4C\) 具有负偶赋值，而 \(MB^2\) 的赋值为奇数。

| \(t\) 在 \(M\) 处的情形 | 两支同号的充要条件 |
|---|---|
| \(v_M(t)<0\) | 总是同号，公共值为 \((M,-2t)_M\) |
| \(t\) 整且 \(t\not\equiv\pm u\bmod M\) | \(\chi(t^2-u^2)=+1\) |
| \(t\equiv\pm u\bmod M\)，令 \(e=v_M(t^2-C)\) | \(\chi((t^2-C)/M^e)=+1\) |

第一行用到 \(D_t\) 的局部平方类为 \(M\)，且 \(h_t/(-2t)\in1+M\mathbb Z_M\)。第二行的两个符号分别为 \(\chi(2(u-t))\) 和 \(\chi(2(-u-t))\)，相乘即得判据。第三行在 \(h_t\) 为非单位的分支上使用
\[
(D_t,h_t)(D_t,h_{-t})=(D_t,M).
\]
两支中相应的单位剩余相差一个负号，而 \(-1\) 模 \(M\) 为平方。故两支符号之比正是 \((D_t,M)_M=\chi((t^2-C)/M^e)\)。这也处理了 \(e>1\) 的情形。

### 同平方类的参数只差常数

设 \(D_{t_j}=d r_j^2\)，其中 \(d\) 固定且 \(t_0\ne t_1\)。写 \(x=X/2,\ b=B/2\)，则 \(x^2-Mb^2=C\)。在 \(\mathbb Q(\sqrt d)\) 上，取通过 \((t_j,\sqrt d\,r_j/M)\) 的割线 \(b=\sqrt d\,(\ell x+\nu)\)。有恒等式
\[
N_{\mathbb Q(\sqrt d)/\mathbb Q}\bigl(b+\sqrt d\,(\ell x+\nu)\bigr)
=(1/M-d\ell^2)(x-t_0)(x-t_1).
\]
这是首项系数为 \(1/M-d\ell^2\)、根为 \(t_0,t_1\) 的二次式。该系数非零：否则多项式至多一次，两个根迫使其恒零，而比较一次项和常数项会矛盾于 \(C>0\)。

因此 \((d,h_{t_1})+(d,h_{t_0})\) 是常数类 \((d,1/M-d\ell^2)\)。特别地，整个 \([D_t]=[-1]\) 族由
\[
t^2+Ms^2=C
\]
参数化。基点 \((u,1)\) 给出的类 \((-1,Y^2+(u-1)^2)\) 分裂，所以**全族都只有常数类**。

取割线斜率 \(\ell=1\)，得到一个字面参数
\[
t=u-\frac{2(u+M)}{1+M}\ne\pm u,\qquad s=1+t-u.
\]
它在 \(M\) 两支同号，且对应的全局常数恰为 \((-1,M+1)\)，因为 \(M\) 是两平方范数。实处符号为 \(+1\)；\(M+1\equiv6\bmod8\)，所以 \(2\) 处为 \(-1\)；所有奇素数处的乘积为 \(-1\)，直接由 \((M+1)/2\equiv3\bmod4\) 得到。总积为 \(+1\)，无需分解 \(M+1\) 或 \(C\)。

这条限制覆盖同一平方类内的全部参数选择。要获得字面障碍，仍需一个不同平方类，或多个类之间真正独立的局部约束。

### 冻结证书和复验

公开证书来自 [PR #1178](https://github.com/Samsen879/a303656/pull/1178/files)，固定提交为 `be9f280ca12a218554c8fdfa7d69ccb66cf95207`。[M_ecpp.json](https://raw.githubusercontent.com/Samsen879/a303656/be9f280ca12a218554c8fdfa7d69ccb66cf95207/analysis/rank7-prime-real-disc-2370/M_ecpp.json) · [独立标准库 replay.py](https://raw.githubusercontent.com/Samsen879/a303656/be9f280ca12a218554c8fdfa7d69ccb66cf95207/analysis/rank7-prime-real-disc-2370/replay.py)

我从固定提交取回文件，核对 JSON 的 SHA-256 为 `fe5471123d4f9d2b8775c23907634856d65173dea30f2e421b8ce524f38ef276`。同目录运行 `python3 -I -S -B replay.py` 得到 `certified prime M 832 38 4595908526371`。PARI 的 `print(primecertisvalid(read("M_ecpp.json")))` 独立返回 `1`，且证书首项等于字面 \(M\)。


This branch's `verify.py` checks the literal rational exception and both sign controls. Root also retrieved the #1178 frozen ECPP pair, verified the certificate hash, and replayed the standalone CRT-compatible primality certificate. No new decision of the literal C.
