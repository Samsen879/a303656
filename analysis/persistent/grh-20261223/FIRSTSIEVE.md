# 两端筛先指定最早的拒绝位置

## 1. 对一列价格共同生效（P-GRH-98 续，PROVED）

本节和 §§2–3 不用 GRH。保留原 schedule C、[D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、新旧全体历史和每颗一次固定的目标。先给本文要付的**平方费用**。取 [RADIAL (3185)](RADIAL.md) 内 $97<q\le Q$ 的活跃零型，即
$$
    p>2^{41},\quad p\equiv3\bmod4,\quad M=(p-1)/2,\quad
    D=[\operatorname{ord}_p9,\operatorname{ord}_p25],\quad
    q=P^+(M)=P^+(D),\quad C=M/D .
$$
每颗给权至多 $1/C$。记 $M=q^b v$，$P^+(v)<q$。本文不限定 $C=1$。用 $s=10$ 为主例，所以 $3\mid M$。同一做法适用于 [RADIAL §2.1](RADIAL.md) 的其它符号指示 $\sigma_s(M)$。$j(e)$ 取 [BLEND (335)](BLEND.md) 与 [PAIREDSIFT §1](PAIREDSIFT.md) 的
$$
        \sum_{e\mid m} j(e)=m/I(m),\qquad
     W(e)=j(e) I(e)^2/e^2,\qquad I(\ell)=(1-\delta_\ell)^{-1}.
$$
实际取 $q\le Q$ 时只在有限面板上用，正项上界可以按上确界解释。命中率 $\tau_p$ 在相应历史上满足
$$
   \left\|\left(\sum_{p:q_p=q}\frac{\tau_p}{C_p}\right)_q\right\|^2
       \le \sum_{97<q\le Q}\sum_{e\ge1} j(e)
                  \left(\sum_{p:q_p=q,\ e\mid v}\frac{I(v)}M\right)^2 .
                                                                      \tag{3484}
$$
确实 (3182)–(3184) 取 $x_p=v$，最后把 $b/I(b)$ 放成 $(v,v')/I((v,v'))$，因局部权随深度单调不降。再按 $j$ 展开即得。主和必须保留 $e=1$。这也给实际见证分配后的同一部分平方价作上界。这里只处理活跃零型和这一份权，不付余下 $1-1/C$。

为使用素性，将 $M=e q f$。$e,f$ 可放宽到全部奇数且各自素因子都 $\le q$。取 $R_0\mid R\mid15015$，$15\mid R_0$。记
$$
      I_{a,R}(v)=\prod_{\ell\mid v,\ \ell\nmid(a,R)}I(\ell),\qquad
      \mathcal M_s(b,R)=\sigma_s(b)\mathbf1_{(2b+1,R)=1} .
$$
这里和下文 $\ell$ 均指素数。额外筛集 $\mathcal L$ 由 $5\le\ell\le z,\ \ell\nmid R$ 按任意固定次序组成。取 $13\le z\le P_0\le97$。置
$$
 U(q,e)=
   \sum_{\substack{P^+(f)\le q,\ f\ {\rm odd}\\eqf\ge2^{40}}}
        \frac{I_{e q,R}(f)}f \mathcal M_s(e q f,R)
                \prod_{\ell\in\mathcal L}\mathbf1_{\ell\nmid2 e q f+1}.
$$
由 $I(v)\le I(e)I_{e q,R}(f)$ 和每个 $M$ 至多对应一颗素数，(3484) 的右侧至多
$$
         \boxed{\quad
     \sum_{97<q\le Q}q^{-2}
           \sum_{P^+(e)\le q,\ e\ {\rm odd}} W(e) U(q,e)^2 .\quad}     \tag{3485}
$$
与 (365) 相同，$eqf$ 表示乘积。下面不会将两端筛的平均通过率相乘。

## 2. 固定一个剩余类再估交集（P-GRH-98 续）

### 2.1 先用任意有限测度

设 $\mu(v)\ge0$ 的总和有限。写 $L(v)$ 为任意非负整数长度，固定 $0\le i\le N$。对每个 $\ell\in\mathcal L$ 给一个单位 $x_\ell\bmod\ell$，谓在该处被筛掉是 $x_\ell v\equiv1\bmod\ell$。对 $i\le k\le N$ 取
$$
 \begin{split}
   m_\ell(k,x)&\le\sum_{L(v)\ge k,\ xv\equiv1\bmod\ell}\mu(v),\\
   B_{\ell t}(k,x,y)&\ge\sum_{\substack{L(v)\ge k,\ xv\equiv1\bmod\ell\\
                                yv\equiv1\bmod t}}\mu(v),
                     \qquad t\text{ 在 }\ell\text{ 前面},\\
   d_\ell(i)&=\min_{x\in(\mathbb Z/\ell)^\times}
      \max_{i\le k\le N}
       \left[m_\ell(k,x)-\sum_{t\text{ 在 }\ell\text{ 前面}}
                     \max_{y\in(\mathbb Z/t)^\times} B_{\ell t}(k,x,y)
       \right]_+ .
 \end{split}                                                         \tag{3486}
$$
对于任意 $E\subseteq\mathcal L$，只在 $E$ 处跳过筛选，则
$$
  \sum_{L(v)\ge i} \mu(v)\prod_{\ell\notin E,\ \ell\in\mathcal L}
                  \mathbf1_{x_\ell v\not\equiv1\bmod\ell}
   \ \le\ \sum_{L(v)\ge i}\mu(v)-\sum_{\ell\in\mathcal L}d_\ell(i)
                                  +\sum_{\ell\in E}d_\ell(i).        \tag{3487}
$$
**证明。** 给定实际各单位。对 $\ell\notin E$，只数第一次被筛掉的位置为 $\ell$ 的 $v$。先取长度至少 $k$，单项减所有更早的相交项给下界。可以先对相交项各自取最坏的 $y$，但这一处的 $x=x_\ell$ 始终相同。把跳过的 $t$ 也算进所减的上界只会降低结果，这里取非负的 $B$。对所有 $k$ 取最大和 0，再对 $x$ 取最小，仍不超过这一处第一次筛掉的总质量。各处实际所数互不相交，故可相加。特别取 $E=\varnothing$ 时右端非负。

这是对 [RADIALFILTER (3368)](RADIALFILTER.md) 内**各前段**的加强，比较须用同一列 $m$ 和 $B$。给定同一个 $k$ 和任意前段，(3486) 的每项至少为 $\min_x m_\ell(k,x)-\sum_t\max_{x,y} B_{\ell t}(k,x,y)$。在前段内相加并用后段非负即得。这里不声称超过另取非前段的最优值。

### 2.2 两端最多需两个标记

取整数步长参数 $u\ge1$，$N=40u$，$b_p=\lceil u\lg p\rceil$。$L(v)$ 由带重数相加的 $b_p$ 给出。允许把一组内步长向大放成同一个值。在 (3485) 中分解 $f=w v$，$P^+(v)\le P_0$，$w$ 的素因子全在 $(P_0,q]$。本节 $v$ 是这个小乘子。对 $a=e q w\bmod R$ 取
$$
 \begin{split}
   \mu_a(v)&=\frac{I_{a,R}(v)}v\mathcal M_s(a v,R),\qquad
   T(i,a)=\sum_{L(v)\ge i}\mu_a(v),\\
   T_0(i,a)&=T(i,a)-\sum_{\ell\in\mathcal L}d_\ell(i,a),\qquad
   T_\ell(i,a)=d_\ell(i,a) .
 \end{split}                                                         \tag{3488}
$$
求和只过上述奇 $v$。$d_\ell(i,a)$ 用 (3486)，相交项可以把 $R$ 换成 $R_0$，因为 $I_{a,R}\le I_{a,R_0}$ 且 $\mathcal M_s(b,R)\le\mathcal M_s(b,R_0)$。取 $E=\{\ell\in\mathcal L:\ell\mid e\}$，其余各处以 $x_\ell=-2e q w\bmod\ell$ 代入 (3487)。$q,w$ 与全部 $\ell$ 互素。定义
$$
  V_j(q,e)=
      \sum_w\frac{I(w)}w T_j\left(
             [N-b_q-L(e)-L(w)]_+,e q w\bmod R\right)
          \qquad(j=0\ \text{或}\ j\in\mathcal L).
$$
$eqf\ge2^{40}$ 蕴涵 $L(v)$ 达到括号中的门槛。因 $w$ 不含 $R$ 中的素因子，(3487) 给
$$
              U(q,e)\le V_0(q,e)+\sum_{\ell\in E}V_\ell(q,e).           \tag{3489}
$$
向上取整长度的步骤在原正项上进行，**不要求** $T_0(i,a)$ 随 $i$ 单调。

令 $\mathcal J=\{0\}\cup\mathcal L$，记 $S(i,j)=\{i,j\}\setminus\{0\}$。于是 (3485) 至多
$$
    \boxed{\quad
      \sum_{\substack{i\le j\\ i,j\in\mathcal J}}
       (1+\mathbf1_{i\ne j})\sum_q\frac1{q^2}
          \sum_e W(e)\mathbf1_{\prod_{\ell\in S(i,j)}\ell\mid e}
                                V_i(q,e)V_j(q,e).\quad}              \tag{3490}
$$
$e,q$ 范围仍与 (3485) 相同。$i=j=\ell>0$ 时只要求 $\ell\mid e$。本式的补回项只在真实需要处收费，无需将 $W(e)$ 乘 (3370) 的 $G(e)^2$，也不用假设共同约数的各素因子独立。

## 3. 逐项计算 (3486)–(3490)

### 3.1 单项与交项（P-GRH-98 续）

用 [PAIREDSIFT §2.1](PAIREDSIFT.md) 的末端阈值递推。单项取 $(r,d)=(R,\ell)$，交项取 $(r,d)=(R_0,\ell t)$。保留联合模 $rd$，初值在门槛 0 上取
$$
                       \mathcal M_s(a,r)\mathbf1_{a\equiv1\bmod d}.
$$
加入 $p\le P_0$ 时跳过 $p\mid d$，因为 $d$ 处只测单位类。其余按 $b=b_p$ 更新旧表 $X$，
$$
 Y(i,a)=\frac{X([i-b]_+,pa)+Y([i-b]_+,pa)}p,\qquad
 X'(i,a)=X(i,a)+I_{a,r}(p)Y(i,a).
$$
$Y$ 累加这个素数一切正幂，$I$ 只乘一次。提取 $m_\ell$ 时要求联合余类模 $R$ 为 $a$、模 $\ell$ 为 $x$。交项保留联合余类模 $R_0\ell$，**先**在模 $t$ 的单位上取最大，**后**固定同一个 $x$ 减去所有交项。对 $k$ 的最大值按门槛倒序累计。$R_0\mid R$ 保证在这一步从模 $R\ell$ 到模 $R_0\ell$ 的直接约化正好是同一个输入。

单项用 $2^{-28}$ 网格向下，交项向上。在 $i=0$ 处下界从全 0 开始，上界从 $\lceil\max_a X(0,a)/(p-1)\rceil$ 开始（以网格单位计），均迭代 30 轮。这两个起点均包住真几何和，每次迭代保持方向。$i>0$ 按长度递增，环形数组留 $b+1$ 行，保留上一份 $X+Y$。加入各项先取所需方向再作 (3486) 的有限极值。对 $R_0=R$，所有交项还保留完整的基本余类。若 $R_0<R$，上界用较少的筛与较大的 $I_{a,R_0}$，不会漏计交项。

### 3.2 合并共同约数（P-GRH-98 续）

在 [PAIREDSIFT (366)–(368)](PAIREDSIFT.md) 的 $2^{-44}$ 网格上，用 (3488) 初始化端点诸列。先对 $p\le P_0$ 求原来的 $T$ 的上界，再原额减去上节的 $d_\ell$，因为它们是确定的二进分数。相应 $T_\ell$ 取这些相同的数。从 $P_0$ 之后，每列都对外部乘子 $w$ 用原本的阈值递推，所有项非负。另保留未扣款的端点列用于比较。

对共同约数列，在原有的 $W$ 之外要加 $\ell\mid e$ 及 $\ell t\mid e$（$\ell\ne t$）的列。加入 $p=\ell$ 的**正幂**的增量给出新列，只从先前没有标记或至多一个标记的列读增量。所有列之后均按原非负递推。按程序的整数更新，在取新标记时读到的“新值减旧值”恰为按 (368) 上整的增量，未把两个独立的上界相减。对 $97<q\le P$，先把 $p=q$ 加入两边，再逐格对 (3490) 的列相乘，故可用 $e,f$ 含 $q$ 的放宽，$e=1$ 的格一直保留。

### 3.3 较大外部素数和误差方向（P-GRH-116 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 $P\ge137$。对 $P<q<2^{24}$ 逐素数筛表后分组，不需零点假设。**只在** $2^{24}<q<2^{64}$ 的四分之一位组按 [PAIREDSIFT (370)](PAIREDSIFT.md) 用第一族 $(1,1,1)$ 的 Riemann zeta 零点假设，取得相同的 $\sigma,\rho,w$ 和 $2^{-150}$ 上整数据。大组中每个素数都与 $R$ 互素。每个 $a\bmod R$ 的乘法置换保持 $(a,R)$，所以对每个公因子类分别递推各列的 $1,2,\infty$ 范数和端点的 $\infty,4,2$ 范数。对每个共同长度和两端门槛的格，取
$$
   \min\{\|W_S\|_1\|T_i\|_\infty\|T_j\|_\infty,\
          \|W_S\|_2\|T_i\|_4\|T_j\|_4,\
          \|W_S\|_\infty\|T_i\|_2\|T_j\|_2\}.                         \tag{3491}
$$
这里表示在该格中各列的向量。中项用两次 Cauchy，末项用一次。大组的外部乘子递推取 (369) 的所有正系数和，此处没有新标记，长端 $W$ 在 $N$ 饱和、短端 $T$ 在 0 饱和，同组所有素数都可用于该组任一 top。范数和根的取整均用 GMP 整数向上。最后按 (3490) 计算非对角的倍数，不能对所有列先平方后加总。

**文献边界。** 查了本库 PAIREDSIFT、RADIALFILTER、WEIGHTEDSIEVE、MARKEDCAP 和关于包含排除的论证。不同于只对无条件交集计费，(3486) 先固定一个单位类，再分别选择长度。证明直接按第一次拒绝分拆，不调用未经核实的外部筛法或概率估计。

## 4. 计算和重放（P-GRH-84 续，FINITE COMPUTATION）

$R=R_0=105$，在 $P_0=97$ 时对 $\ell=11,13,17,19,23,29,31,37,41,43$ 依次筛，$s=10$，共同端 $P=251$。各项为相同网格下 (3490) 的平方上界，乘 $10^{18}$ 取上整。基本列只对 $R$ 筛，主列用 $i=j=0$，补回列为其余各项的和，合计在最后上整之前相加。$h=24$ 的各行完全不需 GRH，$h>24$ 仅 §3.3 所列的一处。

|$u$|$h=\lg Q$|基本列|主列|补回|合计|
|---:|---:|---:|---:|---:|---:|
|4|24|167090068242540321|122916938679241225|4551302066852372|127468240746093597|
|4|64|167183943983672560|122988748924183278|4553213821946955|127541962746130233|
|12|24|151534594586397356|111499899858570958|4151281721849647|115651181580420605|
|12|64|151628382378093024|111571640401786087|4153192233975503|115724832635761590|

在 $u=4$ 的 16905 个 $(i,a)$ 格上，新的 $\sum d_\ell$ 都严格超过只用各个前段、合用一个门槛且将交项的两个余类全取最坏时的值。全格相加各为 596680591240 和 424460521063，单位 $2^{-28}$。这是检查局部扣款，不是两笔价格之差。最后的平方上界仍然远大于 (3337) 的平方余量。它也不涉及 $q\le97$、$P^+(M)>q$、非零型或 $1-1/C$ 的部分。

短表取 $P_0=23,\ P=137,\ R=105,\ R_0=15$，同一 $s$，下限改成 $2^{12}$，只查程序。独立 C++ 程序从 3 到 23 的素因子直接枚举所有 $L_4(v)\le240$ 的奇数共 1443280 个，按 $a+105(1+b^2)$（$0\le b\le3$）取对应的禁止类，若是 0 另给一个指定单位类。每个 $v$ 的 $I_{a,R}(v)/v$ 向下取到 $2^{-55}$。表中所有 102900 项的 (3486) 扣款都小于这批实际第一次拒绝者的向下和。最小余量 $528022481\cdot2^{-55}$。Python 另取 $e<4100,\ w\le401,\ v<2048$ 的有限部分及有理权，核 7052 组标记和 176 个正的列贡献；直接以 $2M+1$ 对全部小素数取余的子表又有 31044 个约数项。

在本目录重放。大表保留每一步汇总与二进扣款表 SHA，复算时 shell 会比较已提交的收据。
~~~bash
bash code/firstsieve.sh 105 15 4 23 2 23 12
g++ -std=c++17 -O3 -Wall -Wextra code/firstaudit.cpp -o .work/firstaudit
.work/firstaudit .work/firstsieve_105_15_4_23_2_23_12.bin | cmp - code/receipts/firstaudit.txt
bash code/firstprice.sh 105 15 4 23 2 23 12 137
python3 -I -B -S code/firstprice.py check | cmp - code/receipts/firstprice_check.txt
for u in 4 12; do
    bash code/firstsieve.sh 105 105 "$u" 43 2 97 40
    bash code/firstprice.sh 105 105 "$u" 43 2 97 40 251
    python3 -I -B -S code/firstprice.py price 105_105_"$u"_43_2_97_40_251 | cmp - code/receipts/firstprice_105_105_"$u"_43_2_97_40_251.txt
done
~~~

### 4.1 按共同约数的格长拆分

在 (3490) 中按 $i=\min(N,L(e))$ 分格，保留分组所用的长度。令 $k=0$ 对应 $i=0$，$1\le k\le10$ 对应 $4(k-1)u<i\le4ku$，其中 $i=N$ 一律另取 $k=11$。每格单独计入 (3491) 的同一个最小值。对 $q\le P$，把未向上取整的和按格分开，再各自取上整。对大组在按格汇总后各自乘该组 $w$，再取上整。按全部格相加不会比 (3490) 的原上界小。

$u=4,\ h=24$ 时，$k\ge5$ 的平方上界为 $.106757608641165182$，$k\ge7$ 为 $.071976877232453104$，$k\ge9$ 为 $.036649783128973108$，$k=11$ 为 $.017440344959486170$。$u=12$ 时相应四个上界为 $.097090496455403246,.065537699497061162,.033235951403028546,.015443607182012913$。两种合计按每个 top 段比较，拆分多出的上界不到 $10^9\cdot2^{-150}$。未拆分各项另与 §4 逐字节相同。直接对收据重放或在 §4 之后重算
~~~bash
for u in 4 12; do
    python3 -I -B -S code/firstsplit.py 105_105_"$u"_43_2_97_40_251 | cmp - code/receipts/firstsplit_105_105_"$u"_43_2_97_40_251.txt
    bash code/firstsplit.sh 105 105 "$u" 43 2 97 40 251
done
~~~
这是**上界本身**的分解。由于长度向上取整，$k\ge5$ 不保证真 $e>2^{16}$，也不能推出真价格的哪一部分占比大。相反，$e>2^{16}$ 者一定在 $k\ge5$，故采用该尾和对这些 $e$ 作上界有效。
