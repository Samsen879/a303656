# 斜率多项式的连续多条 Newton 边

令 $a=9^q,\ b=25^q$，$q\ge1$，给非空、互异、共轭稳定的扭点表 $\Theta\subset\mu_Q^2$，$Q$ 只含 3、5 为素因子。$A=(a,b)$，$R_*=\prod_O\mathbb Z[\xi_{d_O}]$ 如 P642，表点用 $\theta=(\zeta,\eta)$。本篇把 $Z=a-X$ 取成与 [FULL_LIFT](FULL_LIFT.md) 中 $x$ 相反的符号，$y=Y-b$。记
$$
             Z_\theta=a-\zeta,\quad y_\theta=\eta-b,\quad
                     S_\theta=Z_\theta/y_\theta .
$$
二者均不为零。要求非零 $P(S,Y)\in\mathbb Z[S,Y]$ 在所有 $(S_\theta,\eta)$ 消失。问题是斜率坐标的系数能怎样联动。只读研究分别提出按第二轴消极点和比较相邻两张表的办法。

## 1. 全部截断的准确局部模数（P-NTAIL-684 · PROVED）

写
$$
      P(S,b+y)=\sum_{j,l\ge0} c_{jl}S^j y^l,\qquad
                \kappa=\max_{c_{jl}\ne0}(j-l).
$$
以下 $\kappa\ge0$。可先约去公共的 $Y-b$ 次幂，不会破坏消失条件。记
$$
 B(Z,y)=y^\kappa P(Z/y,b+y),\qquad
      [y^h]B=Z^{\kappa-h}E_h(Z)\quad(0\le h\le\kappa).
$$
$B$ 和各 $E_h$ 为整式，$E_0\ne0$。令
$$
     F_t(Z,y)=\sum_{h=0}^t y^h Z^{t-h} E_h(Z),
                       \qquad 0\le t\le\kappa .
$$
有
$$
 \boxed{\quad
       \left.\frac{Z F_t(Z,y)}{y^{t+1}}\right|_\Theta\in R_*
              \quad (0\le t<\kappa),\qquad
       \left.\frac{F_\kappa(Z,y)}{y^{\kappa+1}}\right|_\Theta\in R_* .
       \quad}                                                     \tag{AE1}
$$
在每个分量，整除记号 $u/v\in R_*$ 指真有理商落在指定的幂基整数格。首个结论用**一个** $Z$，不用 $Z^{\kappa-t}$。这包括所有未匹配素数。

### 1.1 证明

末项由 $B(\theta)=0$ 直接得到。对 $t<\kappa$，将系数按 $y$ 的次数截到 $t$，得到 $Z^{\kappa-t} F_t$。原式 $B$ 中 $y^h$ 的系数在 $h\le\kappa$ 时有 $Z^{\kappa-h}$ 因子。固定一个有限处，取任一嵌入，记 $u=v_p(Z_\theta)$ 和 $v=v_p(y_\theta)$。若 $u\ge v$，$F_t$ 每项赋值都 $\ge tv$。若 $u<v$，被截去的项中 $t<h\le\kappa$ 的赋值都至少
$$
   hv+(\kappa-h)u\ \ge\ (t+1)v+(\kappa-t-1)u ,
$$
$h>\kappa$ 的项也有同一下界。因此
$$
            v_p(F_t)\ge(t+1)v-\min(u,v).                         \tag{AE2}
$$
对 $p\nmid Q$，所有嵌入合起来检测幂基上的整性，见 P525 §1.2 的单位 Vandermonde。对 $p\mid Q$，可不假定分歧处的整数环结构。因 $p=3$ 或 5，$Z$ 或 $y$ 在整个幂基环张量 $\mathbb Z_p$ 上是单位（另一个加数被 $p$ 整除）。若 $Z$ 可逆，由 $Z^{\kappa-t}F_t$ 的直接整除即可。若 $y$ 可逆更显然。这证明 (AE1)。在任一匹配处 $p^e\Vert G$，损失最多 $\min(u,v)=e$。在其余处没有损失。

### 1.2 反向延拓不需要更多素数

任给 $t\ge0$、$E_0,\ldots,E_t\in\mathbb Z[Z]$ 且 $E_0\ne0$，设 $ZF_t/y^{t+1}|_\Theta\in R_*$。取普通次数 $w$ 足以在表上满行秩，$a_w$ 为 P525 的指数。对任一 $\kappa>t$，存在 $P$ 在斜率表上消失，最大值恰为 $\kappa$，且前 $t+1$ 条边恰为 $a_w E_0,\ldots,a_w E_t$。若直接给 $F_t/y^{t+1}|_\Theta\in R_*$，则也允许 $\kappa=t$。

事实上，先取 $\kappa=t+1$。由 $a_w$ 的定义，可取普通整数式 $U(Z,y)$，在表上等于 $a_w ZF_t/y^{t+1}$，由 $X=a-Z,Y=b+y$ 代换不引入分母。令
$$
             B=a_w Z F_t-y^{t+1}U,\qquad
                 P(S,b+y)=y^{-t-1}B(Sy,y).
$$
每项在代换后都有 $y^{t+1}$，$P$ 整。首边没有丢掉，逐条核对即得结论。乘 $S^{\kappa-t-1}$ 处理更大 $\kappa$。最后一种情形在 $B$ 中把 $ZF_t$ 换成 $F_t$，用相应的 $U$ 并改除 $y^t$ 即可。这里没给 $U$ 的高度界。

## 2. 有高度界的反向延拓（P-NTAIL-685 · PROVED）

恢复 [P682](FULL_LIFT.md) 的 (FS0)–(FS1)、$i,c$ 及表 $\Theta_q$。仍给任意非负 $t$ 和上一节的 $E_0,\ldots,E_t$，要求 $E_0\ne0$，且
$$
        \left.Z F_t/y^{t+1}\right|_\Theta\in R_*,
 \qquad t+\max_h\deg E_h\le D/(qU^{30}),\quad
 h_E=\ln\max(1,\sum_{h=0}^t\|E_h\|_1).
$$
可取与这些输入**无关**的整数式 $C(Z,y)$，$C(0,0)\ne0$，以及依赖输入的非零整数式 $P(S,Y)$，使
$$
 \boxed{\begin{gathered}
     P(S_\theta,\eta)=0\quad(\theta\in\Theta),\qquad \kappa=t+1,\\
      y^{t+1}P(Z/y,b+y)
        \equiv C(Z,y)Z^{s+1}F_t(Z,y)\pmod{y^{t+1}},\\
      \deg P,\deg C\le D/(qU^{19}),\qquad
      \ln\|P\|_1\le\max(c,h_E)+D/U^{19}.
 \end{gathered}}                                                  \tag{AE3}
$$
这里 $s<K^{12}$ 是 P682 的真点幂零指数。在边序列上 (AE3) 的第三个因子贡献移位，公共 $C$ 逐层三角作用。保留下来的首边为 $C(Z,0)Z^s E_0(Z)$，$Z=0$ 处的额外重数为 $s$。

**证明。** 取 $R=y^{t+1}$，$F=Z^{s+1} F_t$。分式在表上整，且在 $p^e\Vert G$ 处新加的 $s$ 个 $Z$ 因子给出至少 $se$，故可在 (FLI8) 中用 $\nu=0$。$\ln\|F\|_1\le h_E+4q(s+1+t+\max_h\deg E_h)$ 指普通 $X,Y$ 支撑；$|R(\theta)|\ge1$。所以延拓 $L$ 的对数一范数至多 $\max(c,h_E)+D/U^{28}$。取
$$
    M=10B^3 j,\qquad C(Z,y)=a_w (XY)^M H(X,Y),\qquad
         B'(Z,y)=(XY)^M L(X,Y),\quad X=a-Z,\quad Y=b+y.
$$
(FW1) 给 $S_j$ 支撑各轴在 $[-M,M]$ 内。具体地
$$
       B'=C Z^{s+1} F_t-y^{t+1}(XY)^M P_*
$$
其中 $P_*\in S_j$ 为 P682 的延拓。因此为普通整式等式，且 $Z=y=0$ 时 $C\ne0$。两项最低总次均 $\ge t+1$，故 $P(S,b+y)=B'(Sy,y)/y^{t+1}$ 为整数式，满足全部消失条件。因 $E_0\ne0$，有 $B'(Z,0)\ne0$，得 $\kappa=t+1$。

$M\le30D/(qU^{20})$，$h_*=\deg H$ 的上界见 (FLI2) 前，故 $B',C$ 的次数 $\le 5M$，用 $h_*+s+1+t+\max\deg E_h\le M$ 即可。代 $Sy$ 后至多翻倍。由 $X,Y$ 转到 $Z,y$ 以及最后把 $y$ 还原成 $Y-b$，每次对数费用至多 $20qM$，中间代 $Z=Sy$ 与除 $y^{t+1}$ 不增系数和。故总增量 $\le D/U^{19}$。不要求有界次数版能去掉 $Z^s$。

## 3. 同一个第二坐标上方的阶梯（P-NTAIL-686 · PROVED）

仍可用 §1 的小参数。对每个第二坐标的准确阶 $f$，记 $r_f$ 为每个本原 $\eta$ 上方的不同 $\zeta$ 数。它与所取本原根无关，因为单位指数模 $Q$ 到模 $f$ 满射。记
$$
 M_f=\prod_{p\nmid Q}p^{v_p(\Phi_f(b))},\qquad
 G_f=\prod_{p\mid M_f,\ p^e\Vert G}p^e .
$$
不同 $f$ 的 $M_f$ 互素，因为 $p\nmid Q$ 时 $b$ 模 $p$ 的阶正是 $f$。$G_f\mid M_f$，各 $G_f$ 的积为 $G$。确实，$p\mid M_f$ 时在本原 $f$ 次根中恰有一个 $\eta$ 等于 $b\bmod p$，此处 $v_p(\eta-b)=v_p(M_f)$，与另一轴同匹配的 $\zeta$ 也至多一个。$p\mid Q$ 不匹配。

写 $P(S,Y)=\sum_{j=0}^m P_j(Y) S^j,\ P_m\ne0$。任一 $P_j\ne0$ 给出 $l=\operatorname{ord}_{Y=b}P_j$，$C_j(Y)=P_j(Y)/(Y-b)^l$。有
$$
 \boxed{\quad
        \prod_{f:a_f>0}\frac{M_f}{G_f^{\mathbf1_{a_f=1}}}
                       \ \mid\ C_j(b),\qquad
             a_f=(r_f-m+j-l)_+ .\quad}                           \tag{AE4}
$$
若 $\deg P_j<T$ 且 $\ln\|P_j\|_1\le h_j$，则
$$
 \begin{split}
       &l\ln b\le h_j,\qquad
       \ln|C_j(b)|\le h_j-l\ln(b-1)+(T-1-l)\ln b,\\
       &\sum_{f:a_f>0}\big(\ln M_f-\mathbf1_{a_f=1}\ln G_f\big)
                    \le h_j-l\ln(b-1)+(T-1-l)\ln b .
 \end{split}                                                      \tag{AE5}
$$
例如只取若干 $r_f\ge r$ 的层。若这些层 $\sum_f\ln(M_f/G_f)>h_j+(T-1)\ln b$，则 $l\ge r-m+j$。特别首项 $P_m$ 在此条件下必须被 $(Y-b)^r$ 整除。

**证明。** 固定 $p\mid M_f$ 和相应 $\eta$，在分开所有 $Q$ 次根的非分歧环中，$P(S,\eta)$ 被
$$
     D(S)=\prod_{\zeta:\,(\zeta,\eta)\in\Theta}
                          (y_\theta S-Z_\theta)
$$
整除，商先允许分式系数。若 $P(S,\eta)$ 为零式则下述逐系数下界自动成立。否则这些根互异，商的次数 $\le m-r_f$，其系数的最小赋值至少 $-v_p(G_f)$。最后一步用 Gauss 乘法，因 $D$ 的系数最小赋值为 $\sum_\zeta\min(v_p(y_\theta),v_p(Z_\theta))=v_p(G_f)$。$D$ 的 $S^k$ 系数至少有 $y_\theta^k$。因此
$$
       v_p(P_j(\eta))\ge (r_f-m+j)v_p(y_\theta)-v_p(G_f).
$$
除去 $(Y-b)^l$ 后，若 $a_f=1$，以 $C_j(\eta)\equiv C_j(b)\bmod y_\theta$ 得到 $M_f/G_f$ 的整除。若 $a_f\ge2$，$v_p(G_f)\le v_p(y_\theta)$，得到整个 $M_f$。这给出 (AE4)。$C_j$ 乘 $Y-b$，系数和至少增长 $b-1$ 倍（反三角不等式）。另外用 $C_j$ 的 Mahler 量至少 1，乘 $(Y-b)^l$ 往 Mahler 量中增加 $b^l$ 倍，一范数不小于 Mahler 量。这一元事实可直接对根逐个用 P648 §1 的圆平均。于是得到 (AE5)。

高次赋值可以保留在另一个整数上。若 $\Phi_f\nmid P_j$ 且 $a_f>0$，则
$$
      M_f^{a_f}/G_f\ \mid\
             \prod_{\operatorname{ord}\eta=f} C_j(\eta)\ne0,
 \qquad
      a_f\ln M_f-\ln G_f+l\ln|\Phi_f(b)|\le\varphi(f)h_j.         \tag{AE6}
$$
这是上面逐处不等式对整数 norm 的直接后果。后一个界用原始 $P_j=C_j(Y-b)^l$ 的 norm 抵消全部 $\eta-b$。被 $\Phi_f$ 除尽的 $P_j$ 只用 (AE4)，这些 $f$ 的 $\varphi(f)$ 之和至多 $\deg P_j-l$。

把 (AE6) 的高次幂改写为整除 $C_j(b)$ 会错。例如 $q=1,Q=f=3$，两轴本原且 $\zeta=\eta,\eta^2$ 两个方向均入表。取
$$
 P(S,Y)=\big((Y-25)S-(9-Y)\big)\big((Y-25)S-(9-Y^2)\big)
                    +\Phi_3(Y) S^2.
$$
则 $C_2(25)=651,\ l=0,\ a_f=2$。$M_f=217$ 含 31，31 不匹配，因为 $9^3\ne1\bmod31$。故 $M_f^2/G_f$ 不整除 $651$，尽管在根 $\eta$ 上确有 (AE6)。

## 4. 自检与余量

`OPENBLAS_NUM_THREADS=1 python3 -I -B code/angular_edge.py`，依赖 P525 脚本的幂基和 SymPy。使用 $q=1,3$，包括一张第二轴阶严格小于联合阶的表。对 151 件斜率式检验 996 次 (AE1)，其中 150 次去掉首式的 $Z$ 后整除即失败。反向升起 96 份前缀，程序直接用独立方子式作为可用的公倍数，逐条核对。另核了 679 个系数下界、10 组纤维的 30 次高幂整除。将单独的 $\Phi_f$ 项也放到首列后，有 24 个样本否定直接把 (AE6) 用于 $C_j(b)$；初版只在较低列加此项，未暴露这一问题。(AE3) 中的有界提升另用 P682–683 的系数格和直线测试。小表不假设已在 (FS0) 巨大起点以上。

单有首项范数仍然不足。以同宽的 $r$ 个方向、$n$ 个不同 $\eta$ 而言，(AE5) 最多由强迫 $l\ge r$ 给出 $h_m\ge r\ln b$。若按很长的 $S$ 次数作抽屉，$T<n$ 时每列付约 $rn\ln b/T$，这里还没有余量。取 $T>n$ 又已有只依赖 $Y$ 的平凡消失式。这个比较是方向诊断，不是对全部插值的排除结论。整个过程只用扭点表和底数的实际位移，与四类 parity、固定 targets 和先前历史无关，未对 P-z0 或 P-proj 另作假设。
