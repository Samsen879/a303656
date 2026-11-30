# Reach near-square-root actual divisor cutoffs by conductor-first cofactor averaging

**按本原导子先归并，再统计商地址，可把可计算区间统一推进到原除子 \(d\le\sqrt X/(\log X)^B\) 的尺度。** 这覆盖整个原内部素数盒 \(X^{.501}\le p\le X^{.990}\)。对全盒，已计算的互补除子部分是
\[
\frac{\sqrt X(\log X)^B}{9}\le e<\frac{m}{X^{6/25}},
\]
其归一化有符号主项为
\[
\boxed{\displaystyle
\left(\frac1{\sqrt2}-\frac5{2\sqrt6}\right)\alpha E.}
\]
更小的 \(e\) 仍然开放。

### 移动截断定理

保留 \(X<n\le2X\)、原模 \(216/7\) 单元、完整两组标签、真商 \(b(A)=1\) 及原权 \(2\log q/\log X\)。记 \(L=\log X\)、\(u=\log q/L,\ v=\log p/L\)，原正区为
\[
\mathcal B=\{.501\le v\le.990,\quad .001\le u\le1-v-.00001\}.
\]
定义
\[
d\nu(u,v)=\frac{1}{4\sqrt2}
       \frac{2u}{uv\sqrt{1-u-v}}\,du\,dv,\qquad
\alpha=\int_{\mathcal B}d\nu.
\]
\(E\) 是原终端 CRT 首矩轮廓的平方范数。

取固定非降、分段连续的 \(\theta(v)\)，满足 \(\inf\theta>6/25,\ \sup\theta\le1/2\)。取充分大的固定 \(B\)，令 \(U(p)=X^{\theta(v)}/L^B\)。先固定 \(H\) 保留 \(I(A)\le H^2\)。在原配对和中只计算
\[
\sum_{\substack{e\mid m,\ X/(9U(p))\le e<m/X^{6/25}\\
                    m/e\in\mathcal D}}\chi_4(e),
\qquad m=Aqp+(s-t)/9.
\]
记按原分母 \(\sqrt2 L N_X\) 归一化后的量为 \(\mathcal L_{X,H}(\theta)\)。则
\[
\lim_{H\to\infty}\limsup_{X\to\infty}
\left|\mathcal L_{X,H}(\theta)-
 E\int_{\mathcal B}
       \left(\frac1{2\sqrt{\theta(v)}}-\frac5{2\sqrt6}\right)d\nu
\right|=0.
\]
例如可取实际移动轮廓 \(\theta(v)=\min(1/2,v-.1)\)。取常数轮廓 \(1/2\) 即得全盒结论。

### 导子平均与 Cauchy 前沿

换回 \(d=m/e\)，新增门为 \(d\le9mU(p)/X\)。右侧随 \(p\) 非降，所以固定 \(d,A,q\) 后，只需与原实际素数窗再取一次区间交。两端点都保留。

固定 \(H\) 后，删去 \(q\mid h\) 的稀少配对，其中 \(h=(s-t)/9\)。先剥去 \(g=(d,Aq)\le H^2\)。在剩余约化模数 \(d'=d/g\) 上，根为 \(-(h/g)(Aq/g)^{-1}\)。对每个本原导子 \(f\mid d'\)，投影后的根只依赖于 \(Aq/g\bmod f\)。**先求和 \(d'\)，再对该导子上的商地址作 Cauchy–Schwarz**，是本轮突破 \(D<C\) 的步骤。

设商、素数及本原导子尺度分别为 \(C,P,T\)，\(CP\asymp_H X\)。固定导子 \(f\) 时，所有诱导原模数的总重复权
\[
\sum_{\substack{d'\le D\\f\mid d'}}\frac{\varphi(f)}{\varphi(d')}
\]
只有对数损失。商地址到根地址在单位群上为置换。每个整数商的原生 \(A,q\) 拆分数至多为其除数数目，所以模 \(f\) 的地址平方和在 \(f\asymp T\) 上合计至多
\[
(\log X)^{O(1)}TC(1+C/T).
\]
本原角色大筛、Parseval 和二进区间分解给出素数误差的最大端点平方和
\[
(\log X)^{O(1)}(P+T^2)P/T.
\]
素数仍限制在原模 \(168\) 地址。小对数导子用 Siegel–Walfisz，诱导角色也不会删掉窗中素数，因为 \(p>d\)。[Montgomery–Vaughan，The large sieve](https://doi.org/10.1112/S0025579300004708)

两项合并后，相对于 \(CP\) 的误差为
\[
(\log X)^{O(1)}
\sqrt{\frac1T+\frac1C+\frac{T}{P}+\frac{T^2}{CP}}.
\]
所以这一估计的尺度前沿是 \(\min(P,\sqrt{CP})\)。留足对数裕量即可支付全部误差。全原盒有 \(P\gg X^{.501}\)、\(C\gg X^{.010}\)，故可统一用 \(D\ll \sqrt X/L^B\)。当 \(T\asymp\sqrt{CP}\) 时，最后一项已经是常数。这个界本身在那里失去节省，也无法越过它；它没有给出实际算术误差的下界。

消去进程误差后，局部因子仍为同一个 \(C_*\Xi(Aq,h)\)。移动上端的对数是 \(\theta(v)L+O(\log L)\)，短端是 \((6/25)L\)。用此前逐窗短和估计，再与校准斜坡比较，即得两个系数 \(1/(2\sqrt{\theta(v)})\) 和 \(5/(2\sqrt6)\)。用固定 \(v\) 子区间逼近积分，保留真实素数和商权，最后送 \(H\to\infty\)。

全盒取 \(\theta=1/2\) 后，若记剩余小 \(e\) 的原加权和为 \(\mathcal L^{<}_{X,H}\)，则精确剩余关系为
\[
\lim_{H\to\infty}\limsup_X
\left|\mathbb E(V_XP_X)-\frac{\alpha E}{\sqrt2}
                         -\mathcal L^{<}_{X,H}\right|=0.
\]
因此，**若**布尔混合矩趋于 \(\alpha E\)，未算部分必须补回正量 \((1-1/\sqrt2)\alpha E\)。本轮的已证部分没有决定该补偿是否发生。

### 原生移动门复验

下面用固定幂轮廓 \(\theta(v)=v-.1\) 的局部支路检查实际移动门。两行在同一 \(A,q\) 进程上，且都超出了先前 \(d\asymp X^{.40}\) 的截断。有限控制省去用于渐近误差的对数裕量。

Replay with `python3 -I -S -B verify.py`.

输出为 `[(1049683, 50880287, -1)]` 和 `[(2556289, 20894525, 1)]`。全程只读。
