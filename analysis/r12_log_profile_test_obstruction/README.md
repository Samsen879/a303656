# Obstruct all bounded-slope logarithmic divisor orthogonal tests in the stated range

**一整类显式算术检验可以排除。** 在同一实际整数窗内，把平方根带符号除数和的对数斜坡换成任意有界斜率函数，扣掉它的固定 CRT 主响应后，所得检验的 \(L^2\) 范数趋零。这也适用于随 \(X\) 变化的函数和略高于平方根的截断。当前还没有找到能辨别真布尔计数的非退化正交检验。

### 对数除数检验的统一障碍

沿用 \(X<n\le2X\)、\(n\equiv11\bmod216\)、\(n\equiv a\bmod7\) 的实际均匀平均，保留两组完整原生标签及其重数。令 \(m_s=(n-s)/9\)、\(L=\log X\)。用 \(\mathcal D\) 表示由 \(p\ge11,\ p\equiv3\bmod4\) 生成的整数集，含 \(1\)，并在其上写 \(\lambda(d)=(-1)^{\Omega(d)}\)。

对绝对连续函数 \(f:[0,1]\to\mathbb R\)，设 \(f(1)=0\)、\(M=\|f'\|_\infty\)。定义
\[
Z_{f,D}(n)=\frac{\sqrt{\log D}}{L}
  \sum_s\sum_{\substack{d\le D,\ d\mid m_s\\d\in\mathcal D}}
  \lambda(d) f\!\left(\frac{\log d}{\log D}\right),
 \qquad
\Lambda(f)=\frac12\int_0^1\frac{-f'(t)}{\sqrt t}\,dt .
\]
取 \(r(t)=1-t\)，则 \(\Lambda(r)=1\)，\(Z_{r,\sqrt X}\) 就是前轮模型。对固定 \(0<\theta_0<1/2\)，一致地在 \(X^{\theta_0}\le D\le\sqrt{XL}\) 上有
\[
\boxed{\displaystyle
\big\|Z_{f,D}-\Lambda(f)Z_{r,D}\big\|_2^2
 \ll_{\theta_0,\mathcal C} M^2
     \left(L^{-1/2}+\frac{D^2}{XL}\right).}
\]
因而 \(D=o(\sqrt{XL})\) 时，斜率一致有界的检验在去校准后消失。在 \(D=\sqrt X\) 时，甚至允许 \(M=o(L^{1/4})\)。在以上误差趋零的截断范围内，任何有界斜率检验，若渐近正交于每个固定 CRT 投影，特别是正交于常数，便有 \(\Lambda(f_X)\to0\)，从而自身的 \(L^2\) 范数也趋零。

### 实际窗证明

由线性性只需证明 \(\Lambda(f)=0\) 的情形。设 \(U=\log D\)，对公共除数 \(g\) 定义
\[
B_f(g)=\sum_{\substack{d\le D/g\\d\in\mathcal D}}
      \frac{\lambda(d)}d f\!\left(\frac{\log(gd)}U\right).
\]
先前使用的 Selberg–Delange 估计为
\[
A(x)=\sum_{\substack{d\le x\\d\in\mathcal D}}\lambda(d)/d
 =\frac{32K}{21\sqrt{\log x}}+O((\log x)^{-3/2}),\qquad x\ge3.
\]
写 \(a=\log g/U\)。分部求和给 \(B_f(g)=\int_a^1-f'(t)A(e^{U(t-a)})\,dt\)。将 \(A\) 换成主项后，乘上 \(\sqrt U\) 的误差为 \(O(M/\sqrt U)\)，因为未缩放的核误差在正半轴上绝对可积。核 \(\mathbf1_{t>a}/\sqrt{t-a}\) 与 \(1/\sqrt t\) 在 \([0,1]\) 上的 \(L^1\) 距离至多 \(4\sqrt a\)。因此零校准给出
\[
U|B_f(g)|^2\ll M^2\frac{1+\log g}{U}.
\]
这一步对随 \(X\) 变化的 \(f\) 一样成立，无需其导数等度连续。[Selberg–Delange 方法](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/200/4/114347/remarks-on-the-selberg-delange-method)

对一对真实标签，写 \(h=(t-s)/9\)。带符号 CRT 主项为
\[
\sum_{g\le D}\frac{a_h(g)}{g^2} B_f(g)^2,\qquad
a_h(g)=\sum_{\substack{k\mid g\\ k\mid h}}k\mu(g/k).
\]
实际进程点数与周期主项之差至多 \(1\)。由于 \(|f(t)|\le M(1-t)\)，绝对端点预算在归一化后是 \(O(M^2D^2/(XL))\)。

异标签项用 \(g=kv\) 展开绝对值。真实指数矩形上，固定一侧指数和两条 \(5\)-指数后，\(k\mid h\) 的频率至多 \(1/\operatorname{ord}_k(3^6)+1/J\)。端点 \(1/J\) 部分用 \(\sum_{k\le D,\ k\in\mathcal D}1/k\ll\sqrt L\)，给 \(O(M^2/\sqrt L)\)。阶数部分按 \(\operatorname{ord}_k(3^6)\in[2^j,2^{j+1})\) 分组。该组的调和权为 \(O((1+j)^C)\)，由全部可用素数整除 \(\prod_{i\le2^{j+1}}(3^{6i}-1)\) 得到。又有 \(\log k\ll \operatorname{ord}_k(3^6)\) 及 \(\log k\ll L\)，所以插入 \((1+\log g)/U\) 后，阶数部分总计 \(O(M^2(\log L)^{C+1}/L)\)。补因子 \(v\) 的和及其对数矩由 \(v^{-2}\) 吸收。同标签项用 \(a_0(g)=\varphi(g)\)，给 \(O(M^2/\sqrt L)\)。这就证明了所报界。

### 哪个协方差仍然缺失

令 \(V_X\) 为真布尔计数，\(Z_X=Z_{r,\sqrt X}\)，\(E=\|F_\infty\|_2^2\)。前轮的内部超平方根正区 \(P_X\) 有固定 CRT 首矩 \(\alpha F_q\)。因此一个明确、尚可能有效的算术对比是
\[
G_X=P_X-\alpha Z_X.
\]
它渐近正交于每个固定 CRT 投影，而且先前已证的真实混合矩给出
\[
\begin{aligned}
\|G_X\|_2^2&=\mathbb E P_X^2-\alpha^2E+o(1),\\
\langle V_X-Z_X,G_X\rangle
 &=\mathbb E(V_XP_X)-\alpha E+o(1).
\end{aligned}
\]
第一式需要内部正区的**实际自配对**来证实检验是否非退化。第二式需要**实际布尔与内部正区的异标签交叉**来证实它是否有辨别力。前轮测得的 CRT 可测负补偿只确定已扣除的部分。尤其，若能沿同一子序列证明 \(\left|\mathbb E(V_XP_X)-\alpha E\right|\ge c>0\)，由 \(\|G_X\|_2=O(1)\) 即得严格正的布尔 \(L^2\) 残差。本轮没有得到该偏差。

### 原生控制

零校准仍可在单条标签上读到两种严格符号。例如 \(f(t)=(1-t)(t+1/3)\) 满足 \(\Lambda(f)=0\)。同一 \(X=2^{48}\)、模 \(216/7\) 单元和标签 \(s=3206\) 下，以下两行的单标签权分别为正和负。复验只需整数运算。

Replay: `python3 -I -S -B verify.py`.

输出为 `31275016053653 53418242299661`。第一行是原始两平方表示，惰性部分为 \(1\)，故权为 \(1/3\)。第二行只读取 \(1,q\)，权为 \(t(t-2/3)<0\)，其中 \(t=\log q/\log D\)。逐点区分确实存在，但该类检验在完整标签和上无法保留主阶正交质量。全程只读。
