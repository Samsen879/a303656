**任意支撑大小、任意素数幂深度的惯性导子能量都可一起求和。** 按整个乘积 \(m>Z\) 截断，遗漏的局部首矩能量至多
\[
O\!\left(\exp\{-c\sqrt{\log Z\,\log\log Z}\}\right).
\]
这不要求标签指数在不同素数上独立，也无需固定支撑大小。它控制的是固定 CRT 首矩的联合极限。真实移动窗口还差一项可明确写出的首矩估计。

## 任意惯性导子的谱块

沿用 \(71/179\bmod216\) 的真实对数短窗，\(L=\log X\)，\(F=R\) 或 \(R_H\)，\(\mu=5K/(6\log3\,\log5)\)。令 \(\mathcal D\) 为所有素因子均为 \(p\ge7,\ p\equiv3\bmod4\) 的整数。对固定 \(m\in\mathcal D\)，以完整共同周期
\[
i\bmod\operatorname{ord}_m(9),\qquad
d\bmod[18,\operatorname{ord}_m(5)]
\]
及原 \(3\) 进权 \(w_d\)，构造 \(9^i+5^d\bmod m\) 的概率分布 \(\rho_m\)。每个联合地址使用同一个指数对。

记 \(E_m\) 为 \(F/L^{3/2}\) 固定模条件首矩中恰有本原导子 \(m\) 的极限能量。对 \(m>1\)，
\[
E_m=\frac{\mu^2}{m^2}
\sum_{\substack{a\bmod m\\(a,m)=1}}|\widehat{\rho_m}(a)|^2
\le \frac{\mu^2}{m\,\operatorname{ord}_m(9)}.
\tag{1}
\]
上轮的一维计算给出，惯性 \(p^k\) 的每个本原局部密度系数为 \((-1)^k/p^k\)。目标密度经 CRT 相乘，标签平移由一个联合 \(\widehat{\rho_m}\) 表示。固定 \(d\) 后，每个余数最多由一个 \(i\bmod\operatorname{ord}_m(9)\) 命中，故 \(\max\rho_m\le 1/\operatorname{ord}_m(9)\)，再用 Parseval 即得 (1)。固定模首矩仍在两个真实平移端点相减，\(R_H\) 由已证高阶截断误差转移。[Tenenbaum，§II.5 与 §II.8](https://doi.org/10.1090/gsm/163)

## 对整个乘积域求和

有两个统一尾界，常数均不依赖 \(\omega(m)\)：
\[
\begin{aligned}
\sum_{\substack{m\in\mathcal D\\\exists\,p^k\parallel m,\ p^k>Y}} E_m
&\ll \mu^2Y^{-1/2},\\
\sum_{\substack{m\in\mathcal D\\m>Z}} E_m
&\ll \mu^2\exp\{-c\sqrt{\log Z\,\log\log Z}\}.
\end{aligned}
\tag{2}
\]

第一条先按最大底素数 \(p\) 归属。写 \(h_p=\operatorname{ord}_p(9)\)。由 (1)，该组除去 \(\mu^2\) 的总账至多
\[
\frac{1}{(p-1)h_p}\prod_{\substack{q<p\\q\in\mathcal D\ {\rm prime}}}(1-1/q)^{-1}.
\]
乘积为 \(O(\sqrt{\log p})\)。结合阶倒数块界 \(\sum_{U\le p<2U}h_p^{-1}\ll\sqrt{U/\log U}\)，最大底素数在 \([U,2U)\) 的整块能量为 \(O(\mu^2U^{-1/2})\)。这已经支付 \(p>Y\) 的全部支撑。

若底素数 \(p\le Y\) 而 \(p^k>Y\)，写 \(m=p^k d\)，用 \(\operatorname{ord}_m(9)\ge\operatorname{ord}_d(9)\)。刚才的整块证明已给出 \(\sum_{d\in\mathcal D}1/(d\operatorname{ord}_d(9))<\infty\)，其中 \(d=1\) 项取 \(1\)。另外，
\[
\sum_{p\le Y}\sum_{k:p^k>Y}p^{-k}\ll Y^{-1/2}.
\]
对 \(p\le\sqrt Y\) 逐素数用 \(O(1/Y)\)，对 \(\sqrt Y<p\le Y\) 则从 \(k=2\) 起求和。这支付了深幂，允许对同时有多个深幂的导子重复取上界。

第二条保留整个乘积的信息。对最大底素数落在 \([U,2U)\) 的导子，令 \(t=\log(2U)\)，取 Rankin 倾斜 \(\delta=(\log t)/(2t)\)。倾斜 Euler 乘积相对原乘积的对数增量至多
\[
O\!\left(\sum_{q\le2U}\frac{q^\delta-1}{q}\right)
=O(\sqrt t\log t),
\]
因为 \(q^\delta-1\le\delta(2U)^\delta\log q\)，且 \(\sum_{q\le2U}\log q/q=O(t)\)。最大素数自身只额外损失 \(O(\sqrt t)\)。连同阶倒数块界，有
\[
\sum_{\substack{m\in\mathcal D\\ U\le P^+(m)<2U}}m^\delta E_m
\ll\mu^2 e^{-t/4}.
\]
再乘 \(Z^{-\delta}\)。按 \(t\) 在 \(\sqrt{\log Z\,\log\log Z}\) 的两侧求和，即得乘积尾。特别地，\(\omega(m)\ge B\) 蕴含 \(m\ge B!\)，所以**高支撑次数**的总能量也有 \(O(\mu^2 e^{-c'\sqrt B\log B})\) 上界。

## 三素数原生复验

完整共享周期给出
\[
E_{7\cdot11\cdot19}/\mu^2=\frac{99844}{1625342709375},\qquad
E_{7\cdot19\cdot31}/\mu^2=\frac{5313038}{23235684451875}.
\]
后者使用 \(45\times18\) 的共同指数周期，未拆成三个边际。以下复算用三轴均值的容斥，直接提取本原块。

## 真实移动窗口还缺的输入

(2) 已证明全部这些固定 CRT 首矩在 \(L^2\) 中收敛。对移动乘积面板，**实际窗口里的 Gram 误差**也可以单独支付。导子 \(m\le Z\) 的不同本原频率映到目标索引后，间距仍至少 \(Z^{-2}\)，因为 \(216\) 与 \(m\) 互素。几何和及逐行倒数间距求和给
\[
\|G-I\|_{\rm op}\ll Z^2\log(2Z)/T.
\]
因此在 \(Z^2\log(2Z)=o(T)\) 下，所需的新输入是移动面板上的真实首矩系数平方误差
\[
\sum_{\substack{m\le Z\\m\in\mathcal D}}
\sum_{\substack{a\bmod m\\(a,m)=1}}
\left|\left\langle F/L^{3/2},e(an/m)\right\rangle_I
      -c_m(a)\right|^2=o(1),
\]
其中 \(c_m(a)\) 是 (1) 所用的固定模极限系数。固定模展开和乘积尾界尚不能直接给出这个移动估计。即使该估计成立，与全部固定 CRT 测试正交的真实配对残差仍需独立控制。本轮没有推出实际零率改进。

Replay: `python3 -I -B verify.py`. The result sums all fixed local first-moment conductors; the moving and nonlocal components are not declared closed.
