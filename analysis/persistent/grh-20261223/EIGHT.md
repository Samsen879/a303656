# 保留相交的片与八颗初始素数

## 1. 六组与三十片（P-GRH-116 续）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节在 [NONZERO §6](NONZERO.md) 的 (446) 中使用 [PAST (419)](PAST.md)，取原 (12) 同一个新旧历史、每颗一个目标、固定 parity、首次达到 $1/25$ 的反例轮，$\rho=y_\ell=0$。前缀仍到 $2^{39}$，$R'$ 是 §6.1 指定范围给付后 (336) 的整个左边。GRH 只在原来给付的项目使用。分段 $x_i$ 及两项 $z_0,z_1$ 用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$，分别见 [PAIREDSIFT (370)](PAIREDSIFT.md) 与 TRANCHES §1。$U_s$ 用同一 $\zeta_{\mathbb Q}$，见 NONZERO §§3、6。原 (337) 各项用 [TWOMARKS §6](TWOMARKS.md) 所列第 1、3 组的两族域及第一族 $(1,1,1)$，不使用 BLEND §2 的可选扩张。以下改变分组没有新的零点假设。

先作两个共同的改动。若 $\ell\le31$ 或 $\ell>Q=2^{24}$，这一轮没有 (425) 的目标，$x_\ell=\sigma_\ell=0$。故可令 $m_\ell=1$，直接用 $(t_\ell-a_\ell)^2=b_\ell^2$（本处 $d_\ell=0$）及 $t_\ell^2\le 2t_\ell a_\ell+b_\ell^2$。亦可在 (419) 只对这些轮取 $m_\ell\downarrow1$，此时 (417) 恒为零，递推中的转移不变。其余轮在每个片 $s$ 取固定 $m_s>1$，递推及旧表所用 $w,\sigma$ 都与该次计价相同。

$v_s,U_s$ 按 NONZERO §6.1，$P,x_i$ 按 TWOMARKS §6，$G$ 按 [UNIONBANDS §1](UNIONBANDS.md)。组 $0,1,2$ 各取与其相交的片号
$$
 I_0=[1,23),\quad I_1=[22,28),\quad I_2=[27,30), \qquad
 p^w_G=\sqrt{\sum_{s\in I_G}(m_s v_s)^2},\quad
 M_G=\max_{s\in I_G}m_s .
$$
片 1 合并原 0、1。$2^{24}$ 非素数，故片 30 不交组 2。对 $G=3,4,5$ 均取 $M_G=m_{30}=1$，分别取
$$
 \begin{split}
   p^w_3&=P(30,32)+U_{30}+\sqrt{x_6},\\
   p^w_4&=P(31,33)+U_{30}+\sqrt{x_7},\\
   p^w_5&=P(32,35)+U_{30}+\sqrt{\sum_{i=8}^{11}x_i}.
 \end{split}
$$
例 $G=3$ 的右端是 $2^{28}$，必须包括 $2^{27}$ 起的第 31 片。末三组只在增量里分别放大到整个 $U_{30}$，$v_{30}$ 的基价仍只付一次。

在 (446) 用
$$
 \begin{split}
 D_{\cap}={}&.4\cdot .001276043+O+W_*+\sum_{s=1}^{30}m_s v_s^2\\
             &+\sum_{G=0}^5 a_G(M_G a_G+2p^w_G)
              +\max_{G\ge2}M_G\,b^2
              +2b\sqrt{\sum_{G=2}^5(p^w_G+M_Ga_G)^2}
 \end{split}                                                        \tag{537}
$$
代替 $D''$，仍要求 $D_{\cap}+.4R'<.04$ 且 $.001276043+R'\le.2$。$O$ 是旧表 17 段按 $\sigma$ 计的平方和上界。为证 (537)，记在付 $a_G,b$ 之前的未加权基项为 $v$，范数已含 $\kappa_\ell$。先在互斥各片合并 $\langle mv,v\rangle$，再对每个真实组用 $\|(mv)|_G\|\le p^w_G$。加入范数 $\le a_G$ 的项 $f_G$，交叉至多 $2p^w_Ga_G$，加权平方至多 $M_G a_G^2$。加范数 $\le b$、仅出现在 $G\ge2$ 的最后一项时，在这些组上 $\|m(v+f_G)|_G\|\le p^w_G+M_G a_G$，Cauchy 给出末项。即使 $I_G$ 在端点附近重叠，也仅扩大了各交叉项的单侧上界。

### 1.1 用原递推核对

仍用 TWOMARKS §1 的其余权和 $\sigma$。01、11 用 (449) 的 $.815$ 端点，10 用 (450) 的三颗辅助素数与 $.550$ 端点，$J=51,50$ 分别用 $u=10,12$。$q>Q$ 取 48 行。下表为 $D_{\cap}$ 向上至 $10^{-15}$，末列是可取 $R'$ 的上界，顺序 00、01、10、11。

|$J$|00|01|10|11|$R'$|
|---|---:|---:|---:|---:|---|
|51|.003838179607422|.019163712368560|.038989336515008|.034786841232613|.0904，.0520，.0025，.0130|
|50|.003838179607422|.020254380782525|.041332956872563|.036970600035138|.0904，.0493，未通过，.0075|

每个根号向上至 $10^{-24}$，之后用分数到最后一步。额度以 $10^{-4}$ 为单位用严格不等式求最大整数，负数不提供证书。取 $J=50$ 时 $c=10$ 的原 $D''$ 为 $.042065809124007$（向上）。这一步未变更 $W_*$。

~~~sh
# 51 的两项见 NONZERO §6.6。50 的原递推如下
bash code/priority.sh 50 12 815 4
bash code/auxmarks.sh 50 12 7 4
for f in priority_50_12_815_4 aux_50_12_7_4
do
    cmp ".work/$f.txt" "code/receipts/$f.txt"
    python3 -I -B -S code/nonzeroparts.py "code/receipts/$f.txt" | cmp - "code/receipts/price$f.txt"
done
# 只用已提交的收据即可重放 (537)
python3 -I -B -S code/intersections.py | cmp - code/receipts/intersections.txt
~~~

## 2. 在第一次抽取前固定七个筛选坐标（P-GRH-119 续）

仅对 $c=10$ 的 (425)，本节不需要 GRH。取
$$
 {\cal B}=\{3,5,7,11,13,17,19,23\},\quad
 T_0=\prod_{\ell\in{\cal B}}\ell^{k_\ell},\qquad
 \Pr(k_\ell\ge a)=\frac4{3\ell^a}\quad(a\ge1),
$$
各指数独立。按 TWOMARKS §2.1 同一耦合，因这些轮 $I_\ell=4/3$ 且奖励恒为 0，可先取所有这些轮的最大动作。动作若在真实记录上依赖于过去，仍在相同均匀随机数下模拟原策略。至 23 为止没有到期，后续所有非零奖励的指标仅被增加。多出的信息不限制后续动作。

候选约数取全部 $d\mid T_0,\ 3\mid d$，必要性同 CURVE §5。对每个 $d$ 令 $F(d)$ 记录 $5,7,11,13,17,19,23$ 中哪些整除 $d$，从小到大分别用位 0 至 6。往后一切乘子与这些素数互素，故即使两条记录的扩展指数不同，也始终各自保留第一次抽取时的 $F$。不再要求看到 17、19、23 之一时两个系数都要缩小。

令 $a_j(F),m_j,x_j$ 是 [CURVE §5 (450)](CURVE.md) 的 CRT 下界、上侧总质量和每千单位扣款，取 $s=7$；$j$ 以组首递增编号，与二进窗编号无关。在 $l=550$ 时改取
$$
 \beta_F=\min\left(l,\,
      \min_{j:\,T_j>0}\left\lfloor\frac{10^6 a_j(F)}{T_j}\right\rfloor\right),
 \quad T_j=\sum_{i\ge j}m_i x_i,\qquad
 b(d)=\beta_{F(d)}/1000 .                                          \tag{538}
$$
(441) 在 $3\mid d$ 上仍成立，因每组的负项上界用全组、正项下界只在单元素组含本身。这里 $m_j$ 为 CRT 质量，与 (537) 的轮权无关。直接用 (449) 的有序扣款，所有不跳段对各自 $b(d)$ 按相同顺序插值。跳转后这两个系数都不变。故 [WEIGHTMARK §5](WEIGHTMARK.md) 的三个角点、非均匀抽取深度 4、(428)–(429) 均仍适用，只将第一轮改为 29。

### 2.1 初值与余量

设 $T_0=d_0\le 2^B$。枚举其全部合格约数，排序并按相反的次序组合。若没有合格者给 0。$n$ 为合格个数，初始层 $m=\lfloor\log_2 n\rfloor$，按 WEIGHTMARK §5 在 $[\max(0,m-3),m+4]$ 作 (447)，同均匀方案取小。每对的两条记录各取自己的 $\beta_F$。对 $d_0=\prod\ell^{e_\ell}$，
$$
 \Pr(T_0=d_0)=\frac{\prod_{\ell\in{\cal B}} f_\ell(e_\ell)}
                        {d_0\prod_{\ell\in{\cal B}}3\ell},\qquad
 f_\ell(0)=3\ell-4,\qquad f_\ell(e>0)=4(\ell-1).
$$
因为 $\Pr(k_\ell=e)=4(\ell-1)/(3\ell^{e+1})$ 对 $e\ge1$，上式归一。每个初值的期望价向上至 $2^{-128}$。未枚举部分另加
$$
 \max V^{00}\cdot\left[
    \left\lceil\prod_{\ell\in{\cal B}}(1+4/(3(\ell-1)))\right\rceil_{128}
       -\sum_{d_0\le2^B}\left\lfloor \Pr(T_0=d_0)\tau(d_0)\right\rfloor_{128}
                         \right] ,
$$
最后向上至 $2^{-128}$，下标指以 $2^{-128}$ 为单位。这里 $V^{00}$ 是在 29 轮之前的整个未扣款表，已除以当前总权。确实余下情形可直接用均匀抽取，扣款全取零，并用全表最大值控制每单位，合格数至多为 $\tau(d_0)$。乘积即 $\mathbf E\tau(T_0)$。这一论证无需对递推存储的上界再假定任何单调性。$B\le52$，从头至尾 $\prod f_\ell(e_\ell)<4^8\prod\ell<2^{44}$，$d_0\ell<2^{57}$。乘概率和取整均转成 GMP。$B=48$ 时 $(\#d_0,\sum\tau,\#\{3\mid d_0\},\sum n,\max\tau)=(451903,292527149,365336,204204231,5184)$，括号中的质量上界 $<.000000865693$。

### 2.2 不靠主表的局部复核

~~~sh
# 需要 CURVE §5.4 的原 CRT 文件
bash code/sign10.sh 7
python3 -I -B -S code/eightbeta.py | cmp - code/receipts/eightbeta.txt
bash code/firsteight.sh 24 1 16 test
python3 -I -B -S code/firsteight.py .work/eight_24_1_16_test.txt | cmp - code/receipts/eighttest.txt
~~~

[系数](code/receipts/eightbeta.txt) 前四项为 550、396、446、243，逐组核 $1398\cdot128=178944$ 个整数不等式。小表只推至 521，不把完整区间的扣款证明用于较短区间。按逆像复核 267 次正转移、5400 个输出、159698 次非均匀选择。另由 8 个素数幂的直积和直接约数枚举，核 1001 个初始积，618 个有合格约数，共 7958 个合格约数。每次全扫重算最优的下一个降层，28774 次分配及总值均与优先队列一致。
