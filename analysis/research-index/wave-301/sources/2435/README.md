# Sharp short-lag payment for a fixed native Q4 divisor

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is an independent second-moment tool for the fixed original divisor 65 and content 6 on the native wide layer, not the full divisor sum, long-lag estimate, or Boolean theorem. `replay.py` checks the local degeneracy controls and the exact arithmetic of all stated power margins.

**独立推导确认：固定原 $d=65$、$g=6$ 的 Q4 宽层，可以支付完整的对角项和尖锐短滞后 $|r|\le X^{11/40}$，两原相位分别成立。** 折算到原带符号和的 Cauchy 预算是 $O_\epsilon(HX^{-1/80+\epsilon})$。长滞后仍待估。我读到了公开的宽层定义和完成公式，未找到单独发布的短滞后稿，因此以下是独立推导。全程只读。 [原宽层 #2434](https://github.com/Samsen879/a303656/pull/2434) · [原完成 #2415](https://github.com/Samsen879/a303656/pull/2415)

### 全模门槛下保留的界

设 $L=56160$、$M=aL$。令 $T_h(b)$ 是固定 $b\bmod M$ 后，对所有满足原行列式、奇偶、模 $216$ 相位及 $d=65$ 门槛的 $c\bmod M$ 求 $e_M(h'c)$ 的和，其中 $h'=4h$。完成滞后相关
$
\Gamma_a(\ell,h';r)=
\sum_{b\bmod M}e_M(\ell b)T_h(b+r)\overline{T_h(b)}.
$
在 $p\parallel a,\ p\nmid L$ 上，原相位的有理部分为 $4h'r/[b(b+r)]$，至多另乘一个 CRT 单位。只有在 $p\nmid h'r$ 时才有两个不同的简单极点并可用 Weil 平方根界。退化时须允许平凡界。将这些一次素因子组成 $a_{\rm good}$，其余部分记为 $a_{\rm bad}=a/a_{\rm good}$。对高次素数幂用平凡界，在共享素数处保留完整的 $p^{v_p(a)+v_p(L)}$，得到
$
|\Gamma_a(\ell,h';r)|
\ll_\epsilon X^\epsilon
\sqrt{a\,a_{\rm bad}}\sqrt{(a_{\rm good},h'r)}.
$
对 $a\asymp\sqrt X$ 平均，平方满部分和固定共享素数的损失可吸收入 $X^\epsilon$。具体地，展开最大公因子因子后，所需的坏部分倒平方根和为 $O_L(\log X)$。所以对每个非零工作滞后和非零 $h'$，完成界之和为 $O_\epsilon(X^{3/4+\epsilon})$，对角频率一致。 [Weil 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

还有一处必须保留的退化。在 $p\mid d,\ p\nmid a$ 上，两条原斜率 $i_1,i_2$ 的极点在 $r=(i_2-i_1)a\bmod p$ 时合并。因此即使 $p\nmid h'r$，也可能没有平方根节省。对固定 $d=65$，这两个局部因子可以按常数支付。有限对照中，$p=13,a=5,r=2,(i_1,i_2)=(5,8)$ 的一个真实分支在 $h'=4,\ell=0$ 时，12 个非极点项的指数完全相同。共享模 $25$ 的检查也通过：同取 $a=5,b=1$，合法的 $c\bmod25$ 为 $1,16,21$，而 $6,11$ 失败，尽管它们模 $5$ 全部同余。

### 尖锐短滞后，包括交叉项

宽层的角向支撑长度为 $N\asymp X^{9/20}$，振荡量为 $P=KR=X^{7/40}$，其中 $R=X^{-1/40}$。记双端点差的振幅尺度为 $A_w=H/(XR)$。把原余弦拆成两个指数后，同号滞后的角向 Fourier $\ell^1$ 界为
$
O\!\left(A_w^2\sqrt{1+P|r|/N}\right).
$
因为移位后的相位导数相减，在缩放角坐标中只剩 $O(P|r|/N)$。所以在自然短滞后尺度 $J\asymp N/P=X^{11/40}$ 内，这个界为 $O(A_w^2)$。

要覆盖**原双端点权**的交叉项，我用的是正的 Fejér 型二次型。权 $(1-|r|/(2J))_+$ 对应长度 $2J$ 的移动和平方均值，因此可先用正性控制两指数之间的交叉项。随后把尖锐掩码 $\mathbf1_{|r|\le J}$ 除以这条三角权。所得有限格乘子的总变差为 $O(1)$，Fourier $\ell^1$ 为 $O(\log X)$。用调制后的正二次型重建尖锐截断，只添这一个对数；调制在每个滞后上只引入常相位。这个步骤覆盖尖锐截断的完整带符号二阶矩片段。

对角项用原纤维大小直接计数，为 $O_\epsilon(A_w^2X^{23/20+\epsilon})$。非零短滞后项用上述全模完成和，为 $O_\epsilon(A_w^2X^{49/40+\epsilon})$。乘上原 Cauchy 外因子 $(\sqrt X K)^{1/2}$ 后，两笔分别为 $O_\epsilon(HX^{-1/20+\epsilon})$ 和 $O_\epsilon(HX^{-1/80+\epsilon})$。

**剩余缺口是 $X^{11/40}<|r|\lesssim X^{9/20}$ 的带符号长滞后。** 对这一固定除子切片，一个足够的精确目标是把那部分二阶矩做到 $o(A_w^2X^{5/4}/(\log v)^2)$。短滞后的正二次型不能直接上界整个二阶矩；若以常规差分不等式这样做，会再付 $N/J=X^{7/40}$，连对角预算也失去节省。本结论也未支付不同 Brun 除子之间的混合项或完整 Boolean 下界。
