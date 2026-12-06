# Finite modular signatures do not certify the native early norms

**得到了一个无需分解的有限面板反证。** 我构造了两个真实整数目标，保持原三标签、六处物理读数和 \(H<n<2H\)。它们与原生 \(k=0\) 在每个 \(p\le10^7\) 的模 \(p^2\) 读数上完全相同，也保持此前大素数 \(117825508651\) 的模立方读数。第一个目标的第一早余量有私有惰性奇赋值，第二个目标的第二早余量有私有惰性奇赋值。两次否决都用同一个合数证书验证。**原生 \(k=0\) 本身仍未判定。**

### 可迁移的合数证书

写 \(R_i=D(u^2+v^2)+\delta_i\)，其中 \(\delta_i=(H-h_i)/G\)，目标是 \(n=H+GD(u^2+v^2)\)。若某个正整数 \(B\equiv3\bmod4\) 满足
\[
R_i\equiv B\pmod{B^2},\qquad \gcd(B,R_{3-i})=1,
\]
则 \(R_i/B\equiv1\bmod B\)。因此 \(B\) 中每个素因子的赋值在 \(R_i\) 中都原样保留，且这些素因子都不在另一条早余量中。\(B\equiv3\bmod4\) 保证其中至少一个 \(3\bmod4\) 素因子以奇次出现。这直接认证私有否决，**无需给出 \(B\) 的因子或任何素性证明**。

本次使用
\[
B=2147483848863464125817541023,\qquad
M=L(10^7!)^2\cdot117825508651^3,
\]
其中 \(L=\operatorname{lcm}(64,27,103,127,131,151)\)。代码核验 \(\gcd(M,B)=1\)。两组坐标都取 \((u,v)\equiv(2,179)\bmod M\)，故归一化端点及两个早余量都保持原生模 \(M\) 读数。再用 CRT 选择模 \(B^2\) 的坐标，使指定的一条早余量等于 \(B\bmod B^2\)，另一条与 \(B\) 互素。两组还共用同一个整数横坐标。

同一组模 \(B^2\) 数据可用于**任意**与 \(B\) 互素的 \(L\) 的倍数 \(M\)。取坐标的最小非负 CRT 代表后，条件 \(2GD M^2B^4\le H\) 就足以保留普通高度。本次显式 \(M\) 满足 \(2GD M^2B^4<2^{10^9}<H\)。这些反控属于允许两个端点坐标变化的原标签家族。它们说明，仅凭该有限记录和已知整数端点范数，无法推出任一早余量必为两平方。

### 独立复验

脚本只对 \(10^7!\) 作一次模乘积，既无逐素数的余量扫描，也不展开阶乘或原始高幂。


Run `python -I -B verify.py`. Root replay passed both composite saturated odd-inert supports, without factoring either target or the certificate. The coordinates are symbolic CRT integers with rigorous height bound; no raw k=0 decision.
