# 同阶重合常数的另一边，直接计算原并集

## 1. 结论（P-GRH-109 续，PROVED）

保持原 schedule C、历史核与原并集。先只讨论形式零线表。每个标签有奇阶 $h=g=D$ 及模 $D$ 单位斜率 $t$，parity 10、目标 0，坏条件为 $2x_1+1=t(2x_2)\bmod D$。记原 (12) 的新集平方价为 $\mathcal N^2$。标签构成全部面板，旧集为空。

取任意
$$
             0<\beta<1,\quad 0<d_0\le\beta,\quad \varepsilon>0 .
$$
把 [HISTORYLINE (2436)](HISTORYLINE.md) 改为
$$
          C_D(\gamma)\le
     B_{\rho_\gamma,\; c_\gamma^\#+\varepsilon\mathbf1_{[\beta-d_0,\beta]}(\gamma)}(D)^2 ,
                      \qquad 0\le\gamma\le1 .                       \tag{2450}
$$
采用该篇 (2435) 定义的 $\rho,c^\#$ 及 [OVERLAP (2413)](OVERLAP.md) 定义的 $B_{\rho,c}$，每个标签 $v_p=1$。全区间的 (2450) 蕴含其任意网格版。则在任给的共同阶下限外，存在满足 (2450) 的有限表，**原 $\mathcal N^2$ 可以任意大**。可让每个 $D$ 都无平方因子，同阶的不同标签在 top 斜率互异，且 $b_{pt}<D^\beta$。所以 (2436) 的常数在此条件族的开区间上不能再局部一致提高。由于所有项非负，可以截在原 (373) 的首次达到整轮。只对全表主张任意大，对截断主张至少 $1/25$。

§§2–4 不用 GRH。§5 给额外的混合阶控制，§6 在逐字的零点假设下把形式表附于真素数并改动局部值。**真 $3,5$ 不随构造改变**，不反驳真实 (12)、真实 T 或 GRH 的任何逻辑蕴含。

## 2. 缩窄可取的素数位置

### 2.1 一个共同的 top 区间

沿用 [OVERLAP §§6.2–6.6](OVERLAP.md) 的倾斜、标记法及熵 $H=-\beta\log\beta-l\log l$，$l=1-\beta$。为避免旧式中按 $I$ 付的因子 2，本篇给出替换后的参数和误差。取
$$
 \begin{gathered}
  \eta=\min(1,\varepsilon),\quad L_0=10+|\log\beta|+|\log l|,\qquad
  \log(Z/2)\ge\max(2^{60}e^{4L_0}\eta^{-4},10/d_0),\\
  J=\lceil Z^6/\log 2\rceil,\quad X=2^J,\quad V=\log X,\quad
    L=\log V,\quad Y=\exp(V/(100L)),\quad T=\lceil L^2\rceil,\\
   B=15\quad\text{或}\quad B=15^T .
 \end{gathered}                                                     \tag{2451}
$$
不带下标的 $B$ 为公共因子。用 $Z$ 而非 $X$ 决定全部 top：
$$
   e^Z<q\le e^{Z+20},\quad x=\log q,\qquad
               e^{x/2}<\ell< e^Z .
$$
$q,\ell$ 限素数，$\ell$ 用于低位。由 [GROWTH §2](../n-tail-20261213/GROWTH.md) 的 $\sum(\log p)/p$ 误差 6，
$$
       \sum_q 1/q\ge8/(Z+20),\qquad \sum_\ell 1/\ell\le2 .
                                                                    \tag{2452}
$$
前式含上端点，后式可扩至 $q$。

固定 $q$。用本篇的 $m_0$ 即 (2435) 而非 (2413) 的 $m=2m_0$，取
$$
 \begin{gathered}
 a=\log(x/m_0),\quad t_0=x^2/(2\rho a),\quad k_0=t_0/x,\qquad
 (\beta_0,\beta_1,\beta_2)=(\beta,l,l),\\
 \lambda_0=\beta-10/a^2,\quad\lambda_1=\lambda_2=l+10/a^2,\qquad
             x e^{y_i}/y_i=\lambda_i t_0,\quad y_i>1,\qquad
             U_i=\log(x\beta_i/(2\rho)).
 \end{gathered}                                                     \tag{2453}
$$
仍有 $\min(\beta,l,\eta)\ge a^{-1/4},\ L_0<\log a/4,\ \eta a>10^4(\log a)^2$，且 $e^a\le x\le2e^a,\ \log B\le150a^2$。因为 $m_0/(2\rho)=m/(4\rho)$，同 (2430) 有
$$
     |y_i-a|\le2L_0,\quad |y_i-U_i|\le5L_0/a,\quad
       \beta U_0+2l U_1=2\rho a-H .                                \tag{2454}
$$

### 2.2 有序三元组

每个低位素数独立地分到空、0、1、2 四处，权为 $1,z_{\ell0},z_{\ell1},z_{\ell2}$，其中
$$
          z_{\ell i}=\ell^{-1+y_i/x},\qquad
          \mathcal Z=\prod_\ell(1+\textstyle\sum_i z_{\ell i}).
$$
后三处给出互素的 $u,v,w$。以 $T_i,N_i$ 记其对数及素因子个数。称一个三元组合格，若三列均满足
$$
    |T_i-\lambda_i t_0|\le t_0/a^2,\qquad
           |N_i-\beta_i k_0|\le10 k_0/a .
$$
则
$$
      \log\mathcal Z\ge x/a-x/a^3,\qquad
         \Pr\{\text{合格}\}\ge1/2.                                 \tag{2455}
$$

在 (2431) 的分部求和中，积分缺少的最上端对每列至多为 $20 e^{y_i}$，端点开闭均按单侧极限。加上分部求和误差不过 $32 e^{y_i}$。现在 $e^{y_i}=\lambda_i xy_i/(2\rho a)\le2x$，赔率换成概率的误差至多 $6x$。故 $\mathbf E T_i$ 和 $\lambda_i t_0$ 的差至多 $70x+2t_0 e^{-a/2+L_0}<t_0/a^5$。用 $\ell\le q$ 和 $\sum_\ell(\sum_i z_{\ell i})^2\le18$ 得第一式。计数均值用同一积分上限 $x$ 时，端点误差至多 $24\max(2,e^{y_i}/x)$，故 $\mathbf E T_i/x\le\mathbf E N_i\le80+\lambda_i k_0(1+2/y_i)$，距 $\beta_i k_0$ 至多 $4k_0/a$。同 (2431) 的两项方差上界 $2xt_0,2k_0$ 给失败概率至多 $3(8a^4+2a^2)/k_0<1/2$。

## 3. 选公共因子与方向

### 3.1 标记与实际交

用 $r=uv,r'=uw,\ D=Bqr,D'=Bqr'$。本篇 $r$ **不含** $B$。对合格三元组，
$$
 |\log D-t_0|,\ |\log D'-t_0|\le3t_0/a^2,\qquad
 \log(Bu)\le\beta\log D-5t_0/a^2                                  \tag{2456}
$$
并有带撇版本。此处 $x+\log B<t_0/a^2$。固定 $q$ 后，一个无平方因子 $r$ 的合格因子 $f$ 是使 $f,r/f$ 分别满足第 0、1 列条件的约数，素因子都须位于本轮低位区间。完全照 (2432)，每个 $r$ 至多有 $J_*=\exp((H+10L_0/a)k_0)$ 个合格因子，每个**整数** $f$ 以概率 $1/(4J_*)$ 独立标记。只保留恰有一个合格因子被标记的 $r$。对合格三元组，$r,r'$ 同时保留且两边均以 $u$ 作标记因子的概率至少 $1/(8J_*)$。称这种三元组被选。

每个保留的 $r$ 采用它的唯一标记因子 $f$，放 $A_D=\lfloor B_{\rho,c_\beta^\#+\eta}(D)\rfloor$ 个标签。(2433) 用 (2453) 仍有
$$
 x(1-1/(2a)+\eta/(4a)-10\log a/a^2)
      \le \log B_{\rho,c_\beta^\#+\eta}(D)\le x(1-1/(8a)).          \tag{2457}
$$
因为 (2423) 用到的组合 $\log(m_0^2/\rho)+c_\beta^\#$ 仍是 $-2$。式 (2456) 对每个这样的 $r$ 均成立，取 $u=f$ 即可。指定以下单位斜率。

* $B$ 上所有标签相同。每个 $q,\ell$ 选择一个单位 $s_{q\ell}$，在 $f$ 上逐个用它。
* 在 $r/f$ 上用 $s_{q\ell}+j$，同一标签共用一个整数 $1\le j\le 2 A_D$，同阶无重复。每个 $\ell$ 排去的比例至多 $1/\ell+1/(2A_D)$，合起来不足一半。
* 在 $q$ 上从任意至少 $.99q$ 个单位中均匀抽取有序的 $A_D$ 个不同值，每个 $D$ 独立。因 $2A_D<q$ 可以做到。

同一阶的不同标签有
$$
                  b_{pt}=B f\,(r/f,j-j')\le2A_D Bf<D^\beta.       \tag{2458}
$$
这时 (2450) 由 OVERLAP §6.5 的三段检查给出。具体说，$\gamma>\beta$ 时只有自项，右端至少 $e^{1.3x}$。而 $\gamma\le\beta$ 时 $(\rho_\gamma n_{c_\gamma^\#}(\log D))'\le-a/3$，因为常数同时增 $\log4$ 只会使导数减小。区间内再增 $\eta$ 同样，区间左边用 $d_0 a/3> \rho\eta$。其中 $n_c(t)=\log t+\log\log t+c$。

### 3.2 每轮固定一次标记

称一颗标签到达，是 $B r$ 上的全部条件成立。在每个被选的三元组上，$r,r'$ 共享 $u$ 上的斜率，两边私有因子不相交，所以任取两边各一标签，低位 Haar 下同时到达的概率为 $1/(Buvw)$。此后称这样的有序对为选中对，配对没有重复。记
$$
          P_q=\sum_{\rm 被选}\frac{A_D A_{D'}}{Bq^2 uvw}.
$$
它不依赖上述任何斜率。用 (2455) 改写为期望，同 (2434)，
$$
 \begin{split}
   \mathbf E P_q
    &\ge\frac{\mathcal Z}{64Bq^2 J_*}
       \min_{\text{合格}}
          \exp\big(\log B_{\rho,c_\beta^\#+\eta}(D)
                  +\log B_{\rho,c_\beta^\#+\eta}(D')
                     -\sum_i y_iT_i/x\big)\\
    &\ge \frac1{64 Bq}\exp\big(\eta x/(4a)\big).
 \end{split}                                                       \tag{2459}
$$
这里 $\sum_i y_i T_i/x\le x-Hk_0+20 L_0 k_0/a$，与 (2457) 合并后，第二行可舍去的正余量至少为 $\eta x/(4a)-(20\log a+30 L_0+1)x/a^2$。固定每一轮一个使 $P_q$ 达到此下界的标记结果。各轮不需共用标记。

## 4. 从选中对回到原并集

### 4.1 条件于任一对到达

令 $n$ 为本轮到达的标签数。固定低位斜率。条件于低位 Haar 下某一选中对同时到达，记 $S$ 为 $uvw$ 的素因子集，$|S|\le4k_0$。模 $B$ 的条件自动满足，$S$ 的每个坐标在已指定的**单条线**上均匀，其余坐标仍为独立 Haar。对另一个保留的 $r_3$（可等于前两者之一），记 $f_3$ 为其标记因子，$d_3$ 为 $r_3$ 中不在 $S$ 的部分。

若 $r_3/f_3$ 有一因子 $\ell\in S$，则该处原线以外的斜率只在原点成立，条件概率为 $1/\ell$。与原线相同的斜率至多有 $1+2A_{Bqr_3}/\ell$ 个标签。因此这一阶的到达数条件均值至多
$$
                    (1+3q e^{-x/2})/d_3 .
$$
若 $r_3/f_3$ 与 $S$ 不交，则 $\omega(d_3)\ge l k_0/2$，上界用 $q/d_3$。把两类分别按 $S$ 中任意子集求和；第二类在其余素数上另乘 $e^{(a/2)(\omega(d_3)-lk_0/2)}$。由 (2452)，
$$
 \mathbf E(n\mid\text{该对到达})
     \le 2^{4k_0}\big((1+3q e^{-x/2})e^2
                  +q\exp(2 e^{a/2}-lk_0a/4)\big)
       \le q/4.                                                    \tag{2460}
$$
末步用 $4k_0\log2\le3x/a,\ lk_0a/4\ge lx/8,\ l\ge a^{-1/4}$。尤其条件于该对到达时，$n\le q$ 的概率至少 $3/4$。此处并未把任意另一标签视为与该对独立。

### 4.2 top 线的并

给定所有低位，若 $n\le q$，则对 top 抽样后不同斜率数的期望至少为
$$
             n-\binom n2/(.99q)\ \ge n/3 .
$$
同阶无碰撞，异阶独立。每一斜率至少贡献 $q-1$ 个非原点。因此实际并集比例 $\alpha_q$ 满足
$\mathbf E_{\rm top}\alpha_q^2\ge n^2/(36q^2)$。将 $n^2$ 只留选中对，再用 (2460)，有
$$
         \mathbf E_{\rm top}\mathbf E_{\rm Haar}\alpha_q^2
              \ge P_q/48 .                                         \tag{2461}
$$

没有任何标签在低位阶段终止，所有这些坐标均依原核独立均匀。所有 top 大于全部低位，在任何一轮 top，其它更早 top 均未在本轮的任何低位条件出现。实际转移保留已揭示低位的边缘分布。故这里 $\mathbf E_{\rm Haar}$ 正是计算原 (12) 所需的边缘期望，即使先前某轮已经超支也成立。各 $\kappa_q=1$。于是存在同一份 top 斜率使
$$
        \mathcal N^2\ge \sum_q P_q/48
          \ge \frac{\exp(\eta Z/(8\log Z))}{384 B(Z+20)} .         \tag{2462}
$$
右边随 $Z$ 趋于无穷，给定任意阶下限也可使所有 $D$ 超过它。§1 定理得证。

### 4.3 核验

~~~sh
python3 -I -B -S code/linelower.py | cmp - code/receipts/linelower.txt
~~~

三组 $a$ 核 (2451) 以后的幂次比较，99 个有理 $\beta$ 核 (2454) 的系数。用有理权替代 $\ell^{y_i/x}$，8400 个有序项从倾斜概率还原 (2459) 的被选对价格。对低位 $3,5,7,11$，共同部分 3、私有部分取 $5,7,11,35,77$，每阶两条线。逐个坐标枚举全部 $1334025$ 个低位点的分布，压为 64 个到达集合。固定前三阶中异阶的有序对，核 120 个条件期望，包含第三阶和两端均有私有素数重合的情形。前三阶在 $q=13,17$ 分别枚举 493039 和 2571353 种 top 斜率子集的组合，验证不同斜率的期望及实际并集二阶矩的下界。另故意重用一些斜率，直接对 $q=13$ 的实际补集核检查随后 $q=17$ 所读的低位边缘，原并集平方价合计 $252951302566/70716466065245$。这些小例只检验计算步骤，未声称落在 (2451) 的渐近区间。
