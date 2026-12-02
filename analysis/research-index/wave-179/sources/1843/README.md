# Prove an off-axis restriction for every frozen H91 Gaussian representation

Uses the effective two-field method at the exact slope 10 endpoint to prove every actual frozen integer representation has min(|x|,|y|)>10^49 Z_e. Does not rule out representations farther from the axes or produce a tenth positive. Root controls and 9/47/e73 replayed; independent proof pending.

端点 \(x=10Z^2+c/q\) 给出了对**任意实际冻结高斯坐标**的离轴限制。若 \(x^2+y^2=W(Z_e)\) 且 \(e=E+St\) 是冻结指数，则
\[
\boxed{\min(|x|,|y|)>10^{49}Z_e.}
\]
这不要求坐标来自某个预选图。它排除了两条坐标轴附近的整数表示，仍允许更远处的表示。第十个受保护整数正项仍未知。

### 端点定理与坐标限制

设 \(q\ge1,\ c\in\mathbb Z\)，令 \(H=\max(2,q,|c|)\)、\(L=1+\log(1120qH)+\log H\)。若 \(e\ge1000\)，且
\[
W(Z_e)-(10Z_e^2+c/q)^2
\]
在 \(\mathbb Q(\sqrt{10})\) 中为平方，则
\[
\boxed{e<10^{26}q^2H^2L^2(1+\log(60e)).}
\tag{1}
\]
负端点由坐标取反覆盖。这一结论没有加入线性 \(U\) 项。

对实际整数表示，交换坐标并取绝对值，使 \(x\ge y\ge0\)。由于 \((10Z^2+2)^2-W=4Z^2-1>0\)，整数
\[
h=10Z^2+1-x
\]
满足 \(0\le h\le10Z^2+1\)。取 \(q=1,\ c=1-h\)。若 \(h\le10^{97}\)，则 \(H\le10^{97}\)、\(L<600\)。在 \(e=10^{229}\) 代入 (1) 已有矛盾，且 \(e/(1+\log(60e))\) 递增。由于 \(E>10^{229}\)，每个实际冻结表示都必须有 \(h>10^{97}\)。最后用原整数等式
\[
y^2=(16+20h)Z^2+4+2h-h^2
    \ \ge\ (16+10h)Z^2+4+h
\]
即得离轴界。更一般地，(1) 对 \(q=1\) 给出 \(h+2>\sqrt e/[6\cdot10^{13}(\log e)^{3/2}]\)。

### 证明端点定理

乘掉分母后，令 \(D=36q^2-20qc\)、\(C=5q^2-c^2\)。待判整数为 \(DZ_e^2+C\)，若它在 \(K=\mathbb Q(\sqrt{10})\) 中为平方，必等于 \(d_0y^2\)，其中 \(d_0=1\) 或 \(10\)，\(y\in\mathbb Z_{\ge0}\)。只需处理 \(\log H\le e\)，另一情形自动满足 (1)。

若 \(D<0\)，则 \(DZ_e^2+C<0\)，因为 \(Z_e>\gamma^e/64\)、\(|C|\le6H^2\)。若 \(D=0\)，则 \(C=44q^2/25\)，在 \(K\) 中非平方。余下取 \(D>0\)，并写
\[
T=\gamma^e,\quad d=d_0D,\quad \kappa=\sqrt{d/250},\quad
\alpha=d_0y+\sqrt d\,Z_e .
\]
于是 \(N(\alpha)=d_0C\ne0\)，其中范数是第二个 Pell 式中的换号乘积。由 \(2\sqrt{250}Z_e=T-T^{-1}\) 得
\[
\alpha=\kappa(T-T^{-1})+\bar\alpha.
\]
这里 \(d\le560qH\)、\(\alpha>T/64\)，故
\[
|\bar\alpha|<4000H^2/T,\qquad
1<\alpha<2HT,\qquad
\left|\alpha/(\kappa T)-1\right|<10^5H^2/T^2<\exp(-e). \tag{2}
\]

- 若 \(d\) 为平方，\(\bar\alpha\) 是非零整数，但 (2) 给 \(|\bar\alpha|<1\)。
- 若 \(\mathbb Q(\sqrt d)=K\)，则 \(5\kappa\in\mathbb Z\)。令 \(\beta=\alpha/T-\kappa\)，则 \(5\beta\) 是代数整数。由 (2) 得 \(|\beta|<2\cdot10^5H^3/T^2\)、\(|\beta'|<5000H^2\)，故 \(|N(5\beta)|<10^{11}H^5/T^2<1\)。于是 \(\alpha=\kappa T\)，比较范数给 \(C=D/250\)。这要求 \(c/q\) 是 \(125u^2-10u-607=0\) 的有理根，但判别式 \(100\cdot3036\) 非平方。
- 若第二域与 \(K\) 不同，(2) 左侧非零。否则固定 \(\sqrt d\) 并反演 \(T\) 的自同构会把 \(\alpha=\kappa T\) 变成 \(\alpha=-\kappa/T\)。取第二域的范数一 Pell 单位 \(\varepsilon\)，沿用连分数状态计数界 \(\log\varepsilon\le20d\log(2d)\le11200qHL\)。写 \(\alpha=\alpha_0\varepsilon^n\)，其中 \(1\le\alpha_0<\varepsilon\)，则 \(n<60e\)、\(|\alpha_0'|\le60H^2\)。对 \((\alpha_0/\kappa)\varepsilon^n\gamma^{-e}-1\) 用 Matveev 的实数乘积型下界。实复合域次数为 4，三个高度参数可取 \(10^5qHL,10^5qHL,200\)，指数界取 \(60e\)。标准常数乘这些参数小于 \(10^{26}q^2H^2L^2\)。与 (2) 比较即得 (1)。

**独立整数控制。** 原指数 8 的真实高斯坐标经排序后满足端点式和离轴代数不等式，它是离轨控制。另核对了 \(q=5,\ c=8,-1,9\) 的平方域、同域和退化三支。其中前两支在原冻结 \(Z\bmod7=0\) 上均直接读为非平方 5。九个原整数正项、47 个负条件和 \(e=73\) 保护读数均已复验。

### 完整标准库复验

Run `python3 -I -B check.py` in this directory.

```text
cutoff exponent 229 gap floor exponent 49 envelope 34012224000000000000000000
endpoint controls (100, 61) (1000, 124) (0, 44)
actual off-orbit endpoint 8 distinct offset digits 124
protected 9/47/e73 checked
```

Reference: [Matveev (2000)](https://doi.org/10.1070/IM2000v064n06ABEH000314).

