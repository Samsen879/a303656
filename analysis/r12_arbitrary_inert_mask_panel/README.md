# Arbitrarily many inert valuation patterns on a shared actual target

**两条真平方和锚点可以同时支持任意有限数量的独立惰性素数阻断。** 更强地，对每个 \(r\ge1\)，可选出 \(r\) 个不同惰性素数，并在同一个实际 \(n\) 上为它们的每个非空子集 \(J\) 安排一条真实 \(3,5\) 标签。该行的正残余在 \(J\) 内各素数处有精确奇赋值，在其余选定素数处是单位。两条锚点有显式整数平方坐标。全部 \(2^r+1\) 条标签的 \(3\) 指数两两不同，\(5\) 指数也两两不同。

### 素数选择与共同相位

取互异素数 \(\ell_i\equiv3\pmod4\)。由于
\[
\frac{3^{\ell_i}+1}{4}\equiv3\pmod4,
\]
可从中取一个惰性素数 \(p_i\)，使 \(w_i=v_{p_i}(3^{\ell_i}+1)\) 为奇数。它不等于 \(3\)，且 \(\operatorname{ord}_{p_i}(3)=2\ell_i\)：阶整除 \(2\ell_i\)，不整除 \(\ell_i\)，阶为 \(2\) 又会迫使 \(p_i\mid4\)。所以各 \(p_i\) 互异。

令
\[
m_i=w_i+3,\qquad M=\prod_i p_i^{m_i},\qquad
L=\operatorname{lcm}_i\varphi(p_i^{m_i}).
\]
\(M\) 是平方。取 \(c=d=Lk\)，用两个交叉偏移锚点
\[
A=3^{c+3}+5^d,\qquad B=3^{c+1}+5^{d+2}.
\]
这里 \(B-A=24(5^d-3^c)\)。因为 \(24\) 在每个选定素数处都是单位，**锚点同余的精确条件**就是 \(3^c\equiv5^d\pmod M\)。共同周期 \(L\) 同时满足它，两个锚点差的系数无需吸收任何选定素数。

给每个非空 \(J\) 分配不同正整数 \(\nu(J)\in[1,2^r-1]\)，取
\[
E_J=2\prod_{j\in J}\ell_j^2,\qquad
S_J=3^{c+3+E_J}+5^{d+L\nu(J)}.
\]
对任一 \(n\equiv A\pmod M\)，第二轴偏移在模 \(M\) 下消失。若 \(i\notin J\)，精确阶 \(2\ell_i\) 说明 \(p_i\nmid n-S_J\)。若 \(i\in J\)，提升指数给出
\[
v_{p_i}(n-S_J)
  = w_i+2\,\mathbf 1_{\{p_i\in\{\ell_j:j\in J\}\}}
  <m_i .
\]
平方乘积是必要的设计细节。例如 \((\ell,p)=(3,7),(7,547)\) 同时入选时，直接乘指数得到 \(v_7(3^{42}-1)=2\)，反而丢掉 \(7\) 的阻断。平方乘积给出 \(v_7(3^{882}-1)=3\)。

### 同一个真整数与高度

令 \(K=1+(B-A)/(2M)\)，取整数 \(u\) 和 \(v=K-u\)。同一个目标满足
\[
n=A+M(u^2+v^2)
 =B+M\big((u-1)^2+(v-1)^2\big).
\]
两条坐标都是整数。对每个 \(p_i\)，未缩放的两条平方和至多删去一个 \(u\bmod p_i\)：第一条只能在 \(K\equiv0,\ u\equiv0\) 时为零，第二条只能在 \(K\equiv2,\ u\equiv1\) 时为零。因此每个长度 \(\prod_i p_i\) 的完整周期至少有 \(\prod_i(p_i-1)\) 个合格整数，且锚点赋值恰为 \(m_i\)。

设 \(H\) 是所有偏移和 \(M\) 的最大值。对**每个** \(X\ge5^{4(H+L)}\)，取 \(k=\lfloor\log_5 X/(4L)\rfloor\)。所有标签小于 \(2\sqrt X\)，两轴指数都随 \(\log X\) 增长。上式的二次函数最小值小于 \(X\)，因为 \(K<2\sqrt X/M\)。若 \(u_0\) 是上升支上 \(n(u_0)=X\) 的实根，则
\[
u_0<u\le u_0+\frac18\sqrt{X/M}
\quad\Longrightarrow\quad
X<n(u)<2X .
\]
二次式在这段的增量至多 \((\sqrt2/4+1/32)X\)。结合完整周期计数，固定素数组时每个这样的区间有 \(\gg_M\sqrt X\) 个不同真目标。上述阈值完全有效，也允许素数数目随高度无界增长。取 \(\ell_1=3\)，再从 \(4\prod_{i\le r}\ell_i-1\) 选下一素数，即可逐步生成全部面板。

### 小型真整数复验

用较短偏移也能实测三素数。取 \((c,d)=(978,726)\)，锚点偏移为 \((3,0),(1,2)\)，三条测试偏移为 \((2,1),(0,6),(4,8)\)。按素数 \(7,11,19\) 排列，实际残余赋值依次为
\[
(2,2,2),\ (2,2,2),\ (1,0,0),\ (0,1,0),\ (0,0,1).
\]
以下标准库脚本构造并检查实际整数，输出 `3409`，即该 \(n\) 的位长。


Run `python3 -B verify.py`. The included three-prime structural check verifies all seven residue masks by modular exponentiation without materializing the immense exact structural labels. A separate structural \(r=1\) test does construct a literal integer and both coordinates at the prescribed uniform height. The compact three-prime singleton example is also reproduced with actual integers.

For the height quantifier, let \(H\) bound both coordinate offsets of every label as well as \(M\). At \(X\ge5^{4(H+L)}\) the selected \(Lk\) is at most \(\frac14\log_5X\) and each offset is at most the same bound. Hence each label is below \(2\sqrt X\); also \(\sqrt X>M\) and the anchor difference is less than \(2\sqrt X\), giving \(K<2\sqrt X/M\). Modulo each chosen prime, the two excluded residue cases are disjoint as cases of \(K\), so at most one class is lost. Distinct integer \(u\) on the increasing branch give distinct \(n\).

The theorem furnishes a finite selected panel with all masks at each constructed target. It places no restriction on additional primes or labels, and is not a representation theorem at an externally given \(n\).
