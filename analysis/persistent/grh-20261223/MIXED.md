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

## 2. 在模型中固定一个共同约数（P-GRH-66 · PROVED）

### 2.1 逐素数校正

这里只在正的形式主项上计算，不使用零点或真阶独立。取 $J=38,39$，写
$$
   U_J(D)=\frac{J\min(1,D/2^{J-1})}{\max(J,1+\log_2D)},\qquad
   s_\ell^\dagger=\frac{\ell^2-1}{\ell^2-\ell-1},\quad
   S^\dagger(D)=\prod_{\ell\mid D}s_\ell^\dagger .
$$
由 [CALIBRATION (197)](CALIBRATION.md) 同一计算，$N>2^J,\ D>300001$ 的校准模型按 (173) 计，逐共同阶质量至多
$$
 \mathcal B_J^\dagger(D)=
   \frac{1.846}{J\log 2}\left(S^\dagger(D)U_J(D)+
                 \frac{41R^\dagger(D)}{16 b_J}\right),
 \qquad b_{38}=5159,\ b_{39}=6501.                               \tag{236}
$$
确实 $C\ge 2^{J-1}/D$，因为 $2CD$ 是整数且 $2CD+1>2^J$；$\log N\ge\log 2\max(J,1+\log_2D)$，且 $b_J^3<2^{J-1}$。$R^\dagger$ 保留原定义。这里没有把适用于 $D>300001$ 的事件界用于更小的真素数。

对 $q<2^{18}$ 的奇素数，$e$ 只含更小的奇素因子，定义
$$
 H_{q,J}(e)=\sum_{D:P^+(D)=q}\frac{I(r)S^\dagger(D)}{D}U_J(eD),
 \qquad r=D/q^{v_q(D)}.
$$
这是**无 $e\mid r$ 限制**的平移和。记 $b_\ell'=\lceil10\log_2\ell\rceil$，
$w_\ell=I(\ell)s_\ell^\dagger$，$t_\ell=(\ell-1+\ell b_\ell'/380)^{-1}$，
$$
 \beta(\ell^a)=
 \frac{\ell-\xi}{\ell}s_\ell^\dagger
          \frac{1+t_\ell}{1+w_\ell t_\ell},
 \qquad
 \xi=\begin{cases}I(\ell),&a=1,\\1,&a>1,\end{cases}
 \qquad \beta(e)=\prod_{\ell^a\Vert e}\beta(\ell^a).
$$
则
$$
 \boxed{\quad
 j(e)T_{qe}(S^\dagger U_J)
         \ \le\ \beta(e)\,H_{q,J}(e).
 \quad}                                                           \tag{237}
$$

**证明。** 先提取 $e$，令原共同阶为 $eD$。对每个 $\ell^a\Vert e$，提取的系数是 $j(\ell^a)w_\ell/\ell^a=(1-\xi/\ell)s_\ell^\dagger$；余下 $\ell$ 指数 $v\ge0$ 的系数只有 $\ell^{-v}$，不再含 $w_\ell$。固定其它一切量，写 $f_v=U_J(y\ell^v)$。有
$$
 \frac{f_v}{f_0}\ge\frac1{1+v b_\ell'/380},\qquad
 z=\sum_{v\ge1}\ell^{-v} f_v/f_0
       \ge\frac{1}{\ell-1}\frac1{1+\ell b_\ell'/[380(\ell-1)]}
       =t_\ell.
$$
第一步因分子非降，分母增加不超过 $v\log_2\ell$，且初值至少为 38。第二步对概率 $(\ell-1)\ell^{-v},\,v\ge1$ 用凸函数在均值 $\ell/(\ell-1)$ 处的切线。于是 $(1+z)/(1+w_\ell z)\le(1+t_\ell)/(1+w_\ell t_\ell)$。对每个这样的素数依次恢复正常的正指数因子 $w_\ell$，即得 (237)。所有乘积只有有限种素数，每个幂尾几何可加；比较在每次固定其它指数后成立。$e=1$ 时上式为等号。

### 2.2 计算方式

对每个前缀标签，可用下式累加 (235) 中一部分 $c$。定义
$$
 C_J(v;G)=\sum_{q\in G}\kappa_q\sum_e v_{qe}\,\beta(e) H_{q,J}(e).
$$
由 (237)，在 $q<2^{18}$ 的组有
$$
 \langle v,T(\mathcal B_J^\dagger)\rangle_G
 \le \frac{1.846}{J\log2}
   \left(C_J(v;G)+\frac{41\|v\|_G\|T(R^\dagger)\|_G}{16b_J}\right).
                                                                    \tag{238}
$$
在其它组直接使用 Cauchy 或 (221)。实际主项还需计入 $R_{j\sigma}/P_{j\sigma}$ 上界，(238) 本身只涉及形式和。

code/modelmix.hpp 以 [MAIN §2](MAIN.md) 的网格在单一轴上迭代。以一个素数 $\ell$ 的代价 $b_\ell'$ 累加得到 $a$，截顶 1200，仍满足 $\log_2D\ge .963a/10$。从
$$
 A(a)=\min\{1,\ 2^{a/10-(J-1)},\ 10000J/(10000+963a)\}
$$
起（末项即 $J/(1+.963a/10)$），上界 $U_J$。对当前素数 $q$，设
$$
 X(a)=\sum_{i\ge1}q^{-i} A(\min(1200,a+i b_q')).
$$
于是 $X(1200)=A(1200)/(q-1)$，其余由 $(A(y)+X(y))/q$ 给出，$y=\min(1200,a+b_q')$。先输出 $s_q^\dagger X(a)$，再更新 $A\leftarrow A+w_qX$。因位移算子相互交换，输出来的正好上界 $H_{q,J}(e)$，$a=\sum_{\ell^i\Vert e} i b_\ell'$。表仅保留 $a<400$，因为前缀 $e<2^{38}/5$ 给 $a<10\cdot36/.963<400$。

$A,X$ 及输出按 $2^{44}$ 定点逐次上整，含初值十次根用 GMP 上整。所有 $A<2^{60}$ 由逐次断言检查。$\beta(\ell^a)$ 由整式
$$
 \frac{(\ell d-\xi d)(\ell^2-1)(D+380)}
 {\ell(dD(\ell^2-\ell-1)+380n(\ell^2-1))},
 \qquad I(\ell)=n/d,\quad D=380(\ell-1)+\ell b_\ell'
$$
按 $2^{32}$ 上整。$q<2^{18}$ 使分子乘单位后小于 $2^{120}$，分母小于 $2^{90}$。每个局部值 $\le1$ 由逐项检验；按素因子递增顺序上整乘积，再乘平移和回到 $2^{44}$。每个 $q,e$ 的质量用 §1.3 的 $2^{64}$ 上整，二者积用 256 位累加。列 A38、B38、A39、B39 单位为 $2^{-108}$，尚未乘 $\kappa_q$。A 为分界点前，B 为分界点后，只计 $q<2^{18}$，不可误作全部 top。

### 2.3 独立核对

~~~sh
bash code/cost39.sh 8 4 0 4 2 20
bash code/mixed.sh 8 4 0 4 2 20
python3 -I -B -S code/mixed.py test
python3 -I -B -S code/mixed.py direct
~~~

两个编译版本在旧列上逐整数相同。对 22999 个素数逐个核 $\beta(\ell),\beta(\ell^2)$ 的有理值范围。Python 以逆向编号另做平移递推，1543 行测试的四个混合价格列逐整数相同。另枚举 $1<D\le2^{51},\ q\le13$ 的 40704 个奇共同阶，对每个 $q$ 及只含较小奇因子的 $1\le e\le150$，共 62 个 $(q,e)$ 格，直接累加 $e\mid r$ 的 (237) 左侧有限和。分母的 $\log_2D$ 用 $\lfloor30\log_2D\rfloor/30$，每项按 $2^{100}$ 向上取整，两个 $J$ 皆通过。(237) 本身对无限和的证明在 §2.1。

## 3. 在同一 (220) 上增大允许误差（P-GRH-68 · CONDITIONAL）

假设如下。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

### 3.1 分组形式

取 [RESIDUE §§1–3](RESIDUE.md) 的 (220)，允许改变 $\delta$。在 (224) 的最小值中，对任意待检验的有限素数集，先取包含它的初段的最小点，再去掉不在该集中的项。这样非负正部和线性费用只减不增。记正部的向量为 $u$，各组的范数为 $d_G$，令 $d=(\sum d_G^2)^{1/2}\le\delta$。按 (235) 的证明，余下线性费用至多 $\delta-d$。

加回 $\mathcal L$ 内的面板，用 $\Gamma$ 作为每一颗的系数，不再用截顶。$B$ 取 (224) 的中心及增长项，再加 $\mathcal L$ 的真投影和。由 (205)、(217)、(222) 的逐坐标证明，
$$
 0\le B\le 1.004\,T(\mathcal B_{38}^\dagger)+T(F^\circ)+Z,
 \qquad\|Z\|_G\le\eta_G .
$$
这里 $Z$ 为 (205) 中差的正部向量。确实 (222) 可逐坐标取只有一个非零格的测试再消去测试系数，且 (197) 在每个形式共同阶上成立。(205) 只向面板内的候选扣 $.996$，外面的中心只取面板外的候选。原历史下 (215) 的第一至六行按范数，最后一行直接同 $g$ 作内积，仍共用 $a_*=.001642$。

按组取 $y_G\ge\mathcal N_G(P)$，$h_G\ge\|v\|_G$。若用 (238)，$y_G$ 可取原价开方及 $h_G$ 中较小者。取 $b_G$ 为 $B$ 在组内的范数上界，$c_G$ 为 $\langle v,B\rangle_G$ 上界。令 $m_G^{(0)}$ 和 $m_G^{(1)}$ 为 (198) 校准版两项各乘 1.004，$f_G$ 为 (217) 的组上界，取
$$
 b_G=m_G^{(0)}+t_G,\quad t_G=m_G^{(1)}+f_G+\eta_G,\qquad
 c_G=\min\left(h_Gm_G^{(0)},
     \frac{1.004\cdot1.846}{38\log2} C_{38}(v;G)\right)+h_G t_G.
$$
只在已有表的完整小组求 $c_G$。设
$$
 (A_G,R_G)=
 \begin{cases}
 (y_G^2+b_G^2+2c_G,\ h_G^2+b_G^2+2c_G),&\text{混合},\\
 ((y_G+b_G)^2,\ (y_G+b_G)^2),&\text{普通}.
 \end{cases}
$$
第二行可不知 $h_G,c_G$，用原价开方作 $y_G$，由三角不等式。两行都是同一实际历史上、去掉已付项及 $(1-\lambda)$ 后的范数平方上界
$A_G+2d_G\sqrt{R_G}+d_G^2$。置 $A=\sum A_G,\ R=\sum R_G$，逐组 Cauchy 即得充分条件
$$
 \boxed{\quad a_*+\sqrt{A+2\delta\sqrt R+\delta^2}<.2.\quad}       \tag{240}
$$
这里 $R\ge A$，所以仍有 §1.2 的单调性。普通组和混合组可任意选取，最终证书只需代回一次，毋须证明程序所选的组合最优。

### 3.2 实例与使用的零点假设

保持 (218) 的唯一面板不变。以下 **任一行** 的 (220) 成立，便在上面逐字给出的 GRH 下推出原 (12) 的新集结论。第一行的 $\delta$ 替换 (218) 的 .0296，称为 $\mathbf S_{17}^{\rm mix}$。第二行也适用未收前缀的定义。混合组为 $q=3$ 或 $37\le q\le997$，普通组为其余。全体上界已上整。

|$Q$|$\delta$|$10^{15}A$|$10^{15}R$|$10^{12}$ 乘 (240) 左边|
|---:|---:|---:|---:|---:|
|30001|.0337|26781794504890|28725767752162|199987388930|
|100001|.0330|27013983818561|28957957065834|199970587635|

在 (215) 使用 ALLOWANCE §1.1 逐行列明的两域，(203) 仅用 ATOMS §2 中 $(m,u,v)=(D_0r,A_0s,B_0t)$ 的两域。主项 (198) 的大素数界 (121) 及 (217) 的同一类大素数估计使用 $(1,1,1)$ 的第一域 $\mathbb Q$ 的 zeta 函数。§§1–2 及本节其它代数步骤均无额外零点假设。未把 (240) 说成 T 的原价判据。

~~~sh
bash code/mixed.sh 128 64 0 8 2 22
cmp .work/mixed128_64_0_8.csv code/receipts/mixed128_64_0_8.csv
python3 -I -B -S code/jointprice.py first > .work/price_mixed_8.txt
cmp .work/price_mixed_8.txt code/receipts/price_mixed_8.txt
~~~

依赖 [BRIDGE §§1–6](BRIDGE.md) 的全部 128 个流块、原价相应 17 或 20 段、MAIN、NATIVE、ALLOWANCE 的可重放收据。程序重算所有主项系数和投影费用，混合收据的 A38、B38（见 §2.2）在此相加并乘 $\kappa_q/2^{108}$。扫描 66097611 行、2868019058 个约数，按分段核 profile 的标签数、组数、峰值和访问数。两个 64 块段在此只是一个完整前缀，计算用 $G0+Gi+Gc$，没有把分界放在 P211 的 $F$ 处。选择器用二分和有理比较检查 (240)，且单独以表中上整后的两个平方数再判。表的实际费用含交叉和自项，模型的 (238) 只为单向混合项，已在 $2c_G$ 处计了两个方向。
