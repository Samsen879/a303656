复核未发现破坏上一轮 \(Y/\log X\) 下界的误差。新结论是：**在原来的每个对数短窗、每个 \(71/179\bmod216\) 切片上，固定正比例的实际目标，各有 \(\gg(\log X)^3\) 个不同的低 \(K\) 真 \(\kappa\) 标签对。** 这些目标在两个标签族中各有 \(\asymp(\log X)^{3/2}\) 个真 \(\kappa\) 标签。比例常数可依赖固定的窗口和矩形参数。本轮没有得到带符号主项，也没有更新总体零率。

### 原证明审计

写 \(R=\sqrt X\)、\(H=(t-s)/4\)。以下仍使用 \(ax+by=H\) 与原窗的开左闭右两端。

- **共享地址。** 对平方自由筛模 \(d\)，设 \(m=216d,\ g=(a,d),\ q=ag\)。固定兼容地址 \((b_0,x_0,y_0)\bmod m\)。满足 \(b\equiv b_0,\ y\equiv y_0\bmod m\) 后，仍须检查 \(by\equiv H-ax_0\bmod q\)。右端是模 \(q\) 的单位。因为 \((m,q)=g\)，两个进程的 Fourier 频率均为 \(a\) 的倍数时，恰好投影到 \(b,y\bmod g\)。兼容地址上有 \(\phi(q)/\phi(g)\) 个单位根，故若进程点数分别为 \(J_b,J_y\)，这一部分的精确主项为
  \[
  J_bJ_y\,\frac{g^2}{q^2}\frac{\phi(q)}{\phi(g)}
  =J_bJ_y\,\frac{\phi(a)}{a^2}\frac{g}{\phi(g)}.
  \]
  \(g/\phi(g)\) 正好把共享素数处的分母 \(p^2\) 改成 \(p(p-1)\)。内联复验包含零、一、两个共享素因子，后两种的 \(q\) 含素数平方。
- **复合频率与硬窗余项。** 对 \(a\nmid k\)，进程步长产生的非零频率是 \(k(m/g)\bmod a\)。因 \((m/g,a)=1\) 和 \((k,q)\le g(k,a)\)，几何级数给出
  \[
  \sum_{a\nmid k}|\widehat B(k)|\sqrt{(k,q)}
     \ll q\sqrt g\,\tau(a)\log(2a).
  \]
  未加权和为 \(O(q\log(2a))\)。在主投影之外，至少一轴能用加权式。完全 Kloosterman 界的公因子是 \((k,l,q)\)，故即使另一频率为零或非本原也适用。除以 \(q^2\) 后，单地址误差包含在 \(O_\epsilon(R^{1/2+\epsilon}d^2)\) 内。地址数至多 \(d^2\)，原内接矩形数为 \(O(X/Y)\)。取 \(D=X^{1/100}\)、\(\epsilon=1/50\)，全筛误差为
  \[
  O(R^{3/2+\epsilon}D^5X/Y)=O(X^{81/100}L^A)=o(Y/L).
  \]
  取 \(z=X^\delta\)，使固定比值 \((100\delta)^{-1}\) 足够大，基本引理的下界主项为正。内接矩形的舍弃仅用于得到下界，物理端点无需平均或平滑。 [筛法基本引理，Lemma 2.5](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-gaussian-primes-in-sparse-sets/A0778B21557539003BAFE5D2908444E6)
- **大惰性素数。** 对 \(z<p\le X^{1/10}\)，一轴出现 \(p\) 即迫使该余量被 \(p^2\) 整除。若 \(v_p(t-s)=1\)，另一轴确实无平方表示。若 \(p^2\mid t-s\)，两轴同时除以 \(p^2\)。若 \(p\nmid t-s\)，换成两个本原线性式 \(u,p^2u\pm(t-s)\)，额外坏素数只有 \(p\)。商窗长 \(Y/p^2\gg(X/p^2)^{3/4}\)，修正后的推论 2 给出 \(O(Y/p^2)\) 的有序表示上界，常数在原有界碰撞子族上一致。对 \(p>X^{1/10}\)，直接数倍数并用除数界。两段合计 \(O(Y/z)+O_\epsilon(X^\epsilon(YX^{-1/10}+\sqrt X))=o(Y/L)\)。这一扣除发生在去重之前。 [Henriot，推论 2](https://arxiv.org/pdf/1102.1643#page=7)；[2014 勘误](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)

两轴可以独立选择 \(i_p\) 或 \(-i_p\)，**局部坏集大小完全不变**。在 \(p\nmid aH\) 时，两坏集始终不交，各有 \(p-1\) 点。若 \(p\mid H\)，同向共享一条竖线，反向共享一条横线，两种都给 \(3p-2\) 点。若 \(p\mid a\)，同向的两个坏 \(x\) 因 \(b\ne0\) 而不同，反向则因 \(y\ne0\) 而不同。对固定真命中，颜色平均精确等于 \(2^{-K_{\le z}}\) 乘以原角窗内两轴都未同时含任何小分裂共轭因子的表示数。这个角窗计数仍随目标变化；局部颜色平均本身没有给出无权主项。

### 全矩形结论

令 \(L=\log X\)。固定 \(A,\theta,\eta\) 如上一轮，保持原两个标签矩形 \(\mathcal S,\mathcal T\) 及 \(Y\ge X/L^A\)。在切片 \(I_r\) 内定义
\[
U(n)=\sum_{s\in\mathcal S}\kappa(n-s),\qquad
V(n)=\sum_{t\in\mathcal T}\kappa(n-t).
\]
令 \(E(n)\) 为其中满足
\[
\big|\omega_1(n-s)+\omega_1(n-t)-\log L\big|\le\eta\log L
\]
的真交叉标签对数。存在固定 \(c,C>0\)，使每个原窗的每个切片至少有 \(cY\) 个目标满足
\[
E(n)\ge cL^3,\qquad
cL^{3/2}\le U(n),V(n)\le CL^{3/2}.
\tag{1}
\]

关键是以下对**整个矩形**的平均碰撞界。独立取任意两个原矩形的标签，允许同族，令 \(h\) 为差值；重合时把下式左边权重定义为 \(1\)。则每个固定 \(B>0\) 都有
\[
\mathbb E\exp\!\left(B\sum_{p\mid h}\frac1p\right)\ll_{B,\theta}1.
\tag{2}
\]
固定其余指数，变动一个步长为 \(8\) 的 \(3\) 指数。对 \(p\ne3\)，条件 \(p\mid h\) 至多读一个 \(\operatorname{ord}_p(3^8)\) 剩余类，命中率至多 \(O_\theta(\operatorname{ord}_p(3^8)^{-1}+L^{-1})\)。在 \([P,2P)\) 上，阶至多 \(P^{1/3}\) 的素数都整除
\(\prod_{j\le P^{1/3}}(3^{8j}-1)\)，故至多有 \(O(P^{2/3}/\log P)\) 枚。其余素数的阶大于 \(P^{1/3}\)。按二进区间相加，得到
\[
\sum_{p\ge y,\ p\ne3}\frac1{p\,\operatorname{ord}_p(3^8)}\ll y^{-1/3}.
\]
对 \(p>L\) 有确定性贡献 \(O(1/\log L)\)。设 \(S(h)=\sum_{p\mid h}1/p\)，取 \(y=\exp(\exp(u-C_1))\)，用 Mertens 上界令 \(p\le y\) 的贡献至多 \(u-2\)。若 \(y\ge L\)，该事件为空（充分大的 \(X\)）。否则 Markov 给出
\[
\Pr\{S(h)>u\}\ll_\theta \exp(-c_1 e^u)+\frac{\log\log L}{L}.
\]
又 \(S(h)\le\log\log L+O(1)\)，积分时最后一项只花 \(O_B((\log L)^B\log\log L/L)\)。这证明 (2)，没有假定两个标签的素数相位独立。

对 \(j\) 个不同的数值标签，修正的 Henriot 推论 2 给出实际无权 \(j\) 点上界
\[
\sum_{n\in I_r}\prod_{i=1}^j\kappa(n-s_i)
\ll_{A,j}Y L^{-j/2}
 \prod_{p\mid\prod_{i<k}(s_i-s_k)}(1+C_j/p).
\]
为作上界扩到同一个物理区间的全部整数即可。线性式首一，坏素数由差值判别式确定。好素数处有 \(j\) 个不同根，分裂素数每轴补一个 \(1+1/p\)；惰性素数无补项。这给出 \(L^{-j/2}\)。坏素数处只需有限个赋值类，各非平凡类至少限制一个模 \(p\) 根。用 Hölder 和 (2) 可在所有标签上平均该乘积。矩形内的指数标签数值各自单射，因为 \(3\) 轴的最小增长间隙大于整个 \(5\) 轴高度，两族的高度也分开。重复标签按相等模式合并。每个有 \(j\) 个不同标签的模式总贡献为 \(O(YL^{2j-j/2})\)。特别地，
\[
\sum_{I_r}(U+V)\ll YL^{3/2},\qquad
\sum_{I_r}E^2\le\sum_{I_r}U^2V^2\ll YL^6.
\]
上一轮逐对的真下界在 \(\gg L^4\) 个原生对上成立，故 \(\sum E\gg YL^3\)。用 Cauchy–Schwarz，至少 \(c'Y\) 个实际目标达到 \(E\gg L^3\)。再用第一矩删去 \(U+V>CL^{3/2}\) 的目标，令 \(C\) 足够大即可保留固定正比例。结合 \(E\le UV\)，得到 (1)。


## Reproduce

Run `python3 -I -B verify.py` for exact shared address counts, both actual bitset-vs-double-sum moment controls, and all three native inert-tail branches. The positive-proportion conclusion depends on #1819's analytic natural-order lower bound (under separate independent audit), not on the finite controls. No signed asymptotic or actual zero-rate improvement. Dependencies: #1787, #1814, #1819.
