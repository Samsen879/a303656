# Stronger actual sparse target family in all seven mod-7 cells

**七个模 \(7\) 子单元都能覆盖，且稀疏目标族的计数下界可以加强。** 对每个 \(a\bmod7\)，在实际窗口
\[
X<n\le2X,\qquad n\equiv11\pmod{216},\qquad n\equiv a\pmod7
\]
内，有
\[
\boxed{X\exp\!\bigl(-O((\log X)^{1/5}\log\log X)\bigr)}
\]
个目标各有 \(\gg(\log X)^{1/10}\) 个真正的两平方标签，全部可以取 \(d=5\)。前一轮的损失为 \(\exp(-O((\log X)^{1/3}))\)。改进来自同时使用**全部**可容许的 \(W\) 余类，收回只选一个余类产生的 \(W^2\) 损失。

### 七个子单元的真实线性式

令 \(s_i=3^{2i}+5^5\)，从 \(i\ge2\) 起取前 \(k=\lfloor(\log X)^{1/5}/2\rfloor\) 个满足 \(s_i\not\equiv a\bmod7\) 的指数。由于 \(s_i\bmod7\) 循环于 \(0,4,5\)，至多删去三分之一的指数，故 \(\max s_i=X^{o(1)}\)。

取 \(A\) 为满足两个目标同余且大于 \(\max s_i+3024\) 的最小整数，写
\[
n=1512j+A,\qquad (n-s_i)/9=168j+b_i,\qquad b_i=(A-s_i)/9.
\]
令 \(x=\lfloor(2X-A)/3024\rfloor\)，则 \(x<j\le2x\) 的像全部在实际目标窗中。每个 \(b_i\equiv5\bmod24\) 且与 \(7\) 互素。模 \(3,7\) 时，所有线性式恒为单位。对其他惯性素数 \(p\)，选择 \(n\equiv5^5\bmod p\)，则各式同时读到非零的 \(-3^{2i-2}\bmod p\)。

上一轮的固定斜率移植适用于这里的 \(168\)。筛支撑避开 \(2,3,7\)，故外部根计数仍可通过 \(j\mapsto168j\) 交给奇斜率配对模型 \(j+b_i\)。该模型在 \(3,7\) 处也可容许，取 \(j=0\) 即可。素数进程的完整模数变为 \(168W[d,e]\)。对充分大的 \(x\)，\(3,7\mid W\) 且例外素因子 \(p_0>7\)，所以 \(168/\varphi(168W)=2/\varphi(W)\)。所有伴随 \(m\) 的素数计数尺度介于 \(x^{2/3}\) 和 \(338x\)，模数仍为 \(x^{1/5+o(1)}\)。前一轮式 (38) 的共用 \(p_0\) 和最大余类误差适用。 [Maynard，Lemmas 6.1、7.1–7.5](https://arxiv.org/pdf/1910.13384)

### 收回 \(W^2\) 损失

记 \(\nu(p)\) 为该线性族的模 \(p\) 联合根数。令
\[
\mathcal V=\{v\bmod W:\gcd(\textstyle\prod_i(168v+b_i),W)=1\},
\qquad Z=\frac{|\mathcal V|}{W}
       =\prod_{p\mid W}(1-\nu(p)/p).
\]
每个 \(v\in\mathcal V\) 使用**同一组** Maynard 权 \(\lambda_d\)。这些权只依赖联合根数和筛支撑。式 (38) 取最大单位余类误差，因而对各 \(v\) 一致。整数主项与素数主项均与 \(v\) 无关，故在全部 \(\mathcal V\) 上求和时，主项与误差同乘 \(|\mathcal V|\)。

把权写为
\[
w_j=\mathbf1_{\{j\bmod W\in\mathcal V\}}
     \Big(\sum_{d\mid\prod_i(168j+b_i)}\lambda_d\Big)^2.
\]
上一轮的两项加权估计现在给出
\[
\sum w_j\gg xZ,\qquad
\sum w_jH_j\gg\sqrt{k}\sum w_j,
\]
其中 \(H_j\) 为真两平方命中条数。第四次权预算仍为
\(\sum w_j^2\ll x\exp(O(k\log\log x))\)。因为各 \(v\) 的支撑不交，去掉整个 \(\mathcal V\) 指示后即可用同一预算，无需乘 \(|\mathcal V|\)。

可容许性给 \(\nu(p)\le\min(k,p-1)\)。对 \(p\le2k\)，各因子至少为 \(1/p\)，乘积至少为 \(e^{-O(k)}\)。对 \(2k<p\le2(\log x)^{1/3}\)，用 \(-\log(1-k/p)\le2k/p\)。由于 \(k\asymp(\log x)^{1/5}\)，这段素数的倒数和为 \(O(1)\)，故 **\(Z\ge e^{-O(k)}\)**。最后保留 Cauchy–Schwarz 中的 \(k\) 因子，得到
\[
\#\{j:H_j\gg\sqrt{k}\}
\gg \frac{xZ^2}{k\exp(O(k\log\log x))}.
\]
这正是所述七个实际子单元的下界。整个论证只对目标余类求和，未假设标签独立。

### 原生复验

在 \(X=2^{18}\) 内，取 \(c=4,6,8,10\) 及 \(d=5\)。逐单元删去 \(s_i\equiv a\bmod7\) 的标签，在控制模数 \(W=3\cdot7\cdot11\cdot19\) 枚举全部可容许地址，并找出一个命中所有剩余标签的实际目标。

The finite controls below can be replayed with `python3 -I -S -B verify.py`.

复验的七组结果依次为 `(0,2,3213,265475)`、`(1,4,2205,286427)`、`(2,4,2205,266555)`、`(3,4,2205,267851)`、`(4,3,2688,276707)`、`(5,3,2688,264395)`、`(6,4,2205,268715)`。每组最后一项都由直接两平方布尔表核验。

改进后的保证比例仍趋零。它扩大了实际多命中目标族，尚未证明任何一个子单元内的典型发散或新的例外率。

The fixed-even-slope precursor is #1297, independently checked in audit Wave 71 (#787). The additional factor 7 in the slope is already a divisor of W, for all sufficiently large inputs; since the excluded exceptional factor tends to infinity it is not 7. The leading scale of the uniform prime estimate is unchanged. Summing over disjoint admissible classes loses no factor in the fourth-moment comparison. No inference is made about a positive proportion or about typical targets.
