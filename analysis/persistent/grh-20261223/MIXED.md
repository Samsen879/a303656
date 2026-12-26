# 有限前缀与解析主项的混合价格

## 1. 保留前缀内部原价（P-GRH-65 · PROVED）

固定 [GRH §2](GRH.md) 和 [CAPPED §1](CAPPED.md) 的记号。这里只做有限代数及非负极限。有限前缀 $P$ 是任意取定的有限集，不表示 GRH §2 中的数值截止点。把标签 $p$ 写为 $h,g,q,m,n,L,H,r,D$，再设 $x=(m,n)$。对 $z\in\{x,r\}$ 和每颗标签的正权 $w$ 定义
$$
    V(z,w)_{qe}=\sum_{\substack{p\in P:q_p=q\\e\mid z_p}} I(z_p)w_p,
    \qquad
    \mathbf l=V(x,1/H),\quad\mathbf u=V(r,1/H),\quad v=V(r,\gamma/D).
$$
这里 $e$ 只含小于 $q$ 的奇素因子，允许 1，内积为 DIFFERENCE §1 的 $\mathcal J$ 内积。前缀取
$\gamma=\Gamma$ 对 $D>300001$，见 (173)，其余取 $\gamma=D/H$。后者对 (184) 由每行上界 $1/H$ 和投影后条件概率最多增加 $l$ 倍得到。它也可由 [PRICE §1.3](PRICE.md) 直接读取。

### 1.1 两个不同的夹逼

对任意两集 $P,P'$（允许重合）有
$$
 \begin{split}
 \langle\mathbf l,\mathbf l'\rangle_{\mathcal J}
   &\le Y(P,P')\le\langle\mathbf u,\mathbf u'\rangle_{\mathcal J},\\
 \langle\alpha_P,\alpha_{P'}\rangle_{\rm hist}
   &\le \min\left(Y(P,P'),\ \langle v,v'\rangle_{\mathcal J}\right).
 \end{split}                                                       \tag{234}
$$
下式以同一个实际历史和同一套目标计。$v$ 不能用来代替上式中的 $\mathbf u$。

对上式，逐项展开后的同轮系数是
$\kappa_q I([z,z'])(z,z')ww'$，因为 $\sum_{e\mid b}j(e)=b/I(b)$。将原核去掉 $\kappa_q I([r,r'])/(HH')$。两个异标签时，$u=(m,m'),v_0=(n,n')$ 均为 $(x,x')$ 的倍数且均整除 $(r,r')$。三个取小值的候选均至少为 $(x,x')$，其中 $H/\max(h/u,g/v_0)$ 由长轴知至多 $\max(u,v_0)$。同一标签时剩 $H/L$，由 $xL\le H\le rL$ 即得。最后用 $I([x,x'])\le I([r,r'])$。下式对每个有序项用 D-CRIT (9) 的逐项上界及 [CAPPED §1.1](CAPPED.md)。同一标签在两集出现时仍是自项。

### 1.2 与 (224) 合用

设 $P$ 的实际范数至多 $y$，上面 $v$ 的范数至多 $h_0$，可用 (234) 令 $y\le h_0$。另有不必分解到投影格的实付项范数至多 $a$。余下每个有限子面板 $R$ 具有 (184) 的非负系数 $b_p,\gamma_p$，另给非负 $\mathcal J$ 向量 $B$。假定其满足
$$
 \min_{0\le\lambda\le1}\left\{
       \|(\sum_{p\in R}\lambda_p Y_p-B)_+\|_{\mathcal J}
        +5\sum_{p\in R}(1-\lambda_p)d_p b_p\right\}\le\delta,
 \qquad
 Y_{p,qe}=\frac{I(r_p)\gamma_p}{D_p}\mathbf1_{q_p=q,\ e\mid r_p}.
$$
即 [CAPPED (186)](CAPPED.md) 的右端，在 [RESIDUE (224)](RESIDUE.md) 已经使用。这里 $d_p=\kappa_{q_p}I(r_p)/D_p$。若 $\|B\|\le b$ 且 $\langle v,B\rangle\le c$，**一项更精细的充分条件**为
$$
 \boxed{\qquad a+\sqrt{y^2+2c+b^2+2\delta\sqrt{h_0^2+2c+b^2}+\delta^2}
                                           <1/5 .\qquad}            \tag{235}
$$
有若干互不交的 top 组时，可把 $y^2,h_0^2,b^2,c$ 分别用各组对应值的和代入。允许把 $\mathcal L$ 等其它已逐坐标控制的正余量并入 $B$，或与 $\delta$ 相加，两者不可重复使用。

**证明。** 取反例，归一后的实际向量 $g=\alpha_V/\|\alpha_V\|$ 逐分量至多 5。取最小值的 $\lambda$ 并令 $u=(\sum\lambda_pY_p-B)_+$，$d=\|u\|\le\delta$。对 $1-\lambda_p$ 部分与 $g$ 作内积，用 (184) 和一次 inflation，至多 $\delta-d$。对 $P$ 部分和 $\lambda_p$ 部分的和，直接估计实际范数平方。内部第一块至多 $y^2$，混合双向由 (234) 的投影证明和单颗 (184) 至多 $2\langle v,B+u\rangle$，内部第二块至多 $\|B+u\|^2$。所有内积中的系数都非负。若反例只含 $P$ 的一部分，$v$ 仍可取整个前缀，内部上界要求对该部分成立，(234) 以全前缀计立即满足。故总范数至多
$$
 a+\delta-d+\sqrt{y^2+2c+b^2+2d\sqrt{h_0^2+2c+b^2}+d^2}.
$$
因 $h_0\ge y$，此式在 $0\le d\le\delta$ 非降，得 (235)。特别地，未把投影自项大于原价的损失乘在主项上。

### 1.3 实现和小表

在 code/cost39.cpp 取 $2^{64}$ 为单位，逐颗将 $\mathbf l$ 向下取整，$\mathbf u,v$ 向上取整。$j(e)$ 用 $2^{20}$ 精确缩放，因 $p\le2^{39}$ 时 $q=3$ 给 $r=1$，否则 $r<2^{38}/5$。奇素数中最小十个之积已超过此限；各个 $\ell^i$ 的 $j$ 分母至多为 4 且只含 2。把非增指数放在最小奇素数上使积最小，枚举得至多 1152 个约数。直接枚举 $e\mid r$，仅 $e\mid x$ 时也给 $\mathbf l$ 入账。低位向量在同一 $q,e$ 先求和再乘。价格各列单位为 $2^{-148}$，尚未乘 $\kappa_q$。下标 i 是新窗内部，c 是与旧窗两个方向之和，G0 是旧窗的投影平方。L、U、G 分别对应 $\mathbf l,\mathbf u,v$。

各 $e$ 的 $I(e)$ 分子不超过 $2^{18}$，分母不超过 $3^9$。$D/H\le\sqrt D<2^{19}$，故 $(2^{64}\cdot2^{18})\cdot16 D/H<2^{105}$，$16\cdot3^9D<2^{58}$。三次上整用整数二分。逐单元质量相加检查 64 位溢出，$2^{20}j(e)\le2^{20}e<2^{56}$。两质量乘法用 128 位，乘上第三项后累加用 256 位并逐次检查进位。标签数、配对数、访问约数数分别由独立 profile 核验；正式收据见下节。

~~~sh
bash code/cost39.sh 8 4 0 4 2 20
python3 -I -B -S code/cost39.py test
bash code/cost39.sh 128 64 0 3 2 20
python3 -I -B -S code/cost39.py old
~~~

合成及真实共 1543 行（真实 695），705 个 top，40920 个含新端的有序项。Python 以 $\gcd(z,z')/I(\gcd(z,z'))$ 逐对代替按约数累加，整数结果逐列相同；对原核另用 Fraction 逐项夹逼。在原价收据的整窗复核，第 11 桶（$2^{33}$ 之后至 $2^{34}$）$q\le241$ 的 56177171679 项，第 15 桶 $q\le97$ 的 36626458891 项均与重算总数相同，上下界相容。第 11 桶从 P211 分组恢复为自然窗时把 $p=8705089891,q=109$ 的全部配对逐对重算，内部项增加 27037 个，跨窗净增加 36434 个。

另以 python3 -I -B -S code/mixcheck.py 检查 1024 组非负向量上的平方展开与 11264 次有理单调性比较，含 $h_0=y$ 和零余量。
