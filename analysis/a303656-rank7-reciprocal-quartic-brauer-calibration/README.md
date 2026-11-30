# Brauer obstruction for a reciprocal quartic, with native split evaluation control

**得到了一个真正的二下降障碍，但它目前只在小参数反控上闭合。** 同形曲线 \((u,M,C)=(2,109,113)\) 处处局部可解，一个合法的 Brauer 局部和却排除了所有有理四次点。原数 \(113=7^2+8^2\) 仍是整数两平方。把同一类用于字面 \(C\) 时，未知的 \(C\) 惯性支撑不参与求和，但在已知素数 \(M\) 处就出现了两种局部值，故该类单独不能给出障碍。**字面 \(C\) 仍为 UNKNOWN。**

### 可计算的 Brauer 类

写 \(X=Y^2+u^2+1\)，四次覆盖为 \(MB^2=X^2-4C\)。对任意整数 \(t\) 且 \(t^2\ne C\)，令
\[
D_t=M(t^2-C),\qquad h_t=X-2t,\qquad \mathcal A_t=(D_t,h_t).
\]
这是光滑完备曲线上的非分歧四元数类。若 \(h_t=0\)，在该点的剩余域中 \(D_t=(MB/2)^2\)，所以零点处的剩余类消失。无穷远处 \(h_t\) 的极点阶为二。若有理点存在，Hilbert 互反要求该点的全部局部符号之积为 \(+1\)。

当 \(p\nmid 2D_t\) 时，局部符号恒为 \(+1\)。若 \(Y\) 有分母，\(v_p(h_t)=2v_p(Y)\) 为偶数。若 \(Y\) 整且 \(p\mid h_t\)，则 \(D_t\equiv(MB/2)^2\bmod p\)，且右侧非零。因此若 \(\gcd(t,C)=1\)，**所有 \(p\mid C\) 都从求和中消失**。这些素因子仍关系到覆盖是否处处局部可解。

有两条精确的合成边界：

- \(t=\pm u\) 时 \(D_t=-M^2\)，而 \(h_{\pm u}=Y^2+(u\mp1)^2\)。这两个四元数类都分裂。
- 任意 \(t\) 与 \(-t\) 的类之和是常数类 \((D_t,M)\)，因为 \(h_t h_{-t}=M(B^2-4D_t/M^2)\)，括号是二次范数。因此把正负 \(t\) 配对可以消去局部变化，也会消去全部非常数信息。

### 正反控制与字面结果

取 \(t=-15\)。反控 \((u,M,C)=(2,109,113)\) 给出
\[
\mathcal A_{-15}=(763,Y^2+35),\qquad 763=7\cdot109.
\]
曲线处处局部可解。在 \(2,3,5\) 可分别从 \((Y,B)\equiv(0,1)\bmod8,(1,1)\bmod3,(1,1)\bmod5\) 提升。在 \(109\) 用 \(B=0,\ Y^2\equiv-1\bmod109\)，在 \(113\) 用 \(Y=0\) 与 \(M\equiv-4\bmod113\) 为平方。判别式剩余坏素数 \(7,61\) 来自 \(F=-427\)，约化后以 \(B/Y\) 为坐标得到非退化二次曲线，存在 \(Y\ne0\) 的光滑点。其余奇素数由良好约化的 genus-one 点数界给出仿射点，实点取足够大的 \(Y\)。[Weil 的有限域点数界](https://doi.org/10.1090/S0002-9904-1949-09219-4)

这个 Brauer 类的局部值在 \(2,7,109\) 处分别恒为 \((-1,+1,+1)\)：

- 在 \(2\)，\(M\equiv5\bmod8\) 排除非整 \(Y\)。若 \(Y\) 偶，则 \(Y^2+35\equiv3\bmod4\)。若 \(Y\) 奇，令 \(x=(Y^2+5)/2,\ b=B/2\)。从 \(x^2-109b^2=113\) 得 \(4\mid b\)，且 \(x\equiv7\bmod8\)，故 \(Y^2\equiv9\bmod16\)。于是 \(Y^2+35\) 的赋值为二，奇数部分仍为 \(3\bmod4\)。两支的符号均为 \(-1\)。
- 在 \(7\)，若 \(Y\) 是单位或有分母，符号为 \(+1\)。若 \(7\mid Y\)，则 \(Y^2+35\) 的赋值为一、单位部分为 \(5\bmod7\)，符号仍为 \(+1\)。
- 在 \(109\)，\(Y^2\) 的两种约化为 \(-1,-9\)，所以 \(h_t\) 约化为 \(34,26\)，两者均是平方。

其余位置均为 \(+1\)，总积为 \(-1\)。正控取 \((u,M,C,Y,B)=(4,29,45,19/5,132/25)\)。此时同一试验为 \((145,1536/25)\)，所有局部符号均为 \(+1\)，且保留上轮的整数恢复 \(45=3^2+(-6)^2\)。

对**字面** \(u=2370\) 与同一个 \(t=-15\)，\(\gcd(15,C)=1\)，所以同样无需读取 \(p\mid C\) 的 Brauer 值。但在字面素数 \(M\) 处，\(Y^2\equiv-(u-1)^2,-(u+1)^2\) 两支都能在 \(B=0\) 提升，且对应的符号是
\[
\left(\frac{2(u+15)}{M}\right)=+1,\qquad
\left(\frac{2(-u+15)}{M}\right)=-1 .
\]
因此即使字面覆盖处处局部可解，也能在 \(M\) 处改变这个单类的总积。这个失败在已知素数处已经确定，无需分解额外的 \(C-225\)。尚缺的是一个在 \(M\) 处固定、在其余位置仍能给出非平凡总和的类，或新的独立下降信息。


## Reproduce

Run `python -I -B verify.py`. The command checks the genuine small global obstruction and rational positive control, and reproduces the literal M Euler power computations, but does not supply a standalone primality certificate for M. The literal M interpretation uses the existing separate primality result. No occurrence of the original rank-7 cofactor as a Gaussian norm has been settled.
