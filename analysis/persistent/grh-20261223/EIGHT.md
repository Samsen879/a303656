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
