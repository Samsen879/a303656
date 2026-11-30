# A positive native true-prime plus P5 lower bound by a Richert weight

**#1402 的 \(P_8\) 可以无条件降到 \(P_5\)。** 在同一个固定宏观盒、同一真实素数窗内，要求 \(r_2\) 为真素数，且 \(p\) 无极小素因子、\(\Omega(p)\le5\)，原权总计数仍为 \(\asymp X\log X\)。这里 \(\Omega\) 计重数。原双真素数下界仍未证明。[#1402](https://github.com/Samsen879/a303656/pull/1402)

### 参数与权重

保留 #1402 的完整原生标签、模 \(216/7\) 单元、真分裂商 \(A,S\)、干净纤维及方程
\[
Sr_1r_2-Aqp=h.
\]
两枚线性读数仍在原实际端点内取值。沿用 \(C=Aq\le X^{.012}\)、\(r_2\) 尺度至少 \(X^{.493+o(1)}\)、\(p\le X^{.990}\)。令 \(L=\log X\)，取
\[
z=X^{.054},\qquad y=X^{.225},\qquad D=X^{.233}.
\]
在真 \(r_2\) 素数、且 \(p\) 无小于 \(z\) 的素因子的行上，使用 Richert 权
\[
w(p)=1-\frac58
  \sum_{\substack{z\le\ell<y\\ \ell\mid p}}
    \left(1-\frac{\log\ell}{\log y}\right).
\]
若 \(p\) 平方自由且 \(\Omega(p)\ge6\)，惩罚和至少为
\(6-\log p/\log y\ge 8/5\)，故 \(w(p)\le0\)。所有行都有 \(w(p)\le1\)。

重复素因子可直接支付。固定 \(A,q\) 后，在 \(P\asymp X/(Aq)\) 的原窗内，有某个 \(\ell^2\mid p,\ \ell\ge z\) 的整数至多 \(O(P/z+\sqrt P)\)。对固定 \(n,s,t,A,q\)，目标分解 \(m_t=Sr_1r_2\) 唯一，因为 \(S\) 是完整分裂部分且 \(r_1<r_2\) 均为真惰性素数。故删除重复素因子的代价为 \(o(XL)\)，也不会把 \(\omega\) 的界误用成 \(\Omega\) 的界。[Richert 的加权筛](https://doi.org/10.1112/S0025579300004563)

### 正性与模数预算

对每条纤维，把未筛真 \(r_2\) 的参考量记为 \(B_{\mathfrak f}\)，把 \(p\) 的局部筛密度积记为 \(V_{\mathfrak f}(z)\)。主下筛只需水平 \(z^4=X^{.216}\)，给出系数 \(f(4)=2e^\gamma\log(3)/4\)。

对一枚惩罚素数 \(\ell\)，剩余筛水平为 \(D/\ell\)。若 \(D/\ell<z\)，上界时把筛界降到 \(D/\ell\)，并计入密度比，而不把下筛公式延伸到该区间。写 \(\beta=.054,\ b=.225,\ \kappa=.233\)。线性筛上界与素数调和求和给出总惩罚的系数上界
\[
2e^\gamma\frac58\, I,\qquad
I=\int_\beta^b \frac{1-t/b}{t}
                  \frac{dt}{\min(3,(\kappa-t)/\beta)} .
\]
这里较短筛界始终至少为 \(X^{.008}\)。移动例外素数在该正幂范围的倒数和为 \(o(1)\)，故密度比可一致使用。[Jurkat–Richert，线性筛](https://doi.org/10.4064/aa-11-2-217-240) · [线性筛函数及加权用法](https://doi.org/10.1017/S0305004125000258)

无需数值积分即可认证正性：
\[
 I\le\left(\frac{\beta}{\kappa}+\frac13
                     -\frac{\beta}{\kappa-\beta}\right)
             \log(b/\beta)
 <\frac4{15}\frac32=\frac25 .
\]
第一步用 \((1-t/b)/(\kappa-t)\le1/\kappa\)。又有 \(\log3>13/12\)，所以净系数严格大于
\[
2e^\gamma\left(\frac{13}{48}-\frac58\frac25\right)
=\frac{2e^\gamma}{48}>0.
\]

每个惩罚项只使用额外除子 \(\ell d\le D\)。实际 \(r_2\) 进程的模数仍至多是 \(168C\ell d\)，其幂指数为
\[
.012+.233=.245<.493/2.
\]
同一个额外除子可被标记的次数至多为其素因子数，仍由 #1402 的除数权 BV 误差预算支付。原端点继续用最大端点误差控制。于是扣除重复素因子后，加权总和至少为
\[
\left(\frac{2e^\gamma}{48}+o(1)\right)
  \sum_{\mathfrak f}\frac{2\log q}{L}\,B_{\mathfrak f}V_{\mathfrak f}(z)
  -o(XL).
\]
右侧参考和为 \(\asymp XL\)，沿用 #1402 的真商调和质量与原生标签归一化。正权只能来自 \(\Omega(p)\le5\)，故得到实际 \(P_5\) 下界。直接粗筛上界给匹配的 \(O(XL)\)。

有理常数可这样复验：




已证的是同一实际联合计数从 \(P_8\) 降到 \(P_5\)。本证明未认证 \(P_4\)，也未把其中的合数行计入原双真素数扇区。全程只读。
The exact rational checker only checks the constants; the mathematical counting argument is separate. This does not establish true primality for the second variable.
