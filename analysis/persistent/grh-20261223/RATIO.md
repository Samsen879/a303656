# 用同一格内的短轴比值补充分裂计数

## 1. 范围（P-GRH-20 · CONDITIONAL）

沿用 [BALANCE §1](BALANCE.md) 的记号和原 D-CRIT (12)，只估计原来的真实条件二阶矩。所有目标在全体低位状态上固定，允许任意有限面板和固定 parity。唯一附加假设是 $\mathrm{GRH}_{9,25}$。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍取 $X=2^j,\ V=\log X\ge10^{15},\ P=1+V,\ Q=P^{10^7},\ T=Q^{1/12},\ t=\log Q/V<10^{-6}$。在每窗的
$$
                    X^{0.115}<A\le X^{9/40}/P
$$
中，先按 P-GRH-10 仅留 (27)。再要求以下所有条件，才继续保留。
$$
 \begin{gathered}
        q<X^{.09},\qquad A>X^{2/9}/Q^6,\\
        A=a_0 l_1l_2l_3l_4,\qquad
        B=b_0 t_1t_2\cdots t_{11},\\
        b_0<Q,\qquad a_0<t_1 A^2 Q/\sqrt X,\qquad t_1<Q l_4,\\
    X^{.04999}< l_4\le l_3\le l_2\le l_1<X^{.06},
       \qquad X^{.04999}<t_{11}\le\cdots\le t_1<X^{.06}.
 \end{gathered}                                                    \tag{85}
$$
两列均为带重素因子。记上述窗内范围中**不保留**的全体为 $\mathcal D'_j$，则
$$
 \boxed{\quad
       \mathcal N\left(\bigcup_{V\ge10^{15}}\mathcal D'_j\right)
                          <2\cdot10^{-14} .\quad}                 \tag{86}
$$
所以在 (12) 原接口，连同 P-GRH-19，整个长轴和此前的临界 $1/5$ 带可以一起越过。这里给出的新指数至少是 $2/9-6t>0.2222$。与 P234–235 用标记及提前处理低位的方法不同，本篇的每颗标签始终在其自己的 top 收费。

## 2. 低位模数的三分之一次幂节省

只看 (27)，从而 $z_p\ne0$。用 [P226 (C3)–(C4)](../n-tail-20261213/COSETS.md) 的记号，$f=\min(h,g),\ n=(H,f)=MC/(AB)$，并取 $d\mid r$，
$$
 v=(n,d),\quad e=d/v,\quad a_d=(H,d),\quad c_d=(f,d).
$$
有 $a_d c_d=dv$，$e\mid D/n=AB/C^2$。两轴指数独立 Haar 下，给定模 $d$ 的余数后的命中概率记为 $\eta_{p,d}$，令 $R_p(d)=H^2\int\eta_{p,d}^2$。两轴按长模 $a_d$、短模 $c_d$ 的所有格分别有 $N_i$ 个非零目标解，因此
$$
                  R_p(d)/d=\frac v{f^2}\sum_i N_i^2.
$$
这里调用 [P337 (I7)–(I8)](../n-tail-20261213/INDEX_FLOW.md) 的点对部分。所需条件是素域中两乘法陪集的非零和、$a_d\mid H,\ c_d\mid f$。每个不同点对的短比 $\rho\ne1$ 固定后，完整短群到阶 $H/a_d$ 的群用可逆非单项式 Möbius 变换计数。此处不调用该文 (I9) 以后的截点，也不改变事件。其结论给
$$
 \sum_i N_i(N_i-1)
   \le64(f/c_d-1)
        \max\{(H f/a_d)^{1/3}, H f/(a_dp)\}.
$$
加回 $\sum_i N_i\le f$，用 $v/c_d=a_d/d$ 及 $a_d\le d$ 得
$$
 \begin{split}
  R_p(d)/d&\le v/f+64(H/f^2)^{1/3}a_d^{2/3}/d+64H/(pd),\\
  A R_p(d)/d&\le 100Q(1+W),\qquad W=A/d^{1/3}.                 \tag{87}
 \end{split}
$$
最后一步因 $v/f\le C/A,\ C<Q,\ H/f^2=B^2/(AM)\le2Q^2,\ AH/p<1/2$。即使短轴已完全读完，$v/f$ 项也保留。与 (C3) 中的 $e^{-1/2}$ 相比，(87) 在 $v$ 很大、$e$ 很小时仍能节省。这是与大模数分裂误差配合所需的变化。

## 3. 删除 $q\ge X^{.09}$

对一窗中的该部分 $U$，固定 $q,d$，估计 (C4) 中的行
$$
      T_U(q,d)=\sum_{p\in U,\ q_p=q,\ d\mid r_p}
                                    I(r_p) R_p(d)/H_p .
$$
下面 $v,e,W$ 均可随标签变化。若 $W\le qQ^{-6}$，以 $q>Q^6,\ I(r)\le T,\ qd\mid M$ 和 $M\ge X/2$，直接计 $X/(qd)$ 个可能的 $M$，这部分行和至多 $400T Q^{-5}$。

### 3.1 用上已经给定的 q

否则 $W>qQ^{-6}>1$，设 $\xi=\mathbf1_{q\mid AB}$。因 $q>C$ 且 $q\nmid d$，有
$$
 e q^\xi\mid AB/C^2,\qquad v\le n/q^{1-\xi}.
$$
若 $\xi=0$，第二式由 $q\mid n,\ q\nmid v$ 得。现在从 $e q^\xi$ 开始逐个乘入 $AB/C^2$ 剩下的带重素因子，至首次有
$$
             b=e q^\xi z\ge WQ^3/q .
$$
若最初已达标则 $z=1$。一定能停，因为 $B>C^2,\ q>Q^3$；每次所乘不超过 $q$，因 $AB/C^2\mid D$。可以分解 $b=u w,\ u\mid A,\ w\mid B$，任选一种固定分配。

我们同时有
$$
                        d W z\le\sqrt X Q^{-3}.                 \tag{88}
$$
若 $z=1$，由 $d^{1/3}< A Q^6/q$ 得
$$
             dW < A^3 Q^{12}/q^2\le X^{.495} Q^{12}.
$$
若 $z>1$，则 $z<WQ^3/(e q^\xi)$，并且 $n\le\sqrt X Q^2/A^{3/2}$，故
$$
 \begin{split}
 dWz&<Q^3 A^2 v^{1/3}/q^\xi
 \le Q^{11/3} A^{3/2} X^{1/6}/q^{1/3}\\
 &\le Q^{11/3}X^{(3/2)(9/40)+1/6-.03}.
 \end{split}
$$
两式均因 $t<10^{-6}$ 得 (88)。若不将已经固定的 $q$ 分到 $b$ 或 $n$，第二式会在 $A=X^{2/9}$ 附近失去余量。

### 3.2 收取行和

对固定的 $u,w$ 使用 [P-GRH-03 推出的 (15)](MOMENTS.md) 的两族 $(m,u,w),(m,w,u)$ 的 Dedekind zeta 的 GRH，$m=[qd,u,w]\mid M$。这一步的计数至多 $2X/(V b\varphi(m))+30\sqrt X$，每颗行权至多 $400QTdW/X$。在主项用 $W\le qb Q^{-3}$，在误差项用 (88)。同一组标签即使有多个 $z$，上界所需的最大 $1/z$ 也可以用所有实际选法的和放大。具体有
$$
 \begin{split}
 \sum_{u,w\ {\rm used}}\frac{qd}{\varphi([qd,u,w])}
    &\le T^3P,\\
 \sum_{e\mid d}\sum_{z\le X}\frac{\tau(ez)+\tau(qez)}z
    &\le3T^2P^2.
 \end{split}
$$
第一式按 $m=qd k$ 分组，$m$ 来自真实标签，所以 $\tau(m)\le T$。每个 $m$ 最多 $T^2$ 个因子对，且 $m/\varphi(m)\le\tau(m)$。第二式涵盖 $b=ez$ 或 $qez$ 的所有有序分解，非空行 $\tau(d)\le T$，用 $\tau(q)=2,\ \sum_{z\le X}\tau(z)/z\le P^2$。因此
$$
        T_U(q,d)\le400 T Q^{-5}
             +400 T Q^{-2}(2 T^3P/V+90 T^2P^2)<Q^{-3/2}.
$$
由 [P-GRH-10 §1.1](BALANCE.md) 在 $(A d',A,1),(A d',1,A)$ 两族 GRH 下的 $\sum A\le6X$，(C4) 的另一因子 $2\sum I(r)\tau(r)/H\le24T^2$。故单窗平方费用小于 $Q^{-1}$，用 $Q=T^{12},\ T\ge10^{12}P^{12}$。全部这些窗的范数之和至多 $\sum_{V\ge10^{15}}P^{-4}<10^{-14}$，和 (28) 合并即有 (86)，只须再说明剩余必满足 (85)。

## 4. 小 top 下为什么恰有四个和十一个大因子

写 $a=\log_X A,\ g_0=1/2-2a-t$。现在 $q<X^{.09}$。按 (27)，$AB$ 的全部因子在取 $\log_X$ 后都避开闭区间
$$
                 [a+t,1/2-a-t],\quad\text{长度为 }g_0-t.        \tag{89}
$$
因每个因子均可写为 $u w$，$u\mid A,\ w\mid B$。所有素因子均小于 $X^{.09}$，这是由于 $C<Q,\ AB/C^2\mid D$。有
$$
             .2-3t<a\le.225,\quad g_0\ge.05-t .
$$
先让 $u=A$，可知 $B$ 的因子避开 $[Q,X^{g_0}]$。小于 $Q$ 的素因子全乘起来仍小于 $Q$，否则首过时不超过 $Q^2$。记它们的积为 $b_0$，其余 $s$ 颗素因子按重数降序，指数为 $y_1,\ldots,y_s$，各在 $(g_0,.09)$ 内。记 $b_*=\sum y_i$。于是
$$
       (1+a)/2-2t<b_*<(1+a)/2+t .
$$

至少有三颗。最大三颗之和至多 $.27<1/2-a-t$，故小于 $a+t$。若 $s\le8$，其和至少 $3b_*/8>a+t$，矛盾。已有 $s\ge9$，最小四颗之和至多 $4b_*/9<1/2-a-t$。所以这四颗之和小于 $a+t$。而任意四颗都可从这四颗逐一替换得到，一次变动小于 $.09-g_0<g_0-t$，不能跨越 (89)。因此**每四颗**之和都小于 $a+t$。每五颗之和大于 $5g_0>a+t$，故大于 $1/2-a-t$。从 $4b_*/10>a+t$ 和 $5b_*/12<1/2-a-t$ 分别排除 $s\le10$ 和 $s\ge12$，只剩 11。由最大四颗，
$$
        y_1+3(b_*-y_1)/10<a+t,\qquad y_1<.06 .
$$

再让 $w=t_1$，$u=A/d'$，其中 $t_1=X^{y_1},\ d'\mid A$。则 $\log_X d'$ 避开 $[y_1-g_0,y_1-t]$。因此把 $A$ 的指数不超过 $g_0-t$ 的素因子带重乘起来，得到 $a_0<X^{y_1-g_0}$，否则首次达到下限时一定还在该闭区间。任一剩余素因子的指数 $y>g_0-t$，以它替换上面四颗中的一颗，因 $.09-g_0+t<g_0-t$，仍不能跨过 (89)。所以
$$
           y+3b_*/11<a+t,\qquad y<.06 .
$$
五颗以上不可能，因为 $5(g_0-t)>a$。只有三颗以下（含三颗）时，$a<4\cdot.06-g_0<a$，亦不可能。因此恰有四颗 $l_i$。

最后 $y_1-\log_X l_4<.06-g_0+t<g_0$，故 (89) 用于 $(A/l_4)t_1$ 迫使 $t_1<Ql_4$。由
$$
               A\ge l_4^4>Q^{-4}(B/Q)^{4/11}
                   >Q^{-52/11}(AX)^{2/11}
$$
得到 $A>X^{2/9}Q^{-52/9}>X^{2/9}Q^{-6}$。所有小数端点比较都是关于 $a,t$ 的仿射不等式，在上给范围的四个顶点核对即可。证毕。

## 5. 检查

本目录运行 `python3 -I -B -S code/ratiorows.py`。核 §§3–4 的端点和常数。在 $p\le160$ 的惰性素数、四种 parity、所有非空非零目标及全部 $d\mid r$ 上按 fibrekit 周期直接遍历，9042 个投影核 (I8) 及 (87) 的第一式，包含 388 个短轴已读完的情形。缩尺 $Q=11/10$，通过 [P-GRH-10 §1.4](BALANCE.md) 同一素因子证明生成约 61 bit 的素数。$X=2^{610}$ 的 10 个合成面板计 5120 行，直接计 3820，$z=1$ 共 1288，补一因子 10，补两因子 2。另以 $X=2^{1098}$ 的 18 个面板核 589824 个混合因子的区间空档和 (85) 的四加十一分法。缩尺只核所示代数，不声称 $p=2M+1$ 为素数或满足原生阶、$T$ 条件或渐近起点。

## 6. 包括 $2/9$ 并越过端点（P-GRH-21 · CONDITIONAL）

假设仍为 §1 逐字列出的 $\mathrm{GRH}_{9,25}$。令
$$
 L=\log V\ge200,\quad c=4^{1/3},\quad
 \gamma=2c+7/3,\quad \rho=3/\gamma,\qquad
 \Delta=\frac{V^\rho}{e^{50} L^2}.
$$
取 $X^{0.115}< A\le X^{2/9} e^\Delta$ 的**全部**标签为 $\mathcal U_j$。任意有限面板、固定 parity 和 targets，在同一个原历史中
$$
 \boxed{\qquad \mathcal N\left(\bigcup_{L\ge200}\mathcal U_j\right)
                       <3\cdot10^{-14} .\qquad}                  \tag{90}
$$
这里 $.5445<\rho<.5448$。这是 §1 的端点补充，未给出超过 $2/9$ 的固定正幂。下文逐窗用第一矩估计 (85) 中尚需处理的标签，不逐窗开平方。

### 6.1 四因子限制和两种计数

有 $1.587<c<1.588,\ 5.507<\gamma<5.510$，且
$$
 V^{.2}\le\Delta\le V^{.545},\qquad
 10^5\log Q\le\Delta,\qquad 10^6\Delta\le V .
$$
第一条下界在 $L=200$ 用 $(.544-.2)L>50+2\log L$，此后左减右递增。其余直接用 $\log Q\le2\cdot10^7L$。所以 $\mathcal U_j$ 在 §1 范围内。只看满足 (27)、(85) 的部分，由 $l_4>t_1/Q,\ t_1\ge (B/Q)^{1/11},\ B>\sqrt{AX}/Q$，
$$
    X^{1/18}Q^{-2}<l_i<X^{1/18}e^\Delta Q^6,\qquad
                               a_0< e^\Delta Q^8 .
$$
令 $R=e^{2\Delta}$，则 $a_0\le R,\ l_i,t_i>R$。上列 $l_i$ 区间下端的对数大于 $V/19$，对数长度至多 $3\Delta$。用 (65)（指 [EARLY](EARLY.md) 的编号）对区间内的素数求和，
$$
  \sum_l\frac1{l-1}\le\frac{38(3\Delta+3.11)}V\le250\Delta/V .
$$
故遍历该区间内**所有有序四元组**（可重复），
$$
           \Lambda=\sum_{l_1,\dots,l_4}\prod_{i=1}^4
                          \frac1{l_i-1}\le e^{24}\Delta^4/V^4.   \tag{91}
$$

定义强乘性权，每颗不同素因子只取一次。
$$
\begin{array}{c|ccc}
      &\ell\le Q& Q<\ell\le R& \ell>R\\\hline
 F(\ell)&3&c&2\\
 G(\ell)&1&2c&2
\end{array}
$$
因 $M=Bf$ 且 $B$ 在 $Q$ 以上只有十一颗因子，全部大于 $R$，得
$$
       I(r)\le2^{\omega(M)}\le 2^{11/3} F(M)^{2/3}G(f)^{1/3}.
$$
这一步用 $3^2\ge8$ 和 $c^2(2c)=8$。对非零目标，用基线 [P20 (T1)](../n-tail-20261213/TRIANGLE.md) 在 $Hf>300^3$ 时的上界，令 $U=f/\sqrt H$，则 $U^2=MA/B^2<Q^2$，故
$$
      H\mu(F_p)\le(41/20)U^{-2/3}+4/A\le7U^{-2/3}.
$$
此处 $F_p$ 仍是原坏事件。对任意子集 $\mathcal S$，由 Hölder 得
$$
 \begin{split}
 \sum_{\mathcal S}\kappa_q I(r)\mu(F_p)
        &\le160\,\mathfrak C^{2/3}\mathfrak H^{1/3},\\
 \mathfrak C&=\sum_{\mathcal S} A F(M)/M,\qquad
 \mathfrak H=\sum_{\mathcal S} G(f)/f^2 .
 \end{split}                                                      \tag{92}
$$
与 [BALANCE (35)](BALANCE.md) 的区别是保留了 $U^{-2/3}$ 的全部幂次。它允许在中段素数上同时减少 $F,G$。

### 6.2 分裂一侧，仅对余因子截断

先排除
$$
        \operatorname{rad}_{R}(N_0)>X^{.001},\qquad
        N_0=H/(t_1\cdots t_{11})=n b_0/C .
$$
$N_0$ 是整数，因 $H=nB/C,\ C\mid b_0$，且 $N_0\le X^{1/6}Q^{12}\le X^{.17}$。这里 $\operatorname{rad}_R$ 表示 $\le R$ 的不同素因子之积。逐个乘至首超 $X^{.0005}$ 得平方自由 $d\mid H,\ X^{.0005}<d\le X^{.001},\ P^+(d)\le R$。由 $A^2 d\le X^{.45}$，用 [EARLY (75)](EARLY.md) 对 $(Ad,A,1),(Ad,1,A)$ 两族 Dedekind zeta 的 GRH 及 $I(M)\le T$，这部分的第一矩费用至多
$$
 \frac{16 T eP}{3V}
     \sum_{\substack{d>X^{.0005},\ d\text{ 奇平方自由}\\P^+(d)\le R}}
                          \frac1{\varphi(d)}
 \le \frac{16 T eP}{3V} e^5(\log R)e^{-V/(4000\Delta)}
 < V^{-5}.
$$
其中 $\sum_A1/\varphi(A)\le eP$，中间取 $d^{1/\log R}$ 并用 EARLY §1.2 的 Euler 积，$0.3+1.6(1+E(1))<5$。末式因 $V^{.455}/4000>10^8 L$，在 $L=200$ 即成立。以下 $\mathcal S$ 不含这些标签。

把 $N_0$ 的所有 $\le R$ 的素数幂去掉，记余下的整数为 $N'$。对 $N'\le X'=X^{.17}$ 用 [P-GRH-17 (64)](EARLY.md) 的 $\eta=.28$ 一行。保留其权中只含 $>R$ 素因子的 $d'$（含 1），且只保留 $z_k>R$ 的补充权，记为 $b_1(d')$。仍支配 $2^{\omega(N')}$，因为若需要第 $k$ 份权，第 $k$ 个去掉的素因子 $>R$ 而 $\le z_k$。并且
$$
                   \sum b_1(d')/\varphi(d')\le400V/\Delta .
$$
具体地，$J(y)=\prod_{\ell\le y}(1-1/\ell)^{-1}$，$J_{\rm odd}$ 去掉 2。由展开包含 $m\le R$ 的全部倒数，$J_{\rm odd}(R)\ge(\log R)/2=\Delta$。初始权的总价不超过 $2^{10}J_{\rm odd}(X')/J_{\rm odd}(R)$。对每份余下的补充权，在 EARLY §1.2 的 Euler 积中也省去至少 $J_{\rm odd}(R)$，因为各个被省去的因子 $1+\ell^{\gamma_k}/(\ell-1)$ 至少是 $(1-1/\ell)^{-1}$。从而由 (67) 得总价不超过 $(2^{10}e^{.3}+460)\cdot.17V/\Delta$。

在平方自由的 $d_0\le X^{.001}$、$P^+(d_0)\le R$ 上取 $b_0'(d_0)=\prod_{\ell\mid d_0}(F(\ell)-1)$。由剔除范围，$F(N_0)\le\sum_{d_0 d'\mid N_0} b_0'(d_0)b_1(d')$，其中 $d=d_0d'\le X^{.001+.17\cdot.28}\le X^{.049}$。使用 [BALANCE §2.3](BALANCE.md) 的初等局部比较及 $J(y)\le e^4(1+\log y)$，有
$$
 \begin{split}
 \sum b_0'(d_0)/\varphi(d_0)
  &\le e J(Q)^2 J(R)^{c-1}
          \le e^{16}(\log Q)^2\Delta^{c-1},\\
 \sum_{a_0\le R} F(a_0)/\varphi(a_0)
  &\le e^3 J(Q)^3 J(R)^c
          \le e^{30}(\log Q)^3\Delta^c .
 \end{split}
$$
第一式的中段用 $1+(c-1)/(\ell-1)\le(1-1/\ell)^{-(c-1)}\exp(1/(\ell(\ell-1)))$。第二式逐幂相加后的局部项用 $1+b\ell/(\ell-1)^2\le(1-1/\ell)^{-b}\exp(b/(\ell(\ell-1)))$（$b\ge1$）。这些上界均可多乘一份较小素数处的大于 1 的因子。

于是 $\sum_A F(A)/\varphi(A)\le 16\Lambda e^{30}(\log Q)^3\Delta^c$。以 $F(M)\le 2^{11}F(A)F(N_0)$，$A^2 d\le X^{.494}\le\sqrt X/(12V)$，再次用 (75) 对 $(Ad,A,1),(Ad,1,A)$ 两族 GRH，得到
$$
 \begin{split}
 \mathfrak C
 &\le \frac{2^{13}}V
      \left(\sum_A F(A)/\varphi(A)\right)
      \left(\sum_{d_0,d'}b_0'(d_0)b_1(d')/\varphi(d_0d')\right)\\
 &\le e^{100}(\log Q)^5\Delta^{2c+2}/V^4 .                        \tag{93}
 \end{split}
$$
注意此处使用 (75) 中**回到 (3)** 的吸收条件 $d_{\rm field}\le\sqrt X/(12V)$，不要求 $X^{.494}\le X^{.485}$。这里 $V\ge e^{200}$，$0.006V\ge\log(12V)$。

### 6.3 高度一侧与结账

由 $f=M/B$ 的范围和 $A$ 的上下界，
$$
    X^{7/18}e^{-2\Delta}<f\le X^{7/18}e^\Delta,\qquad
                           l_1l_2l_3l_4\mid f.
$$
后者因 $f=n A/C,\ C<Q$。每个 $f$ 至多对应 $6f/V$ 颗惰性素数，用 $(9^f-1)(25^f-1)$ 的整除关系。只在高度一侧使用，**不**对一个 $f$ 的所有可能 $A$ 重复收费。按 (91) 的四元组求和后，写 $f=l_1l_2l_3l_4 m$，有 $G(f)\le16G(m)$，$m$ 在对数长度 $3\Delta$ 的区间 $(w,w']\subset(0,X]$。照 [BALANCE §2.4](BALANCE.md) 的卷积，取 $b=2c$，
$$
 G(m)\le\sum_{\substack{s\mid m,\ s\text{ 平方自由}\\ P^+(s)\le R}}
                (b-2)^{\omega(s)}\tau(m/s).
$$
逐幂的中段上界为 $k+1+(b-2)k\ge b$。展开 $m=sij$，给定 $s,i$ 时 $j$ 的倒数和至多 $1+3\Delta$，因此
$$
 \sum_{w<m\le w'}G(m)/m
    \le (1+3\Delta)P J(R)^{b-2}
    \le e^{20}P\Delta^{2c-1}.
$$
故
$$
 \mathfrak H\le\frac{96}V\Lambda e^{20}P\Delta^{2c-1}
                          \le e^{50}\Delta^{2c+3}/V^4 .           \tag{94}
$$

代入 (92)，得第一矩代价至多
$$
 160 e^{250/3}(\log Q)^4\Delta^{2c+7/3}/V^4
                 \le e^{-100}/(V L^7).
$$
验证用 $\log Q\le2\cdot10^7L,\ 2\gamma>11$ 和
$\log160+250/3+4\log(2\cdot10^7)-50\gamma<-100$。连同 §6.2 排除的代价，跨窗直接用第一矩得
$$
 \sum_{\log V\ge200}\left(V^{-5}+\frac{e^{-100}}{V(\log V)^7}\right)
 \le4e^{-4\cdot199}+\frac{e^{-100}}{3\cdot199^6}<10^{-40}.
$$
开方再加 (86) 得 (90)。

### 6.4 检查

本目录运行 `python3 -I -B -S code/four.py`。有理比较核 (90)–(94) 的参数、乘积常数、端点和无穷和。以不同素数下界的 534 个粗数支撑检查截断停点，401 个用长分支。以 7 和 47 替代 $Q,R$，在 $p\le2^{18}$ 的 10868 颗合格标签上核插值幂次，$c^3=4$ 消去根式；另核 4500 个奇数的卷积。精确大尺度范围另由上述解析证明给出。
