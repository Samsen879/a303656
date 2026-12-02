**稀疏多项式的 \(12/5\) 常数可降到最大真实阶 \(m\ge64000\)。** 在 \(m\ge39304\) 时，同一证明给出 \(601/250\)。用后一常数和实际联合阶的计数容量，完整整窗复验通过了 **\(L=1/65536\)**。

依冻结的物理输入，对每个实数 \(X\ge2^{2^{34}}\)，A303656 异常在 \((X,2X]\) 内的比例，以 \(\lfloor2X\rfloor-\lfloor X\rfloor\) 为分母，严格低于：

| 矩输入 | 上界 |
|---|---:|
| 安全 \(K_{42}<2/3\) | **15980.622865971853 ppm** |
| 物理 \(K_{42}<277/1000\) | **15973.367278804984 ppm** |

这个起点的 \(\log X\) 是 \(1/1024\) 候选的 \(1/64\)，cap 较松。此前候选的数值及根独立审计状态单列。

### 保留次数中的减项

设 \(a,b\) 为两个实际子群的阶，\(m=\max(a,b)\)，\(h=\operatorname{lcm}(a,b)\)，\(z=(mh)^{1/3}\)。沿用原辅助多项式的 \(A=\lfloor\alpha z\rfloor,\ M=\lfloor\beta z\rfloor,\ B=\lfloor h/A\rfloor\)，其中 \(\alpha=4/5,\ \beta=8/5\)。关键是保留
\[
 D_0=A-1+m(B-1)<\frac{z^3}{A}+\alpha z-\boldsymbol m .
\]
设 \(m\ge k^3\) 且 \(v=z/h\)。则 \(z\ge k^2,\ v\le1/k\)，并且 \(m/z^2=v\)。归一化次数界中的最后两项可合并为
\[
 \frac{\alpha+\beta/2}{1-\alpha v}-\frac{v}{\beta}.
\]
它在 \(0\le v\le1/k\) 上递增。令 \(\alpha_-=\alpha-1/k^2,\ \beta_-=\beta-1/k^2\)，总次数上界除以 \(Mz\) 后至多为
\[
 \frac1{\alpha_-\beta_-}
 +\frac{\alpha}{\beta_-k^2}
 +\frac{\alpha+\beta/2}{1-\alpha/k}
 -\frac1{k\beta}.
\]
在 \(k=40\) 时，这个有理式严格小于 \(12/5\)；在 \(k=34\) 时严格小于 \(601/250\)。两个端点都满足 \(D_0<(4/3)z^2\)。所以在 \(4(mh)^2\le p^3\) 的分支上，原稀疏块仍有不同的模 \(p\) 指数，导数重数证明照常成立。互补分支仍由 Jacobi 界支付 \(3/p\)。 [原稀疏多项式及互补分支](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/README.md)

### 实际联合阶支付非对角尾

新点取 \(Z=19\cdot2^{28},\ H_3=40000,\ H_5=10000\)。完整 \(L_3(H_3)\) 使未保留素数的实际 \(a>40000\)。固定同一碰撞中的实际素数地址及三个完整指数，伴侣权仍是 \(\gcd(a,\operatorname{ord}_d3)/\operatorname{ord}_d3\)。层和界
\[
 C(a)<\frac{891}{3700}(\log a+3)
\]
在这里成立。包含整数的对数至多 \(2aj^2\)，因为 \(\log P_0<21055\) 且 \(a\ge40000\)；其双对数大于 \(\log a>10\)。按 \(1/[j(j+1)]\) 求和后即可使用上式。保留高幂的旧 \(I_{P_0}(H_3)\) 只需 \(H_3\ge35801\)，而 3 轴容量 \(\log L_3(t)<.34t^2\) 在 \(t\ge40000\) 重新核验。**本条新证明链的这些用途均不再需要 \(H_3\ge10^6\)**。旧五核路线的原门限没有改动。 [伴侣和及其适用域](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/sources/COFACTOR_SELF_CONTAINED.md) · [保留高幂全尾](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/sources/FULL_LCM_POWER_TAIL.md)

对角支路按 \(a\) 的容量求和。非对角支路保留真实 \(h\)，用
\[
 C(a)(mh)^{-2/3}\le
 \frac{891}{3700}\frac{\log H_3+3}{H_3^{2/3}h^{2/3}} .
\]
这里用到 \((\log a+3)a^{-2/3}\) 递减。联合阶容量可独立用整数矩形证明。对 \(t\ge40000\)，取 \(r=\lceil(5/2)\sqrt t\rceil,\ s=\lceil(6/5)\sqrt t\rceil,\ N=rs\)。若 \(h(p)\le t\)，矩形 \(\{3^i5^j:0\le i<r,\ 0\le j<s\}\) 的 Vandermonde 至少给该素数 \(N(N-t)/(2t)\) 次。对数上界用两坐标最大值的均值，分别小于 \(2r/3\) 和 \(2s/3\)。由于 \(N\ge3t\)，得到
\[
 \sum_{h(p)\le t}\log p
 <t(r\log3+s\log5)<4.7t^{3/2}.
\]
把这条容量送入原 \(1/(p-1)\) 装填界，再对下降核做 Abel 求和。前 32 个二进组用定向对数，剩余用直线包络与几何尾。两支路都对真实累计量求和，共享阶无需独立假设。

### 整窗复验与下一条界限

完整 \(Q=\operatorname{lcm}(q_Z,L_3(40000),L_5(10000))\) 和原 \(Q_I\) 都保留。这里只需模 \(4\) 的显式素数计数；BMOR 表中的 \(x_\theta(4)=4800162889\)、\(c_\theta(4)=0.0004822\) 允许这个 \(Z\)。晶格余量严格大于 \(265229399\)，\(v_5(Q)=13,\ v_{17}(Q)=7\)。签名终点为 \(2^{32}\)，终点至 \(Z\) 的实际惰性段和两库新增惰性素数均付清。每个整数标签 \(\sigma\) 保留 \(X-\sigma,2X-\sigma\) 两端点及原重数，楼层差恰等于原整数分母。 [BMOR 模 \(4\) 表与第 1.7 推论](https://arxiv.org/pdf/1802.00085#page=5)

| 复验行 | 精确值 |
|---|---:|
| 对角 / 联合阶非对角，向上取整，\(10^{-24}\) | 689675430286101 / 115272177363481742 |
| 保留高幂 / \(3/p\)，向上取整，\(10^{-24}\) | 446761872109108 / 294101865668046 |
| 全尾实际付款，\(10^{-24}\) | 116702716531544997 |
| \(2^{28}\) 低段扫描，安全 / 物理，\(10^{-18}\) | 12730858853249 / 8206955981931 |
| 一次取整总付款，安全 / 物理，\(10^{-18}\) | 15756421280965443 / 15749165693798574 |

若继续使用 \(Z\ge4800162889\) 和完整 \(q_Z\)，则 \(L\le1/131072\) 时，**实际晶格条件已失败**。因为 \(\log Q\ge\theta(Z)>.9999Z\)，而下一二进起点只有 \(\tfrac12\log X=2^{32}\log2\)。这是这组 AP 输入及完整 \(q_Z\) 下的障碍，继续缩小 \(H_3\) 也付不了。



## Reproduction and domain audit

Run `python3 -B replay_low_order.py /path/to/analysis/research-index` against the [pinned Wave 314 tree](https://github.com/Samsen879/a303656/tree/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index). The two rational sparse-order gates are independent of the physical scanner. The original size bound D0 retains the strictly helpful -m term.

For the Euler factors and packing at Z, the explicit [BMOR Theorem 1.2 modulus-four row](https://arxiv.org/pdf/1802.00085#page=5) applies at 4,800,162,889, with coefficient 0.0004822 < 1/2000 < 1/840, so the older general 8e9 threshold is unnecessary. Below Z in the signed terminal, the full interval starts at 2^32 > 10^6: apply the separate 0.024 theta coefficient from [Corollary 1.7](https://arxiv.org/pdf/1802.00085#page=7), giving exactly the endpoint and integral error factors in the script. This is not a pointwise result; [#2502](https://github.com/Samsen879/a303656/pull/2502) and later certificates remain much tighter on their own ranges.
