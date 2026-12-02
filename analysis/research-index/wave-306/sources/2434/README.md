# A finite-grid obstruction to the term-by-term Weil proof budget

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Run `python3 -I -B replay.py` for both native phase controls, the exact local gate product, and the literal large-height lift. The obstruction concerns the proposed proof budget only, not the actual absolute or signed short-window remainder.

**复验通过。** 在 $K=X^{1/5}$、归一化深度 $\asymp X^{-1/20}$ 的宽层上，固定原除子 $d=65$，双端点相减后的角向 Fourier $\ell^1$ 下界确实保留在原有限完成格上。逐频率代入 Weil 上界再取绝对值，这笔预算至少为 $\gg HX^{1/16}$。它没有给出实际 Kloosterman 加权绝对和的下界，也没有给出物理带符号和的下界。复验全程只读。 [原 Q4 频率与导子](https://github.com/Samsen879/a303656/pull/2409) · [原行完成](https://github.com/Samsen879/a303656/pull/2415)

### 有限格上的下界

取 $g=6$、$n=4$、$Z=9X/20$，以及 $\sqrt{X/26}\le a\le\sqrt{X/24}$ 的正角向扇区。令
$
q=a^2+b^2,\quad M=9q-12+4/q,\quad
R=X^{-1/40},\quad U_\pm=2\sqrt{(Z+H_\pm-M)/q},
$
其中 $H_-=0,\ H_+=H$。用固定光滑窗截取 $(Z-M)/(XR^2)\in(0.03,0.06)$。这里始终在原 $q$ 带内，且 $b/a\asymp1$。

写 $\nu=h'/L$、$L=56160$，原物理频率为 $\xi=2\nu=h/(108d)$，即 $h'=4h$。去掉光滑窗和模一的中心相位后，原角向权恰为
$
\frac{2\sin(\pi\nu(U_+-U_-))}{\pi\nu}\,
\cos(\pi\nu(U_++U_-)).
$
因为 $U_+-U_-=4H/[q(U_++U_-)]$，且 $K(U_+-U_-)\ll X^{-13/120}$，振幅在窗的内部为 $\asymp A$，其中 $A=H/(XR)$。写 $s=b/a$。在宽度 $\asymp R^2$ 的角区间内，余弦相位的二阶导数绝对值为 $\asymp K/R^3$，所以缩放到单位区间后的振荡量为 $P=KR=X^{7/40}$。

在有限的 $a$-点格上，支撑长度 $N\asymp aR^2$ 满足 $N\gg P$。对每个 DFT 频率加入的线性相位不会改变二阶导数。离散 van der Corput 界给出 $\|\widehat W_a\|_\infty\ll AR^2/\sqrt P$，同时以 $\cos^2$ 展开和 Parseval 得到 $\|\widehat W_a\|_2^2\gg A^2R^2$。因此
$
\|\widehat W_a\|_1\gg A\sqrt P=\frac HX\sqrt{\frac KR}.
$
固定原 $b\bmod L$ 的格也满足同一个论证，只把样本数改为 $N\asymp aR^2/L$。由于 $L$ 固定，仍有 $N\gg P$。 [离散二阶导数界](https://arxiv.org/pdf/1601.04493#page=1)

对全 $aL$ 完成还可作精确检查。把角向权在一个 $a$-点代表区间外置零，则
$
\widehat W_{aL}(L\ell)=L^{-1}\widehat W_a(\ell).
$
取 $a\equiv7\bmod L$、$h'=L\nu$ 且 $\nu$ 为整数。在这些频率上，原完成和按 CRT 恰为 $G_\alpha S_a(\ell,-4\nu)$，其中 $G_\alpha$ 是原模 $L$ 的门槛计数。两个相位均有 $G_\alpha=1{,}658{,}880>0$。因此下界所在的格没有被原相位或 $d=65$ 门槛消掉。对 $\asymp\sqrt X$ 个 $a$ 和 $\asymp K$ 个原频率，逐项使用平方根尺度的 Weil 上界，预算至少为
$
X^{3/4}K\,\frac HX\sqrt{\frac KR}=HX^{1/16}.
$
这层确属未付双高部分：原有效导子 $\gg X/K\gg H$，而物理端点宽度 $\asymp XR/K=X^{31/40}$，大于先前终端支付使用的宽度。 [原全模完成](https://github.com/Samsen879/a303656/pull/2415) · [Weil–Estermann 界](https://www.cambridge.org/core/journals/mathematika/article/abs/on-kloostermans-sum/DED1120FD0994F590EA6E980D07D0F43)

### 可移植的原算术对照

取 $(a,b,g)=(7,4,6)$，则 $q=65$，底行是 $(c,e)=(6+7t,4+4t)$。模原周期 $216d=14040$ 的全部合法参数为：

| 相位 | $t\bmod14040$ | 一个字面见证 $(c,e,m)$ |
|---|---|---|
| 73 | $230,446,4806,5846,7830,8870,13230,13446$ | $(1616,924,866881)$ |
| 181 | $810,1850,6210,6426,7250,7466,11826,12866$ | $(5676,3244,10685701)$ |

我用原行列式、奇偶和 $65\mid m(m+24)$ 逐项枚举，并核对模 $L$ 恰为四个提升。独立枚举模 $32,27,5,13$ 的局部对数，两相位均为 $64,36,15,48$，乘积正是上面的 $G_\alpha$。

这两个余类也通过了 **$d=65$ 已进入真实 Brun 支撑** 的整数提升。取 $a=L13^{1000}+7$、$X=25a^2$、$J=\lfloor X^{1/20}\rfloor$，设
$
V=(Z+12-9X/(200J))/9-a^2.
$
取不超过 $\sqrt V$ 的最大 $b\equiv4\bmod L$。精确整数检查确认 $(a,b)=1$、原 $q$ 带和上述深度门槛均成立。把表中 $(c_0,e_0)$ 按
$
c=c_0+L\left(\frac{ae_0-4-bc_0}{L}\bar b\bmod a\right),
\qquad e=(4+bc)/a
$
提升，两相位均保留原门槛。该对照验证的是余类活性。此时 $13\le v<17$，原 Brun 系数为 $\rho(65)y_0(65)=28/75$。 [原 Brun 构造](https://github.com/Samsen879/a303656/pull/2276)

**一个精确的待证关联**是对这一固定 $g=6,d=65$ 的光滑宽层，在每个原相位、每个原起点证明
$
\left|\frac{4\rho(65)y_0(65)}L
\sum_a\sum_{\substack{h'\ne0\\4\mid h'}}
\chi\!\left(\frac{2h'}{LK}\right)
\sum_{\ell\bmod aL}\widehat W_{a,h'}(\ell)\,
\mathfrak S_{\alpha,a}(\ell,h')\right|
=o(H/\log v).
$
这里 $\mathfrak S$ 是含原模 $216$、原奇偶和 $d=65$ 门槛的全模完成和，$W$ 保留原双端点差。这个关联估计会支付该固定除子切片；本次复验确定的是逐项 Weil 预算的限制。
