**\(L=2^{-20}\) 候选已重新全量重放。** 冻结 \(Z=2^{26}, H_3=165^2, H_5=100^2\) 后，对每个实数 \(X\ge2^{2^{30}}\)，候选证明给出
\[
\frac{\#(\mathcal E\cap(X,2X])}{\lfloor2X\rfloor-\lfloor X\rfloor}
<
\begin{cases}
184498461410617448/10^{18} & \text{安全矩},\\
184466343687978417/10^{18} & \text{物理矩}.
\end{cases}
\]
物理矩一列约为 \(18.4466\%\)。本包只覆盖这组标尺。

## 证明

**模数和 Euler 付款。** 固定完整
\[
Q=\operatorname{lcm}\bigl(q_Z,L_3(H_3),L_5(H_5)\bigr),\qquad
Q_I=216\prod_{\substack{p\mid Q\\p\ge7,\ p\equiv3\pmod4}}p.
\]
其中 \(q_Z=\operatorname{lcm}(1,\ldots,Z)\)，\(L_b(H)=\operatorname{lcm}_{j\le H}(b^j-1)\)。圆分恒等式给出两个库的完整对数预算 \(K_0=29658580089/100\)。新增惰性素数只读 \(4\nmid j\) 的指标，因为其模 \(p^\nu\) 阶的二进赋值至多一。这给出惰性预算 \(K_I=61788970301/250\)。

在 \(Z\le x<4800162889\) 用 BMOR 的模 \(4\) 系数 \(3/125\)，其后用 \(1/2000\)，均乘 \(x/\log x\)。令 \(z=\log Z,\ v=\log(4800162889)\)，两个类的平方 Euler 误差由
\[
U=2\left[\frac3{125}\left(\frac1z+\frac{3}{2z^2}\right)
 -\left(\frac3{125}-\frac1{2000}\right)\left(\frac1v+\frac1{2v^2}\right)\right]
\]
支付。以 \((1-U)^{-1}\) 控制指数后，底部三个界仍为 \(C_1^2<.602z,\ C_3^2<(4/3)z,\ W_0^2<7.60z\)。普通素数斜率在整个 \(x\ge Z\) 可取 \(1\pm\epsilon\)，\(\epsilon=27/10000\)。对类密度 \(d\)、斜率误差 \(e\)、新增对数容量 \(K\)，累计质量由 \(2eZ+\min(K,(d+e)(x-Z))\) 控制。积分给出普通、分裂、惰性三项 \(1/(p-1)\) 上包 \(0.0943,\ 0.0637,\ 0.0592\)。对于 \(\psi(Z)-\theta(Z)\)，平方、立方和余下 23 层的合计由 \(1.02 Z(2^{-13}+2^{-17}+23\cdot2^{-19})\) 支付。因此 \(\log q_Z<1.003Z\)。两标尺均验证 \(\frac12(693147/10^6)2^{30}-\log Q-230\log2>8234311\)。[BMOR 定理 1.2 和推论 1.7](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf) · [Rosser–Schoenfeld 定理 8–10](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)

**仅按 \(h\) 分桶的全尾。** 对未保留素数 \(p>Z\)，令 \(a,b\) 为两个实际阶，\(m=\max(a,b)\)，\(h=\operatorname{lcm}(a,b)\)。完整库给出 \(a>H_3,\ b>H_5\)。原稀疏多项式的取整式在 \(k=30\) 时小于 \(2407/1000\)，且最大稀疏指数仍小于 \((4/3)(mh)^{2/3}\)。原补集 Jacobi 界继续支付 \(3/p\)。于是使用
\[
\rho(p)\le (ab)^{-1}+\frac{2407}{1000}(mh)^{-2/3}+\frac3p .
\]

同一个碰撞投影到余因子 \(d\)，固定三个完整指数及第四个指数的模 \(a\) 相位，所得因子是 \(\gcd(a,k_d)/k_d\)，其中 \(k_d=\operatorname{ord}_d3\)。对整个余因子集合求和时，\(k_d/\gcd(a,k_d)\le j\) 的模数都整除由 \(P_0,3^a-1,\ldots,3^{ja}-1\) 生成的完整最小公倍数。其对数在 \(a\) 与 \(2aj^2\) 之间，后者用 \(\log P_0<21055\) 和 \(a\ge27225\) 验证。用旧 totient 界，并保留 \(P_0\) 的 Euler 除数 \(>37/5\)，再按 \(1/[j(j+1)]\) 求和，得到 \(C(a)<(891/3700)(\log a+3)\)。这里 \(\sum_{j\ge1}\log j/[j(j+1)]\le1\)。

因此对每个实际素数都有
\[
C(a)(mh)^{-2/3}
<
\frac{891}{3700}(\log H_3+3)H_3^{-2/3}h^{-2/3}.
\]
这一步在分桶前完成。仅对 \(h/H_3\) 作二进分桶。联合阶容量 \(\sum_{h(p)\le t}\log p<4.7t^{3/2}\) 在 \(t\ge27225\) 成立。原 Vandermonde 矩形用边长 \(\lceil5\sqrt t/2\rceil,\lceil6\sqrt t/5\rceil\)，取整误差由 \(\sqrt t\ge165\) 支付。将累计容量代入装填界后，Abel 权为 \((1-r)r^j\)，\(r=2^{-2/3}\)。前 32 桶用定向对数，余项用斜率 \(\frac32(1+\epsilon)\log2\) 的线性上包。对角项单独按实际 \(a\) 分桶，使用 \(\log L_3(t)<.34t^2\) 和 \((ab)^{-1}\le(H_5a)^{-1}\)。[原 \(h\)-Abel 证明与代码](https://github.com/Samsen879/a303656/pull/2509/files)

**低于 35801 的高幂伴侣。** 令 \(M=35801,\ A=297/250\)。旧伴侣定理仅在 \(s\ge M\) 使用
\[
F_{P_0}(s)<\frac{15}{37}(A\log s-1/2).
\]
由 \(F_{P_0}\) 单调，对 \(1\le H<M\) 直接分割
\[
I_{P_0}(H)=\int_H^M F_{P_0}(s)\frac{ds}{s^2}
          +\int_M^\infty F_{P_0}(s)\frac{ds}{s^2}
<
\frac{15}{37}\left(\frac{A\log M-1/2}{H}+\frac A M\right).
\]
取 \(H=27225\)。遗漏 \(p^\nu\) 的阶仍严格大于 \(H\)，因为完整 \(L_3(H)\) 已保留每个更短阶的整个素幂。\(53/(10\sqrt Z\log Z)\) 这一纯素幂计数因子只需要 \(\sqrt Z\ge7481\)，此处 \(\sqrt Z=8192\)。\(3/p\) 项另外用 \(J(3/p)\le3J(1/p)\) 及包含负左端项的 Abel 界 \(\sum_{p>Z}\log p/p^2<(1+3\epsilon)/Z\) 支付。四行覆盖完整混合余因子。全尾在最后一次向上取整，付款为 `1161265482257150324` 个 \(10^{-24}\) 单位。[旧伴侣定理及高幂计数证明](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-309/sources/updates/wave-292/sources)

**Signed 终点与实际 AP。** 原有符号分带最后的 \(j=52\) 给出 \(P=\lfloor\sqrt{2^{52}}\rfloor=Z\)。低段实扫支付了截至 \(P\) 的全部 13 行。余下投影差只支撑于含有某个 \(p>Z\) 的惰性导子，其加权质量分数为 \(1-\prod_{p>Z,\,p\mid Q_I}(1+1/p)^{-1}<.0592<47/500\)。这个分数同时适用于循环质量及原 \(v_3^2\) 瞬态权。模 \(5,17\) 的瞬态沿原独立付款行保留。实际深度 \(v_5(Q)=11,\ v_{17}(Q)=6\) 由 \(Z\) 的素幂夹界和第一遗漏幂上的实际阶验证。

加权 AP 模数是 \(680m_0\)，其中 \(m_0=216\prod_{7\le p\le35801,\ p\equiv3(4)}p\)。实算 \(2\cdot680m_0\) 恰有 25,820 位。原误差 \(10^{39}(2\cdot680m_0)^4t^{-2}X^{-1/8192}\) 中，\(t^{-1}<2^{11}\)，所以在该起点的二进指数至多 \(130+4\cdot25820+22-2^{17}<-220\)。两标尺的 `400` 指数余量均保持。固定模数下，光滑主项的唯一需重查的导数由 \((891/1850)(2-z)+(89/375)z<0\) 控制。其余前缀及粗尾上包随长度下降。每个实际整数标签 \(\sigma\) 保留原重数和 \(X-\sigma,2X-\sigma\) 两端，楼层差恒等于 \(\lfloor2X\rfloor-\lfloor X\rfloor\)。最终各加原冻结头 `224201585006408` 和两单位余量。[实际终段与整窗转移](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-309/README.md) · [加权 AP 接口](https://github.com/Samsen879/a303656/blob/36e9eb25979bcf8f21a801d6e47461c50898940a/analysis/research-index/wave-318/sources/antecedents/ORDER_FILTERED_WEIGHTED_INTERFACE.md)

## 完整驱动

保存为 `replay_L20.py`，运行 `python3 -B replay_L20.py /path/to/analysis/research-index`。本地镜像的参数目录是 `a303656-codex-audit/updates`，其中有 [Wave 314 底本](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-314/sources/2478/replay.py)。默认执行全部阶段。驱动的 SHA-256 为 `c6faad4ba07aff12b5ceef830da1b89fee2f88cb0dc936b2f4165b8acb56f482`。




## Root directed replay and scope

The independent root execution reproduced both final principal numerators, the 1,977,401-prime low scan, the tail, and physical guards. The signed terminal is the actual Z, not merely a prime-order cutoff; every prime power is kept in Q. In the high-power term the constant 53/10 is the prime-power counting bound having sqrt(Z)>=7481, while the companion integral alone is split at the older 35801 domain. All bounds are for the real half-line stated above with literal integer floors and both endpoints. The later-onset #2514 and #2509 give substantially tighter caps. No pointwise result is asserted.
