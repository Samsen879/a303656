# A physical shared-square stationary sieve (fixed d=65)

This draft records only the exact identity, local vanishing, and actual finite controls. It does not bound the unrestricted two-full-width signed sum, does not address the whole Boolean statistic, and makes no conjecture-level claim. The soft/hard tail scale discussed in the research turn is intentionally not claimed here.

Run `sha256sum -c SHA256SUMS`, then `python3 -I -B check_shared_square.py` in this directory. The three point-source scripts are included, preserving the original two physical endpoints, modulus 216 phases and the d=65 Brun condition. The checker is independent of the unspecified mid-shift aggregate bound.

固定 \(d=65\) 的双全宽硬块有一个新的精确筛。**两侧原留数共享平方素因子时，小行列式把联合完成化成两个分离的极点，可以整格消去部分硬边近碰撞。** 原两相位上都找到了距硬边 \(O(1/[x,y])\) 的保留与消失对照，使用实际扭转 \(53/77\)。双全宽和仍有一段带符号相关待估，下面给出它的范围。

### 联合完成与双极点筛

固定原物理行 \(j\) 和原 \(h'\)。两侧原留数为 \(x,y\)，令 \(\Lambda=[x,y]\)。设
\[
 f_{i,x}(s)=\mathbf1_{(x,m_{i,s})=1}\,e_x(4h'\overline{M m_{i,s}}),
 \qquad e_b(z)=e^{2\pi iz/b}.
\]
以 \(c_{i,x}(\nu)=x^{-1}\sum_{r\bmod x}f_{i,x}(j+r)e_x(-\nu r)\) 表示伴随系数。对**每一个**差频 \(\kappa/\Lambda\)，有带符号恒等式
\[
 \sum_{\nu/x-\mu/y=\kappa/\Lambda\bmod1}
 c_{+,x}(\nu)\overline{c_{-,y}(\mu)}
 =
 \frac1\Lambda\sum_{r\bmod\Lambda}
 f_{+,x}(j+r)\overline{f_{-,y}(j+r)}e_\Lambda(-\kappa r).
 \tag{1}
\]
证明只需对差频纤维的 \((x,y)\) 个成员求和。正交迫使两侧移位在模 \((x,y)\) 下相同，CRT 随即给出一个 \(r\bmod\Lambda\)。因此硬区间仍逐格选择 \(\kappa/\Lambda+\tau/M\)，共享门槛、原 \(h'\)、物理 \(q_j\) 和双端点因子都可留在外层。

设奇素数 \(\rho\) 在 \(x,y\) 中的指数同为 \(e\ge2\)，写 \(x=\rho^e x_0,\ y=\rho^e y_0\)。假定 \(\rho\) 与 \(2h'MV_+V_-\alpha_+\alpha_-\Delta\) 互素，其中
\[
 \Delta=\alpha_-m_{+,s}-\alpha_+m_{-,s}=2p/D .
\]
在模 \(\rho^e\) 的局部因子，取 \(z=\alpha_+m_{-,j+r}\)。两极点在 \(0,-\Delta\)，指数形如
\[
 \frac{A}{z+\Delta}-\frac{B}{z}-cz+\mathrm{const},\qquad
 \frac AB\equiv\frac{\alpha_-y_0}{\alpha_+x_0}\pmod\rho ,
\]
且 \(c\bmod\rho\) 是 \(\kappa\bmod\rho\) 的单位倍数。按 \(z\mapsto z+\rho^{e-1}t\) 求和，局部因子在下式没有合法根时**精确为零**：
\[
 B(z+\Delta)^2-Az^2-cz^2(z+\Delta)^2=0\bmod\rho,\qquad z\ne0,-\Delta .
\]
每个这样的共享素数至少排除两个 \(\kappa\bmod\rho\) 类，因为导数映射只有 \(\rho-2\) 个输入。特别地，当 \(\rho\mid\kappa\) 且 \(A/B\) 为非平方时整格消失；当 \(e=2\) 且 \(A/B\) 是异于 \(1\) 的平方时，该局部因子非零。多个共享素数的筛选用 CRT 直接相乘。

大分母截断下使用这个筛有一个必要范围条件：该差频纤维的**所有**成员都须通过截断。例如两侧各有一个对侧没有的素数幂 \(>X^{1/5}\)，且其素数与 \(\kappa\) 互素，就自动满足。只通过部分纤维的格子仍保留原逐项选择。

### 原样本与未支付项

原 \(7^2,11^2\) 局部正根支在两相位都给出扭转 \(53/77\)。取实际宽度尺度的硬边 \(\beta=1/\lfloor X^{1/40}\rfloor\)。表中 \(\rho\) 是共享平方素因子，\(r,s\) 是两侧独有的素数，取原留数 \(x=\rho^2r^{2a},\,y=\rho^2s^{2b}\asymp\sqrt X\)。

| 原相位 | 保留 \((\rho,r,s)\) | 消失 \((\rho,r,s)\) |
|---|---|---|
| \(73\) | \((17,19,23)\) | \((53,17,19)\) |
| \(181\) | \((23,19,31)\) | \((53,19,23)\) |

每组在 \(\beta\) 两边各有一个实际差频，距离至多 \(\rho rs/\Lambda\)。独有素数幂上的驻点按 CRT 选成两个简单根，偶指数的局部完成非零。表中的消失来自共享平方因子，保留组的联合系数非零。回放使用原硬 \(q\) 前缀及原上下端点；这里认证的是单格复系数，整个前缀里的带符号叠加仍需估计。

