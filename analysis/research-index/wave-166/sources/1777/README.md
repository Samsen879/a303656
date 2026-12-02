**原 \(C\) 和 \(T\) 仍为 UNKNOWN。** 我核验了字面高斯坐标 \(b\) 在 \(10^6\) 以下的全部素因子，找到了一个新的可用支持素数 \(P=669637\)。它单独使用或与 2 合用都被严格排除。任何非平凡平方类 \(\delta\) 仍须含一个大于 \(10^6\) 的分裂素因子。另得到 \(\delta=1\) 分支的精确二进赋值，强于模 16 或模 32 条件。

### 字面支持与奇素数限制

仍取 \(c=2370,\ N=C-c^2=a^2+b^2,\ k=bc\)。确定性筛和逐素数除法给出
\[
b=2\cdot5\cdot4787\cdot669637\cdot R.
\]
这四个素因子的赋值均为 1。\(R\) 为 381 位合数，且没有 \(\le10^6\) 的素因子。只对 \(b\) 做了这个有界计算。

对真正提升，设
\[
x^2\pm kq^2=\delta\,u_\pm^2,\qquad \gcd(x,q)=1.
\]
若奇素数 \(p\mid\delta\)，比较两式赋值可知 \(v_p(k)\) 必为奇数。除去该素幂后，两式首单位之比为 \(-1\)，故 \(p\equiv1\bmod4\)。若 \(v_p(k)\) 为奇数、\(p\nmid\delta\)，则两式的首单位都来自 \(x^2\)，故 \((\delta/p)=1\)。

因此可写
\[
\delta=2^\epsilon P^\eta H,\qquad \epsilon,\eta\in\{0,1\},
\]
其中 \(H\) 只含 \(R\) 中有奇赋值的 \(1\bmod4\) 素因子。逐项实算后，必要条件为
\[
\begin{aligned}
(H/3)&=(-1)^\epsilon,&
(H/79)&=(-1)^\eta,\\
(H/4787)&=(-1)^{\epsilon+\eta},&
(H/P)&=(-1)^{\epsilon+\eta},\\
(H/C)&=(-1)^\eta .
\end{aligned}
\]
在 \(P\mid\delta\) 的分支，除去一层 \(P\) 后使用了实算的 \((k/P\,/\,P)=-1\)，其中分子 \(k/P\) 为整数商。最后一式来自提升必须给出 \(\sqrt{2\delta}\bmod C\)。取 \(H=1\) 时，第一、第二式已经强制 \(\epsilon=\eta=0\)，所以已知支持只剩 \(\delta=1\)。

还有一个直接约束本原坐标的字面条件：
\[
\left(\frac{\delta}{5}\right)=-1
\quad\Longleftrightarrow\quad v_5(x)=1.
\]
这里 \(v_5(k)=2\)，且 \(k/25\equiv4\bmod5\)。若 \(v_5(x)=1\)，则 \(q\) 是单位，除去 25 以后，两式恰有一式是两倍非零平方，另一式为零。若 \(v_5(x)\ne1\)，两式的首单位来自 \(x^2\) 或 \(\pm(k/25)q^2\)，均为平方。特别地，\(\delta=1\) 排除 \(v_5(x)=1\)。

### \(\delta=1\) 的精确二进条件

字面 \(k\equiv28\bmod128\)。若 \(q\) 奇，分别按 \(x\) 奇、\(v_2(x)=1\)、\(4\mid x\) 检查模 16，两式中总有一式非平方。故 \(h=v_2(q)\ge1\)，且 \(x\) 奇。

取带符号的 \(U,V\)，满足 \(U^2=x^2+kq^2,\ V^2=x^2-kq^2\) 及 \(U,V\equiv x\bmod4\)，置 \(Z=UV=\pm z\)。两次平方差给出
\[
\begin{aligned}
v_2(U-V)&=2+2h,\\
v_2(x^2-Z)&=3+4h,\\
v_2(U+V-2x)&=2+4h .
\end{aligned}
\]
第一式用 \((U-V)(U+V)=2kq^2\) 和 \(v_2(U+V)=1\)。第二式用 \(x^2-Z=(U-V)^2/2\)。第三式用 \((U+V-2x)(U+V+2x)=-(U-V)^2\)，其中第二因子的赋值恰为 2。特别地，规范符号下 \(Z\equiv x^2\bmod128\)。

这些赋值不能继续提高。真实对照 \(K=254364\equiv28\bmod128,\ x=1945,\ q=2,\ U=-2191,\ V=-1663\) 同时达到三条等式。取模数 \(3643633=UV\)，还得到饱和块 \(1663,2191\)，均为 \(7\bmod8\)。这说明字面二进条件本身仍容许真正提升。本轮没有取得原 \(C\) 的提升、模根或因子。


## Reproduce

Run `python3 -I -B verify.py`. The 1,000,000 cutoff applies only to the literal companion coordinate b; no factor of literal C or new rank-7 conclusion. Dependencies: #1760, #1768, #1773.
