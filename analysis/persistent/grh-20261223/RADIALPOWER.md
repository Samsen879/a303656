# 保留原素数幂投影，免去另一次方向均值

## 1. 以参与方向的素数幂分行（P-GRH-98 续，PROVED）

§§1–3 不用 GRH。沿用 [RADIAL (3178)–(3180)](RADIAL.md) 与 [RADIALDEGREE §1](RADIALDEGREE.md) 的均匀提升。要点是先用 $x_p=u_p$ 作整个非负候选表的估计，再拆开方向。**本篇不比较**这样得到的 $\Delta_u^2$ 与 (3199) 的 $\mathcal D_s(B)^2$。两者分别上界同一实际支付所需的方向部分，不能据此断言其中一个关于子表单调。

在 $97<q\le Q$ 取活跃候选（原 (3185) 中 $\sigma_s(M)=1$ 的部分），还可扩成 [RADIALLEAD §2](RADIALLEAD.md) 的 $B^+$。只按 $q=P^+(M)$ 分轮，$M=q^a u,\ P^+(u)<q$。对扩表内每颗，在每个 $2<\ell<q$ 取 $\ell^{v_\ell(D)}$ 处的真方向并均匀提升至 $\ell^{v_\ell(u)}$。当 $\ell\nmid D$ 时取均匀列。扩表新增标签的真 top 可以不同，这些方向在此只用来放大整个非负候选表。各素数上取直积，同一颗两端的提升按独立平均计算。

写 $i=I(\ell),\ b=v_\ell(u)$。取 (3347) 的 $d_b=i^{[b>0]}\ell^{-b}$ 和 $k(b,c)=i^{[b+c>0]}\ell^{-\max(b,c)}$。令
$$
 \begin{split}
   j_h&=j(\ell^h),\qquad \beta_h=\beta(\ell^h),\qquad
   l_h=j_h-\beta_h=\gamma(\ell^h)(1-1/\psi(\ell^h)),\\
   \xi_{p,\ell,h}&=\frac{\nu_{p,\ell^h}-U_{\ell^h}}
                           {\sqrt{1-1/\psi(\ell^h)}}\quad(1\le h\le b),\\
   N^0_\ell(b,c)&=d_b d_c\!\left(1+\sum_{h=1}^{\min(b,c)}\beta_h\right),
   \qquad
   H_{\ell,h}(b,c)=l_h\,d_b d_c\,\mathbf1_{h\le\min(b,c)} .
 \end{split}                                                         \tag{3371}
$$
$U_{\ell^h}$ 是均匀概率列，$\nu$ 是上述提升投到 $\ell^h$ 的概率列，$h>b$ 时约定 $\xi=0$。于是 $\|\xi\|\le1$，$l_h>0$，由 (3219) 及 $\sum_{h=1}^m j_h=\ell^m/i-1$（$m\ge1$），
$$
                 N^0_\ell+\sum_{h\ge1}H_{\ell,h}=k_\ell .            \tag{3372}
$$
这是逐项非负的正半定分解，$H_{\ell,h}$ 都是秩一。

令 $\mathcal L_q$ 为 $q$ 以下全部奇素数。取 $\varnothing\ne T\subseteq\mathcal L_q$ 和 $\mathbf h=(h_\ell\ge1:\ell\in T)$。在每一 $q,T,\mathbf h$ 的行构造
$$
 F(u)=\sum_{p:\ q_p^*=q,\ u_p=u} q^{-a_p}
                    \bigotimes_{\ell\in T}\xi_{p,\ell,h_\ell},
             \qquad q_p^*=P^+(M_p),\quad a_p=v_q(M_p).
$$
本节在全表求和；截断时另指明所用子表。则 (3180) 取 $a_p$ 一栏为 $I(u_p)/M_p$（该栏与本篇指数 $a_p$ 区别开），方向平方价为
$$
 \boxed{\quad
 \Delta_u^2=\sum_{q,T,\mathbf h}\left\langle F,
        \left(\bigotimes_{\ell\in T} H_{\ell,h_\ell}
                \otimes\bigotimes_{\ell\notin T}N^0_\ell\right)F
                                               \right\rangle .\quad}   \tag{3373}
$$
外层未选号都在 $\mathcal L_q$ 内。二次型按 $u,u'$ 直接求和，内积作用在方向列上。

**证明。** 在 (3180) 固定 $f=\prod_{\ell\in T}\ell^{h_\ell}$，对素数集合 $T$ 以外的 $d$ 求和（$(d,f)=1$）。每个未选素数处得到 (3371) 的 $N^0$。两个端点的权各分解成 $q^{-a_p}\prod d_b$，选中的素数要两端都满足 $h_\ell\le b$。在该处 $T_f$ 作用为减去均匀列，范数归一化的系数平方乘 $\gamma$ 正是 $l_h$。得 (3373)。此处没有先把 (3183) 上界为单纯相合条件，所以不需要再加 (3346) 中的 $w_2$。代价是 $h>1$ 的方向仍然要读。

## 2. 未选素数的收缩快于只读第一层的版本（P-GRH-45 续，PROVED）

以前缀表外另查过 [RADIALSUBSET §2](RADIALSUBSET.md) 与 [RADIALMARKOV §1](RADIALMARKOV.md) 的核。这一处只须比较两个加权方差，下面给出对新核的直接证明。对固定 $\ell$ 写
$$
 \begin{split}
  A&=1+i/(\ell-1),\qquad s_h=\sum_{b\ge h}d_b=i\ell^{1-h}/(\ell-1),\\
  \mu_b&=\sum_cN^0(b,c)=d_b(A+\sum_{h\le b}\beta_h s_h),\\
  B^0&=\sum_b\mu_b=A^2+\left(\frac i{\ell-1}\right)^2
                   \left(\beta_1+\frac{\beta_2}{\ell^2-1}\right),\\
  S_\ell&=\sum_{h\ge1}\beta_h s_h=\frac i{\ell-1}
                   \left(\beta_1+\frac{\beta_2}{\ell-1}\right),\qquad
  C^0=\mu\mu^t/B^0,\qquad R^0=N^0-C^0.
 \end{split}                                                        \tag{3374}
$$
因为 $\beta_h$ 从 $h=2$ 起不再变化。取 $\Delta_\mu$ 为以 $\mu$ 作对角的矩阵，则
$$
 \boxed{\quad
 0\preceq R^0\preceq\lambda_\ell^0(\Delta_\mu-C^0),\qquad
 \lambda_\ell^0=\frac{S_\ell}{A+S_\ell}=
 \begin{cases}
    (2\ell-1)/(3\ell(\ell+2)),&\ell\le31,\\
    1/((\ell+1)^2+1),&\ell>31 .
 \end{cases}\quad}                                                    \tag{3375}
$$
尤其大素数处是平方反比。旧 (3351) 的 $\mu,C$ 不能用在这里。

**证明。** 下界仍由正半定核中的常向量投影。由 $N^0(b,c)\ge d_b d_c$，对任意实列 $x$，
$$
 \begin{split}
 \langle x,(\Delta_\mu-N^0)x\rangle
 &=\tfrac12\sum_{b,c}N^0(b,c)(x_b-x_c)^2\\
 &\ge \min_\alpha\sum_b A d_b(x_b-\alpha)^2
 \ge \frac A{A+S_\ell}\min_\alpha\sum_b\mu_b(x_b-\alpha)^2\\
 &=\frac A{A+S_\ell}\langle x,(\Delta_\mu-C^0)x\rangle .
 \end{split}
$$
用 $\mu_b\le(A+S_\ell)d_b$ 即可。绝对收敛由 $x\in\ell^2(\mu)$ 和行和控制，所需向量版按分量相加。代入 (3178) 给出两个有理常数。

## 3. 可实际形成的方向统计（P-GRH-98 续，PROVED）

用 (3373)，并允许在任意 $p,\ell,h$ 将 $\xi$ 改为 0。把 $T$ 以外的因子展开 $N^0=C^0+R^0$。对 $E\subseteq\mathcal L_q\setminus T$ 按 (3354) 的方法定义两份价格，使用下表的局部核：

|二次型|$\ell\in T$|$\ell\in E$|其余|
|---|---|---|---|
|$P^0_{q,T,\mathbf h,E}$|$H_{\ell,h_\ell}$|$R^0$|$C^0$|
|$V^0_{q,T,\mathbf h,E}$|$H_{\ell,h_\ell}$ 的行和对角阵|$\Delta_\mu-C^0$|$C^0$|

全部非负，并且
$$
          P^0_{q,T,\mathbf h,E}\le
           \lambda^0(E)V^0_{q,T,\mathbf h,E},\qquad
 \lambda^0(E)=\prod_{\ell\in E}\lambda_\ell^0 .                        \tag{3376}
$$
由 (3375) 和 $H_{\ell,h}\preceq$ 其行和对角阵。对 $E$ 先求和，固定 $q,u$ 用 $\sum q^{-a}\le1/(q-1)$ 作 Cauchy，再对 $T,\mathbf h$ 求和并添上空集，由 (3372) 得
$$
 \sum V^0_{q,T,\mathbf h,E}\le
    \sum_{p\ \mathrm{in\ table}}\frac{1}{(q_p^*-1)(q_p^*)^{a_p}}
                      \prod_{2<\ell<q_p^*}\bar m_{\ell,v_\ell(u_p)} ,
                                                                        \tag{3377}
$$
其中 $\bar m$ 是 $k$ 的行和，只对奇素数取积。和 (3356) 一样，固定 $(q,u,a)$ 至多一个 $M$，否则这一式不能这样用。右边正是 [RADIALPUSH (3275)](RADIALPUSH.md) 第 0 种权所控制的和。

只求 $P^0$ 时，**只有 $E$ 上的指数需要做独立分格**。对每个 $\mathbf c=(c_\ell:\ell\in E)$ 形成一列
$$
 \sum_{\substack{p:\ q_p^*=q,\ v_\ell(u_p)=c_\ell\ (\ell\in E)\\
                       v_\ell(u_p)\ge h_\ell\ (\ell\in T)}}
 q^{-a_p}
 \prod_{\ell\notin T\cup E}\mu_{\ell,v_\ell(u_p)}
 \bigotimes_{\ell\in T}
   \big(\sqrt{l_{h_\ell}}\,d_{v_\ell(u_p)}\,\xi_{p,\ell,h_\ell}\big).
                                                                        \tag{3378}
$$
在 $\mathbf c$ 上用 $\otimes_{\ell\in E}R^0_\ell$，最后再乘
$\prod_{\ell\notin T\cup E}(B^0_\ell)^{-1}$ 一次。$d$ 和 $l_h$ 各在本地素数取值。未独立分格并不允许去掉这些权。若不求 $V^0$，可把 (3377) 全付作截断误差的系数。

## 4. 只读有界素数幂分母（P-GRH-98 续，PROVED）

这一步仍不用 GRH。每个 $\ell<q\le Q$ 令 $L=L_\ell=\lfloor\log_\ell Q\rfloor$，$w=\ell^L$。先把 (3373) 按所选的 $\mathbf h$ 分成两部分。

1. 若有 $\ell\in T$ 使 $h_\ell>L_\ell$，整行另付。
2. 其余行，仅在所有 $\ell\in T$ 都有 $b=v_\ell(u)\le L_\ell$ 时保留该端点。其余端点在该行置零。这一步是**范数近似**，未假设删点使有符号的平方和减小。

剩下部分称为 $P_{\rm read}$，已含全部 $E$。对 $b\le L$，只需 $9^{M/\ell^b},25^{M/\ell^b}\bmod p$。若两者生成的群阶为 $\ell^j$，则 $j=v_\ell(D)$，将两者各提高到 $\ell^{j-\min(j,h)}$ 次幂，再取 $x^A=y^B$ 的原始核即给 $\min(j,h)$ 处的方向。$j=0$ 时直接取均匀列。理由是 $\ell$ 以外的部分已被消去，和用 $D/\ell^{\min(j,h)}$ 相比，同乘的幂是 $C/\ell^{b-j}$，与 $\ell$ 互素。再均匀提升到 $h$。这在 $q=P^+(M)$ 不等于真 top 时也正确，因 $\ell<q$。因此 (3378) 上无需先找两个全阶。

用 (3243) 的 $B_\ell=1+i(3\ell-1)/(\ell-1)^2$，$B_{<q}=\prod_{2<\ell<q}B_\ell$。在局部定义
$$
 \pi_{\ell,h}=\frac{j_h s_h^2}{B_\ell}=
 \frac1{B_\ell}\begin{cases}
 i(\ell-i)/(\ell-1)^2,&h=1,\\
 i\ell^{1-h}/(\ell-1),&h\ge2 .
 \end{cases}
$$
固定 $\ell$ 后，以下三量中 $L,w$ 只取该素数的值，
$$
 \begin{split}
 H_\ell^*&=\sum_{h>L}\pi_{\ell,h}
          =\frac{i\ell}{B_\ell(\ell-1)^2w},\\
 X_\ell^*&=\sum_{1\le h\le L}\pi_{\ell,h}\ell^{h-1-L}
          =\frac{i(\ell-i+(L-1)(\ell-1))}{B_\ell(\ell-1)^2w},\\
 Y_\ell^*&=\sum_{1\le h\le L}\pi_{\ell,h}\ell^{2(h-1-L)}
          =\frac{i(w-i)}{B_\ell(\ell-1)^2w^2}.
 \end{split}                                                          \tag{3379}
$$
按所有相关素数置
$$
 \begin{split}
  H_Q^*&=\sum_{97<q\le Q}\frac{B_{<q}}{(q-1)^2}\sum_{\ell\in\mathcal L_q} H_\ell^*,\\
  (J_Q^*)^2&=\sum_{97<q\le Q}\frac{B_{<q}}{(q-1)^2}
      \left[\left(\sum_{\ell\in\mathcal L_q} X_\ell^*\right)^2
                          +\sum_{\ell\in\mathcal L_q}Y_\ell^*\right].
 \end{split}
$$
那么对原核心表有
$$
    \boxed{\qquad\Delta_u^2\le
         H_Q^*+\big(\sqrt{P_{\rm read}}+J_Q^*\big)^2 .\qquad}          \tag{3380}
$$

**证明。** 先回到 (3217) 固定 $q,e$，所选幂 $f=\prod_{\ell\in T}\ell^{h_\ell}$ 为 $e$ 的一部分，$e/f$ 与 $f$ 互素。所有这类行的对角因子之和加上 $f=1$ 为 $j(e)$，每行都非负。这是 (3219)，概率列版由凸性。有任一选中幂超过 $w_\ell$ 的行全平方价，至多为用 $j(e)$ 乘整行质量平方，并限 $e$ 至少有一处指数大于相应的 $L_\ell$。

在其余行上，删去的端点属于以下并集：$\ell^h\Vert e$ 且 $1\le h\le L_\ell,\ \ell^{L_\ell+1}\mid u$。可将这个并集放宽到全部有限 $q,e$ 行而不再看 $f$。令 $H_{q,e}$ 为 [RADIALJUMP §1 (3344)](RADIALJUMP.md) 的整数质量。对固定 $\ell,h$，把两端中的**每个候选**映到将自身 $M$ 除以 $\ell^{L_\ell+1-h}$ 的像，得到 $e$ 仍整除去掉 $q$ 幂后的部分，$I$ 不变，像在本组互异。因此删去部分的范数平方至多
$$
   \sum_{q,e} j(e) H_{q,e}^2
              \left(\sum_{\ell^h\Vert e,\ 1\le h\le L_\ell}
                                      \ell^{h-1-L_\ell}\right)^2 .
$$
固定 $q$，按 (3344) 后的正 Euler 计算，添 $e=1$ 后 $j(e)H_{q,e}^2$ 的总质量为 $B_{<q}/(q-1)^2$。局部 $v_\ell(e)=h\ge1$ 处恰有 $j_h s_h^2/B_\ell$ 的份额，因两端的指数都至少为 $h$。整数乘积中不同素数的坐标独立，同一素数的不同 $h$ 互斥。(3379) 分别是超过上限的份额、删端因子的均值与二阶矩。对超限行用并集上界，对删端的平方和放宽方差为二阶矩，分别得到 $H_Q^*$ 和 $(J_Q^*)^2$。两批行正交；只在第二批内对未删与删去部分使用三角不等式。这证明 (3380)。没有把真实素数看成乘积测度。

## 5. 核验（P-GRH-84 续，FINITE COMPUTATION）

额外指数集合的阈值为 $\lambda^0(E)>2^{-k}$，表内数目含空集。按 (3375) 的两个有理式递减，先在 $\ell>31$ 用 $\ell<2^{k/2}$，再按素数递增地枚举，每次只延长仍过阈值的集合。$k=8$ 一行还有 $17,19,23,29,31$ 可作单元素，因它们均在第一支的范围，枚举时应先纳入到 31 的所有素数。

|$k$|集合数|最大大小|最大乘积|最大素数|
|---:|---:|---:|---:|---:|
|8|17|2|55|31|
|10|44|2|323|31|
|12|74|3|899|61|
|14|147|3|2737|113|
|16|269|4|13547|251|
|18|516|4|20995|509|
|20|1020|5|110143|1021|
|24|4137|5|911183|4093|

程序另对 605 个系数、5500 个核元检查 (3371)–(3372)、(3377) 对应的局部行和，并对 $3\le\ell\le251$ 的所有素数及 997、65537 核对 (3375) 两个差矩阵在指数 0 到 9 的主块。110 个块的 1100 个有理主元中 1055 个为正，其余为零且对应消元后的余行均零。大素数首个 $\beta_1=0$，故这里不能要求严格正定。

(3379)–(3380) 的上界为

|$\lg Q$|$10^{18}H_Q^*$|$10^{24}(J_Q^*)^2$|$10^{15}J_Q^*$|
|---:|---:|---:|---:|
|28|2394148548159|5584340034858431|74728441941|
|32|255207758051|329446343273453|18150656828|
|40|5853508873|1200918606890|1095864320|

[radialpower.py](code/radialpower.py) 用正整数在 $2^{-102}$ 格上整。对至 $A_0=2^{24}$ 的奇素数，先在 $q>97$ 付此前前缀的两种外层项，再乘 $B_q$ 并加入该素数的三个局部量。对 $\ell\le251$ 检查三式与 $j_h s_h^2/B_\ell$ 的逐项有理和相符。更大 $q>A_0$ 的 $B_{<q}/(q-1)^2$ 之和按 [RADIALMARKOV (3252)](RADIALMARKOV.md) 的尾段至多 $.018303938049052$，不用 GRH。此时新素数 $\ell>A_0$ 的 $L$ 为 1（只用表中 $Q$），$H_\ell^*,X_\ell^*\le2/\ell^2,\ Y_\ell^*\le2/\ell^3$，故对三串局部和各加 $2/A_0,2/A_0,1/A_0^2$ 后再乘上述尾界。$J$ 开根上整。

**真表。** 取 [RADIALDEGREE](RADIALDEGREE.md) 检查用的四轮，$q=101,127,211,241$，共 1219 颗，$u\ne r$ 有 180 颗。四轮 $u$ 内最大素数幂分别是 4879681、389017、1874161、531441，均在 $2^{28}$ 内。重新按次数计算 (3373)，均匀提升后两端在模 $\ell^h$ 的相合概率由
$$
    t=(\ell^h,r_p,r_{p'}),\qquad
    \frac{\psi(t)}{\psi(\ell^h)}
       \mathbf1_{\theta_p(t)=\theta_{p'}(t)}
$$
给出。相合指示只对两个真方向共同的深度求值。程序用 (3371) 的 $N^0$ 作常项，各 $h$ 的 $\gamma$ 乘上述概率减均匀概率后求和作一次项，在每一对上乘出关于 $|T|$ 的多项式。同时把常项换为 $C^0$，得到只取 $E=\varnothing$ 的版本，未出现在任一端的素数也须保留 $C^0(0,0)$。各次系数按 $2^{-168}$ 网格下整后各补一单位，分别计算对角和异对的有理区间。三类的全 $E$ 版本在次数相加后均与 [radiallevels.txt](code/receipts/radiallevels.txt) 的 $-2$ 行相交。共查 7014 个实际局部方向与 243139 个含对角无序对。10 类如下，表内按 $10^{27}$ 倍下整，另加 1 即为上界。

|次数|全 $E$|只取空集|全 $E$ 的异对|
|---:|---:|---:|---:|
|1|733526292791|341096613080|−311615476|
|2|55672272164206|32792060577353|−2192091986|
|3|1213658328337706|846348727732841|−621747568|
|4|9343096705152422|7249105334298055|−259510310|
|5|28705643303858866|24553928630067026|14761798|
|6|30550236052141600|28228138550523255|119699|
|7|8930148954422195|8591014404688910|0|
|8|688803542235855|680196461162097|0|

重放前按 RADIALTEST、RADIALDEGREE 取得相同基表，再从本目录执行
~~~sh
python3 -I -B -S code/radialpower.py | cmp - code/receipts/radialpower.txt
python3 -I -B -S code/radialpowerreal.py | cmp - code/receipts/radialpowerreal.txt
~~~

## 6. 代回桥段（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节同 [RADIAL §3](RADIAL.md)、[RADIALGRID §2](RADIALGRID.md) 只对 (370)、(176) 所列素数和调用第一族 $(1,1,1)$ 的 Riemann zeta 零点假设。(3377) 的数值用 [RADIALPUSH §4](RADIALPUSH.md) 同一范围。代回 (3203)、原 (12) 时继承 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 和 [REPORT §4.1](REPORT.md) 的逐项清单。

取 (3202) 的同一 $(\mathcal I,B,\alpha)$ 及 (3296) 的 $Q,j_0,t,U_>$。在 $q\le Q$ 的核心内用 §1 的 $B^+$，可固定为所有 $p>2^{41},\ p\le2^{256}$ 中满足 $M<2^{j_0}$（$j_0=0$ 时不加这一条）、$97<P^+(M)\le Q$、惰性及活跃条件的素数。在 (3378) 按 §4 截断幂与端点，只计 $\lambda^0(E)>2^{-k}$，所得各 $P^0$ 之和记作 $P^0_k$。则 (3202) 中的 $R_s+\mathcal D_s(B)^2$ **可换为**以下表达式，保持足够性：
$$
 \boxed{\quad
   R_s+U_>+
   \left(t+\sqrt{H_Q^*+
              \left(J_Q^*+\sqrt{P^0_k+2^{-k}\mathfrak V_{s,0}}\right)^2}
                                                        \right)^2 .
 \quad}                                                               \tag{3381}
$$
00 类仍只须 $R_{00}$。上式没有 $w_h$。它所需的偏差与 (3346) 的不同，不比较两个未知条件的强弱。

**证明。** 在 (3191) 的实际非负两两乘积先用 $x=u$ 的 (3182)–(3184)，按 $I([r,r'])\le I([u,u'])$ 同样支付非零目标的均值。在 $q\le Q$ 的核心内加入所有额外活跃候选，每一颗只在 $P^+(M)$ 一处，以 $I(u)/M$ 加入；原 (3185) 的候选都在该轮，不会与别的 $M$ 重复。新增者只用整个非负乘积估计，不需要在该轮提供真实见证。已活跃的实际候选仍只算一次；不活跃的实际候选按 (3191) 用均匀提升。全部均值仍由 (3187) 的同一个 $v_s$ 表控制，该式只需同一个 $M$ 在 $P^+(M)$ 出现至多一次且 $x\mid u$。实际混合对与非零对的其余费用没有新增见证，仍由 (3195)、(3198) 控制。这就在全表一起用了 $R_s$，没有把中心化的量按集合放大。

对活跃列，在 $q>Q$ 可保留 (3199) 或同用均匀提升，按 (3219) 付 $U_>$。在 $q\le Q$，按 (3180) 同一组 $(q,d,f)$ 向量分出 $M\ge2^{j_0}$ 的部分（$j_0=0$ 则为空），(3219)、(3226) 给该部分范数至多 $t$。核心部分先用 (3380)，再由 (3376)–(3377) 和 (3275) 得 $P_{\rm read}\le P^0_k+2^{-k}\mathfrak V_{s,0}$。合并各正交部分及同一组内的范数即得 (3381)。注意这里没有将 $\mathcal D_s(B)$ 单独放大到 $\Delta_u$。

下表取 $s=10,\ k=16$。$R_s+U_>$ 以 (3346) 的上整值减掉 (3296) 实付的整笔 $w_2$，方法同 (3365)。$2^{-16}\mathfrak V_{s,0}\le .000004559329962492$。末列只作示例，另假设 $P^0_{16}\le.02^2$。

|$\lg Q$|$j_0$|$R_s+U_>$|$t$|范数示例|
|---:|---:|---:|---:|---:|
|28|160|.000706137229990556|.007102514733414|.038133526543412|
|32|192|.000639324285923921|.002884346573559|.034195899739450|
|40|0|.000630518345226791|0|.032173399161177|

重放计算及 §5 三张表的核对
~~~sh
python3 -I -B -S code/radialpowercost.py | cmp - code/receipts/radialpowercost.txt
~~~
**未证** $P^0_k$ 的相应估计，(3202) 的其余项和 (3337) 的远段也未由本篇支付。
