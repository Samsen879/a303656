# Complete the actual smooth frequency band via the full determinant modulus

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. A separate independent proof verified both turning and bulk and corrected the radius/depth distinction. Run `node replay.js` for exact full-modulus, pole, and shared-prime-power controls. This pays one smooth band for each phase and every start within the stated q range, not the rest of the tail or the full Boolean count.

**全模 $aL$ 完成通过复验，$D^{3/2+\epsilon}$ 成立。** 若 $R_0=X^{-1/125}$ 指归一化半径，候选分界处的主体区预算是 $O_\epsilon(HX^{3/4000+\epsilon})$，没有幂次节省。转折侧可以覆盖这一分界以下的全部深度。把分界半径移到 $X^{-13/6000}$ 后，同一个 $K=X^{3/20}$、$v=X^{1/2000}$ 的平滑带可以完整拼合，得到逐起点
$
O_\epsilon(HX^{-13/6000+\epsilon}),
$
例如 $O(HX^{-1/500})$。这保留原 $q$ 带和两个模 216 相位，适用于固定紧支撑、远离零的光滑偶乘子。它没有达到上一轮的 $O(HX^{-1/200})$ 目标。复验全程只读。 [#2409 原余项](https://github.com/Samsen879/a303656/pull/2409) · [#2415 原完成](https://github.com/Samsen879/a303656/pull/2415)

### 全模完成与共享素数幂

固定 $a,g,d$，令 $n=24/g$、$L=864d$。在 $b,c\bmod aL$ 上先要求 $(a,b)=1$ 和 $a\mid n+bc$，再用 $e=(n+bc)/a\bmod L$ 施加原门槛。若 $p^j\Vert a$、$p^\ell\Vert L$，则 $e\bmod p^\ell$ 由 $b,c\bmod p^{j+\ell}$ 决定。特别是 $p\mid(a,d)$ 时必须保留 $p^{j+1}$。CRT 对两个加性频率只乘以局部单位，保持它们的整除条件。

对 $p\mid d,\ p\nmid a$，四条原直线 $e-ic=\sigma g(a+ib)$、$i^2=-1,\ \sigma=\pm1$ 给出
$
c=\sigma iag-\frac{in}{a+ib}.
$
极点 $a+ib=0$ 会要求 $n=0\bmod p$，因此该分支无点。两种 $\sigma$ 对应不同的原高度，不能重合。同一 $\sigma$ 的两条斜率恰在 $n=\sigma g(a^2+b^2)$ 时重合，须各扣一次。每个符号至多两处。代换 $z=a+ib$ 后，四个分支都是逆元参数为 $h'n$ 乘单位的 Kloosterman 和，扣重只添 $O(1)$。这里 $h'=4h$，物理频率始终是 $\xi=h/(108d)$。在指定支撑内，原有效导子满足 $c_\tau(h)\gg X/(DK)\gg H$。 [原物理频率与导子](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/ROOT_AUDIT.md) · [Estermann](https://www.cambridge.org/core/journals/mathematika/article/abs/on-kloostermans-sum/DED1120FD0994F590EA6E980D07D0F43)

共享 $p\mid(a,d)$ 上，固定单位 $b\bmod p^{j+1}$，至多四个 $e\bmod p$ 合法，每个确定一个 $c\bmod p^{j+1}$。因此局部平凡界为 $4p^{j+1}$，相对于平方根界的损失为 $O(p^{(j+1)/2})$。对 $a$ 平均时，每个 $p\mid d$ 的局部损失由
$
1+\sum_{j\ge1}\frac{p^{(j+1)/2}}{p^j}=O(1)
$
控制，乘积可吸收到 $d^\epsilon$。模 864 的固定部分也保留原素数幂。再用除数展开平均频率的最大公因子因子，留下的是 $\sum_{d\le D}|\rho(d)y_0(d)|\sqrt d\ll D^{3/2}$。这一步使用实际 Brun 支撑及原系数。 [原 Brun 权](https://github.com/Samsen879/a303656/pull/2276)

### 两侧实际支付的范围

设 $M=(g^2q+n^2/q-48)/4$，归一化深度为 $(Z+H-M)_+/X$，其平方根记为 $R$。在主体区，先把原双端点差写为高度积分。半径 $\asymp R$ 的一层，高度导数权在 $s=b/a$ 上的幅度为 $O(R^{-1})$，导数界为 $O(SR^{-3}(1+KR))$，支撑长度为 $O(R^2/S)$，其中 $S$ 是该层的角向尺度。$L^2$ 插值给 Fourier $\ell^1$ 界 $O(R^{-1}\sqrt{1+KR})$。完整的 $aL$ 完成于是给出半径 $R\ge R_0$ 的预算
$
O_\epsilon\!\left(
HX^{-1/4+\epsilon}D^{3/2}K R_0^{-1}\sqrt{1+KR_0}
\right).
$
在 $R_0=X^{-r}$、$KR_0\gg1$ 时，相对 $H$ 的指数是 $-13/4000+r/2+\epsilon$。代入 $r=1/125$ 得 $+3/4000+\epsilon$。若候选的 $X^{-1/125}$ 指的是**归一化深度**，则半径指数为 $1/250$，主体区已有 $1/800$ 的幂次余量。

转折侧有一项可补上上一轮未用的节省。对 $K^{-1}\lesssim R\le R_0$，两个端点半径可比，而且 $K(F_+-F_-)\ll HK/(XR)\ll1$。Poisson 先重合成全部原 Brun 除子，再用同一个原核在两个半径之间的差。由均值积分，两个端点的 Schwartz 衰减共同乘上 $O(HK/(XR))$。短底行计数取 $B\asymp\sqrt X R$、$W\asymp XR/K$，故每层耗费
$
O_\epsilon\!\left(X^\epsilon H\bigl(R+X^{-1/60}R^{1/3}\bigr)\right).
$
在 $R\lesssim K^{-1}$ 时，直接用 $B\asymp\sqrt X/K,\ W\asymp X/K^2$，得到 $O_\epsilon(X^{19/30+\epsilon})$。这些估计包含两个端点的物理尾部。切分只施加于原行，保持同一个原窗口，原半端点原子另计。因而转折侧在 $R_0=X^{-r}$ 给出 $O_\epsilon(HX^{-r+\epsilon})$；令 $r=13/6000$ 即与主体区平衡。

### 精确有限对照

取 $a=25,\ g=4,\ d=5$，即 $L=4320,\ aL=108000=864\cdot125$。我分别用原行列式先解 $c\bmod25$ 后提升，以及直接在 $864$ 和 $125$ 两侧枚举后做 CRT，逐对比较了全模的 $(b,c)$ 集合。两个原相位各有 6912 个模 864 对、300 个共享模 125 对，合成后各有 **2,073,600** 对，两路完全一致。

共享模数不可降为 25。取 $b=1$，$c=119,44$ 模 25 同余，对应 $e=5,2$。前者通过原 $5\mid m(m+24)$ 门槛，后者失败。另在互素分量 $p=13$ 上，四个有理分支去掉极点后产生 48 项，精确扣去重复的 $(b,c)=(2,8),(11,5)$ 后，与原门槛直接枚举的 46 项完全一致。整个结果只支付上述平滑投影，未解决其余频率或完整 Boolean 下界。
