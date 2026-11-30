# Shared moving Vaughan prime truncation on the native shoulder

Uses #948/#952. This absolute saving handles only the designated shared-prime part of the full weighted square. The nonsynchronous-prime remainder is still a genuine signed short-window correlation, not a solved main term.

**#952 的肩部二阶矩可以扣除两侧共享同一移动 Vaughan 素数的整类项。** 对底素数不整除 \(c\) 的共享项，按原权求绝对和为
\[
O\!\left(VJ^2X^{-1/100}\right)
\]
每个实际低模类成立。这里 \(V\asymp pq/K\) 是提升后的肩部长度，\(J=E/c\)。这是从原 Vaughan 乘积中精确分出的部分，节省来自共享除子的进程约束。两侧使用不同 Vaughan 素数时的带符号相关仍未解决。 [#952 的实际肩部平方](https://github.com/Samsen879/a303656/pull/952/files) [#948 的实际根预算](https://github.com/Samsen879/a303656/pull/948/files)

### 共享素数幂的精确扣除

保留原权
\[
B(e_i)=\sum_{\substack{h_i\mid e_i\\h_i>X^{1/80}}}\Lambda(h_i).
\]
固定低模类和提升地址 \(D'=\rho+CZ\)。两侧仍须同时满足 \(p\mid D'e_1+w\)、\(q\mid D'e_2+w\)，保留原 \(\chi_4(pq)/(r_1r_2)\)、两个实际指数窗和伴随素数门。

在 \(h_1,h_2\) 同为某枚素数的幂时，设
\[
u=\min(h_1,h_2),\qquad v=\frac{u}{(u,c)}.
\]
两侧的实际指数都在同一个 \(c\)-余类。写 \(e_i=e_0+cz_i\)，则 \(u\mid e_1,e_2\) 要么无解，要么令两个 \(z_i\) 都落在同一个模 \(v\) 的余类上。剔除 \(e_1=e_2\) 后，该层至多有 \(O(J^2/v^2)\) 个有序地址对：若 \(v\) 超过窗口跨度便无命中，否则进程计数中的端点常数可吸收入 \(J/v\)。

给定 \(c\) 后，每个素数幂 \(v>1\) 唯一确定对应的 \(u\)。固定 \(u\) 的两个 Vaughan 幂选择及其对数权可用对数幂支付。每条非零仿射形式在原读素数范围内只有 \(O(1)\) 枚素因子，伴随素数仍按真实候选求和。因此，对任意 \(R\ge2\)，**整个 \(v>R\) 的共享层**满足
\[
\ll VJ^2(\log X)^C/R.
\]
\(e_1=e_2\) 的层为 \(O(VJ(\log X)^C)\)。零值 \(D'e_i+w=0\) 沿用 #948 的单独预算。若共享底素数不整除 \(c\)，就有 \(v=u>X^{1/80}\)，得到所报节省。这个结论也覆盖底素数整除 \(c\)、但去掉低模强制部分后仍足够大的幂。小的强制重叠和不同底素数的项继续保留。

### 剩下的配对估计

固定第一侧的实际 \((p,e_1)\) 后，令 \(Z=z_p(e_1)+p\,b\)。第二侧读的是同一个字面 \(w\) 下的真实形式
\[
q\mid (\rho+Cz_p(e_1)+Cp\,b)e_2+w.
\]
在代表尺度，\(b\) 窗长 \(U\asymp V/p=X^{.098+o(1)}\)，实际 \(e_2\) 进程长 \(J=X^{.271+o(1)}\)，而 \(q=X^{.428+o(1)}\)。固定 \((q,e_2)\) 只读一个 \(b\bmod q\) 的地址。单个 \(q\) 的连续面积预算是 \(UJ/q=X^{-.059+o(1)}\)，所以逐 \(q\) 的完整进程主项不足以控制实际短窗占用。

一个足够的输入是，在保留上述剩余 Vaughan 项及真实第二侧符号后，令 \(R(p,e_1)\) 为这条短进程的第二侧权与其完整模 \(q\) 密度项之差，证明
\[
\sum_{p,e_1}|R(p,e_1)|^2
\ll_A PJ(UJ)^2(\log X)^{-A}.
\]
这里可先支付伴随素数碰撞，再用第一侧实际系数的 \(O(PJ(\log X)^C)\) 平方预算作 Cauchy–Schwarz。所得尺度正是 \(VJ^2\) 上的对数节省。此输入尚未证明。

### 内联原生复验

#952 的正号肩部地址同时含有真实共享项 \((\log 11)^2\) 和真实非共享项 \(\log173\,\log281\)。两项都使用同一提升整数 \(D'=79253524499\) 上的实际双整除。有限测试中 \(11>X^{1/80}\) 且 \(11\nmid c\)。

