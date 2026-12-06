# A pointwise signed low-frequency slice of the native double-high short-window remainder

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Independent analytical review and root enumeration agree. Run `python3 -I -B replay.py`. The cross-grid residue multiset, true endpoint-count differences, and the simple-turning rational control are exact; the final sine/cosine values in the finite illustration are numerical. This is not a full Boolean density result.

**逐起点界成立，所需的最小修订是把共同微移明确为共同平移后取均值。** 对每个实数起点 $X/3\le Z\le X$，固定 $C>0$，在 $X/32<q\le X/16$、$H=CX^{2/3}$、$v=X^{1/2000}$ 下，两个原相位各自的真实双高余项在 $0<|\xi|\le X^{1/50}$ 内的带符号贡献为 $O(HX^{-1/60})$。两条 PR 的 base 均核对为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。复验全程只读。 [冻结提交](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d) · [#2409 原余项](https://github.com/Samsen879/a303656/pull/2409) · [#2415 完成公式](https://github.com/Samsen879/a303656/pull/2415)

### 原投影与完成格

令 $n=24/g$，把两行同时作高斯单位旋转，取 $a>0,\ |b|<a$。每组四个方向恰有一个代表。写 $s=b/a,\ u=c/a,\ q=a^2+b^2$，由 $ae-bc=n$ 得
$
m=P(s,u)=A(s)(u+\gamma(s))^2+M(s),
\quad A=q/4,\quad \gamma=\frac{bn}{aq},\quad
M=\frac{g^2q+n^2/q-48}{4}.
$
原中心坐标是 $x=(ac+be)/(2q)=(u+\gamma)/2$。设原行周期 $P_d=216d$，完成格周期 $L=864d$。原谐波 $h$ 的物理频率为 $\xi=h/(108d)$，在完成格上恰为 $h'=4h$。每个原相位余类分成四个完成格余类。四项的单位根和在 $4\nmid h'$ 时为零，在 $h'=4h$ 时为四，恰好抵消 $1/L$ 与 $1/P_d$ 的差。平移中心只产生相位因子，不移动频率。因此两个格上的选择是同一个投影，逐 $d$、逐相位成立。 [原行周期和物理频率](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/ROOT_AUDIT.md)

令 $K=X^{1/50}$、$D=v^{29}$。在所选频段内，$|h|\le108dK$。#2409 每个原分支的奇模数 $n_\tau$ 都含 $Q=q/2^{v_2(q)}$，所以
$
c_\tau(h)=n_\tau/(h,n_\tau)\ \ge\ Q/|h|\gg X/(DK)\gg H .
$
因而这整段通过原高导子门槛，也通过高 $q$ 门槛。已付平滑条带的乘子支撑在 $|\xi|\asymp X^{7/30}(\log\log X)^{3/4}$，与本段的指示函数乘积恒为零。这个分割发生在原傅里叶系数上，两笔支付没有重计。 [高导子分支与已付条带](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/ROOT_AUDIT.md)

### 临界行与幂次预算

一次固定平移会保留平方根奇点。一个精确的反例控制是 $X=36^3$、$(a,b,g)=(32,-29,6)$、$q=1865$，取 $Z=16773+4/1865=M(-29/32)$。这里 $M'(-29/32)\ne0$。下端截面在切点的一侧有平方根项，导数平方的积分发散。任意足够小的固定平移只会移动这个切点。

可用的微移是对两个**物理高度**共同加 $r$，在 $0\le r\le X^{-8}$ 上取均值，且仅在有限频段的截面积分中进行。记 $\lambda=H/X$、$\delta=X^{-9}$、$w=(M(s)-M(0))/X$、$T=(Z+H-M(0))/X$、$T_*=\lambda+\max(T,0)$。在 $|s|\le2$ 上有 $w\asymp s^2$、$|w'|\asymp |s|$。令 $F$ 为取均值后的截面傅里叶权，乘上一个在 $[-1,1]$ 恒为一的光滑截断。对 $|h'|/L\le K/2$，有
$
\|F\|_2^2\ll\frac{\lambda^2}{\sqrt{T_*}}\log X,\qquad
\|F'\|_2^2\ll\sqrt{T_*}\log X .
$
第一式来自上下半径之差，以 $y=T-w+r/X$ 计，其平方由 $\min(\lambda,\lambda^2/y)$ 控制，再用 $ds\ll dw/\sqrt w$。第二式在两端切点附近用
$
J_\delta(t)=\frac1\delta\int_0^\delta\frac{\mathbf1_{t+z>0}}{\sqrt{t+z}}\,dz.
$
其平方在端点附近的积分为 $O(\log(2+\lambda/\delta))$，而 $(w')^2ds\ll\sqrt{T_*}\,dw$。在 $y>2\lambda$ 处先相减再求导，奇异部分由 $|w'|\lambda(y^{-3/2}+K/y)$ 控制，平方积分为 $O(\sqrt{T_*}(1+K^2\lambda))$。截断和相位的正则项也可吸收，因为 $K^2\sqrt\lambda=o(1)$。这两个 $L^2$ 界必须保留同一个 $T_*$。在周期 $L$ 上按频率分段作 Cauchy–Schwarz，得到
$
\|\widehat F\|_{\ell^1}
\ll L^{-1/2}\|F\|_2+(\|F\|_2\|F'\|_2)^{1/2}
\ll\sqrt{\lambda\log X}.
$

完成时，固定 $b,c_0,e_0\bmod L$，写 $c=c_0+Lt$。原行列式给出 $bt\equiv(ae_0-n-bc_0)/L\bmod a$。分解 $a=A_1a_L$，其中 $a_L$ 保留 $a$ 与 $L$ 共有的全部素数幂。在 $A_1$ 上有 $t\equiv-L^{-1}(n\bar b+c_0)$，所以完成仍使用原逆元系数 $h'n$。Weil–Estermann 界及 $a_L$ 上的平凡界给出 $X^\epsilon\sqrt{aa_L}\sqrt{(h',A_1)}$，至多两个 $b$ 区间的完成只添对数。每个 $a,d$ 至多有 $L^2$ 个兼容三元组。再用
$
\frac1L\sum_{\substack{0<|h'|\le LK/2\\4\mid h'}}\sqrt{(h',A_1)}
\ll_\epsilon K A_1^\epsilon,\qquad
\sum_{a\ll\sqrt X}\sqrt{aa_L}\ll_\epsilon X^{3/4}L^\epsilon
$
并保留原系数 $\rho(d)y_0(d)$，得到
$
O_\epsilon\!\left(X^{3/4+\epsilon}D^3K\sqrt{H/X}\right)
=O_\epsilon(X^{3881/6000+\epsilon}).
$
目标 $HX^{-1/60}$ 的指数为 $3900/6000$，余量为 $19/6000$。 [原完成](https://github.com/Samsen879/a303656/blob/7838a933205c73f21d8853bb03fba8d3d2b1842c/analysis/r6_q4_native_signed_dyadic_start_average/README.md) · [原 Brun 权](https://github.com/Samsen879/a303656/pull/2276) · [Estermann](https://www.cambridge.org/core/journals/mathematika/article/abs/on-kloostermans-sum/DED1120FD0994F590EA6E980D07D0F43)

恢复时，每个截面系数的改变量至多 $O(\sqrt\delta)=O(X^{-9/2})$，因为每个半径的改变量都如此。每个原余类的频数乘 Poisson 归一化为 $O(K)$，行与原余类总数为 $O(XD^2)$。这给出 $O(XD^2KX^{-9/2})$，强于所要求的 $O(XD^2KX^{-4})$。恢复的是原端点的有限傅里叶投影。原半开计数的端点原子另计，遇等号时下端为 $-1/2$，上端为 $+1/2$。 [#2409 端点公式](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/row_remainder_proof.md)

### 可复验的数值对照

取 $X=46656,\ H=1296,\ Z=22321$。此时 $\lfloor D\rfloor=1$，原投影正频率恰为 $1\le h\le133$。我枚举了全部带内原始行，同一行分别走原周期和完成格。精确比较的是指数的**整数多重集**。原路取 $R=ac+be\bmod216q$。完成路枚举 $ae_0-bc_0\equiv24/g\bmod864$ 的余类，施加原奇偶和模 216 门槛，再用上面的 $bt$ 同余重建。每一行的完成格结果恰是把每个原 $R$ 替成 $R+216qj,\ j=0,1,2,3$。

| 原相位 | 有门槛余类的 $(a,b,g)$ 数 | 原余类数 | 完成格余类数 | 带符号贡献，两路浮点值一致 |
|---|---:|---:|---:|---:|
| 73 | 1218 | 3956 | 15824 | $53.20030632254739$ |
| 181 | 1218 | 3956 | 15824 | $-15.742293837560588$ |

逐行复算带符号值时，令 $S_Y=\sqrt{[q(4Y+48-g^2q)-n^2]_+}/q$。每个 $R,h>0$ 的项为
$
\frac{8}{\pi h}
\bigl[\sin(2\pi h S_{Z+H}/216)-\sin(2\pi h S_Z/216)\bigr]
\cos(2\pi hR/(216q)),
$
其中 $8$ 已含四个高斯单位。

另取真实整数行 $(a,b,g,q,m)=(31,-28,4,1745,22321)$ 和 $(33,-31,1,2050,45541)$。以 $c_*=-n b^{-1}\bmod a$ 为代表，$d=1$ 的原参数 $t\bmod216$ 分别是 $\{5,45\}$ 和 $\{8,14,32,62,80,86,104,134,152,158,176,206\}$。两行在 $(m-H,m]$ 与 $(m,m+H]$ 的字面计数分别是 $1,0$，对称计数均为 $1/2$，所以原子归属可直接复算。作为单独的 $d=5$ 算术对照，两行的共享奇素数幂模数分别为 $25,125$，原余类数为 $4,24$，完成格为 $16,96$。完成模数分解分别为 $(A_1,a_L)=(31,1),(11,3)$，我逐指数核对了两种 CRT 分支。这个 $d=5$ 对照在该小 $X$ 的 Brun 截止之外。

复验覆盖的是指定 $q$ 带内这一段非零频率。其余双高频率的逐起点控制和完整 Boolean 下界仍未解决。
