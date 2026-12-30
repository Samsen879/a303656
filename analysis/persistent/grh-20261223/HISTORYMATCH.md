# 由分裂位的两处比较恢复整个 (12) 历史

## 1. 允许各素数读不同深度（P-GRH-60 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

[PAIRRAY (2842)](PAIRRAY.md) 在单一模数给每条轴一个公用单位。这两个单位未必相等。这确实不确定数值方向，但**可以保留方向是否相合，还可以保留原始并集在全历史上的平方费用**。这里证明此点，并在少量行失败时计入对后续轮的影响。

在有限惰性素数面板 $\mathcal P$ 上取 $M_p=(p-1)/2,\ p>5$，旧新可以任意分组，应用时仍取 $10^7$ 截断。受检表在每处给出两个非零剩余类 $\tilde a_p$，分别对应 $a=3,5$，并要求
$$
              \tilde a_p^{M_p}\equiv a^{M_p}\pmod p .             \tag{2988}
$$
其两轴平方的共同周期 $\tilde D_p>1$。真表与受检表逐颗使用**相同**的目标 $z_p\in\mathbb F_p$，固定一次 parity。保持 [D-CRIT §§2–4、10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 原 schedule C，使用两张表各自的完整新旧历史。真表 $a$ 的平方阶记 $o_{p,a}$，受检表用波浪号。两表可有不同的阶和 top。

### 1.1 只在最高层取一次辅助集合

对每个 $\ell\mid\prod_p M_p$ 置 $m=\ell^{\max_p v_\ell(M_p)}$，两条轴分别在最大幂 $m$ 用 [STABLEPAIR §1 (2881)–(2883)](STABLEPAIR.md)。真表的 GRH **仅为**两族 $(m,1,1)$，另加 $a=3$ 时两族 $(m,\ell,1)$ 和 $a=5$ 时两族 $(m,1,\ell)$。对每个 $a$ 和 $\ell$ 选的辅助表只须在该文 $E,E'$ 两域满足该文规定的支撑和 (2882)，不把它当成真 Euler 乘积。保留该文 $Y,\mathcal R,\mu_r,T,\mathcal J$，在辅助位置给出受检指数 $\tilde u_r(a)$，与面板交叠时取同一值。也可以直接给出以下单位集比例下界替代该辅助公式。按 (2883) 有
$$
 \frac{\mu(\mathcal J)}{T}>
     \eta_\ell=\frac{.36-.857/\ell-15/1024}{.365}>.1616,\qquad
 \mathcal J=\{r\in\mathcal R:\ell\nmid u_r(a)\tilde u_r(a)\}.        \tag{2989}
$$
其中 $w_r$ 是任一本原 $m$ 次单位根，$w_r^{u_r(a)}\equiv a^{(r-1)/m}\pmod r$。小模数 $t\mid m$ 用本原根 $w_r^{m/t}$，于是指数恰为原指数模 $t$。

每颗 $p$ 只在 $t=\ell^{v_\ell(M_p)}>1$ 比较。在 $p$ 处用上述同样定义，但在模 $t$ 的两个指数 $u_p(a),\tilde u_p(a)$ 中分别用 $a,\tilde a_p$。对 $r\in\mathcal R$，若 $p=r$ 视为通过，否则检验
$$
             u_p(a)\equiv h u_r(a)\pmod t
          \quad\Longrightarrow\quad
             \tilde u_p(a)\equiv h\tilde u_r(a)\pmod t
                         \quad\text{对每个 }h\bmod t .             \tag{2990}
$$
左边可以完全用两个有理位置的整数条件来写。$\ell\ne a$ 时是 (2837)–(2838) 的有解性，$\ell=a$ 时用 [RAMIFIEDPAIR (2877)](RAMIFIEDPAIR.md)，$L=v_\ell(t)+1$，两处乘子 $1,-h$。记不通过者总权除以 $T$ 为 $e_{p,\ell,a}$，一次不通过只计一次。这里采用 (2842) 的单向检验，真表当然全部通过。

### 1.2 公用单位和例外费用

给定非负权 $c_p$，记
$$
 \begin{split}
  d_p &= 1-\prod_{\ell\mid M_p,\ a\in\{3,5\}}
                    (1-\min(1,e_{p,\ell,a}/\eta_\ell)),\\
  B_p &= \mathbf1_{\{\exists\,\ell\mid M_p,\ a=3,5:
                                  2e_{p,\ell,a}\ge\eta_\ell\}} .
 \end{split}                                                         \tag{2991}
$$
**结论。** 存在模 $2\operatorname{lcm}_p M_p$ 的两个单位 $s_3,s_5$，以及 $\mathcal E\subseteq\mathcal P$，使
$$
 \tilde a_p\equiv a^{s_a}\pmod p\quad
           (p\notin\mathcal E,\ a=3,5),\qquad
 \sum_{p\in\mathcal E} c_p\le
        \min\left\{\sum_p c_p d_p,\ \sum_p c_p B_p\right\}.           \tag{2992}
$$
若每行 $e_{p,\ell,a}\le.0808$，可取 $\mathcal E=\varnothing$。即使有些模数的 $\mathcal J$ 不相交也成立。

**证明。** 对每个 $(\ell,a)$ 独立地在其 $\mathcal J$ 中按 $\mu$ 选一个 $r$，在最大模数 $m$ 取 $s_{\ell,a}=\tilde u_r(a)/u_r(a)$。对通过的 $p$，在 (2990) 取 $h=u_p(a)/u_r(a)\bmod t$ 得相同比例，即 $\tilde u_p(a)=s_{\ell,a}u_p(a)\bmod t$。$p=r$ 时也成立。故对固定 $p$，任意一项不匹配的概率至多 $d_p$。总权取期望给出第一界。

另在每一个 $(\ell,a)$ 上只取 $B_p=0$ 的 $p$。对一个位置，满足 $\tilde u_p(a)=s u_p(a)\bmod t$ 的单位 $s\bmod m$ 非空，因为总有通过的 $r\in\mathcal J$。它们是一个模 $\ell$ 幂的同余类在单位集上的限制，允许整个单位集。任两位置都有一个共同通过的 $r\in\mathcal J$，因为两者失败权之和小于 $\eta_\ell T$。这些同余类两两相交，模数最大的一类包含在所有其余类内。逐项共选得第二界。选总损失较小的一套。

最后，对每条轴分别由 CRT 兼取所有 $s_{\ell,a}$ 和 $s_a\equiv1\bmod2$。每个 $p\notin\mathcal E$ 上，$\tilde a_p/a^{s_a}$ 的 $(p-1)/t$ 次方对所有极大奇素数幂 $t\mid M_p$ 为 1，其 $M_p$ 次方由 (2988) 也为 1。这些指数的 gcd 是 1，故 (2992) 成立。

## 2. 核的精确变动和历史（P-GRH-47 续，PROVED）

本节不取零点假设，直接以 (2992) 中的两公用单位及一个例外集为输入。两表可以共同扩到 $N=\operatorname{lcm}_p M_p$ 的平方环面。增加的未用位总是均匀的，每轮揭示整个 prime-primary 块；即使当前轮没有标签也照常揭示，若该坐标在以后被使用，后文不能把后续费用振幅设为零。固定 $c=(c_1,c_2)$ 后，记 $c_3=c_1,c_5=c_2$，取置换
$$
                x_a\ \longmapsto\ s_a x_a+(s_a-1)c_a/2\bmod N .
                                                                    \tag{2993}
$$
它逐块作用且每个低位投影都双射。对 $p\notin\mathcal E$ 有
$\tilde a_p^{2x_a+c_a}=a^{2(s_ax_a+(s_a-1)c_a/2)+c_a}\bmod p$，平方阶亦相同。故在置换后的受检表中，这一颗的真实坏事件连同目标、支撑、top 都与真表相同。非零目标也成立。

特别地，若无例外，则每一步 D-CRIT §3 的核都被这同一置换共轭。从初始的一个点逐轮归纳，两个全历史分布也被同一置换共轭，**原 (12) 的真实新集费用完全相同**。对两处共同可读的任意 $e\mid (D_p,D_{p'})$，两条低位方向相合与否、相合的最大约数均不变。确实 $9^u25^{-v}=1$ 的齐次关系经对角矩阵 $\operatorname{diag}(s_3,s_5)$ 的逆像变换，投到 $e$ 后仍是同一个双射。真实方向的数值则可以不同。

### 2.1 有例外时的精确核距离

同一轮记 $d=\delta_q$，条件坏子点比例为 $x$。好、坏子点的密度分别记为
$$
 G(x)=\frac1{1-\min(x,d)},\qquad
 H(x)=\begin{cases}0&x\le d,\\ (x-d)/(x(1-d))&x>d.\end{cases}
$$
对两个坏子集 $U,U'$，按均匀概率 $\mu_q$ 记 $x=\mu_q(U)\le x'=\mu_q(U')$，交换顺序亦可。对应的两个条件概率核满足
$$
 \|P_U-P_{U'}\|_{\rm TV}
   =\mu_q(U'\setminus U)(G(x)-H(x'))
   \le \frac{\mu_q(U'\setminus U)}{1-d}.                            \tag{2994}
$$
因为 $G,H$ 均不减，且 $H\le1\le G$，只有新增的坏子点会减少概率；总变差即减少的概率之和。两集合无须嵌套。$x=x'=d$ 时最后的常数达到。

### 2.2 误差中保留未来轮

设 $\kappa_q=(4\delta_q(1-\delta_q))^{-1}$。以 $\mathcal V$ 表示真表在自己的全历史上的 $\sum_q\kappa_q\mathbf E[\alpha_{V,q}^2]$，$V$ 是新集；$\tilde{\mathcal V}$ 同义。在未置换的受检表上，以 $\tilde F_q(x,y)$ 表示从第 $q$ 轮后到最后一轮的**新集费用的条件期望**，给定全部前面状态 $x$ 和本轮坐标 $y$。不可达状态也按核表由后往前递推，末轮之后为零。置
$$
             O_q=\max_x\{\max_y\tilde F_q(x,y)
                                      -\min_y\tilde F_q(x,y)\}.
$$
可用任何上界，如后续轮的 $\sum_{q'>q}\kappa_{q'}$。若受检表中整个 $q$ 坐标从未被任何事件使用，$O_q=0$。$O_q$ 在 (2993) 下不变。单颗用实际目标的均匀命中率 $\omega_p$，令
$$
 \begin{split}
 r_p&=D_p/q_p^{v_{q_p}(D_p)},\qquad M_p^*=I(r_p)\omega_p,\qquad
 I(r)=\prod_{\ell\mid r}(1-\delta_\ell)^{-1},\\
 c_p&=2\mathbf1_{p\in V}\kappa_{q_p} M_p^*
       +\frac{O_{q_p} M_p^*}{1-\delta_{q_p}}
       +\frac{O_{\tilde q_p} \tilde M_p^*}{1-\delta_{\tilde q_p}} .
 \end{split}                                                         \tag{2995}
$$
其中 $\ell$ 只过素数。$M_p^*$ 不是 $(p-1)/2$。也可将 $\omega_p,\tilde\omega_p$ 分别换成 $1/\max(h_p,g_p),1/\max(\tilde h_p,\tilde g_p)$，由两轴的单射性足够。则
$$
               \mathcal V\le\tilde{\mathcal V}
                                    +\sum_{p\in\mathcal E}c_p .       \tag{2996}
$$

**证明。** 将受检表依 (2993) 置换至真表的坐标，后续函数同样置换。记第 $q$ 轮在共同低位 $x$ 上真、受检核分别为 $P_q,\tilde P_q$。在真历史上逐轮加减受检表余下的条件期望，首端为 $\tilde{\mathcal V}$，末端为零，故
$$
 \mathcal V-\tilde{\mathcal V}=
 \sum_q\mathbf E_{\rm true}\left[
    \kappa_q(\alpha_{V,q}^2-\tilde\alpha_{V,q}^2)
                  +(P_q-\tilde P_q)\tilde F_q\right].
$$
第一项只需计真表新增的坏子点，按 $x$ 固定，至多 $2\kappa_q$ 乘本轮真表中例外新颗的条件覆盖率之和。第二项保留了旧集的影响。它由 (2994) 至多为 $O_q/(1-\delta_q)$ 乘**两表**在此轮的全部例外颗的条件覆盖率之和，因任一方向的单边集合差均由相应例外颗覆盖。所有低位均按真历史取期望。由 D-CRIT (4)，两表的单颗期望各至多 $M_p^*,\tilde M_p^*$，因为它们只依赖各自的低位支撑，真历史对任意低位集都给同一膨胀界。累加即 (2996)。本论证未在删去例外颗后的历史上估算任何费用。

## 3. 接回原问题（P-GRH-60 续，CONDITIONAL）

在 §1 的同一 GRH、辅助检验和量词下，对所有有限真面板、固定的四种 parity 及逐颗固定的任意目标，若都可给出满足 §1 条件的受检表，使
$$
 \boxed{\qquad
       \tilde{\mathcal V}
        +\min\Big\{\sum_p c_p d_p,\ \sum_p c_p B_p\Big\}<.04 ,
       \qquad}                                                       \tag{2997}
$$
则得原 (12)、(N) 和 LP；再加 A2、V 得密度结论。权 (2995) 不依赖公用单位的选择，故直接对它用 (2992)、(2996)。这里只用基线 D-CRIT §9.1 的旧集小于 $.64$、§10 和 P1，没有别的 GRH 调用。约定每颗 $p>10^7$ 为新集，其余为旧集。**(2997) 未证。** 该充分条件保留了原 (12) 的量词，也允许旧集只参加第二、三项的误差。若受检表恰为真表，检验虽全对，仍缺 $\mathcal V$ 的上界。单凭两处的相合性，未得同阶重数的数值上界。

## 4. 检验

~~~sh
python3 -I -B -S code/historymatch.py | cmp - code/receipts/historymatch.txt
~~~

[收据](code/receipts/historymatch.txt) 有以下三组。

* 对两种 $\delta$，枚举 1 到 48 个子点的 281448 组大小与交集，(2994) 等式全对，378 个正上界取等。
* 取 $\ell^E=27,25,49,121$，用小素数作缩小辅助表，在两轴分别作 8 套扰动，枚举 47616 次 (2990)，其中 29760 次需要降幂。用实际单位权重比核 §1.2，64 组低失败率的行均给出唯一的最大模数单位。此处没有在小表上套用 (2989) 的常数或假定受检谱满足 (2882)。
* 取 $N=45,63,75,105$，真素数取 $M_p\mid N$ 的所有惰性 $p>5$。只为检验 §2，将 $p>11$ 记为新。先全表同时取 $s_3=11,s_5=13$，再单改一颗，重算两种次序。336 次比较、1469448 个状态中，85 组改动改变价格，36 组是只改旧颗，另有 36 次 top 改变。例 $N=45,c=00$，$z_p=3^2+5^{2(1+p\bmod4)}\bmod p$。在公用单位表上仅将旧颗 7 的第一轴改用 $-11$，价格从 $388696/30016575$ 变为 $218852/11317725$。两方向的误差界均为 $64/2025$。这也说明直接删掉 (2995) 两个 $O$ 项会错。

推导仅用前述库内的两处比较、CRT 和 D-CRIT 的显式核。检索过本目录同类的核与重数结果，不需新增文献。
