**非对称阶门方案在 \(L=1/1024\) 通过了完整整窗复验。** 固定 \(H_3=10^6\)，把 \(H_5\) 降到 \(40000\)，并重证未保留素数和保留高幂的全尾。在冻结物理输入下，对每个实数 \(X\ge 2^{2^{40}}\)，A303656 异常在 \((X,2X]\) 内的比例，以 \(\lfloor2X\rfloor-\lfloor X\rfloor\) 为分母，严格低于：

| 矩输入 | 上界 |
|---|---:|
| 安全 \(K_{42}<2/3\) | **1858.645341872414 ppm** |
| 物理 \(K_{42}<277/1000\) | **1857.925381913380 ppm** |

这是更早的起点，cap 明显较松。此前各点的较紧 cap 仍限于各自的起点。本轮走的是另一套真实窗设计，原双 \(10^6\) 库的共同质量必要条件仍保持原来的作用域。

### 只在 3 轴保留大阶门

设 \(p\nmid Q\)，令 \(a=\operatorname{ord}_p3,\ b=\operatorname{ord}_p5\)，\(m=\max(a,b)\)，\(h=\operatorname{lcm}(a,b)\)。原稀疏多项式的整数取整要求的是 **\(m\ge10^6\)**。它使用 \(m\le h\le m^2\) 与 \(z=(mh)^{1/3}\ge10^4\)。其中 \(A/h\le .008\)，归一化次数界由
\[
 \frac1{.7999\cdot1.5999}
 +\frac{.8}{1.5999\cdot10^4}
 +\frac{1.6}{.992}<\frac{12}{5}
\]
支付。互补区用 Jacobi 界给出 \(3/p\)。因此，只要 \(Q\) 保留完整的 \(L_3(10^6)\)，实际未保留素数就满足
\[
 \rho(p)\le \frac1{ab}+\frac{12/5}{(mh)^{2/3}}+\frac3p
 \le \frac1{aH_5}+\frac{12}{5a^{4/3}}+\frac3p.
\]
这里 \(H_5=40000\) 用于对角项，而全素幂进入条件仍由完整 \(L_3(H_3)\) 保证。旧五核积分有两轴门限，本轮用下面的新全尾替代它。 [最大阶版稀疏多项式证明](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/README.md) · [陪集与 Jacobi 归一化](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/sources/GLOBAL_ENERGY_AND_TAUBERIAN.md)

### 非对称全尾

对实际混合模数 \(p^\nu d\)，令 \(k=\operatorname{ord}_d3\)，\(f=\gcd(a,k)/k\)。在同一碰撞事件内先固定实际 \(p\) 地址及三个完整指数，最后一个 3 指数在 \(d\) 上仍有 \(1/f\) 个等权像。故 \(\rho(p^\nu d)\le f\rho(p)\)，同时有 \(\rho(p^\nu d)\le1/k\)。这样，前两项付 \(f\) 权，\(3/p\) 付 \(\min(3/p,1/k)\)。

对互素于原低素数集 \(P_0\) 的整个伴侣 \(d\)，有
\[
 \sum_{(d,P_0)=1}\frac{f}{d}
 <\frac{891}{3700}\left(\log a+\frac73\right).
\]
证明是按 \(j\ge k/\gcd(a,k)\) 用 \(1/[j(j+1)]\) 展开。该层伴侣整除 \(\operatorname{lcm}_{i\le j}(3^{ai}-1)\)。补入 \(P_0\) 后，包含整数的对数在 \(a\) 与 \(1.2aj^2\) 之间。对它应用显式 \(n/\varphi(n)\) 上界，再除去低素数 Euler 因子 \(>37/5\)。最后使用 \(\sum_{j\ge1}\log j/[j(j+1)]\le1\)，得到上式。所有伴侣都保留在这一正和内。 [显式除数和输入](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/sources/COFACTOR_SELF_CONTAINED.md)

素数端只用 3 轴容量。对 \(t\ge10^6\)，圆分和给出 \(\log L_3(t)<.34t^2\)。令 \(A_j=2^jH_3\)，在 \(a\in[A_j,A_{j+1})\) 上取递减核的左端值 \(g_j\)。到 \(A_{j+1}\) 为止的 \(1/(p-1)\) 累计容量有形如 \(B+Dj\) 的上界。对累计容量做 Abel 求和，付款是 \(Bg_0+D\sum_{j\ge1}g_j\)。这样每个素数只在实际累计和里入账一次，最后只剩两个几何级数。其余两项分别是 \(3/(2Z)\) 的完整 \(3/p\) 项，以及原 \(53/(10\sqrt Z\log Z)\,I_{P_0}(H_3)\) 的保留高幂项。 [完整保留高幂证明](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/sources/FULL_LCM_POWER_TAIL.md)

### 真实窗与付款

固定 \(Z=2^{35}\)，并保留
\[
 Q=\operatorname{lcm}(q_Z,L_3(10^6),L_5(40000))
\]
及原完整 \(Q_I\)。晶格余量严格大于 \(11\,827\,494\,180\)。普通、分裂、惰性 Euler 上包分别为 \(979/10000,623/10000,587/10000\)。实际保留深度为 \(v_5(Q)=15,\ v_{17}(Q)=8\)。有符号终点取 \(2^{35}=Z\)，终点之后的所有惰性支撑均已付。每个整数标签 \(\sigma\) 保留原重数和两个物理端点 \(X-\sigma,2X-\sigma\)，其楼层差等于原整数分母。

| 复验行 | 精确值 |
|---|---:|
| 未保留素数前两项，向上取整，\(10^{-24}\) | 18079954913690184 |
| 保留高幂全尾，向上取整，\(10^{-24}\) | 8170825797391 |
| 完整 \(3/p\) 项，向上取整，\(10^{-24}\) | 43655745685101 |
| 全尾实际付款，\(10^{-24}\) | 18131781485172677 |
| \(2^{28}\) 低段扫描，安全 / 物理，\(10^{-18}\) | 1104731257685 / 712150982707 |
| 总付款，只取整一次，安全 / 物理，\(10^{-18}\) | 1634443756866004 / 1633723796906970 |

本轮方案还有一个实际模数障碍。保持 \(H_3\ge10^6\) 时，任何 \(Q\) 都含 \(L_3(10^6)\)，其对数大于 \(331\cdot10^9\)。在 \(L\le1/2048\) 的起点，\(\frac12\log X\le2^{38}\log2<193\cdot10^9\)，故这一族的实际 \(Q<\sqrt X\) 已经失败，与两库交叠量无关。



## Replay and domain checks

Run `python3 -B replay_asymmetric.py /path/to/analysis/research-index` against the [pinned Wave 314 tree](https://github.com/Samsen879/a303656/tree/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index).

The [complete cofactor proof](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/sources/COFACTOR_SELF_CONTAINED.md) uses the negative lower Abel endpoint for the 1/p component. At the actual Z=2^35, the same proof applies since log Z>24 and
`(15/37)*(Z/(Z-1))*(297/250+(86/125)/24)*(10003/10000) < 1/2`.
The ordinary prime slopes here follow from BMOR modulus 4 and `2/(840*24)+5/Z < 1/10000`. Thus subadditivity charges the 3/p part only once, below 3/(2Z). The retained-higher-power proof requires H3>=35801 rather than a 5-axis floor; all mixed coefficients use the original complete cofactors, not independent prime models.

This is a density certificate, not a zero-exception or pointwise result. The later tighter [1/256 certificate](https://github.com/Samsen879/a303656/pull/2494) remains in force on its own real range.
