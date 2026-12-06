# Quadratic pullbacks for the H91 offset-9 norm problem

**得到 \(t+9\) 的二次有理下拉障碍，并构造了经过原 Pell 点的局部正控。** 若二次有理映射在 \(\mathbb P^1(\mathbb Q_{11})\) 上的像跨越两个模 \(11\) 剩余类，则下拉后不可能在 \(\mathbb Q(v)\) 中成为两平方和。特别地，**能命中原 Pell 轨且有有理极点的二次映射全部排除**，包括二次多项式和有有理有限极点的分式。另有一条带真正有限极点的映射，经过每个原 Pell 点，在 \(\mathbb Q_{11}(v)\) 中确实是范数，却在模 \(49\) 被精确否决为全局范数。

### 模 11 的精确判据

令 \(s=w/(y+1)\)、\(D=1-250s^2\)、\(N=4s(1+250s^2)\)。则
\[
F(s)=t(s)+9=\frac{F_{10}(s)F_{50}(s)}{D^8},
\qquad F_a(s)=aN^2+3D^4 .
\]
\(F_{10}\) 在模 \(11\) 的 \(\{\pm1,\pm3,\pm4,\pm5\}\) 上有八个单根，且这些点上 \(D F_{50}\ne0\)。Hensel 提升得到 \(F\) 在 \(\mathbb Q_{11}\) 中的八个单零点 \(\alpha\)。另一方面，\(F_{10}\) 在 \(\mathbb F_{49}\) 中无根且模 \(7\) 保持次数，故没有次数至多二的有理因子。二次映射的分支值次数至多二，因此这八个零点中没有一个是其分支值。

设 \(\phi(v)\in\mathbb Q(v)\) 的次数为二。把 \(\phi(v)=s\) 写成关于 \(v\) 的二元二次方程，记其判别式为 \(\Delta(s)\)。若 \(F(\phi(v))\) 在 \(\mathbb Q_{11}(v)\) 中是两平方和，则每个 \(\alpha\) 上方的纤维必须满足
\[
\Delta(\alpha)\in -\mathbb Q_{11}^{\times2}.
\]
理由是这些纤维非分支，所以拉回的零点仍为一阶。若其剩余域不含 \(i\)，两平方和在该处只能有偶赋值。二次纤维的剩余域含 \(i\)，恰好要求上述平方类。

用 \(11\) 的偶次幂归一化 \(\Delta\)，使系数最小赋值为 \(0\) 或 \(1\)。后者会在至少六个零点处给出奇赋值，故不可能。于是模 \(11\) 的二元二次式必须在这八个地址上都取非平方或零。非退化二次式最多在七个仿射地址做到这一点，线性式最多六个。因此归一化后必有
\[
\overline{\Delta}=c\ell^2,\qquad c\text{ 为非平方}.
\]
任何有 \(\mathbb Q_{11}\) 原像的 \(s\)，其判别式必须是平方或零。因此整个局部像只能约化到 \(\ell=0\) 这**一个**射影剩余类。

若像中含 \(s_0\in11\mathbb Z_{11}\)，这个条件进一步成为**充要条件**：\(\overline{\Delta}=c s^2\)，其中 \(c\) 非平方。充分性如下。八个零点均为单位，所以它们的纤维全在 \(\mathbb Q_{11}(i)\) 中分裂。\(F_{50}\) 模 \(11\) 分解为四个不同的不可约二次因子
\[
(s^2-3s-1)(s^2-s-5)(s^2+s-5)(s^2+3s-1),
\]
提升后也都在 \(\mathbb Q_{11}(i)\) 中分裂。因此拉回值是范数乘常数。任取一个正常的局部特殊值，因 \(\phi(v)\equiv0\pmod{11}\)，其值模 \(11\) 为 \(9\)，是平方单位，常数障碍也消失。

### 经过原轨，但仍有全局反证

对任意原整数 Pell 点，设 \(\sigma=w/(y+1)\)。原守卫给出 \(\sigma\in49\mathbb Z_7\cap121\mathbb Z_{11}\)。取
\[
\phi_\sigma(v)=\sigma+\frac{11v^2}{1+v^2}.
\]
它在 \(v=0\) **确实命中原点**，继承原点的 \(e=73\) 负证。它的判别式模 \(11\) 为 \(-4s^2\)，由上面的充要条件，\(F\circ\phi_\sigma\) 在 \(\mathbb Q_{11}(v)\) 中确实是范数。

这条映射也确实超出正则 Pell 自映射类。目标 Pell 无极点 \(s=\pm1/\sqrt{250}\) 各有两个不同的有限原像，四个原像不可能全落在源 Pell 参数的两个无穷点上，故拉回的 Pell 坐标在源仿射曲线上有有限极点。

但在 \(v=2\)，有 \(\phi_\sigma(2)\equiv48\pmod{49}\)，从而
\[
F(\phi_\sigma(2))\equiv42\pmod{49}.
\]
其 \(7\)-赋值恰为一，否决全局范数恒等式。这个反证发生在 \(v=2\)，并不裁定 \(v=0\) 的原整数 \(t+9\)。原轨的继承证书仍是 \(2t+73\equiv4259\cdot4017\pmod{4259^2}\)。[原 Pell 证书 #213](https://github.com/Samsen879/a303656/pull/213)


The norm criterion concerns divisors of rational functions: inert irreducible places must have even multiplicity, split finite places contribute norms, and the remaining constant square class is tested at a regular value. No tenth integer positive follows. Run `python replay_quad.py` for the independent finite checks.
