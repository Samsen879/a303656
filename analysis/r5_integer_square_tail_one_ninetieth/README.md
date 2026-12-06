# An X^(1/3−1/90) tail for large integer square divisors

设 \(0<c<C\) 固定，\(cX\le V<V+H\le CX\)，\(q=2^j3^i\le X^{2/3+1/1000}\)，\(i,j\ge0\)，\(J=H/q\)。对任意 \(a\bmod q\)、\(z\ge1\)，一致有
\[
\#\{(g,m)\in\mathbb Z_{>0}^2:g>z,\ (g,q)=1,\ 
 V<g^2m\le V+H,\ g^2m\equiv a\bmod q\}
\ll_{c,C} J/z+X^{1/3-1/90}.
\]

先设 \(a\) 既约。令 \(\kappa=1/90\)。小段 \(g\le X^{1/3-\kappa}\) 逐 \(g\) 计 \(J/g^2+O(1)\)。大段 \(g>X^{1/3+\kappa/2}\) 先固定 \(m\le CX/G^2\)，其中 \(G=\max(z,X^{1/3+\kappa/2})\)。模 \(q\) 至多有八个平方根类，每个 \(m\) 给 \(O(1+J/\sqrt{Xm})\) 个候选，合计 \(O(X/G^2+J/G)\)。上截点只取 \(1/3+\kappa/2\)，因为交换变量后的余因子高度是 \(X/G^2\)。

中段在任意截短壳 \(I\subset[P,2P]\) 内处理。对两个实际端点 \(W=V,V+H\)，取整式的误差由
\[
S_h(W,I)=\sum_{\substack{g\in I\\(g,q)=1}}
e\!\left(hW/(qg^2)-ha\bar g^2/q\right),\qquad 1\le h\le R=X^{7/400}
\]
控制。Erdős–Turán 后积分小数部分，主项精确为 \(J\sum_{g\in I,(g,q)=1}g^{-2}\)。两端点分别估计，保留原半开窗。 [Erdős–Turán，定理 III](https://www.renyi.hu/~p_erdos/1948-02.pdf)

- **\(q<X^{27/100}\)** 时按模 \(q\) 切片。沿 \(g=u+qt\)，实相位二阶导数量级为 \(hXq/P^4\)，模逆项恒定。对截短切片作二阶导数检验，再按 \(1/h\) 求和，得到壳误差
  \[
  O\!\left(P/R+\sqrt{XqR}/P+\sqrt{q/X}\,P^2\right).
  \]
- **\(q\ge X^{27/100}\)** 时令 \(q_h=q/(h,q)\)。取步长 \(B=\prod_{\ell=2,3}\ell^{\lceil v_\ell(q_h)/4\rceil}\)，并给仍整除 \(q\) 而已从 \(q_h\) 消失的素数补一次幂。沿 \(g=u+Bt\)，模逆平方是精确三次式，首项分母 \(K=q_h/(q_h,4B^3)\asymp q_h^{1/4}\)。实相位按长度 \(P\max(1,hW/(qP^2))^{-1/3}\) 分块，保留二次 Taylor 项，余项总变差 \(O(1)\)。完整块在切片中的长度标度 \(N_0\ge X^{0.154}\)，且 \(K\ll X^{0.168}\)。两次 Weyl 差分对任意截长 \(N\le O(N_0)\) 给出
  \[
  \ll_\epsilon X^\epsilon
  (N_0K^{-1/4}+N_0^{3/4}+K^{1/4}N_0^{1/4}).
  \]
  这里末次线性系数的分母只损失 \((6,K)\)，再按两移位的乘积归组。首项在求和时保留 \((h,q)^{1/16}\)，由
  \[
  \sum_{h\le R}(h,q)^{1/16}/h
   \ll \log(2R)\sum_{d\mid q}d^{-15/16}\ll\log(2R)
  \]
  得壳误差 \(O_\epsilon(P/R+X^\epsilon P(q^{-1/16}+X^{-0.038}))\)。这一步比逐频率取最坏公共因子有余量。 [#128 的逆平方立方展开](https://github.com/Samsen879/a303656/pull/128/files)

取 \(P\) 的上下端 \(X^{1/3-\kappa}\)、\(X^{1/3+\kappa/2}\)，上述误差的四个临界指数分别低于 \(1/3-\kappa\) 达 \(1/1200,1/1440,17/1800,1/4800\)。因此可吸收除数界及壳数的对数损失。非既约 \(a\) 先除去 \(d=(a,q)\)，以 \(X/d,q/d\) 为新尺度，\(J\) 保持不变。若新模数少了原素因子，放松相应单位条件仍给上界。

Run `python3 verify.py` without optimization for two identical exact counts of the actual moving-window pairs and positive/negative integer controls. This note addresses the scalar square tail only. It neither asserts a stronger graph theorem on its own nor gives prescribed-target coverage. The earlier, weaker version is [#141](https://github.com/Samsen879/a303656/pull/141).
