# Height obstruction and complete small-error recovery for complementary Gaussian factors

**字面 rank-7 的共享虚坐标四次子族中，翻转范数 \(T\) 与标量 \(|B|\) 必须相差超过 \(2^{401}\)。** 结合上一轮的 \(T>2^{402}\)，对选取较小翻转部分的取向，有
\[
2^{402}<T<|B|-2^{401}.
\]
更一般地，互补高斯因子之间的有理比例误差给出一个显式高度上界。固定比例与固定误差时，四次消元能直接回收所有候选，无需逐个扫描 \(Y\)。原 \(C\) 仍为 **UNKNOWN**。

### 互补因子的高度障碍

保留字面 \(C\)、\(u=2370\)、\(M=C-u^2\) 和 \(N\pi=M\)。令 \(r=u-1,\ s=u+1\)。图中的整数点满足
\[
G=(r+iY)/\pi,\qquad B^2+4=N(G)N(s+iY).
\]
按上一轮的高斯取向分解，存在 \(\epsilon=\pm1\)、高斯单位 \(\omega\) 与高斯整数 \(\eta,Q\)，使
\[
\eta Q=\omega G(s+\epsilon iY),\qquad
\bar\eta Q=B\pm2i .
\]
取单位使 \(B\ge0\)。记 \(T=N\eta\)。对任意正整数 \(a,b\)，令 \(D=bQ-a\eta,\ F=ND\)。行列式给出 \(D\ne0\) 及精确恒等式
\[
TF=(bB-aT)^2+4b^2.
\]

**高度界。** 对每个这样的整数点及每组 \(a,b\)，
\[
\boxed{|Y|\le 2u\sqrt M\,F+6M^{3/4}\sqrt{abF}.}
\]
证明如下。设 \(P=(r+iY)(s+\epsilon iY)\)、\(\xi=|\eta|,\ \psi=|Q|\)。高斯整数 \(\bar\omega\pi D^2\) 的虚部非零，因为其在 \(\pi,\bar\pi\) 的赋值奇偶相反。其相位与 \(P\) 的相位之差，是 \(D\) 分别相对 \(\eta,Q\) 的两个相位差之和。利用 \(|\det(\eta,D)|=2b,\ |\det(Q,D)|=2a\)，三角不等式给出
\[
1\le \sqrt M F\frac{2u|Y|}{|P|}
     +2\sqrt M\sqrt F\left(\frac b\xi+\frac a\psi\right).
\]
若 \(|D|<a\xi/2\)，则 \(\rho=\psi/\xi\in(a/(2b),3a/(2b))\)，故 \(b\sqrt\rho+a/\sqrt\rho<3\sqrt{ab}\)。代入 \(\xi\psi=|P|/\sqrt M\) 与 \(|P|\ge Y^2\)，即得上界。若 \(|D|\ge a\xi/2\)，则 \(\xi\le2\sqrt F/a,\ \psi\le3\sqrt F/b\)，直接得到 \(Y^2\le6\sqrt M F/(ab)\)，也蕴含所述上界。

对字面 \(M\)，已有取向同余给出 \(|Y|\ge L\)，其中 \(L\) 有 831 位。下方程序用整数运算严格比较，排除了整个范围
\[
F\le2^{400},\qquad abF\le2^{407}.
\]
特别地，若 \(|B-T|\le2^{401}\)，取 \(a=b=1\)，则 \(T>2^{402}\) 与 \(TF=(B-T)^2+4\) 推出 \(F<2^{400}\)，矛盾。选择较小翻转部分可令 \(T\le\sqrt{B^2+4}\)，而此处 \(B>1\)，故 \(T\le B\)。

### 固定误差的完整回收

给定 \(a,b,D\)，写 \(\eta\bar D=J+ic\)，其中 \(c=\pm2b\)，再写
\[
R(J)+iI(J)=\bar\omega\pi D^2(J+ic)\bigl(a(J+ic)+F\bigr).
\]
令 \(H=bF^2,\ k=s+\epsilon r\)。原复数等式等价于
\[
Y=\frac{I(J)}{Hk},\qquad
\epsilon I(J)^2+Hk^2R(J)-H^2k^2rs=0.
\]
四次首项非零，因为 \(\operatorname{Im}(\bar\omega\pi D^2)\ne0\)。每组单位及符号至多四个 \(J\)，总计至多 64 个。回代检查 \(Y,\eta,Q,G\) 的整性及本原条件。这也给出任意固定 \(a,b\) 和有界 \(ND\) 子族的有效有限性。

正反控使用同一小型图 \(u=44,\ \pi=7+18i,\ D=-1,\ b=1\)。\(a=8\) 恢复 \(Y=4,\ B=101\)，其中 \(\eta=3-2i,\ Q=23-16i\)，确有 \(Q-8\eta=-1\) 及 \(\bar\eta Q=101-2i\)。\(a=7\) 的完整回收为空。标准库程序已实跑，整数符号分段另与 1,000 个小四次式的逐点结果一致。

Replay the integer margin and fixed-error controls with `python3 -I -S -B verify.py`.

覆盖边界是共享虚坐标图中具有指定比例误差的整数点。尚无定理保证任一实际点具有落入排除范围的比例与误差，也没有得到原 \(C\) 的坐标或惰性奇赋值因子。
