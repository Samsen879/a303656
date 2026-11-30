# Stronger shifted two-form Selberg upper bound on a genuine high marked band

**换元后可无条件压低一个高标记素数带的实际联合上界。** 在 #1408 的 \(P_4\) 测试参数下，对 \(X^{.222}\le\ell\le X^{.225}\)，新界的主系数至多是原单标记线性筛包络的 \(3/4\)。这个改进保留真实 \(r_2\) 素性、原标签、CRT 地址及两端点。它没有关闭 \(P_4\) 下界。[#1408](https://github.com/Samsen879/a303656/pull/1408)

### 实际换元与上界

沿用 #1402 的宏观盒，令 \(L=\log X\)、\(C=Aq\)、\(R=Sr_1\)。原方程是 \(Rr_2-Cp=h\)，原 \(p\) 地址模 \(168\)。取初筛界 \(z=X^{.0466}\)。对每个标记 \(\ell\) 固定原 \(A,q,S,r_1,s,t\)：

- 若 \(\ell\mid R\)，干净门强制 \(p\) 为模 \(\ell\) 单位，没有标记命中。
- 若 \(\ell\mid h\) 且 \(\ell\nmid R\)，标记强制 \(\ell\mid r_2\)，而实际窗中 \(r_2>\ell\)，也无命中。
- 其余情况，\(\ell>C\)，故 \(\ell\nmid C\)。原进程中 \(\ell\mid p\) 给一个参数地址。写 \(p=\ell u\)，换元后的两条式子为
  \[
  u=u_0+168Rj,\qquad r_2=r_{20}'+168C\ell j.
  \]

这条 \(j\) 窗仍由原 \(X<n\le2X\) 的两个端点确定，长度参数
\[
N=\frac{X}{1512CR\ell}\gg X^{.256}.
\]
在这条实际整数进程上，对 \(r_2\) 作素性上筛，对 \(u\) 只筛小于 \(z\) 的素因子。两者的筛水平统一取 \(Q=X^{.125}\)，故 \(Q^2=o(N)\)。

记 \(B_{\mathfrak f}\) 为原纤维的真 \(r_2\) 素数参考量，\(g_\ell=1/(\ell-1)\) 为允许标记的局部密度，\(V_{\mathfrak f}(z)\) 为原来的小素因子生存积。则这个真实联合命中数至多
\[
\boxed{\displaystyle
\left(e^\gamma\frac{2475}{392}+o(1)\right)
 B_{\mathfrak f}g_\ell V_{\mathfrak f}(z).}
\]
误差在原盒及整个标记带内一致。

### 分母常数与严格比较

令 \(\nu_1(r)\) 为 \(r_2\) 单独的坏根数，\(\nu_2(r)\) 为 \(r_2,u\) 合并后的坏根数。定义
\[
a_r=\frac{\nu_1(r)}{r-\nu_1(r)},\qquad
\Delta_r=\frac{\nu_2(r)}{r-\nu_2(r)}-a_r.
\]
在筛分母里，每个素数先给 \(a_r\)，只在 \(r<z\) 加上 \(\Delta_r\)。展开两部分，并只保留附加因子积 \(b\le z\)，得到
\[
G(Q)\ge
 \sum_{b\le z}\Delta(b)
 \sum_{\substack{d<Q/b\\(d,b)=1}}a(d).
\]
两条权均按平方自由整数乘法扩展。第一条调和和的首项为
\(C_1\log(Q/b)\prod_{r\mid b}(1+a_r)^{-1}\)。第二条归一化权
\(\Delta_r/(1+a_r)=g_r/(1-g_r)\)，其调和首项为 \(C_2\log z\)。这两条渐近对实际系数一致：提取调和因子后，常规局部系数的差为 \(O(r^{-2})\)；例外素数整除大小为 \(X^{O(1)}\) 的整数，卷积的绝对质量及绝对对数矩只有 \((\log\log X)^{O(1)}\) 损失。因此
\[
G(Q)\ge(1-o(1))C_1C_2\log z\,\log(Q/z).
\]
用 \((N+O(1)+Q^2)/G(Q)\) 作上界，再代入
\(B_{\mathfrak f}g_\ell\sim N/(C_1\log r_2)\) 和
\(V_{\mathfrak f}(z)\sim e^{-\gamma}/(C_2\log z)\)，即得到所报常数。[Nowak，Selberg 筛 Lemma 1](https://arxiv.org/pdf/math/0410010)

在同一标记带，原包络的系数至少是
\[
e^\gamma\frac{2(.0466)}{.233-.222}
=e^\gamma\frac{466}{55},
\qquad
\frac{2475}{392}<\frac34\frac{466}{55}.
\]
因此可逐纤维、逐真实标记改进，再乘原非负惩罚权求和。#1408 的负余量证书已经在 \(\log\ell/\log X\le .233(21/25)=.19572\) 的区间成立。本轮改进的带在其上方，单独替换这一带仍不足以证明 \(P_4\)。

### 原生复验

这条有限行使用旧原生纤维，核对真实标记及换元；它不作为宏观盒渐近证据。




输出为 `35325460246865008516067 88873 72944195647 96834691951`。已证的是这一带的真实惩罚项上界改进，原双素数计数及 \(P_4\) 下界仍未决定。全程只读。
The bound is for this specific upper marking band; it cannot by itself reverse the certified P4 deficit at smaller markings.
