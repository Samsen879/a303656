# Canonical r-factor switching and a disjoint third region

**三因子换元覆盖了一块真正的新区域。** 在其中，\(n+h\) 没有大于 \(X^{2/3}\) 的素因子，而且任取两枚素因子 \(u,v\)，都不存在满足 \(X/(uv)<d<\sqrt{\max(u,v)}\) 的第一轴素数。三因子换元仍可去重捕获超过全部真实第二轴点的 \(1/2000\)。这个比例对整数 \(1\le h\le2X\) 一致。

## 一般 \(r\) 因子换元

记 \(b\) 为两平方布尔指示，\(B_h(X)=\sum_{X<n\le2X}b(n+h)\)。固定 \(r\ge2\)，按升序选择 \(r-1\) 枚分裂素数 \(\ell_i\equiv1\bmod4\)，以及一枚较大的动态分裂素数 \(e\)。设
\[
 X^{a_i^-}<\ell_i\le X^{a_i^+},\qquad
 X^{s_0}<Pe\le X^{s_1},\qquad P=\prod_{i=1}^{r-1}\ell_i ,
\]
其中各冻结区间严格有序且不交，\(0<s_0<s_1<1\)。定义
\[
 \beta_-=s_0-\sum_i a_i^+,\qquad
 \beta_+=s_1-\sum_i a_i^-,
\]
并要求
\[
 \beta_->a_{r-1}^+,\qquad 1-s_0<a_1^-.
\tag{1}
\]

若 \(Pe\mid n+h\)，余商 \(k=(n+h)/(Pe)\le4X^{1-s_0}<\ell_1\)，对充分大的 \(X\) 成立。因此这 \(r\) 枚素数就是 \(n+h\) **按重数排序的最大 \(r\) 枚素因子**，每枚只出现一次。这个规则给出确定的唯一分配，无需除以排列数。若还需指定第一轴素数 \(d\)，可选候选中的最小者。

令 \(N(n)\) 数 \((X^{c_0},X^{c_1}]\) 内整除 \(n\) 的分裂素数。对固定的阶数 \(j\ge1\)，假设
\[
 1-s_0<c_0<c_1<a_1^-,\qquad j c_1<\beta_-/2.
\tag{2}
\]
在满足上述因子窗口且 \(b(n+h)=1\) 的整数上，令 \(T_j=\sum_n\binom{N(n)}j\)，\(T_0\) 为点数。则
\[
 \frac{T_j}{B_h(X)}
 =\Phi_r\,\frac{\mu^j}{j!}+o(1),\qquad
 \mu=\frac12\log\frac{c_1}{c_0},
\tag{3}
\]
其中
\[
 \Phi_r=\frac1{2^r}
 \int_{s_0}^{s_1}\int_{\prod_i[a_i^-,a_i^+]}
  \frac{da_1\cdots da_{r-1}\,ds}
       {a_1\cdots a_{r-1}(s-\sum_i a_i)\sqrt{1-s}}.
\]
误差一致于 \(1\le h\le2X\)。\(T_0\) 只需 (1)。若 \(j=1,2\) 均可用，去重捕获率下界为 \(\Phi_r\max(\mu-\mu^2/2,\mu/(1+\mu))\)。

**动态指数的上端确为 \(\beta_+\)。** 每行有 \(X^{\beta_-}<e\le X^{\beta_+}\)。把冻结指数限制在各自左端附近，并把总乘积指数限制在 \(s_1\) 附近，得到一个正体积子箱。由 (3)，对每个固定 \(\varepsilon>0\)，在该箱内有正比例的真实第二轴点满足 \(e>X^{\beta_+-\varepsilon}\)。若 \(j=1,2\) 可用，同样可要求存在候选 \(d\)。因此 \(\beta_+\) 在实际点上可以逼近，而素数分布的统一模数预算必须按 **下端** \(\beta_-/2\) 计算。

### 证明

固定冻结元组，只让 \(e\) 在 \((X^{s_0}/P,X^{s_1}/P]\) 中变化。两平方判据给出 \(b(Pek)=b(k)\)。取一个无序 \(j\) 元组 \(d_1,\ldots,d_j\)，设 \(q=\prod d_i\)。由于 \(d_i\) 小于所有选定第二轴素数且大于 \(k\)，若 \(d_i\mid h\) 则该行为空；其余可用行给出 \(e\) 在模 \(4q\) 的一个既约类。不同无序元组对应不同模数。

在二进区块 \(T<e\le2T\) 上逐 \(k\) 使用 Bombieri–Vinogradov，保留原来要求的
\[
  (X+h)/(Pk)<e\le(2X+h)/(Pk).
\]
由 (2)，模数比 \(T^{1/2}\) 小一个固定幂。每块 \(k\le4X/(PT)\)，故误差在所有冻结元组上只支付
\(\sum_{\ell_1,\ldots,\ell_{r-1}}P^{-1}=O(1)\)。包括二进区块求和后，总误差为 \(O_A(X/\log^A X)\)。 [Bombieri，On the large sieve](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300005313)

主项中的整数和始终为
\[
 \sum_{(X+h)/(Pt)<k\le(2X+h)/(Pt)} b(k).
\]
实际商尺度 \(X/(Pt)\ge X^{1-s_1}\)，故 Landau 渐近一致给出 \((c_{\rm LR}+o(1))X/(Pt\sqrt{\log(X/(Pt))})\)。令 \(s=\log(Pt)/\log X\)，动态素数给出 \(ds/[2(s-\sum a_i)]\)，各冻结分裂素数的倒数和给出 \(da_i/(2a_i)\)。第一轴无序素数和趋于 \(\mu^j/j!\)，因为删去的 \(d_i\mid h\) 至多 \(O_{c_0}(1)\) 枚，而重复素数项趋零。以 \(B_h(X)\sim c_{\rm LR}X/\sqrt{\log X}\) 归一化，即得 (3)。 [Landau 渐近及误差](https://arxiv.org/abs/2111.12662)

## 与前两种换元严格不交的三因子区域

取
\[
 (a_1^-,a_1^+]=(0.24,0.27],\qquad
 (a_2^-,a_2^+]=(0.29,0.345],\qquad
 (s_0,s_1]=(0.97,0.999],
 \qquad(c_0,c_1]=(0.035,0.085].
\]
动态指数范围是 \((0.355,0.469]\)，二阶模数指数至多 \(0.17<0.355/2\)。余商指数至多 \(0.03<0.035\)。

- 最大素因子 \(e\le X^{0.469}\)。这排除了此前要求大于 \(X^{2/3}\) 的单因子换元。
- 任意两枚素因子的乘积至多 \(X^{s_1-a_1^-}=X^{0.759}\)。即便选较大者作动态素数，仍有 \(uv\sqrt{\max(u,v)}\le X^{0.9935}<X\)。所以整个满足 \(X/(uv)<d<\sqrt{\max(u,v)}\) 的两**素因子**换元类都排除在外，包括此前的具体乘积窗口。这个障碍的范围是动态变量为一枚素数、另一枚素数冻结的机制。

在这一区域，\(\mu=\frac12\log(17/7)>2/5\) 且 \(\mu<1\)。由三个指数之积不超过 \(1/27\)，
\[
 \Phi_3\!\left(\mu-\frac{\mu^2}{2}\right)
 >
 \frac{27}{4}\cdot\frac3{100}\cdot\frac{11}{200}
 \cdot\frac{283}{2000}\cdot\frac8{25}
 >\frac1{2000}.
\]
其中 \(283/2000<\sqrt{0.03}-\sqrt{0.001}\)。所以这是旧覆盖之外的实际新增份额。与此前两个不交下界合并，三种机制捕获超过 \(21.35\%\) 的真实第二轴点。

若沿用第一轴的惯性平方层上界，冻结块 \(P\) 与第一轴模数互素且 \(P\equiv1\bmod4\)，乘以 \(P\) 保持此前的单位平均。取 \(R=X^{0.03}\)、平方层截断 \(m\le X^{0.0001}\)，模数指数预算为 \(0.085+2(0.03)+2(0.0001)=0.1452<0.355/2\)，且 \(2(0.0001)<1-s_1\)。因此这个新区域也可接入原上界机制。以上捕获比例本身只涉及真实第二轴。


Reproduce integer factorization, exact endpoints, and native disjointness gates with `python replay.py`. In particular the third region is disjoint from all one-dynamic-prime two-factor choices of the stated form, not just the previously selected box. The union captures true second-axis points, not the unrestricted pair correlation.
