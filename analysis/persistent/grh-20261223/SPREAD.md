# 先支付方向平均，只留下真实角度偏差

## 1. 同一共同低位上的两种权（P-GRH-98 · PROVED）

沿用原 schedule C、[D-CRIT §10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 和 [RAYS §1](RAYS.md)。固定任一共同 parity、每颗一次选定的目标和同一个新旧全体历史。任取有限惰性素数面板的子表 $P$，在零型和非零型分别给定任意非负份额 $u_{0p},u_{1p}$。下文控制按实际类型乘份额后单颗比例之和的范数，也就能控制在每个命中点只选一个见证时的相应部分。全篇不使用 GRH。

记 $a_p=I(r_p)/D_p$，$s_p$ 为零型可解标志。$b_p$ 是非零目标的完整均值乘 $D_p$ 的上界，$V_p(m)$ 为 [CENTER (106)](CENTER.md) 的真实非零型条件方差除以 $m$。对每个 $d\mid r_p$ 要求 $v_p(d)\ge V_p(m)$ 对所有非零目标及所有 $m\mid d$。可取
$$
 b_p=\min\{D_p/H_p,1/(2C_p)+\sqrt p/n_p\},\quad
 v_p(1)=0,\quad
 v_p(d)=\min\left\{\gamma_p^2,\ b_p k_p d/D_p+\sqrt{p k_p^3}/D_p\right\}\quad(d>1)
$$
其中 $n_p=(h_p,g_p),\ k_p=D_p/n_p$，$\gamma_p$ 如 [MIXED §1](MIXED.md)。两分支分别来自未中心化上界与 (106)。也可用 (285) 或 (289) 的更小合法上界。

对奇整数 $e>1$、每颗奇素数 $\ell$，置
$$
 \begin{split}
 w_\ell&=\frac{\ell/I(\ell)-1}{\ell-1},\quad
 w(e)=\prod_{\ell\mid e}w_\ell,\quad H(e)=\frac{\varphi(e)}{I(e)^2 w(e)},\\
 \psi(e)&=e\prod_{\ell\mid e}(1+1/\ell).
 \end{split}
$$
这里 $H(e)$ 是方向权，非长轴。$\psi(e)$ 是模 $e$ 原始二元向量在同时乘单位下的类数，因 $\ell^v$ 上有 $\ell^{2v}-\ell^{2v-2}$ 个原始向量，每类 $\varphi(\ell^v)$ 个。写 $\theta_p(e)$ 为模 $e$ 的零方向（可等价地用它的零化方向）。定义
$$
 \begin{split}
 z_{qe,\theta}
   &=\sum_{\substack{p\in P:\ q_p=q,\ e\mid r_p\\\theta_p(e)=\theta}}
                a_p s_p u_{0p},\qquad z_{qe}=\sum_\theta z_{qe,\theta},\\
 A&=\sum_{q,e>1}\kappa_q H(e)z_{qe}^2/\psi(e),\\
 \Delta^2&=\sum_{q,e>1}\kappa_q H(e)
                  \sum_\theta(z_{qe,\theta}-z_{qe}/\psi(e))^2,\\
 M_0&=\sum_q\kappa_q\left(\sum_{p\in P:q_p=q}
                   a_p\max(s_p u_{0p},b_p u_{1p})\right)^2,\\
 B_0&=\sum_{\substack{p,t\in P:\ q_p=q_t=q\\d=(r_p,r_t)}}
       \kappa_q\frac{I([r_p,r_t])d}{D_p D_t}
                u_{1p}u_{1t}\sqrt{v_p(d)v_t(d)} .
 \end{split}                                                       \tag{325}
$$
$B_0$ 的记号表示所有同轮有序对，含自项。对给定 $q,e$，正交分拆的两项分别是全体方向的平均与偏差。称 $Z=A+\Delta^2$。则有
$$
 \boxed{\quad \mathcal N_{\rm sum}^2\le
                 M_0+\left(\sqrt{A+\Delta^2}+\sqrt{B_0}\right)^2 .\quad}   \tag{326}
$$
分母 1 的常数项只需取一次最大值。高分母部分在抽取角度偏差后，非零端仍按 (105) 中的**原系数**付费。计算时可只分辨部分方向；用同号的总和替代同一方向的总和，先放大平方和，再从中扣 $z_{qe}^2/\psi(e)$，也能给 $\Delta^2$ 的上界。该扣除中的分母仍是全部方向数。

### 1.1 证明

按 (164) 的证明，先以 D-CRIT (4) 对每对**完整非负函数的乘积**转到 Haar。去掉 $\kappa_q a_p a_t$ 及份额后，使用
$$
    \frac1{I(d)}\int f_p f_t,\qquad f_p=D_p\tau_p .
$$
仅在此时抽出 Haar 均值乘积。其系数 $1/I(d)\le1$，全表可用 $M_0$。两端均为非零目标时，中心化乘积按 (106) 后的 Cauchy 用 $d\sqrt{v_p(d)v_t(d)}/I(d)$，合计不超过 $B_0$。两端均为零且活跃时，分母恰为 $e>1$ 的项至多是 $\varphi(e)\mathbf1_{\theta_p(e)=\theta_t(e)}/I(d)$。因 $0<w_\ell<1/I(\ell)$ 及 $e\mid d$，系数不超过 $H(e)$。故合计至多 $\sum\kappa_q H(e)\sum_\theta z_{qe,\theta}^2=Z$。

混合时，非零端在分母 $e$、方向 $\theta$ 上全部 Fourier 系数的 Euclidean 范数记为 $F_p(e,\theta)$，如 RAYS §2。用
$$
     \sqrt{\varphi(e)}/I(d)\le \sqrt{H(e)}\sqrt{w(e)}
$$
和 Cauchy，混合部分合计至多 $2\sqrt{Z B'}$，其中
$$
 B'=\sum_{q,e>1,\theta}\kappa_q w(e)
 \left(\sum_{\substack{p:q_p=q,\ e\mid r_p\\z_p\ne0}}a_p u_{1p}
                    F_p(e,\theta)\right)^2 .
$$
$z_p$ 在此专指真实目标。$Z$ 已允许全部活跃标签。现在证明 $B'\le B_0$，这是两个权配合的关键。

固定同轮两颗非零标签，取 $m\mid d$，对每个 $\ell^\nu\Vert d$ 以概率 $w_\ell$ 保留整块 $\ell^\nu$，否则不保留，选择互相独立。这只是有限恒等式，不对真素数作概率假设。于是
$$
 \Pr(e\mid m)=w(e)\ (e\mid d),\qquad
 \mathbb E m=\prod_{\ell^\nu\Vert d}(1+w_\ell(\ell^\nu-1))
                         \le d/I(d).
$$
每个因子在 $\nu=1$ 为等号，除以 $\ell^\nu$ 后非增。对固定 $m$，将两侧所有 $1<e\mid m$ 的方向一起作 Cauchy。Parseval 给每侧的平方和恰为 $m V_p(m)$ 或 $m V_t(m)$。故
$$
 \sum_{1<e\mid d} w(e)\sum_\theta F_p(e,\theta)F_t(e,\theta)
     \le \mathbb E[m\sqrt{V_p(m)V_t(m)}]
     \le d\sqrt{v_p(d)v_t(d)}/I(d).
$$
乘相应系数即得 $B'\le B_0$ 并完成 (326)。这里若仅有 $V_p(d)$ 的上界而没有同时控制其所有约数，最后一步未必可用。

### 1.2 扩大面板时的处理

$M_0$、$B_0$、$Z$ 的非负原式对增加候选均不减。$\Delta$ 单独未必单调，子表可取较大候选表的**整个** $Z$ 上界。也可让 (326) 的 $A+\Delta^2$ 只对纯零部分取更小价格。具体以 $j(e)$ 代 $H(e)$ 得到 $Z_0$，则右边可取
$$
            M_0+Z_0+2\sqrt{Z B_0}+B_0.
$$
因为相合分母是某个 $c\mid d$ 的全部约数，去掉常数后的贡献为 $(c-1)/I(d)\le c/I(c)-1/I(d)$。此式本身还不足以推出 $Z_0$。须将零零对的**常数项一起**放回，再按 (164) 使用 $c/I(d)\le c/I(c)$，其中 $e=1$ 的系数已经在 $M_0$ 中按 1 支付。混合及非零配对不变。

## 2. 紧接 $2^{39}$ 的例子

对所有 $p>2^{39}$、$C=1$，零目标全部取 1，非零目标仅在 $k\le31$ 时取 1。其余份额为零。对任意有限截断，可取
$$
 \boxed{\quad M_0\le .000946214438844,\quad
      A\le .001024401104988,\quad B_0\le .000166848577842 .\quad}    \tag{327}
$$
不用 $p$ 为素数以外的统计假设。若单独估所有零型，则 $M_0+A$ 开方至多 $.044391615693$，用未分别上整的和。对两种合计若 $\Delta\le.02$，则 (326) 给 $.059266098027$ 的范数上界。**没有证明这条偏差假设**。即使 $C=1$，只估均值仍然无法控制真实的零线平方和。

### 2.1 证明

令 $J=38$，$D=M\ge2^J$。每个共同阶至多给一个候选。$p/D\le2+2^{-J}=P$，非零端 $k\le K$ 时取 $b=\tfrac12+K\sqrt{P/2^J}$。$K\le1023$ 仍有 $b<1$。所以 $M_0$ 用 [CENTER (112)](CENTER.md) 的 $G_1(J)$。按 (105)–(109) 的偏差项取
$$
 S=\sqrt{Kb},\qquad T=(PK^3)^{1/4},\qquad
 B_0\le S^2 P_{SS}(J)+2ST P_{ST}(J)+T^2 P_{TT}(J) .
$$
这里 $\sqrt{v_p(d)}\le S\sqrt{d/D}+T/D^{1/4}$ 对所有 $m\mid d$ 都适用。这就是 (327) 的两边。

对 $A$，逐个提出 $e\mid r$。将 $D=e D'$，$P^+(D')=q$，$I(r)\le I(e) I(r/e)$。此时必须有 $2eD'+1$ 与 15015 互素。记 $l_e=\max(0,J-\lceil\log_2 e\rceil)$，由 (108) 和 (112)，
$$
 \begin{split}
 A&\le \sum_{e=3,5,7,9} \rho(e)G_e(l_e)
                        +\sum_{e\ge11,\ e\ {\rm odd}}\rho(e)G(l_e),\\
 \rho(e)&=\frac{I(e)^2H(e)}{e^2\psi(e)}
   =\frac1{e^2}\prod_{\ell\mid e}
      \frac{I(\ell)(\ell-1)^2}{(\ell+1)(\ell-I(\ell))}
       \le\frac{\tau(e)}{e^2}.
 \end{split}                                                       \tag{328}
$$
最后每个因子至多 2，由 $I(\ell)\le2$ 直接通分。这里 $G$ 是不筛的均值列，低位与 (108) 同一权。对 $11\le e<2^{16}$ 逐个有理上整到 $10^{-22}$。在 $2^{b-1}<e<2^b$ 取奇整数，$\sum\tau(e)\le2^b(1+.347b)$，由先固定一个奇因子求和。故第 $b$ 段的 $\rho$ 和不超过 $4(1+.347 b)2^{-b}$。到 $b=80$ 后余和不超过 $4(1+.347\cdot82)2^{-80}$，乘 $G(0)$。由此给出中间一项的上整。

### 2.2 重放与适用范围

按 [CENTER §§2–3](CENTER.md) 重放三份整数表后，从本目录执行

~~~sh
python3 -I -B -S code/spread.py | cmp - code/receipts/spread.txt
~~~

[收据](code/receipts/spread.txt) 对 $37\le J\le60$ 的八个点、七个 $K$ 和五个偏差假设给出相应列。$J=37$ 适用于 $2^{38}$ 端点。程序检查 $1\le d\le4096$ 的所有奇数下 10108 个随机因子分布恒等式；在 [RAYS §3](RAYS.md) 的小面板上核 528 个非空目标标签、144 次方向中心化、292 个混合方向、1072 个非零有序对和 86 个零有序对。按 (325)–(326) 使用完整 $Z$，未要求方向复合后仍均匀。
