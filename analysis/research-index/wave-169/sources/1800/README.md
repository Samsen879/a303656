**绕开了“差值必须是两平方”的限制。** 直接给两个真实剩余同时构造平方和表示，可在原 \(f=g=1\) 矩形的正比例大间距子域上，得到每对标签至少
\[
\gg_{A,\theta}\frac{|I|}{(\log X)^{3A+35}}
\]
个真实双 \(\kappa\) 命中。所选子域甚至可以要求 \(v_3(t-s)=3\)，因此完全在上一轮差值平方表示架构之外。这是对数幂损失的下界，尚未达到局部扣量的 \( |I|/\log X\) 尺度。

## 保留实际短窗的下界

令 \(L=\log X\)，\(I\subset[X/2,X]\) 的长度为 \(Y\ge X/L^A\)。固定 \(0<\theta<1\)。考察原核心标签对 \(s<t\le X/4\)，满足
\[
h=t-s\le X^\theta,\qquad 864\mid h,\qquad
r-s\equiv1+y_r^2\pmod{216},
\quad y_{71}=54,\quad y_{179}=0.
\]
令 \(H=h/4\)。取两份表示
\[
n-s=(x+\ell)^2+(y+j)^2,\qquad
n-t=(x-\ell)^2+(y-j)^2.
\]
它们的差恰由线性方程 \(\ell x+jy=H\) 指定。取
\[
(\ell,j,x,y)\equiv(1,0,0,y_r)\pmod{216}.
\]
由于 \(216\mid H\)，线性式与这些条件相容。构造出的目标属于实际切片 \(n\equiv r\bmod216\)，且两侧剩余是与 \(3\) 互素的奇数。

取 \(R=\sqrt X\)、\(P=R/L^{A+9}\)，枚举 \(P\le\ell,j\le2P\) 中满足指定相位且 \((\ell,j)=1\) 的方向。Möbius 计数给出 \(\gg P^2\) 个方向。每个方向上的整数解是一条步向量为 \(216(j,-\ell)\) 的格线。平移后的平方和向量 \((x+\ell,y+j)\) 所在直线距原点
\[
\frac{H}{\sqrt{\ell^2+j^2}}+\sqrt{\ell^2+j^2}=o(R).
\]
因此在向外半线上，**直接用原窗口两个端点**切出的实际格点参数区间长度为
\[
N_{\ell,j}\asymp \frac{Y}{RP}.
\]
此处没有先用完整周期替代窗口。

### 在方向上平均筛误差

设 \(S=\ell^2+j^2\)。惯性素数若同时整除 \(x\pm\ell,y\pm j\)，必整除 \(H\pm S\)。对原始方向，惯性素数不能整除 \(S\)，故一个素数至多出现在一个符号的拒绝表中。每个 \(p\ge7\) 又至多禁掉一个格线参数余数。精确容斥给出每条线的保留数
\[
N_{\ell,j}\prod_{p\ {\rm 禁读}}(1-1/p)
+O\!\left(2^{\omega(|H^2-S^2|)}\right).
\]
保留点上的两个真实剩余都无惯性素因子。主乘积统一 \(\gg1/L\)。

这里可以支付**平均误差**，无需逐方向使用最坏除数界。因为 \(H=o(P^2)\)、\(S\asymp P^2\)，
\[
\sum_{\ell,j}2^{\omega(|H^2-S^2|)}
\ll \sum_{S\asymp P^2}\tau(S)\tau(S-H)\tau(S+H)
\ll P^2L^7.
\]
第一步用了 \(r_2(S)\le4\tau(S)\)。第二步用 Hölder 和 \(\tau^3\le d_8\)。主项每方向至少为 \(N_{\ell,j}/L\gg L^8\)，所以总计得到
\[
\gg P^2\frac{Y}{RP L}=\frac{Y}{L^{A+10}}
\]
份通过的**真实有序表示**。

一个目标的表示重数 \(M_n\) 至多为 \(r_2(n-s)r_2(n-t)\)。由 Cauchy–Schwarz 和 \(\tau^4\le d_{16}\)，
\[
\sum_{n\in I}M_n^2\ll XL^{15}.
\]
再次用 Cauchy–Schwarz 去掉表示重数，便有
\[
\#\{n\in I_r:\kappa(n-s)\kappa(n-t)=1\}
\gg \frac{Y^2}{XL^{2A+35}}
\ge \frac{Y}{L^{3A+35}}.
\]
所用除数矩不等式可逐素数核对：把 \(k\) 个介于 \(0\) 与 \(a\) 的整数编码为沿 \(1,\ldots,a\) 出现的 \(2^k\) 类成员模式次数，得到 \((a+1)^k\le d_{2^k}(p^a)\)。

## 原标签矩形中的正比例子域

两侧取 \(c,c'\equiv0\bmod8\)，取 \(d\equiv8\bmod216\)、\(d'\equiv80\bmod216\)。让 \(c'\log3/L\) 落在比 \(c\log3/L\) 更高的固定区间，且两侧 \(5\) 幂的指数高度更低。例如可取 \(c\) 高度在 \([\theta/4,\theta/3]\)，\(c'\) 在 \([\theta/2,2\theta/3]\)，两侧 \(d\) 高度在 \([\theta/12,\theta/6]\)。这些条件给出 \(\Theta(L^4)\) 个带重数的大间距对，并满足上述模 \(864\) 和原目标相容条件。

同时 \(v_3(d'-d)=2\)，由 LTE 得 \(v_3(h)=3\)。所以这些差值都不是两平方，两个指数轴也都在真实变化。定理逐对成立，因而给出整个矩形上的无条件正贡献下界 \(\gg YL^{4-(3A+35)}\)。


## Reproduce

Run `python3 -I -B verify.py`. Modular checks independently verify the positive-fraction phase conditions, then actual integer line controls show true inert-free pairs at an odd 3-adic gap on both slices. The finite illustrated line uses a separate admissible residue, not the asymptotic construction's primitive-direction count. Whole-grid signed remainder and zero rate still unresolved. Dependencies: #1787, #1789, #1793, #1796.
