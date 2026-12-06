把模 \(r^2\) 的根条件作为第四个坐标接入 Subspace Theorem 后，固定素数支撑的非有效排除范围从 \(r\le Z^{1/3-\varepsilon}\) 推进到 **\(r\le Z^{1-\varepsilon}\)**。这覆盖题中的 \(r=457^{1+2107710m}\)、\(\log r=\ell+O(1)\) 廊道。我还得到一个可与原始 \(R\) 比较的逐超平面高度界。缺少的是例外超平面系数的有效上界，因此还不能排除冻结轨道上的全部有限例外。

### 可迁移定理

固定允许的奇平方自由数 \(h>1\)、有限分裂素数集 \(S\) 和 \(0<\delta<1\)。记
\[
r_S=\prod_{p\in S}p^{v_p(r)}.
\]
在原 Pell 轨道上，满足整数平方测试且
\[
\boxed{\displaystyle \frac{r^5}{r_S^4}\le Z^{1-\delta}}
\]
的解只有有限多个。特别地：

- 若 \(r\) 完全由 \(S\) 支撑，条件就是 \(r\le Z^{1-\delta}\)。
- 若 \(r_S\ge r^\theta\)，则 \(r\le Z^{(1-\delta)/(5-4\theta)}\) 已足够。

证明使用整数向量 \(\mathbf x=(rZ,rY,c,1)\)。在实处取四个形式
\[
x_1,\quad x_2-\sqrt{250}\,x_1,\quad x_3-10\sqrt h\,x_1,\quad x_4.
\]
由两条原整数方程
\[
Y^2-250Z^2=1,\qquad
c^2=100hr^2Z^2+11h^2r^4+18hr^2-4
\]
可知，实处乘积为 \(O_h(r^5/Z)\)。

在每个 \(p\in S\)，取一个代数 \(p\)-进根 \(\tau_p^2=-4\)，并令其在 \(p\mid r\) 时与 \(c\bmod p\) 同支。由于 \(c^2+4\equiv0\bmod r^2\)，且另一因子 \(c+\tau_p\) 是单位，得到
\[
v_p(c-\tau_p)\ge2v_p(r).
\]
有限处使用独立形式 \(x_1,x_2,x_3-\tau_p x_4,x_4\)，因此该处的乘积至多为 \(p^{-4v_p(r)}\)。素数支撑固定，根方向只有有限种，可对每种方向分别应用定理。总乘积为 \(O_h(r^5/(Zr_S^4))\)，在所述条件下按向量高度的固定负幂衰减。[\(p\)-adic Subspace Theorem 原文](https://www.degruyterbrill.com/document/doi/10.1515/crll.1976.288.86/html)

若有无穷多个解，则某个真有理超平面含有一条无界子序列。上述条件还蕴含 \(r\le Z^{1-\delta}\)。将超平面方程除以 \(rZ\) 并取极限，会得到 \(1,\sqrt{250},10\sqrt h\) 的有理线性关系。这三个数独立，因为 \(h\) 为奇平方自由数且 \(h>1\)。前三个系数因而全为零，而最后一坐标恒为 \(1\)，也排除了只剩常数项的超平面。

### 逐超平面比较原始 \(R\)

对题中的 \(h=17\) 廊道，\(\log r=\ell+O(1)\) 且 \(\log\beta>18\)，所以最终有 \(r\le Z^{1/2}\)。在这段范围内，若见证落在
\[
A(rZ)+B(rY)+Cc+E=0
\]
上，令 \(Q=\max(|A|,|B|,|C|,|E|)\)，则有明确的必要条件
\[
\boxed{Z<5\cdot10^7Q^4.}
\]

实际上，除以 \(rZ\) 后，原两条方程给出
\[
0<|A+B\sqrt{250}+10C\sqrt{17}|\le212Q/Z.
\]
左端是非零代数整数的绝对值。其余三个共轭各小于 \(60Q\)，故由整数范数得到左端至少为 \((60Q)^{-3}\)。

因此，**若能给例外超平面的整数法向量提供 \(Q\le e^R\) 的上界**，就可与原始冻结高度直接比较：\(5\cdot10^7e^{4R}<\beta^{2R}/64<Z_0\)。本轮没有证明这个系数界，也没有得到覆盖整个冻结轨道的有效阈值。

### 不同素数支撑的原轨道复验

取 \(h=17,r=13\cdot113=1469\)，即 \(D=73370674\)。我核对了七门右端依次为
\[
1,2,1,16,4,20,904
\quad(p=3,7,11,19,23,31,4259),
\]
均为单位平方。模 \(13^2\) 的两根为 \(29,140\)，模 \(113^2\) 的两根为 \(3420,9349\)。这些是原轨道上的局部控制，没有构成 \(+25\) 整数见证。

我复跑了原验证器，得到 `PASS: 9 integer identities +47 coprime negative blocks`，首 48 门也通过，并独立重验了实际 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。以下用法为 `python3 -I -B check.py verify_nine.py verify.py`。 [固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

See `check.py`.

新增的是模 \(r^2\) 对有限处乘积的额外 \(r_S^{-2}\) 节省，以及可直接比较原始 \(R\) 的逐超平面界。第十个受保护的整数见证仍未找到。

Independent root replay checks both pinned protected controls and the genuine two-prime support example. The finiteness result assumes fixed h and fixed S, without an effective exceptional-hyperplane height. The per-hyperplane comparison is effective only conditional on its coefficients.
