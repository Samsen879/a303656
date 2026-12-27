# 在真点指定局部系数并消去全部扭点

沿用 [FAN_DELETION](FAN_DELETION.md) 的全部参数，特别是 $i$ 满足 (FS5)，$c\ge D/U^{10}$。取
$$
   A=(a,b)=(9^q,25^q),\quad (x,y)=(X-a,Y-b),\quad
   \mathfrak m=(x,y),\quad w=32T_q,\quad E=E_q,\quad V=V_q(i,c).
$$
$\Theta$ 在本篇指 $\Theta_q$。$\mathcal A$ 是 $V$ 在 $A$ 处的局部行模，$\mathfrak b$ 是它在 $\mathbb Q[x,y]$ 的理想。若 $\mathcal A=0$ 则 $\mathfrak b=(1)$，$s=0$，否则 $s$ 是使 $\mathfrak m^s\subset\mathfrak b$ 的最小整数。由 (FD2)、(RJ3)、(SP4) 得
$$
                       0\le s\le \dim\mathcal A<K^{12}.
$$
这里 (SP4) 取 $C=c-D/U^{18}$。对每个含 $\mathfrak m^h$ 的有理局部理想 $\mathfrak a$ 记
$$
          m_p[\mathfrak a]=
              \min_{P\in\mathfrak a\cap\mathbb Z[x,y]}v_pP(\Delta_p)
                     \qquad (p^e\Vert G)
$$
按 [RELATIVE_JET](RELATIVE_JET.md) §1 的真匹配积 $G$ 和位移 $\Delta_p$。只读研究提出先用乘子把对偶行降至极小者，再对代数系数分离式使用有理配对。这里连同整个 $\mathfrak b$ 作乘积，保留其全部非齐次限制。

## 1. 结论（P-NTAIL-680 · PROVED，证明在 §§2–4）

给整数 $1\le r\le U^{30}$，记
$$
             n=s+r,\qquad \mathfrak a=\mathfrak m^r\mathfrak b,\qquad
                        j=i+d_q+r .
$$
存在**同一个**正整数 $D_1$，$\ln D_1\le D/U^{43}$，可用于下列每件 $\nu\in\mathfrak b\cap\mathbb Z[x,y]$。要求 $\deg\nu<n$ 且
$$
          v_p\nu(\Delta_p)\ \ge\ m_p[\mathfrak a]\quad(p\mid G).
                                                                  \tag{IL0}
$$
用 $m_p[\mathfrak b]+re$ 代右端也足够，因为可乘 $x^r$ 或 $y^r$ 达到这个值。令 $h_\nu=\ln\max(1,\|\nu\|_1)$。存在整数 Laurent 式 $F\in S_j$，满足
$$
 \boxed{\begin{gathered}
     F|_{\Theta}=0,\qquad
       F(a+x,b+y)\equiv D_1\nu\pmod{\mathfrak a},\\
                 \ln\max(1,\|F\|_1)
                          \le\max(c,h_\nu)+D/U^{38}.
 \end{gathered}}                                                   \tag{IL1}
$$
同余在有理截断环中，负幂在 $A$ 展开。当 $\mathfrak b=\mathfrak m^s$ 时，(IL0) 是逐 $p$ 的 $(r+s)e$，(IL1) 则精确保留总次 $<s+r$ 的整张系数表。一般情形必须按**饱和**乘积理想取 $m_p[\mathfrak a]$。不预设等于 $m_p[\mathfrak b]+re$。

## 2. 两种代表和降次数法（P-NTAIL-678 · PROVED）

### 2.1 两种代表

记 $a_w$ 为 P525 在表 $\Theta$ 的普通总次 $w$ 上的指数。存在普通整数式 $F_0$ 和实式 $Q_0$，普通总次至多 $w+n$，都在 $\Theta$ 上为零，在 $A$ 处同余于 $a_w\nu\bmod\mathfrak a$，且
$$
                        \ln\max(1,\|Q_0\|_1)\le h_\nu+D/U^{1000}.  \tag{IL2}
$$
整数者由 (IL0) 及 P665 的 $a_w\ker\sigma\subseteq Y$，截断次数 $n$ 适用，因 $\mathfrak m^n\subseteq\mathfrak a$。实式可直接取
$$
                      Q_0=a_w\nu(X-a,Y-b)-(Y-b)^n T
$$
其中 $T$ 按扭点上的商插值，$|Y-b|\ge b-1$。P633 和 (FS4) 给次数 $\le w$ 的右逆范数 $\le\sqrt{N_q}\exp M_{\rm MP5}$。取共轭平均后为实，故
$$
 \|Q_0\|_1\le
 a_w e^{h_\nu}(1+b)^n
       \left[1+(w+1)N_q e^{M_{\rm MP5}}
                         ((1+b)/(b-1))^n\right] .
$$
由 $n\le K^{12}+U^{30}$、$\ln(1+b)<4q$ 及 (FS4) 得 (IL2)。此处没有估 $F_0$ 的范数。

令 $D_l=x^l y^{r-l}$，$0\le l\le r$。有
$$
                 F_0-Q_0=\sum_l D_l R_l,\qquad
 R_l\in\mathfrak b_{\mathbb R},\quad R_l|_\Theta=0,\quad
                          \deg R_l\le w+s+r .                      \tag{IL3}
$$
先在总次 $<n$ 截断中分解，乘子可截到 $<s$，余下次数 $\ge n$ 的每项任意提 $D_l$ 后仍在 $\mathfrak m^s$ 内。对 $l>0$ 以总次 $w$ 补 $T_l$，使 $R_l-D_0 y^s T_l$ 在 $\Theta$ 上为零，并给 $R_0$ 加 $D_l y^s T_l$。全式不变，$D_0$ 在每个扭点非零，故最后 $R_0$ 也为零。这里在 $s=0$ 时只用第二种分解。

### 2.2 离指定行空间近的整行

在 $S_j$ 上用行空间
$$
 R=E_j+\{\text{取 }F(a+x,b+y)\bmod\mathfrak a
                  \text{ 的全部行}\}.
$$
它是有理空间。令 $z$ 为任一整数行，$y_*$ 为它向 $R^\perp$ 的正交投影。则
$$
  \|y_*\|_2< e^{-c-4qr}\quad\Longrightarrow\quad
          z(D_l P)=0\quad
    (P\in S_i,\ P\perp V_i,\ 0\le l\le r),                         \tag{IL4}
$$
其中 $P$ 乘积作为 $S_j$ 元素时补中心单项式。对于实、复组合仍可用双线性延拓。

**证明。** 在 $i+d_q$ 次考虑 $z_l(F)=z(D_lF)$。它是整数行，到 $(E+\mathcal A)_{i+d_q}$ 的欧氏距离严格小于 $e^{-c}$。确实 $D_l$ 的卷积范数至多 $(1+b)^r$，乘子送 $\mathfrak b$ 入 $\mathfrak a$，故 $z-y_*$ 的这次变换就在所需空间内。这里在环面取中心单项式作平凡化。

首先 $z_l$ 在整个方案 $\mathcal W_q$ 的行空间中。因为各 $l_q$ 次生成元的单项式倍都被 $(E+\mathcal A)_{i+d_q}$ 消灭，且范数 $<e^c$，故与 $z_l$ 配对为模 $<1$ 的整数。(FW2) 给成员关系。再把 $z_l$ 与次数 $d_q$ 的全体单项式相乘降到 $i$ 次，所得整数行各自距 $V_i$ 小于 $e^{-c}$，因 $(E+\mathcal A)$ 是子模。把这些行全部加给 $V_i$，终值仍为子模，因 $d_q$ 次单项式在原方案上张满。若有任何真增加，每加一个独立整行到已有饱和格，体积至多乘该行的投影长度，饱和后只会更小。故 $h+c\dim$ 严格下降，与极小矛盾。于是所有这些行已经属于 $V_i$，取中心单项式得 (IL4)。这个证明无需将 $R$ 全部放入原方案，也未假定 $\mathcal A$ 的局部理想由其最低齐次项生成。

## 3. 代数分离式的共同分母（P-NTAIL-679 · PROVED）

仍取 (IL4) 的 $z,y_*$。按 (FD2) 的构造，在最后补次以前取 $J_A$。由 (FS7)、(FL3) 加上单点式，度数至多 $b_0=2D/(qU^{387})$。将两个轴的下标同移 $\lfloor 10B^3 b_0\rfloor$，得普通代数系数式 $H$，满足
$$
 \deg H\le h_*=40B^3 b_0,\qquad
       h_1(H)\le D/U^{76},\qquad H(A)\ne0,\qquad H V_-\subset E.
$$
用 (FD1) 全部点在环面，故移动是乘局部单位。所有共轭也适用。任一共轭仍以 $H$ 记，令
$$
                       P_H=1-(1-H/H(A))^r .
$$
在 $A$ 处 $P_H\equiv1\bmod\mathfrak m^r$，而 $H\mid P_H$。由 (FW1) 及
$$
                  w+3n+2rh_*<JB^3/1000
$$
下文每个送入 (IL4) 的 $P$ 都在 $S_i$ 内。该不等式用 $rh_*\le80D/(qU^{57})$、$JB^3\ge D/(2qU^{20})$ 与 P656 §1.1 的 $T_q$ 上界。特别是只在 $S_i$ 的中心放普通次数，无需把普通次数限制到 $J$。

对任两共轭 $H,H'$，
$$
 \boxed{\qquad z(F_0P_H)=z(F_0P_{H'})=z(Q_0P_H)\in\mathbb Q,
 \qquad (z-y_*)(F_0)=(z-y_*)(Q_0P_H).\qquad}                       \tag{IL5}
$$
确实 $P_H-P_{H'}=P_H(1-P_{H'})-P_{H'}(1-P_H)$。将 $1-P_{H'}$ 的各个 $D_l$ 提出，乘回 $F_0P_H$ 的每个乘子都垂直于 $V_i$。因其在 $\mathfrak b$ 内，且 $P_H$ 先把 $V_-$ 送入 $E$，再被 $F_0$ 消去。对称处理另一项得第一等号，由有理 $z,F_0$ 和共轭不变性得有理性。(IL3) 中每个 $P_H R_l$ 也有同样消去性，即得第二等号。最后 $z-y_*\in R$，$F_0,Q_0P_H$ 在表上为零，且在 $A$ 处相差 $\mathfrak a$ 内的式子，故得末式。

写 $L_\nu(H)=\ln(|H|_\nu/|H(A)|_\nu)$，使用 P648 的规范。有限处非负，在复处至少 $-4q h_*$。对同一处枚举系数的全体嵌入 $\sigma$。令
$$
 d_*=\prod_p p^{\left\lfloor r\min_\sigma L_p(\sigma H)/\ln p\right\rfloor}.
$$
则
$$
 \boxed{\quad d_* z(F_0P_H)\in\mathbb Z,\qquad
       \ln d_*\le D/U^{44},\qquad
       \ln\|P_H\|_1\le D/U^{44}\text{ 对某个复共轭成立}.\quad}      \tag{IL6}
$$
对每个素数，取最小损失的嵌入，用 $z,F_0$ 的整数性和 $P_H$ 的二项式展开，所求配对的 $p$ 进模至多 $\exp(r\min_\sigma L_p(\sigma H))$。配对已在有理数中，故指数可向下取整。乘积有限。按积公式，$\ln d_*\le r(h_1(H)+4q h_*)$，复处可取 $L_\infty(\sigma H)\le h_1(H)$，故 $\ln\|P_H\|_1\le r(h_1(H)+\ln 2)+\ln 2$。由 $r\le U^{30}$ 得 (IL6)。两处可选不同嵌入，$d_*$ 不依赖于 $\nu$ 或 $z$。

## 4. 取整（P-NTAIL-680 续）

取 $D_1=d_* a_w$。由 (FS4) 和 (IL6) 有 $\ln D_1\le D/U^{43}$。令
$$
 L=R^\perp\cap\mathbb Z^{S_j},\quad l=\dim R^\perp,\quad
              \rho=\exp(-\max(c,h_\nu)-D/U^{40}).
$$
坐标为 $S_j$ 中的单项式。$L^*$ 是全整数格向 $R^\perp$ 的正交投影，因为 $L$ 饱和，其整数泛函都可延拓。若 $y_*\in L^*$、$\|y_*\|\le\rho$，取它的一件整数原像 $z$，则 (IL4) 适用。由 (IL5) 两式相减和 (IL6)，
$$
     d_*y_*(F_0)\equiv d_*y_*(Q_0P_H)\pmod{\mathbb Z},
       \qquad |d_*y_*(Q_0P_H)|\le
          \rho\exp(h_\nu+D/U^{1000}+2D/U^{44})<1/10.
$$
第一式说明所取复值也为实。由 [P367](DUAL_SPECTRUM.md) §1.1 的 Gaussian 证明，$d_*F_0$ 到 $R^\perp$ 的投影距 $L$ 至多 $4l/\rho$。具体取 $L_0=L^*$、$\sigma=\rho/(2\sqrt l)$。短向量上的相位实部至少 $\cos(\pi/5)>3/4$，尾权至多 $2^{l/2}e^{-2\pi l}$，故归一实部仍大于 $1/2$，(X12) 的后半论证不变。$l=0$ 时距离直接为零。

而 $d_*F_0$ 到 $R$ 的投影等于 $d_*Q_0$ 的相应投影。减去上段取得的 $L$ 中整列，得整数 $F$，保留消表性和 (IL1) 的同余，且
$$
   \|F\|_1\le (20B^3 j+1)\left[d_*\|Q_0\|_1+4l/\rho\right].
$$
由 $\ln(20 B^3j+1)\le2K$（$j\le3J$）、$l\le(20 B^3j+1)^2$ 得 (IL1)。

## 5. 反查

本目录 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/product_lift.py`，依赖同目录小表测试的 SymPy、NumPy。按实际 $A=(9,25)$ 和一组 $A=(2,2)$ 的扭点数据用整数 Hermite 和 Smith 比较。41 组有理子空间消表分解的秩通过，316 次给定局部数据的整数像通过，其中 182 次要对测试向量先乘非平凡因子以满足 (IL0)。8 个乘积需饱和，6 个局部最小赋值严格低于 $m_p[\mathfrak b]+re$。另以有二次域系数的分离式及有分母的导数差行作 48 次共轭配对测试，12 组参数端点核费用。小格的成员检验直接在整数像做，不指认它们为 (FS0) 的极小者。Gaussian 转移的数值小例见 P367。

这给定了整个短局部数据的延拓，在 $\Theta$ 上使用恰好一重消失。只得到整数 Laurent 式，把它移入普通次数会给局部数据多乘一个单项式单位。未给小代价的任意 $\nu$，尤其未给 (IL0) 的解在真点外的额外零点。结论与固定 targets、parity、任意先前历史无关，既未丢弃零目标，也未用投影作覆盖推断。T 仍缺。
