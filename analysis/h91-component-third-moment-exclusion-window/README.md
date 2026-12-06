# Exact component-compressed third moments for a finite integer exclusion window

同一冻结窗口 \(0\le k<10^{12}\)、同一 \(65{,}000\) 惰性素数面板内，被至少一个素数排除的整数个数现可夹在
\[
\boxed{119140965195\ \le\ \#\{\text{被排除的 }k\}\ \le\ 119400674755.}
\]
上一轮的区间为 \([119130849339,126552116214]\)。这次先合并组件内部的障碍，再精确计算组件间三阶交集。没有扩大素数面板。 [冻结 H91 评价器](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)

## 压缩与精确计数

每个素数的指标 \(B_p\) 使用已核验的实际阶 \(T_p\) 和逐根奇赋值圆柱。以 \(\gcd(pT_p,qT_q)>1\) 连边，然后在每个组件内计算
\[
U_C=1-\prod_{p\in C}(1-B_p).
\]
乘法使用广义 CRT，丢弃冲突的圆柱，并合并相同圆柱的系数。与整数窗口无交集的圆柱也可删除，因为它在窗口内的所有后续乘积都为零。组件间的模数支撑互素，但**有限窗口的计数仍用 CRT 和取整处理**。

103 个素数指标压成了 **92 个组件指标、558 个带符号项**。最大组件仅 21 项。跨组件先合并两项，得到 59,156 个仍与窗口相交的带符号圆柱。计算三阶项时，若一个两项圆柱的模数已达到窗口长度，它至多包含一个整数，第三项只需在该整数上作同余测试。

设 \(t(k)=\sum_C U_C(k)\)。精确账本为

| 量 | 精确值 |
|---|---:|
| \(\sum_k t(k)\) | 126,540,713,949 |
| \(\sum_k \binom{t(k)}2\) | 7,408,503,009 |
| \(\sum_k \binom{t(k)}3\) | 268,463,815 |

三阶 Bonferroni 给出上界。下界还可利用这笔三阶账本：对 \(1\le t\le92\)，
\[
1-\left(t-\binom t2\right)=\frac3t\binom t3
\ \ge\ \frac3{92}\binom t3.
\]
对每个整数应用该不等式，再向上取整，就得到所报下界。

还有一个**无需枚举三阶交集**的可迁移证书。对组件的带符号项 \(c[a:m]\)，令 \(\mu_C=\sum c/m\)、\(L_C=\sum|c|\)。对任意三个不同组件，圆柱模数互素，每个乘积圆柱在长度 \(H\) 的窗口内与其周期均值乘 \(H\) 相差不到一。因此
\[
\left| S_3-H e_3(\mu_C)\right|\le e_3(L_C),
\]
其中 \(e_3\) 是三阶基本对称和，可线性递推。本窗口右端为 \(27,743,982\)。仅用这一证书也能将上界收紧到 \(119428419694\)。

## 增量复验

接在上一轮窗口复验之后运行。所需变量是已生成的 `rows`、`roots_log`、`count`、`join` 和 `H`。代码重新校验实际阶与首位提升账本的散列，并固定压缩后的组件账本。我已运行三阶 CRT 计算。


Copy the pinned `moments.py` and `verify.py` from [#1463 frozen input](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window) into this directory; run `python -I -B components.py`. Root complete replay matched. No prime beyond 65,000 or eventual asymptotic claim.
