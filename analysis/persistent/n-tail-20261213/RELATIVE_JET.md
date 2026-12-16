# 真点局部行的相对指数

写出 [FAN_DELETION](FAN_DELETION.md) 两侧高度比较的算术意义。仅考察一个真点，不在本篇开根。把两个局部商的比较直接写在它们的维数差上。分别对两张表作 (LQ1)、(LQ3) 再相减，会多付旧维数倍的误差。

## 1. 嵌套的两个局部商（P-NTAIL-665 · PROVED）

沿用 [LOCAL_QUOTIENT](LOCAL_QUOTIENT.md) §1 的 $\Theta,Q,A=(a,b),b_*=|b|\ge\max(2,|a|)$，$(Q,M_A)=1$，取根次数为 1。令 $G$ 为其准确匹配积，$W=\ln G$，$\Delta_p=\theta_p-A$。记 $\mathfrak m=(x,y)$。$D_0\subseteq D_1$ 是两个有理行模，均在 $\mathbb Q[x,y]/\mathfrak m^s$ 的对偶中，$s\ge1$。容许零模。它们分别对应理想 $\mathfrak b_0\supseteq\mathfrak b_1\supseteq\mathfrak m^s$，记
$$
 \begin{gathered}
  B_i=\mathbb Z[x,y]/(\mathfrak b_i\cap\mathbb Z[x,y]),\quad L_i=\dim D_i,\quad
         l=L_1-L_0,\qquad h_i=h(D_i),\\
  m_p(D_i)=\min_{F\in\mathfrak b_i\cap\mathbb Z[x,y]}v_p F(\Delta_p),\quad
  \Xi_i=\prod_{p\mid G}p^{m_p(D_i)},\qquad
                             g(D_i)=\ln\Xi_i-h_i .
 \end{gathered}
$$
$h_i$ 在局部次数 $<s$ 的标准单项式基取，扩大截断仅补零。零模对应全环理想，$h(0)=0,\Xi(0)=1$。$B_i$ 在本节表示取整数系数的局部商，允许幂零元。

令 $w$ 使普通总次 $w$ 的求值满行秩，$a_w$ 如 P525，$j\ge w+s$。总次 $j$ 的扭点普通求值行记为 $E_j$，$D_i$ 的行平移到 $A$ 并作用于总次 $\le j$ 的式子，记为 $D_{i,j}$。置 $U_j(D_i)=E_j+D_{i,j}$，$C_i$ 为它们的接合指数，按 (LQ1)。有
$$
             \boxed{\qquad
                \Xi_1/\Xi_0\ \mid\ C_1/C_0\
                              \mid\ a_w^l\,\Xi_1/\Xi_0 .\qquad}    \tag{RJ1}
$$

**证明。** $B_i$ 均为自由整模，$B_1\to B_0$ 满射，核记 $K$，秩为 $l$。对 $B_i$ 都有满射
$$
          \sigma_i:B_i\longrightarrow\mathbb Z/\Xi_i,\qquad
          F\mapsto (F(\Delta_p)\bmod p^{m_p(D_i)})_{p\mid G},
$$
由整数常数和中国剩余定理。$m_p(D_i)$ 有限，由 $\mathfrak m^s$。$K$ 在 $\sigma_1$ 下的像恰为模 $\Xi_0$ 约化的核。逐 $p$ 取达到 $m_p(D_0)$ 的式子，它的类在 $K$ 中，故该充分必要的最小赋值在这个像内能达到。有限循环群按素数的投影决定子群。

记 $Y_i$ 为在 $\Theta$ 消失的总次 $\le j$ 整数式平移 $X=a+x,Y=b+y$ 后在 $B_i$ 的像。则 $C_i=[B_i:Y_i]$，把扭点取值的目标取为它自己的像，局部取值已满，正是 P642 §2.1 的联合矩阵。并且
$$
                 a_w\ker\sigma_i\subseteq Y_i\subseteq\ker\sigma_i.
$$
右半是逐 $p$ 代入。左半取 $z\in\ker\sigma_i$，由局部总次 $<s$ 的整数式表示，逆平移回 $X,Y$ 后在 $R_*$ 的值属于 P642 §2 的 $\mathfrak d$，因该理想的商正是各匹配分量模 $p^{m_p(D_i)}$ 的积。由 (LQ2) 乘 $a_w$ 后可在同一次数内用局部为零的整式消掉这些值。$Y_1$ 满射到 $Y_0$，所以 $C_1/C_0=[K:Y_1\cap K]$。其中 $[K:K\cap\ker\sigma_1]=\Xi_1/\Xi_0$，剩余指数整除 $a_w^l$，得证。

## 2. 实处投影的维数差（P-NTAIL-666 · PROVED）

假设有复系数普通多项式 $I$ 消去 $\Theta$，$\deg I\le j-s+1$，$I(A)\ne0$。则
$$
 \boxed{\begin{split}
  \mathscr H&:=h(U_j(D_1))-h(U_j(D_0))+g(D_1)-g(D_0),\\
  \mathscr H&\ge l\left(\ln\frac{|I(A)|}{\|I\|_1}
       -(s-1)\ln(1+b_*)-\tfrac12\ln n_s-\ln a_w\right),\\
  \mathscr H&\le l\big(j\ln(1+b_*)+\ln(j+1)\big),
                \qquad n_s=s(s+1)/2 .
 \end{split}}                                                       \tag{RJ2}
$$

**证明。** 取 $D_0$ 的饱和整基延为 $D_1$ 的饱和整基，后 $l$ 个向量到 $D_0$ 正交补的投影体积为 $\exp(h_1-h_0)$。将全部行按 $F\mapsto F(a+x,b+y)\bmod\mathfrak m^s$ 变换。它们仍是各个 $D_{i,j}$ 的饱和基，因逆平移给整数满射。后 $l$ 行投影到 $U_j(D_0)$ 的正交补后，体积为
$$
              (C_1/C_0)\exp(h(U_j(D_1))-h(U_j(D_0))).
$$
这是将两个联合整基的体积相除，旧扭点体积相消。上述平移矩阵每列一范数 $\le(1+b_*)^j$，总列数开方 $\le j+1$，投影后可先去掉局部 $D_0$ 的部分，给出上界。

反向用 $I(X,Y)(X-a)^r(Y-b)^t,\ r+t<s$ 的列。算子范数 $\le\|I\|_1\sqrt{n_s}(1+b_*)^{s-1}$。它在行上杀掉 $E_j$，并将 $D_{i,j}$ 按局部乘 $I$ 的转置映到 $D_i$。在 $D_1/D_0$ 上这个作用的行列式为 $I(A)^l$，因为减常数后幂零。在复欧氏范数上使用投影，算子投到旧模正交补后，再取 $l$ 阶体积，故
$$
 |I(A)|^l e^{h_1-h_0}
 \le \big(\|I\|_1\sqrt{n_s}(1+b_*)^{s-1}\big)^l
       (C_1/C_0)e^{h(U_j(D_1))-h(U_j(D_0))}.
$$
结合 (RJ1) 得下界。这里没有把相对高度直接换成两个绝对高度的误差和。

## 3. 极小者的真点局部判据（P-NTAIL-667 · PROVED）

恢复 P662 的 (FS0)–(FS1) 参数、满足 (FS5) 的 $i$、$\Theta_q$、$A=(9^q,25^q)$、$Q=Q_q$，$\mathcal A$ 为 $V_q(i,c)$ 在 $A$ 处的行模。$\Xi,g,W$ 按本篇 §1，用 $\Theta_q$ 作为表，取根次数仍为 1。设
$$
                            \eta=D/U^{18}.
$$
对局部截断次数 $\le J/10$ 的任意有理子模 $\mathcal B\subseteq\mathcal A\subseteq\mathcal B'$，有
$$
 \boxed{\begin{split}
    g(\mathcal A)-g(\mathcal B)
                &\ge(c-\eta)\dim(\mathcal A/\mathcal B),\\
    g(\mathcal B')-g(\mathcal A)
                &\le(c+\eta)\dim(\mathcal B'/\mathcal A).
 \end{split}}                                                       \tag{RJ3}
$$
若 $W>c+\eta$，则 $\mathcal A\ne0$。若 $W<c-\eta$，则 $\mathcal A=0$。且 $W$ 至少为 (FS0) 原表所有实际匹配素数的完整对数匹配积，至多 $3KD$。

**证明。** 由 (FD2) $\mathcal A$ 的长度 $<J/100$，所以也可在所给截断内表示。$w=w_0=32T_q$。用 $j=J$，(RJ2) 下界中的插值式可取 P643 的 $I$，取 $v=w+1$，其次数 $\le w+1$，在 $A$ 的值模 $\ge1$，对数一范数 $\le M_{\rm MP5}+6K$。(FS4) 及 $s\le J/10$、$\ln(1+25^q)<4q$ 给出误差每维至多
$$
              D/U^{90000}+4qJ+2K .
$$
加上 (FD3) 的 $D/U^{76}$ 仍小于 $\eta$，得第一行。用 $j'=40B^3i$ 作 (RJ2) 上界，结合 (FD4) 得第二行，此时误差每维 $\le320 B^3Jq+2K<\eta$。当 $\mathcal A=0$ 时可加一个普通点，此时 $g=W$。反之非零时 $\ln\Xi\le s W$，取 $\mathfrak m^s$ 在其理想中的最小 $s\le\dim\mathcal A$，$h\ge0$。两种断言遂得。

最后原表 $Q_{\rm old}=qQ_q$，因 $q$ 整除所有阶。两张表用于取 gcd 的两个幂相同，旧匹配在取幂后仍在新表内。反方向不必成立。各 $p$ 处的新匹配点准确阶 $e\in(D_q/2,D_q]$，$p\nmid Q_q$，故 $p^{v_p(G)}\mid 9^{qe}-1$，由 $e$ 次根具有同一模 $p^{v_p(G)}$ 值。对至多 $K$ 个不同阶求和得上界。未假定无高素数幂。

### 3.1 最靠近 $W$ 的结论

设 $W\ge D/U$，取 $c=W-D/U^{10}$，则 $c$ 在允许区间，$\mathcal A\ne0$。用 $s$ 表示刚才的最小幂次，$L=\dim\mathcal A$，有
$$
 \boxed{\qquad
 (L-s)W+h(\mathcal A)+\sum_{p^e\Vert G}(se-m_p(\mathcal A))\ln p
        \le 2LD/U^{10}.
       \qquad}                                                     \tag{RJ4}
$$
直接在 (RJ3) 取 $\mathcal B=0$；其它每个子模同样有第一行的边际限制。由 P644，对 $s\ge2(L-s)+3$ 还有 (LQ5) 的同一切向，右边取 $2LD/U^{10}$，因为 P644 §4.2 在 (LQ4) 后只用这里的三项。若 $s=1$，则 $L=1$ 且 (RJ4) 左端为零。此处没有得到矛盾。

## 4. 核验

本目录 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/relative_jet.py`。以嵌套的局部截断、有分母弧、多重普通点为例，用中心 Hermite 指数直接核对 (RJ1)，用 Gram 行列式及有理插值核对 (RJ2)。29 套系统共 216 次比较，122 次旧模非空，150 次准确匹配指数增加，9 次有额外指数。末四组使用 P643 自检的 $(2,2)$、$Q=45$、$G=73$。尺度另见 `python3 -I -B -S code/fan_deletion.py`。这些测试没有把任一小方案认定为 (FS0) 范围的极小者。

本篇用真匹配积和真扭点位移，仍须控制 $s$ 大小时局部生成元所能产生的接触。与固定 targets、全部历史、零目标及 parity 无关，未对覆盖事件使用投影倒推。T 未证。
