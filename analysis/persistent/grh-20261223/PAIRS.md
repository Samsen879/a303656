# 多点计数与同时分裂

## 1. 八点计数越过 $1/4$（P-GRH-24 · CONDITIONAL）

沿用 [PRICE §§1–2](PRICE.md) 的 $M,A,B,C,H,f,X=2^j,V=\log X,\ L=\log V,\ s,\epsilon,\ W(p),Z_i,J_i$。只在完整周期估计中调用基线的多点引理，不用其尾部核、次序或阈值。假设为

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

对非零目标，若 $f\ge64,\ p>2 f^2$，定义
$$
 \begin{split}
 \mu_3&=(p-3)\left(\frac H{p-1}\right)^3,\qquad
 D_3=\max(16H^{3/5},96H^3/p^2),\\
 U_3&=\frac{12}f+\frac{4\mu_3}f+\frac{460p}{f^3}
                           +\frac{8\sqrt{D_3}}{f^{2/3}},\\
 Z'_1&=\min(Z_1,A U_3^{1/8}).
 \end{split}                                                    \tag{101}
$$
其余情况取 $Z'_i=Z_i$。则 [P-GRH-14 (50)–(51)](PRICE.md) 的删除条件中 $Z_i$ 可统一换为 $Z'_i$，仍取原来的 $J_i$ 和同一份 $10^{-13}$ 范数预算。也可在 (42) 直接这样代换。特别地，**原 (12)** 有如下明确范围。
$$
 \begin{gathered}
  L\ge180,\quad X^{.22}\le A\le X^{.251},\quad z_p\ne0
                       \quad\Longrightarrow\quad
             Z'_1\le X^{-\epsilon} W^{1-s}.                      \tag{102}\\
  L\ge180,\quad A\ge X^{.115},\quad C\le X^{.2494},\quad z_p=0
                       \quad\Longrightarrow\quad
             Z_0\le X^{-\epsilon}W^{1-s}
                 \text{ 或 } Z_0 J_0/(q-1)\le X^{-\epsilon} W^{1-2s}.
                                                                    \tag{103}
 \end{gathered}
$$
因此 P-GRH-19、23 加本节能一起覆盖远端 $A\le X^{.2494}$ 的两类 targets，和其上至 $A=X^{.251}$ 的全部非零目标，**包括** (98)。仍须分别加上前两卡费用。这里允许任意有限面板和此前全体 targets 产生的同一历史，不要求非零 targets 的标签单独形成历史。

### 1.1 整周期命中数

以 $E$ 记一个非零目标在完整的 $H\times f$ 周期内的命中数。短群 $B_0$ 中的 $w$ 须满足 $t-w\in b A_0$，$A_0$ 为长群且 $t,b\ne0$，每个这样的 $w$ 唯一对应一个解。$\mu(F_p)=E/(H f)$。对 $f\ge64,\ p>2f^2$，应用 [P301 (M1)](../n-tail-20261213/MORE_PAIRS.md)，取 $j_{\rm pairs}=3$，四对点有相同乘积。只需用 [P298–299 (W1)–(W2)](../n-tail-20261213/SHIFT_MOMENTS.md) 的三平移。全部 $(p-2)((p-1)/H)^3$ 个类含空类，类的大小 $L_c$ 有均值 $\mu_3$、方差至多 $100\mu_3$、上确界不超过 $D_3$。对 $F\ge2\mu_3$ 有
$$
      \sum_{L_c>F} L_c
       \le \frac4F\sum_c(L_c-\mu_3)^2
       \le 400p^2/F.
$$
因而 (M1) 逐项除以 $f^5$ 给出
$$
 \left(\frac Ef\right)^8
  \le\frac{12}f+\frac{2F}f+
       \frac{25600p^2}{F f^5}+\frac{8\sqrt{D_3}}{f^{2/3}} .
$$
取 $F=\max(2\mu_3,112p/f^2)$，用 $224+25600/112<460$ 即得 $E/f\le U_3^{1/8}$。这里不需要 [P302 (M2)](../n-tail-20261213/MORE_PAIRS.md) 中窄的阶比区间。

故 $\mu(F_p)\le Z'_i/M$。此处 (101) 本身没有用 GRH。由 PRICE §1.3，(42) 中只把无条件均值界换掉，条件上确界仍用 $dJ_i/M$，所以 (46)–(48) 逐式仍成立。再用 PRICE §§2.1–2.3，$m=[u,v], u\mid A,v\mid B$ 时只在 (15) 对 $(m,u,v),(m,v,u)$ 调用上面两族 Dedekind zeta 的 GRH。$W$ 的整体估计、inflation 的高矩和结账均未变。

### 1.2 在 $1/4$ 右侧的余量

写
$$
  a=\log_X A,\quad h=1-a,\qquad y=\log_X f,\quad b=y-h/2.
$$
此处 $h$ 为实指数，$H\le X^h$。由 [PRICE (49)](PRICE.md)，在 $L\ge180$ 有
$$
             s<.00422,\quad \epsilon<.0000003,\qquad V>10^{77}.
$$
可在 $L=180$ 代 $\log P\le L+1$ 检查，此后上界递减。由 (55) 中 $c_-<.115,\ c_+>.2494$ 得 (103)。在 (102) 的范围，取 $w=\min(a,1/2-a)$，$(u,v)=(A,1)$ 及高度项给出
$$
  W\ge X^w,\qquad W\ge B^2/X\ge X^{a-2b}/4 .
$$
若 $b<-.0006$，由 $.251\cdot.00422<.001060$ 得
$$
   (1-s)(a+.0012-\log_X4)-\epsilon>a ,
$$
所以 $Z'_1\le A$ 已足。若 $y\ge.49$，则 $b\ge.10$，此时 $Hf>300^3$，PRICE §1 的整面上界给
$$
         Z'_1/A\le 2/A+(41/20)(H/f^2)^{1/3}
                        \le5X^{-1/15}.
$$

在 $b\ge-.0006,\ y<.49$ 内，$f>X^{.37},\ 2 f^2<p$，(101) 已可用。各项上界及各自的最大指数如下。
$$
\begin{array}{c|r|r}
 &\text{上界}&\text{指数上界}\\ \hline
 12/f&12X^{-y}&-.37\\
 4\mu_3/f &32X^{3h-2-y}&-.0494\\
 460p/f^3&920 X^{1-3y}&-.1217\\
 32H^{3/10}/f^{2/3}&32X^{.3h-2y/3}&-.02456\\
 8\sqrt{96}H^{3/2}/(pf^{2/3})&80X^{1.5h-1-2y/3}&-.0896
\end{array}
$$
用 $.749\le h\le.78$。第四项指数 $-h/30-2b/3$ 最接近零。得
$$
          U_3\le1200 X^{-.02456},\qquad
                          Z'_1\le A X^{-.00306}.
$$
于是 (102) 只需 $a-(1-.00422)w+.0000003\le.00306$。分段仿射的最大值在 $a=.251$，等于 $.00305108$。严格余量约 $8.92\cdot10^{-6}$。上述代价只需整面命中率，不对低位纤维使用 (101)。

### 1.3 检查

本目录运行 `python3 -I -B -S code/eight.py`。有理端点和常数通过，$p\le2^{18}$ 中满足 $f\ge64,\ p>2f^2$ 的 35 颗惰性素数上核 525 个完整周期的非零目标，总命中数 29708。另外对 $11\le p\le71$ 的 90 对参数核三平移均值、方差、上确界与三种截点，含空类共 13260259 类，非空 113837 类。小尺度 (101) 常大于 1，所核的是各代数上界。
