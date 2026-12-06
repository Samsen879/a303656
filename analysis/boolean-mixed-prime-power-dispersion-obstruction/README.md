# A genuine mixed prime-power frequency defeats squarefree-panel dispersion

Refutes the stated sufficient dispersion hypothesis of [#799](https://github.com/Samsen879/a303656/pull/799) when R is the growing squarefree panel of [#797](https://github.com/Samsen879/a303656/pull/797) and Q=108. The strictly positive contribution is for one exact conductor, not the whole residual. The sphere of actual arithmetic remains unchanged.

**增长的平方自由面板存在一个真实的带权色散障碍。** 对原中心化模 \(Q=108\) 和上一轮的完整增长面板 \(R\)，导子
\[
q=7^2\cdot43=2107
\]
仍在面板外。在离 \(1/q\) 最近的窗口 Fourier 频率，真实切换权有 \(\gg L^{-1/2}\) 的归一化频谱质量，且至少一个原生相位的标签乘子有 \(\gg M_X^2\) 的大小。这直接否定了上轮假设的 \(o(1/L)\) 异常质量界。这个频率的索引为 \(\asymp X\)，远离已支付的低频区。若只扣除这次识别出的精确导子，它在真实 Boolean 配对中的贡献有一个严格正的首项。其余频率的符号仍待估计，#553 的 \(\pi/2\) 上界未变。

## 1. 共享指数保留了 \(7^2\) 的提升信息

令 \(\lambda=3\cdot9^U+5\cdot25^V\bmod q\)，两个指数各用其**完整模 \(q\) 周期**。记其分布为 \(\nu_q\)，并令
\[
E_q=\sum_{(j,q)=1}|\widehat\nu_q(j)|^2.
\]
对 \(q=49\ell\)，Ramanujan 和给出精确公式
\[
E_q=\mathbb E\!\left[
 (49\mathbf1_{49\mid\lambda-\lambda'}-7\mathbf1_{7\mid\lambda-\lambda'})
 (\ell\mathbf1_{\ell\mid\lambda-\lambda'}-1)
\right].
\]
实际结果是
\[
E_{49\cdot43}=\frac{16942}{3969}>0,\qquad E_{49\cdot71}=0.
\]

两条幂序列模 \(49\) 的阶都是 \(21\)。模 \(43\) 的两个阶也都是 \(21\)，所以记录一条幂序列的模 \(43\) 地址时，记录的是决定其模 \(49\) 提升的同一个指数周期。相反，模 \(71\) 的 \(25\) 阶为 \(5\)。固定 \(25^V\bmod71\) 和 \(25^V\bmod7\) 后，该轴的七个模 \(49\) 提升等量出现，整个本原混合频谱归零。这解释了反控的零值，也说明为什么不能用独立的模 \(7\)、模 \(43\) 分布替代完整周期。由于 \(\nu_q\) 为有理分布，本原频率互为 Galois 共轭，\(E_q>0\) 蕴含每个本原频率都非零。

## 2. 面板外的异常质量下界

使用上一轮保留原窗口误差的压缩记号。\(L=\log X\)、\(M_X=L^2/(\log3\log5)\)、\(X=432Z\)，\(I=(X/4,X/2]\) 补零至长度 \(N\)，其中 \(R\mid N\)。\(f_r\) 是活跃相位 \(r\) 上的真实切换权，按实际 \(Q\) 纤维中心化。切换带仍为 \(X^{2/3}<p\le X^{3/4}\)，逐项权仍为 \(b(u/p)\log p/L\)。设 \(\nu_X\) 为离 \(N/q\) 最近的整数，并记 \(\delta_X=\nu_X-N/q\)，故 \(|\delta_X|\le1/2\)。 [#553 的标签约束及真实窗口](https://github.com/Samsen879/a303656/pull/553/files)

**频率确实留在完整面板之外。** 对充分大的 \(X\)，\(R\) 包含 \(7,43\) 而只含一份 \(7\)，所以 \(q\nmid R\)。\(1/q\) 与任意 \(a/R\) 相距至少 \(1/(qR)\)，大于 \(1/(2N)\)。故 \(\nu_X\notin\mathcal G_R\)，其中 \(\mathcal G_R\) 是**全部约分导子整除 \(R\)** 的频率集合。

**真实切换权在该频率有首项。** 商轴的模 \(49\) 首项在单位类、赋值 \(1\) 类和零类分别为 \(8/7,0,1\)，所以其本原因子为 \(1/49\)。模 \(43\) 首项的非主因子为 \(-1/43\)。按完整 \(q\) 周期合并后，源首项在 \(1/q\) 的 Fourier 系数恰为 \(-1/q\)。逐一保留两个原前缀端点，应用固定模商计数和分部求和，得到对每个活跃 \(r\)
\[
\widehat f_r(\nu_X)=
-\frac{(8/3)ZK_{\rm LR}J_X}{q\sqrt L}\,\Psi_X+o(X/\sqrt L),
\qquad
\Psi_X=\frac1{|I|}\sum_{u\in I}e(-\delta_Xu/N).
\]
这里用不除以 \(N\) 的 Fourier 变换。若用相对区间起点坐标，只多一个共同单位相位。\(J_X\) 是上一轮的有限分裂素数和，趋于 \(J=1/\sqrt3-1/2\)。\(|\Psi_X|\ge2/\pi+o(1)\)；固定 \(Q\) 的中心化项在本原 \(q\) 频率没有首项。故 \(|\widehat f_r(\nu_X)|\gg_q X/\sqrt L\)。结合 Plancherel 与 \(\|f_r\|_2^2\ll X/\sqrt L\)，得到原异常质量所用的
\[
\mu_r(\{\nu_X\})\gg_q L^{-1/2}.
\]
这一步使用实际布尔商与原 \(\log p/L\) 权。 [Balog–Wooley，引理 2.1 与分部求和](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

**标签乘子不能把它消掉。** 对真实排序的三角和 \(H_r\)，先把相位加总，再取实部。排序不改变余弦。模 \(16\) 的奇偶筛与完整模 \(q\) 指数周期分离，因为两条幂序列的模 \(q\) 阶都是奇数。于是
\[
\frac1{M_X^2}\Re\sum_r H_r(N/q)\longrightarrow
\frac1{32}\left|\widehat\nu_q(4^{-1})\right|^2>0 .
\]
左边的 \(H_r(N/q)\) 表示直接在 \(1/q\) 处评价指数和。换成 \(\nu_X/N\)，误差为 \(O(M_X^2/L^3)\)，因为保留的标签差至多 \(X/L^3\)。所以每个充分大的窗口都有某个相位满足 \(|H_r(\nu_X)|\gg_q M_X^2\)，从而至少一个固定相位沿无限子列违反上轮的异常质量条件。各相位的源首项相同，因此先合并相位也无法消掉这个频率。用 \(1/N\) 的 Plancherel 因子，并支付上一轮已核算的两端窗口误差，得到实际残核下界
\[
\boxed{\displaystyle
\|(1-P_R)\mathcal K_I\|_2^2\gg_q \frac{XM_X^4}{L}.}
\]
拟需的平方范数尺度是 \(XM_X^4/L^{3/2}\)。因此这个平方自由面板至少还需处理混合素数幂导子。

## 3. 精确导子 \(2107\) 的 Boolean 账目

若从一开始将共同区间补零至 \(\operatorname{lcm}(R,q)\) 的倍数，可以在同一空间中做完整 \(R\) 投影和**精确导子 \(q\)** 投影。额外补位为 \(O(qR)=X^{o(1)}\)，原真实窗和硬权保留。两项正交。对精确导子 \(q\)，将实际 \(b\) 的固定模首项与上述源首项配对，对全部本原频率求和，得到
\[
\lim_X\frac{L}{2ZM_X^2}
 \big\langle \mathcal D_q b_I,\mathcal D_q\mathcal K_I\big\rangle
=\frac{K_{\rm LR}^2J}{24}\frac{E_q}{q^2}
=K_{\rm LR}^2J\,\frac{197}{4917257604}>0 .
\]
常数 \(1/24\) 来自原生有序标签比例 \(1/32\)、活跃窗比例 \(1/2\) 和模 \(108\) 的首项 \(8/3\)。这里仅记入本原导子 \(2107\)，没有同时记入它的真因子，也没有声称它与剩余频率相加后仍为正。

## 精确复验

```python
from collections import Counter
from fractions import Fraction as F

def orbit(a,m):
    out,x = [1],a%m
    while x != 1:
        out.append(x)
        x = x*a%m
    return out

def energy(ell):
    q = 49*ell
    a,b = orbit(9,q),orbit(25,q)
    z = [3*x+5*y for x in a for y in b]
    def collision(d):
        return sum(n*n for n in Counter(v%d for v in z).values())
    n = q*collision(q)-49*collision(49)-7*ell*collision(7*ell)+7*collision(7)
    return (q,len(orbit(9,ell)),len(orbit(25,ell)),len(a),len(b),
            n,len(z)**2,F(n,len(z)**2))

assert [len(orbit(a,49)) for a in (9,25)] == [21,21]
for ell in (43,71):
    print(*energy(ell))
assert energy(43)[-1] > 0 and energy(71)[-1] == 0
print(energy(43)[-1]/(24*2107**2))
```

```text
2107 21 21 21 21 830158 194481 16942/3969
3479 35 5 105 105 0 121550625 0
197/4917257604
```
