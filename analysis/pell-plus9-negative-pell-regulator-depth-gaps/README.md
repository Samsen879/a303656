# Regulator and spacing constraints for the original signed negative Pell template

**负号分支的实高度门加强到**
\[
\boxed{\displaystyle 79^h>\frac{m^2}{10^{36}(\log m)^6}},\qquad m=R+Mk.
\]
此前同一分支的对数损失是八次。接上 #707 已有的 \(k\ge10^{2665}\)，得到 **\(h\ge2900\)**，无需再提升 79 进位。还有一个间隔结论：每个深度至多一个可能命中的 \(k\)。若两次命中的深度为 \(h_1<h_2\)，则 \(h_2>3h_1\)，且在 \(h_1\le10^{30}\) 时有严格的 **\(h_2>4h_1\)**。

这些结论仍允许孤立的近四次逼近。下文给出一个保留真实有限前缀的合成反控，说明有限前缀、宇称和实高度门本身为何不足以结束这条分支。

## 负号分支专用的调节子界

令 \(q=79^h,\ N=2q-1,\ d=\operatorname{sf}(N)\)。负号分支要求 \(h\) 偶数，所以 \(N\equiv1\bmod16\)，进而 \(d\equiv1\bmod8\)。于是 \(d\) 本身就是域判别式，且 \(2\) 分裂。最大整环模 \(2\) 的单位群是平凡的，故其基本单位 \(\epsilon\) 已在 \(\mathbb Z[\sqrt d]\) 中。若存在负 Pell 命中，\(\epsilon\) 的范数必为 \(-1\)。在这里可以直接使用它，省掉 #707 通用界中的子序和范数倍率。[#707 的证明与适用范围](https://github.com/Samsen879/a303656/pull/707/files)

令 \(H_K\) 为实二次域的通常类数。Dirichlet 类数公式给出
\[
2H_K\log\epsilon=\sqrt d\,L(1,\chi_d).
\]
用本原特征的高斯和展开及有限几何和界，可得
\[
\left|\sum_{n\le x}\chi_d(n)\right|\le \sqrt d(1+\log d).
\]
具体地，第 \(a\) 个非零频率的几何和至多 \(d/(2\min(a,d-a))\)，对 \(a\) 求和即可。取截点 \(\lceil\sqrt d(1+\log d)\rceil\)，前段用调和级数，后段用分部求和，得到
\[
L(1,\chi_d)\le \tfrac12\log d+\log(1+\log d)+4<\log q .
\]
最后一步用 \(d<2q,\ \log q>20\)。因此
\[
2\log\epsilon<\frac{\sqrt d\,\log q}{H_K}.
\]
这个界保留了平方自由核和类数两个参数。[实二次类数公式](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0281428A50D346C43649541C8232ADC3/S000497270002030Xa.pdf/on_a_class_number_formula_for_real_quadratic_number_fields.pdf)

## 显式系数与实高度

把负 Pell 单位 \(V+W\sqrt N\) 写成 \(\pm\epsilon^j\)，其中 \(j\) 为非零奇数。置 \(\sigma=\operatorname{sgn}(j)\)、\(v=\epsilon^{2|j|}\)，并用原两序列恒等式
\[
X+X^{-1}+298
=\eta_\sigma v+\eta_{-\sigma}v^{-1}+60q^2c,\qquad X=\lambda^m,
\]
其中
\[
\eta_\sigma=60q^2\left(\frac{N+5}{4N}+\frac{\sigma}{\sqrt N}\right),
\qquad c=\frac{5-N}{2N}.
\]
若 \(q>m^2\)，所报高度界立即成立。否则 \(7q^2<\eta_\sigma<30q^2\)、\(|c|<1/2\) 给出 \(v<2X\)、\(2|j|<300m\)，以及
\[
0<|\eta_\sigma\epsilon^{2|j|}\lambda^{-m}-1|
<10^3q^2/X<e^{-m/2}.
\]
严格非零来自两个二次域不同。\(N\equiv-1\bmod79\) 为非平方，\(10\) 模 \(79\) 为平方，故 \(\mathbb Q(\sqrt d)\ne\mathbb Q(\sqrt{10})\)。若乘积为一，\(\lambda^m\) 就是有理数，与其共轭 \(\lambda^{-m}\) 不等矛盾。

次数四的实合成域中，三个 Matveev 高度参数可取
\[
150,\qquad \frac{\sqrt d\,\log q}{H_K},\qquad 13\log q.
\]
第三项可直接核对。\(N\eta_\sigma\) 是代数整数，两共轭均小于 \(30Nq^2\)，且 \(\eta_\sigma\) 的本原最小多项式首项系数至多 \(N^2\)，故 \(4h_{\rm Weil}(\eta_\sigma)<13\log q\)。前置常数小于 \(6\cdot10^{12}\)。用 \(\log q\le2\log m\) 比较上下界，在 \(q\le m^2\) 的范围得到更具体的条件
\[
m<5\cdot10^{17}\frac{\sqrt d}{H_K}(\log m)^3,
\qquad
\frac{d}{H_K^2}>\frac{m^2}{3\cdot10^{35}(\log m)^6}.
\]
再用 \(d<2q\) 即得开头的统一界。这里从平方自由域取单位只用于高度比较，原 \(W\) 的整性、\(5\mid V\) 和原范数匹配仍然必要。[Matveev 原文](https://www.mathnet.ru/eng/im314) · [实数乘积形式，定理 2.1](https://real.mtak.hu/104757/1/AMI_50_from131to144.pdf)

#707 的冻结下界适用于这个模板，因为 \(-\det F=400N\)，平方自由部分仍是 \(d\)。代入 \(m>10^{2781}\)，下面的纯整数比较排除 \(h\le2899\)。本轮复验使用 #707 已有的 \(k\) 下界，没有重跑其位数反馈。

## 近四次逼近的间隔与边界

精确赋值给出
\[
|k-\kappa|_{79}=\frac{79}{q^2}
<\frac{79\cdot10^{72}(\log m)^{12}}{m^4}.
\]
在原高度范围内，上面的实界也推出 \(q>m\)。因此
\[
k<10^{-98}(5h)^3\,79^{h/2}.
\]
对同一 \(h\)，所有候选共用一个模 \(79^{2h-1}\) 的类，而这个上界小于该模数，故至多一个候选。若 \(h_1<h_2\)，则较深候选与较浅候选在模 \(79^{2h_1-1}\) 相同，但精确赋值不同。较浅候选已经是这个类的最小非负代表，故较深候选至少为 \(79^{2h_1-1}\)。与实高度上界比较得 \(h_2>3h_1\)。若 \(h_1\le10^{30}\)，纯整数不等式 \(79(20\cdot10^{30})^3<10^{98}\) 把它加强到 \(h_2>4h_1\)。

**严格边界。** 固定任意真实的有限前缀 \(K\)，可在其后构造合成 79 进数
\[
\xi=K+\sum_{i\ge0}79^{r_i},
\qquad r_{i+1}=4r_i+1983,\quad r_i\equiv659\bmod3960 .
\]
截断至 \(r_i\) 的整数 \(k_i\) 恰有 \(v_{79}(k_i-\xi)=r_{i+1}\)，对应 \(h_i=(r_{i+1}+1)/2\equiv330\bmod1980\)。这些截断可以同时满足新实高度界，且 \(h_{i+1}/h_i\to4\)。这证明有限前缀、精确赋值宇称和高度间隔规则仍容许无穷多候选。对真正的 \(\kappa\)，仍缺一个针对这些奇赋值索引的逼近下界，或原范数等式的进一步障碍。原 \(R,M\)、47 负门及 \(e=73\) 保持。

### 内联复验

Run `python3 replay.py`.
