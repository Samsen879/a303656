# 真实方向的同时限制和旧集接合

## 1. 低位过度吻合的排除（P-NTAIL-265 · PROVED）

沿用 [PROFILE_GUARD](PROFILE_GUARD.md) 的记号，$A=2a+c_1,\ B=2b+c_2$ 是中心化指数。用 $w=(i,j)\in\mathbb Z^2\setminus\{0\}$，按 $\pm$ 只取首个非零分量为正的一半，$H(w)=\max(|i|,|j|)$。把 $w=cw_0$ 写成正整数乘原始整数向量。每个惰性素数 $p>3$ 的 $h,g,D,r,L,q$ 按 [SHARED_POWER](SHARED_POWER.md) 定义。对 $w$ 置
$$
       d_p(w)=D_p/\operatorname{ord}_p(9^i25^{-j}).
                                                                    \tag{G1}
$$
此定义允许负数和某一分量为零。给定某个面板中已读的一段素数，在每个 $\ell$ 的两轴各补齐到 $k_\ell$ 位，记
$$
       R(w)=\prod_{\ell\ {\rm 已读}}
          \ell^{\min(k_\ell,v_\ell(Aj-Bi))}.
$$
$0$ 的赋值理解为无穷。如果给的 $z_p=0$ 且在当前前缀有可能延续至 $F_p$，则
$$
        \prod_{\ell\ {\rm 已读}}\ell^{v_\ell(d_p(w))}
                    \ \mid\ R(w),\qquad R(w)\mid c R(w_0).
                                                                    \tag{G2}
$$

**证明。** 由 [PROJECTIVE §1](PROJECTIVE.md)，命中须有 $9^A=25^B$。对 $d\mid D_p$，由 $9^{D_p/d},25^{D_p/d}$ 生成的群阶为 $d$，故模 $d$ 的两个指数差的核是一条循环线。向量 $w$ 落在其上当且仅当 $\operatorname{ord}_p(9^i25^{-j})\mid D_p/d$，即 $d\mid d_p(w)$。当 $d$ 只含已读因子，$A,B$ 模 $d$ 在延续中不再改变。两向量在同一条循环线上，故行列式为零模 $d$。这里没有从行列式为零倒推命中，也没有要求 $(A,B)$ 原始。第二个整除逐素幂按乘法赋值直接成立。

### 1.1 一次使用所有短整数向量

对 [PROFILE_GUARD (F1)](PROFILE_GUARD.md) 的任一套 $J$，给组 $u$ 用
$$
      B_J(u)=\left\lfloor \frac{\exp(M_J(u)/2)}{8u^8}\right\rfloor .
$$
每个原始 $H(w_0)\le B_J(u)$ 对应一份模板，在 $\ell^k$ 上用 $Aj_0-Bi_0=0\bmod\ell^k$。因坐标 2 可逆而向量原始，比例恰是 $\ell^{-k}$。数目至多 $4B_J(u)^2$，只占 (F1) 后上限的 $1/16$，余下可留给任何预定的 $\ell$ 进方向模板。于是用该文的一套强制删除，除去最终总质量 $<U_0^{-6}$ 的公共异常集，和所有零目标命中同时有
$$
       H(w_0)\le B_J(u)
        \quad\Longrightarrow\quad d_p(cw_0)<c\exp(T_J(u)).
                                                                    \tag{G3}
$$
更强的版本直接对 $d_p(w_0)$ 用 $c=1$。只给有限面板时，只需用 $T_J(u)\le\max_p\log D_p$ 的那些组，外面的 (G3) 自动满足，因为 $T_J$ 递增至无穷。用 (G3) 排除标签时计算的是**最终**坏质量，仅把这些标签留作公共异常，不将它们当作每一条前缀都安全。

例如，若某个投影 $d\mid D_p$ 的方向格中有高度 $H\le B_J(u)$、分量公因子 $c$ 的非零整数向量，且 $d\ge c e^{T_J(u)}$，则相应的零目标标签可并入上述异常。这个检验在**所有** $d\mid D_p$ 上可同时使用。尺度为 $\log B_J(u)=u-J\lambda(b)/2-8\log u-\log 8$ 加取整误差，$T_J=u^2/b$，故 $\log B_J(u)/\sqrt{T_J\log T_J/2}\to1$。实际使用的是明确的 $B_J,T_J$。还有一个不依赖整数高度的版本，若一个固定的方向模板在 $d$ 的各素幂上均为 $p$ 的投影线且 $\log d\ge T_J(u)$，则所属标签的零目标命中同样在公共异常内。特别是把 [TOP_SADDLE §4](TOP_SADDLE.md) 中所有低位统一换成任意一套单位方向也不影响这个检验，只需一份模板即可排去低位乘积足够大的部分。

### 1.2 每个素数块内的静态限制

以下只用 schedule C，取 $\Gamma=2^{20}$。在每个完整块 $\ell$ 上再强制删除存在原始 $w_0$ 和 $1\le k\le k_\ell$ 使
$$
         \ell^k\mid Aj_0-Bi_0,\qquad
                      \ell^k>\Gamma k^2 H(w_0)^2                   \tag{G4}
$$
的状态。对固定 $k$，满足高度条件的向量至多 $4\ell^k/(\Gamma k^2)$ 个，每个比例为 $\ell^{-k}$，故每轮费用小于 $8/\Gamma$。可与 §1.1 强制项取并，用 (F2) 的同一核。实际上 (G4) 给出更小的起点。每个可能命中的零目标都有
$$
 \begin{split}
      \ell^k\mid d_p(w_0)&\quad\Longrightarrow\quad
                                \ell^k\le\Gamma k^2 H(w_0)^2,\\
      |v_\ell(h_p)-v_\ell(g_p)|&\le\max\big(\{0\}\cup
                           \{k\ge1:\ell^k\le\Gamma k^2\}\big).
 \end{split}                                                       \tag{G5}
$$
第二式由两个轴向的 $d_p$ 分别为 $D_p/h_p,D_p/g_p$ 得到。特别 $\ell>\Gamma$ 时两阶的 $\ell$ 进赋值相同，因为 $\ell^{k-1}\ge k^2$ 对这些素数成立。故只要零目标还能命中，$D_p/(h_p,g_p)$ 就整除一个与面板无关的固定整数。在 §1.1、§1.2 中，零目标的符号条件若不合，原本就应删去空事件。

### 1.3 同时控制一整盒向量

任一通过 (G4) 的前缀、任一正整数 $W$，均有
$$
     \sum_{\substack{w\bmod\{\pm1\}\\1\le H(w)\le W}}\log R(w)
                     \le W^2(21\Gamma+32\log W).                  \tag{G6}
$$
先看对数费用的辅助估计，对 $t\ge\Gamma$，
$$
         \sum_{\ell^k\le t k^2}\log\ell\le 2t                      \tag{G7}
$$
（奇素数，$k\ge1$）。必有 $k\le2\log t$，在 $k=2\log t$ 比较 $k\log3-2\log k$ 与 $\log t$，其后按导数。$k\ge2$ 有 $\ell\le2\sqrt t$，用 $k\le2^{k-1}$ 及 $t\ge\Gamma$ 比较 $t k^2$ 与 $(2\sqrt t)^k$。因此由 [EXCESS §3](EXCESS.md) 上界为 $(8/5)t+(32/5)\sqrt t\log t<2t$。

仅计原始 $w$，令 $m_\ell=\min(v_\ell A,v_\ell B,k_\ell)$。前 $m_\ell$ 层用 (G4) 的轴向和 (G7)，所有向量合付至多 $8\Gamma W^2$。固定 $\ell,k>m_\ell$，若 $k\le k_\ell$，去掉公共幂后的线性式原始，故任两匹配向量的行列式被 $\ell^{k-m_\ell}$ 整除。不同原始方向间行列式非零，长度至多 $\sqrt2 W$，射影角距离至少 $\ell^{k-m_\ell}/(2W^2)$（用 $\sin t\le t$）。所以至多 $1+8W^2/\ell^{k-m_\ell}$ 条。第一项按 (G4)、(G7) 合计至多 $2\Gamma W^2$。第二项按 $\ell\le\Gamma W^2$ 合计至多
$$
     8W^2\sum_{\ell\le\Gamma W^2}\frac{\log\ell}{\ell-1}
           \le 8 W^2(\log(\Gamma W^2)+10),
$$
用 [ENDPOINT §3.1](ENDPOINT.md) 和 $\sum_{n\ge3}\log n/(n(n-1))<4$，后者用 $2\log n/n^2$ 积分。由 (G2) 对每个公共因子 $c$ 把 $W$ 换成 $\lfloor W/c\rfloor$，另加 $4W^2(\log c)/c^2$，用 $\sum c^{-2}\le2$ 和 $\sum(\log c)/c^2\le2$。合得 (G6)，常数中已吸收 $16\log\Gamma+168$。

**数值检查。** `python3 -I -B -S code/native_guard.py`。$7\le p\le10^4$ 的真实惰性素数与 $H(w)\le4$ 共 24720 个向量标签对，9888 个非原始，7269 个 $r\mid d_p(w)$。按每类零 fibre 的前至多三个点检验 111360 例 (G2) 和轴向条件。另验 840 个格角计数和 65 个低阈值强制删除并集。

## 2. 同一个向量同时支付任意多的 top 幂（P-NTAIL-266 · PROVED）

固定一轮 $q$、任意实际前史和 $w=(i,j)\ne0$，用严格早于 $q$ 的部分算 $R=R(w)$。允许任意有限个本轮真实惰性素数，**只取**零目标，且
$$
        r_p\mid d_p(w)\qquad\Longleftrightarrow\qquad
                     9^{iL_p}=25^{j L_p}\pmod p.                  \tag{G8}
$$
则该组在当前低位的新块命中比例之和满足
$$
       \boxed{\quad \sum_p\tau_p\ \le\
             \frac{H(w)(50+12\log R(w))}{\log q}.\quad}           \tag{G9}
$$
这里没有限制 $p$ 的大小、$L_p=q^\nu$ 中的 $\nu$、所用素数个数，或两个阶的比例。甚至不要求先通过静态强制删除。另有 $R$ 的既定上界时也能用该上界代入。

### 2.1 证明

只保留 $\tau_p>0$ 的项，(G2) 给 $r_p\mid R$。每个这样的事件概率恰为 $1/L_p$，按完整新块计，参见 [PROJECTIVE (L1)](PROJECTIVE.md)。先取 $N=1024R^2$，$x=\log q$。

在 $\nu\le N$，对固定 $L=q^\nu$，全部不同的 $p$ 整除同一个非零整数
$$
             9^{i_+ L}25^{j_- L}-9^{i_- L}25^{j_+ L} ,
$$
这里 $i_\pm=(\pm i)_+$，$j_\pm$ 同理，非零性来自 3、5 的唯一分解。其绝对值的对数至多 $L H(w)\log225<6LH(w)$。每个 $p>q^\nu$。所以这部分合计至多 $6H(w)(1+\log N)/x$。

后半不能再一直使用单个整数的调和界。按 $A=N,\ B=\lfloor A/4\rfloor$ 对 $A<\nu\le A+B$ 分块，随后将 $A$ 换为 $A+B$。每一层令 $P_\nu$ 为该层所有保留素数的无重乘积。由 $r_p\mid R$，
$$
                P_\nu\mid \gcd(9^{R q^\nu}-1,25^{R q^\nu}-1).
$$
不同层的乘积两两互素，因为 $q$ 部准确。用 [SQUARE (S3)](SQUARE.md) 的矩形块，在 [TOWER 引理 2](TOWER.md) 取底数 $9,25$，公共指数 $R q^A$，矩形两边都是 $q^{\nu-A}$，$Z=2q^B$。边长奇，平方和至多 $Z^2$，且 $R q^A\ge1200(256Z)^2$，由 $A-2B\ge512$ 即得。由此
$$
       \sum_{A<\nu\le A+B}\left(\frac{\log_3 P_\nu}{R q^\nu}\right)^2
                                \le(639/128)^2 .
$$
Cauchy 给本块总价至多
$$
            \frac{5R\log3}{x}\frac{\sqrt B}A
                     \le \frac{5R\log3}{2x\sqrt A}.
$$
因为 $A+B\ge6A/5$，几何和因子至多 $12$。后半总计至多 $30R\log3/(x\sqrt N)<2/x$。合并，$6(1+\log1024)+2<50$，即得 (G9)。证明使用了 $R$ 是一个**共同倍数**，不对 $1\le r\le R$ 另加 $R$ 份费用。

### 2.2 对任意短关系的逐轮价

通过 (G4) 的前史下，取本轮在某个 $H(w)\le W$ 满足 (G8) 的所有零目标。重复者只需算一次，由 (G6)–(G9) 总比例至多
$$
   \frac{W^3}{\log q}(253\Gamma+384\log W).                       \tag{G10}
$$
用 $4W^2$ 个向量和 $200+252\Gamma\le253\Gamma$ 即得。因而可以在每个轮**同时**选取
$$
 W_q^*=\max\Big(\{0\}\cup
   \{W\in\mathbb N_{\ge1}:10^4 W^3(253\Gamma+384\log W)\le\log q\}\Big)
                                                                    \tag{G11}
$$
而只付单轮 $10^{-4}$。$W_q^*$ 趋向无穷，起点由整数比较给出，若求计算上界时对数接近阈值，可只取经严格区间验证合格的 $W$。更一般地，只要 (G9) 总和在通过守卫的低位都不超过 $10^{-4}$，可按自己的离散方向清单计算。此处的小费用针对每个具体前史，在 R01 核里由正部阈值直接消化，不能拿固定常数对所有轮求和。

**计算检查。** `python3 -I -B -S code/native_guard.py` 的 (G8) 双向对照共 24720 个，含 7269 个满足者。另核 150 个 $q,R,A$ 的后半块参数，没有把计算范围当成 $W_q^*>0$ 的示例。

## 3. 不枚举 targets 的剩余条件（P-NTAIL-267 · CONDITIONAL）

本节只用 $J=2$，即原 schedule C。新量只涉及阶、关系、有限次算术和给定实数的有界幂级数。其目标是 (N)，不要求原 T 判据本身成立。

### 3.1 表的定义

保留 [WEIGHTED §2.1](WEIGHTED.md) 的 $A_{4,*}$。对每个正整数 $N$，只另外加入 $p>4\cdot10^9,\ 300001<D_p\le N$ 的真实惰性素数，记为 $E_N$。每个 $D$ 只需 $p\mid9^D-1$，原生双周期按 [SHAPES (Y1)](SHAPES.md) 筛定。给定阶的有向条件均能用模 $p$ 幂运算检验。允许选 §1.1 所说的额外原始线性方向模板，连同各组的整数方向总数须满足 (F1) 后的上限。

$A_{4,*}$ 每颗只用一个符号 $*$，对应 $W_{p,*}=1/H_p,\ a_{p,*}=1$。$E_N$ 每颗有两个可能符号 $0,+$，表示零和非零目标。若有以下任一证明，则将该颗的 $0$ 符号直接去掉。
* (G5) 中某个不等式失败。
* 按实际 $d_p$ 和 $w_0$ 验出 (G3) 不可能成立，或所选额外模板在 $\log d\ge T_J(u)$、$d\mid D_p$ 的每个素幂投影上都给出该线。
* 有 $1\le H(w)\le W_{q_p}^*$ 满足 (G8)。

前两项的整数向量检查只需有限见证。用 (G5) 时 $\ell^k\le D_p$，高度上限由 (G4) 的反向不等式直接读出。用 (G3) 时只需检验原始向量版本，因为 (G1) 给 $d_p(cw_0)\le c d_p(w_0)$。所有圆整边界可选保守的一侧，不必认定未知实数相等。

对保留的符号，取 [SHARED_POWER (P1)](SHARED_POWER.md) 的 $(e_{p,\pm},\sigma_{p,\pm})$（下标实际在 $\{0,+\}$ 中），并取 $W_{p,\pm}=e_{p,\pm}/D_p$。每个符号可独立取实数 $0\le a_{p,\pm}\le1$。它表示交给二阶项的份额。对同轮 $p,t$，按 [TARGET §2](TARGET.md) 的共同两轴低位计算 $d_3,d_5,H_{p\mid d},H_{t\mid d}$。置
$$
 \begin{split}
 V(p,t)=\kappa_q I([r_p,r_t])\ \max_{\xi,\zeta}\,
       a_{p,\xi}a_{t,\zeta}\min\left\{
 d_3d_5 W_{p,\xi}W_{t,\zeta},\
 \frac{W_{p,\xi}}{H_{t\mid d}},\
 \frac{W_{t,\zeta}}{H_{p\mid d}}\right\},\qquad
         \kappa_q=\frac{1}{4\delta_q(1-\delta_q)} .
 \end{split}                                                       \tag{G12}
$$
只对两端各自保留符号取最大，含 $p=t$，这时即使取两种不同符号也只是增加上限。不同轮置零。

每个有余份的轮 $q$ 选任意实数 $d=m+\theta\ge1$（$m=\lfloor d\rfloor$），此处 $d$ 与 (G12) 的共同低位不同。对 $p\in E_N$ 令
$$
 b(r)=\sum_{p:q_p=q,\ r_p=r}\frac1{L_p}
       \max_\xi (1-a_{p,\xi})e_{p,\xi}^{1/d}\sigma_{p,\xi}^{1-1/d} .
$$
用该 $b(r)$ 算 [SHARED_POWER (P6)](SHARED_POWER.md) 右侧，记为 $C_q$。若全无余份取 0。此式可直接用有限和求值，因为其条件期望为 $\sum_r b(r)t([R,r])/t(R)$。置 $h_0=2^{-20}$。

### 3.2 单条假设及结论

**$S_{\rm guard}$。** 对每个正整数 $N$，可按 §3.1 选取模板、份额和各轮实阶，使
$$
 \boxed{\displaystyle
  \frac{\sum_{p,t\in E_N}V(p,t)+
            2\sum_{p\in E_N,\ t\in A_{4,*}}V(p,t)}{0.219}
           +\sum_q\frac{h_0^{1-d}C_q}{1-\delta_q}
        \ \le\ \frac{0.038818519988250877}{0.219}+10^{-6} .}       \tag{G13}
$$
第一项包含所有有序项，第二项中 $d$ 为各自的选择。结论为 **$S_{\rm guard}\Rightarrow(\mathrm N)$**。

**证明。** 对给定任意面板补齐至旧集、$A_{4,*}$ 及某个 $E_N$，固定四类中的任一个和所有 targets。先删除 §3.1 中对应该符号的已排除零目标，把 (G4) 和 (F4) 的强制删除放在各自轮。对 (G11) 所覆盖的零目标还须在其 top 轮并入实际坏事件。它们只在通过先前 (G4) 的概率 1 历史上估计，(G10) 给出 $10^{-4}$ 上限。按 §1.1 删除的标签由最后的公共异常付费。若全部删项都未发生，则共同避点对原问题有效。这个处理不要求改变实际 targets，所有后续事件的前史来自动作已经合并的同一核。

旧集用 [RESERVE §2](RESERVE.md) 的 $0.78\delta_q$。$A_{4,*}$ 与 $E_N$ 保留标签的 $a$ 份用 $0.219\delta_q$。因 $W$ 为全域概率上界，对后者的比例和用 [BATCH (B1)](BATCH.md) 的二阶式及两个方向取 min，逐项即 (G12) 上界。自对也有两个完整新块分别平均，故可包括第一项 min。前缀内部恢复原价。余份用 $h_0$，(P6) 的所有系数非负，按实际符号逐端改为最大值有效。所需的每轮阈值总额有
$$
         8/\Gamma+U_0^{-2}+10^{-4}+h_0<0.001/4\le0.001\delta_q .
$$
故正部次可加及强制核公式给出最终坏质量上界
$$
    0.798137+
    \frac{0.005181480011749123+0.038818519988250877}{0.219}
         +10^{-6}+U_0^{-6}<0.9991.
$$
用同一对指数的 CRT 投影即得结论。

(G13) 至少容纳 [TOP_SADDLE §2.1](TOP_SADDLE.md) 的 $S_{\rm top}$（统一符号版本）。取 $a_{p,\xi}=1-w_p$，不去符号也可，(G12) 逐项不大于原价。按 (Q6) 选 $d$，(P6) 自身就被 (P8) 右边上界，因此 (Q7) 证明中的二阶以外那笔小于 $10^{-6}$。全交给二阶则直接容纳 (W5) 的真实计数版本。这里没有证明 $S_{\rm guard}$。

**检查。** `python3 -I -B -S code/guard_price.py`。在七个同轮小面板上核 156 个有序阶对的原价恢复，全部 parity，零和过原点两类实际 targets。以相应真实 $W$ 检查 2496 个符号对（包括同一素数上不同符号作上界），再用常量前缀和随符号变化的有理份额验 848 个整面板分配。先在全部低位上计算，再将每颗的两种条件平均全相同的状态合并复算，计数一致。阈值和总余量用 Fraction。有限前缀及旧集重放命令与 [TOP_SADDLE §2.1](TOP_SADDLE.md) 相同。
