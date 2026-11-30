# A uniform logarithmic kernel for the low auxiliary frequencies

**完整四核扇区的 \(\omega(k)\le3\) 次级和，可以统一化为显式对数核，实际窗口上的替换误差是 \(o(C_{B,X})\)。** 这一步覆盖全部四核、移动标签和原辅因子支撑，不调用短窗均匀性。化简后仍需估计一个带符号的实际 CRT 和。两组原生复验表明，固定同一四核和同一模 7 条件权，**完整低阶和**仍可异号，尽管每个低阶系数都非负。

### 全范围对数核

沿用 \(Z=X^{3/5}\)、\(L=\log X\)，核心 \(K=ab>X^{16/15}\) 由四枚大于 \(X^{1/5}\) 的好素数构成。对每个无序原筛配对 \(\{a,b\}\)，置
\[
U=\frac{\log(Z/a)}L,\qquad V=\frac{\log(Z/b)}L.
\]
令 \(D_h=\prod_{\ell\mid h,\ \ell>W,\ \ell\equiv3(4)}(1-2/\ell)\)，\(D_k=\prod_{\ell\mid k}(1-2/\ell)\)。\(k\) 始终为好素数平方自由数。定义
\[
\Psi_k(U,V)=D_k
\sum_{\substack{u,v\mid k\\[u,v]=k}}
\left(\prod_{\ell\mid(u,v)}(g_\ell-1)\right)
\left[\min\left(U-\frac{\log u}{L},V-\frac{\log v}{L}\right)\right]_+,
\qquad g_\ell=\frac2{\ell-2}.
\]
则在全部原支撑上一致有
\[
C_k(Z/a,Z/b)=a_WD_hL\,\Psi_k(U,V)
   +O_W\!\left(3^{\omega(k)}(1+\log L)^2\right).
\]
对于 \(\omega(k)\le3\)，\(\Psi_k\ge0\) 也精确成立。把正部最小值写成对两个剩余截止的共同积分，每个截面的三态放置和就是上次的低阶非负组合式。

统一误差来自
\[
V_{h,k}(x)=a_WD_hD_k\log^+ x+O_W((1+\log L)^2)
\qquad(0<x\le Z).
\]
这里 \(0<|h|\le X,\ k\le Z^2/K<X^{2/15}\)，所以排除素数可统一处理。取 \(Y=L^4\)。整除 \(hk\) 且超过 \(Y\) 的素数对正除子和的改变量为 \(O(L^2/Y)\)。对其余排除素数，逆因子的 \(1/\log Y\) 绝对矩为 \((\log Y)^{O(1)}\)，因为 \(g_\ell e<1\) 对 \(\ell\ge11\) 成立。当 \(\log x\ge(\log L)^2\) 时，在卷积因子 \(\sqrt x\) 处分开，短段使用固定筛展开 \(V_0(x)=a_W\log x+d_W+O_A((1+\log x)^{-A})\)，长段由绝对矩控制。线性项的对数矩只再支付 \(O(\sum_{\ell\le Y}\log\ell/\ell)=O(\log L)\)。更小的 \(x\) 直接用 \(V_{h,k}(x)\le V_0(x)\ll 1+\log^+x\)。最后代入原 \(C_k\) 的至多 \(3^{\omega(k)}\) 项精确式。 [#647 的固定筛展开](https://github.com/Samsen879/a303656/pull/647/files) · [#665 的逆因子方法](https://github.com/Samsen879/a303656/pull/665/files)

### 在实际命中上求和

固定标签对，令 \(\nu(n)=w(n)\chi_{s,t}(n)\)、\(P=\sum_n\nu(n)\)，并定义
\[
M_K(k)=\sum_{X<n\le2X}\nu(n)\mathbf1_{K\mid z_sz_t}\eta_k(n),
\qquad z_s=(n-s)/4,\quad z_t=(n-t)/4 .
\]
这里求和限于原活动子单元。固定半素数 \(a\) 后，每个实际目标最多有十五个伙伴 \(b\)，因为两侧各至多四枚大素因子，扣除 \(a\) 后至多剩六枚。另一方面，**只对 \(a\) 的命中取边际**时，真实窗口有以下可直接用 CRT 验证的上界：
\[
\sum_n\nu(n)\mathbf1_{a\mid z_sz_t}|\eta_k(n)|
\le
\frac{4P}{a}\frac{4^{\omega(k)}}k
+O_{W,H,w}(2^{\omega(k)}).
\]
逐素数展开 \(|\eta_\ell|=g_\ell+(1-g_\ell)\mathbf1_{\ell\mid z_sz_t}\) 即得。每个固定屏蔽类保留实际纤维长度，局部主项是 \(4/\ell\)，每条根的取整误差至多一。这一步没有为被丢掉的另一半核心代入任何期望。 [#694 的真实窗口边际方法](https://github.com/Samsen879/a303656/pull/694/files)

因此，全扇区实际低阶和等于
\[
\frac{2}{\theta^2a_WD_hL}
\sum_K A(K)\sum_{\{a,b\}}
\sum_{\substack{1<k\le Z^2/K\\\omega(k)\le3}}
\Psi_k(U,V)M_K(k)
\ +\
O\!\left(\frac{P}{a_WD_h L}\frac{(1+\log L)^6}{L}\right),
\qquad \theta=\frac35 .
\]
误差估计用 \(\sum_a1/a=O(1)\)、\(\sum_{\omega(k)\le3}12^{\omega(k)}/k=O((1+\log L)^3)\) 和 \(D_h^{-1}\ll\log L\)。CRT 取整项至多 \(X^{11/15+o(1)}\)，可吸收。用同一个统一分母估计替换 \(V_h(Z)^2\) 也在显示误差内。保留有序异数值标签对的重数并乘回 \(L/(N_BM_X^2)\)，即得两个实际子单元的 \(o(C_{B,X})\)。

化简后，需要估计的是下列**至多八项的实际中心化差分**：
\[
M_K(k)=g(k)\sum_{d\mid k}(-1)^{\omega(d)}
              \frac{d}{2^{\omega(d)}}H_{Kd},
\qquad
H_m=\sum_n\nu(n)\mathbf1_{m\mid z_sz_t}.
\]
若各 \(H_{Kd}\) 恰为均匀项，差分会相消。但这里每个 \(H_{Kd}\) 仍是同一真实窗内的命中数。对固定 \(k\)，\(\Psi_k(U,V)=\min(U,V)+O_k(L^{-1})\)，所以连单辅素数的实际差分也不能靠系数衰减删掉。**尚缺的是上述对数权下这些差分的联合带符号估计。** 下面的反控只排除逐核心统一定号，未证明渐近主阶反例，也未推出新的异常率。

### 复验完整低阶和

取字面 \(X=2^{120}, Z=2^{72}, T=2^{128}\)，保留 \(W=H=7\)、模 \(7^3\) 屏蔽和原条件权。每组固定同一四核，切换到另一组原生标签之后，实际条件权仍相同。所有筛配对的小截止介于 209 和 436 之间，所以任何两素数支撑都含 11，两个支撑的并至多有三个素数。程序验证**全部非恒定项**恰为低阶和，并独立比较直接振幅与系数展开。

Run `python3 replay.py`.

末列为完整非恒定低阶和，省去共同正因子 \(2A(K)/V_h(Z)^2\)，再乘 \(10^6\) 向下取整。

```text
3 5 220 306 254 [19, 31] -4795714
3 5 220 101 254 [] 5504835
7 13 4 109 254 [11] -3734287
7 13 4 159 254 [] 4388697
```
