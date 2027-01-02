# 小素数支撑上的全部共同低位

## 1. 把比例不受限的阶对也纳入首单位（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、schedule C、任意共同 parity、每颗一次指定目标和新旧同一份全体历史。在 [NEARGCD (2168)](NEARGCD.md) 有限段 $2^{41}<p,p'\le2^{256}$，按两个共同阶 $d,d'$ 合并有序对。仍只取 $1<d,d'\le2^{255}$ 奇数、$q=P^+(d)=P^+(d')$。置
$$
 d=q^a r,\quad d'=q^{a'}r',\quad e=(r,r'),\qquad
 K_{dd'}=\frac{\kappa_q I([r,r'])}{q^{a+a'}[r,r']},
 \qquad R=15015=3\cdot5\cdot7\cdot11\cdot13 .
$$
取 $H\mid R$。令 $e_0$ 为 $e$ 去掉所有整除 $H$ 的素数幂后的余数。定义
$$
 \begin{split}
  b_d&=\mathbf1_{d\ge 2^{40},\, (2d+1,R)=1},\\
  U_H(d,d')&=b_d b_{d'} I(e_0)/e_0,\\
  V_{\rm same}(d,d')&=\mathbf1_{d=d'\ge 2^{40}},\qquad
  V_{\rm near}(d,d')=V((d,d'),dd'/(d,d')^2)\quad\text{用 (2168)} .
 \end{split}                                                        \tag{2179}
$$
$H=1$ 时 $e_0=e$。与 $V_{\rm near}$ 不同，$U_H$ 允许比例任意大、共同阶的最大公因数仅等于 $q$。任何 $C=1$ 的真实位置均有 $b_d=1$，因为此时 $p=2d+1$。若两个端点均有 $b=1$，当 $e$ 没有 $H$ 外的素因子时整笔给一单位，否则按剩余部分给分数。无须两颗同窗。

**定理。** 以下第一张表只用上述第一族 $(1,1,1)$ 的 Riemann hypothesis。
$$
 \sum_{d,d'}K_{dd'}U_H(d,d')\le A_H,\qquad
 \sum_{d,d'}K_{dd'}V_{\rm same}(d,d')\le .000618224348769440 .       \tag{2180}
$$

|$H$|$10^{18} A_H$|加 $V_{\rm same}$ 后允许的余价|加 $V_{\rm near}$ 后允许的余价|
|---:|---:|---:|---:|
|1|776350241346135|.00720|.00536|
|3|1428952290681032|.00655|.00471|
|5|1144496535261851|.00683|.00499|
|15|2105773811649314|.00587|.00403|
|105|2814231877915743|.00516|.00332|
|1155|3436063005698964|.00454|.00270|
|15015|4090217892847107|.00389|.00205|

这里“加”指预留预算时相加，下式逐阶对只取较大者。设 $a=\mathrm{same}$ 或 $\mathrm{near}$，定义
$$
     Z(H,a)=\sum_{d,d'}K_{dd'}\big(F_{dd'}-
                    \max\{U_H(d,d'),V_a(d,d')\}\big)_+ .             \tag{2181}
$$
$F_{dd'}$ 是 (2168) 的真实系数，含自项和重复。由 (2180)、[NEARGCD (2169)](NEARGCD.md)，只要 $Z(H,a)$ 小于等于表内任一对应的余价，就有 $\mathfrak G_{\rm ax}\le.0086$。这里从不把同一项的已付系数扣两次。例如表内一条未证输入为
$$
           \boxed{Z(105,\mathrm{same})\le .00516,\qquad
                                   S_*\le 2^{-17}.}                 \tag{2182}
$$
其中 $S_*$ 取 [INVERSE (2161)](INVERSE.md) 的真域 $p>2^{256}$。此时
$.002814231877915743+.000618224348769440+.00516=.008592456226685183$。
故在开头 GRH 下 (2182) 蕴涵原 (12)、(N)、LP，另加 A2 和 V 得 [REPORT §3.1](REPORT.md) 的密度结论。已付的是 (2180)，尚未证明 (2182)。

上述后续蕴涵用 INVERSE (2162)–(2163)，同一处的 GRH 清单照用。EXACTSIEVE 中 $a,m_a$ 按该文，取两族 $(m_a,Ca,Ca)$ 与第一族 $([60,m_a],Ca,Ca)$。PLAINPOWER (1526) 中 $a$ 按该文，取两族 $(C,C,C),(Ca,C,C)$ 和第一族 $([60,Ca],C,C)$。高幂、虚质量及补偿只用第一族 $(1,1,1)$。没有增加假设或把不同域当作独立。

## 2. 先在共同低位上抽出允许的支撑

这里不用 GRH。取 [BARE §2.1](BARE.md) 的 $j(u)=\sum_{v\mid u}\mu(u/v)v/I(v)\ge0$，则
$$
 \sum_{u\mid e,\ \operatorname{rad}(u)\mid H} j(u)
      = \frac{e/e_0}{I(e/e_0)}
      =\frac{e}{I(e)}\frac{I(e_0)}{e_0}.
$$
这也给 $0<U_H\le1$（当 $b_d b_{d'}=1$）。用 $K_{dd'}=\kappa_q I(r)I(r')e/(dd'I(e))$，得到**精确的**平方和
$$
    \sum K_{dd'}U_H
      =\sum_q\kappa_q\sum_{\substack{\operatorname{rad}(u)\mid H\\P^+(u)<q}}
         j(u)\left(\sum_{\substack{d:\ P^+(d)=q\\u\mid r}}
                                b_d I(r)/d\right)^2.                \tag{2183}
$$
约定 $P^+(1)=1$。所以即使 $e_0>1$，本式没有对 $r,r'$ 作互素假设。当 $U_H=1$ 时，两个不同的阶若各对应一颗、两颗 $\Gamma=1$，(2181) 中不收该阶对。对其它位置保留原 $\Gamma$ 和 (1874) 的两轴改进。

固定 $u$，设 $g=\operatorname{rad}(u)$，写 $d=u q^v f,\ v\ge1,\ P^+(f)<q$。则
$$
  I(r)=I(u) I_u(f),\quad
  I_x(f)=\prod_{\ell\mid f,\ \ell\nmid (x,R)} I(\ell),\quad
  W(u)=\frac{j(u)I(u)^2}{u^2}.
$$
这里 $I(r)$ 的等式用了 $\operatorname{rad}(u)\mid R$。于是 (2183) 抽出 $W(u)$ 后，内和的每项为 $(q^v f)^{-1} I_u(f)$ 乘 $b_{u q^v f}$。仍要求 $q<2^{255}$，去掉 $d\le2^{255}$ 而放大上界。共同部分的所有幂由
$$
 W(1)=1,\qquad W(\ell)=I(\ell)(\ell-I(\ell))/\ell^2,\qquad
 W(\ell^v)=I(\ell)(\ell-1)/\ell^{v+1}\quad(v\ge2)                    \tag{2184}
$$
积性给出，$g$ 确定后每个 $\ell\mid g$ 至少取一次，不计其它素因子。

## 3. 私有部分的两步递推

### 3.1 终端素数幂单独计价

基本步与 [PAIREDSIFT (366)–(368)](PAIREDSIFT.md) 一致，改为保留指定的共同支撑、真 $q$ 的全部正幂、无符号列以及各个 $g$ 的单独上界。令 $b=32,N=40b,\ s_\ell=\lceil b\lg\ell\rceil$，$L(u)=\sum_{\ell^v\Vert u} v s_\ell$，$i(u)=\min(N,L(u))$。阈值列为
$$
    T_i(x)=\sum_{\substack{f\text{ 只含已处理的素因子}\\L(f)\ge i}}
                 \frac{I_x(f)}f\mathbf1_{(2xf+1,R)=1},
    \quad 0\le i\le N,\quad x\bmod R .
$$
初始仅 $T_0(x)=\mathbf1_{(2x+1,R)=1}$，其余为 0。处理 $q\le997$ 时先计算
$$
  Y_i(x)=\sum_{v\ge1}q^{-v}T_{(i-vs_q)_+}(xq^v)
        =q^{-1}\big[T_{(i-s_q)_+}(xq)+Y_{(i-s_q)_+}(xq)\big].         \tag{2185}
$$
若 $d\ge2^{40}$，必有 $v s_q+L(f)\ge N-i(u)$，所以所需的端点余和不超过 $Y_{N-i(u)}(u)$。对每个 $P^+(g)<q$ 在 $M_i(g)$ 上加
$\kappa_q\max_{(x,R)=g}Y_i(x)^2$，随后才给 $T_i(x)$ 加上 $Y_i(x)$ 乘以 $1$ 或 $I(q)$，前者用于 $q\mid(x,R)$。因先前的素因子均异于 $q$，把 $x$ 乘上 $q^v$ 不改变任何先前的 $I_x$ 因子。就算 $q\mid R$，这也是从 $xq$ 读出，不需要置换。$M$ 从零列开始，$i=0$ 的循环初值用 $\max_x T_0(x)/(q-1)$ 上整，从右式正迭代 52 次即可保留上界。这里**没有**在终端的 $Y$ 上再乘 $I(q)$。

### 3.2 余下素数按步长分组

每个 $g$ 保留 $T_i=\max_{(x,R)=g}T_i(x)$ 的上界。对 $997<q<2^{20}$，按 $s_q$ 相同分组，用 fibrekit 生成素数。对 $20\le l\le254$ 用 $(2^l,2^{l+1})$ 一组，统一把步长放大为 $a=(l+1)b$。设组内 $q\ge z$，$s,w$ 分别上界 $\sum 2/q,\sum 1/q^2$，取 $y\ge (s+1/z)/2$ 且 $0<y\le s<1$。小组直接向上取整，大组只在这里调用第一族 $(1,1,1)$ 的 RH 与 [DYADIC (121)](DYADIC.md)，按 $z=2^l,\ h=2^{\min(10,\lfloor l/4\rfloor)}$ 取
$$
       s=\frac{2(1+1.62/h)}l,\qquad
       w=\frac{.722+1.53/h}{lz}.
$$
按 PAIREDSIFT §2.2，组内总指数 $m>0$ 的系数至多 $s y^{m-1}$，因为单个素数系数为 $2/q^v$，只用标记并去掉一个因子的递推。组内所有素数都与 $R$ 互素，乘法保留 $g$。此组的步长为 $a$ 时，先对每个 $i$ 算
$$
   E_0=s T_0/(1-y),\qquad E_i=sT_{(i-a)_+}+yE_{(i-a)_+}\ (i>0),
   \qquad T\gets T+E .
$$
用**已更新的全组**的 $T$ 上界终端以前的私有部分，允许其多计。把 (2185) 的三段 $v=1,2,\ge3$ 分开，在 $M_i(g)$ 上再加
$$
        w\left(T_{(i-a)_+}+\frac{T_{(i-2a)_+}}z+
                             \frac{T_0}{z(z-1)}\right)^2 .           \tag{2186}
$$
因为 $q>997$ 已有 $\kappa_q=1$。最后 $A_H$ 取
$$
    \sum_{g\mid H}\sum_{\operatorname{rad}(u)=g}
                            W(u)M_{N-i(u)}(g)                        \tag{2187}
$$
的上界，即得 (2180) 第一项。第二项直接取 NEARGCD §3 的 $A_{320}$，该处 $A$ 的网格为 $1/8$，分子是 $747387377541814569324$，分母 $2^{80}$。

## 4. 复算和误差

### 4.1 整数方向

* [sharedpart.cpp](code/sharedpart.cpp) 的列 $T,Y$ 都在 $2^{-44}$ 网格上整。$Y$ 的 0 格先用全类最大值给迭代初始上界，始终单调地应用保序映射，不要求达到不动点。每次普通加法检验 64 位进位，乘以最多为 4 的分子用 128 位再除。小素数部分的 $M$ 分母 $3\cdot2^{88}$，汇总的每个 $Y$ 分子检验 $<2^{57}$，单次平方后乘数至多 4，先前累计和与新和均检查小于 $2^{123}$。
* [sharedpart.py](code/sharedpart.py) 把 $M$ 上整到 $2^{-144}$，阈值列及非负组系数 $s,y,w$ 上整到 $2^{-100}$。私有列作 (2186) 时先对各项分别上整，$wT^2$ 分子除以 $2^{156}$ 上整后加在 $M$ 上。对固定 $g$，在 $i(u)$ 处卷积 (2184)，末位 $N$ 饱和。若 $\ell^{v_0}$ 首次使本因子自身步长达到 $N$，$v_0\ge2$，则从这里到无穷的全部质量是 $I(\ell)/\ell^{v_0}$，不再逐个列出。卷积乘数保持精确分数，每项向上到 $2^{-100}$，(2187) 每个 $g$ 的总价再上整到 $10^{-18}$。
* [sharedverify.py](code/sharedverify.py) 对 $R=15,P=41,b=2$ 用另一份实现逐格比较 $4\cdot81$ 个整数对。在相同参数下用 $D$ 的下限 $2^{10},2^{12},2^{14}$、上限 $2^{16}$，先按 $q$ 和 $r$ 的 15 支撑部分分组，再用每一对的真实最大公因数作价。分别有 1214、1048、699 个阶，分组后的直接有序对 5790、5722、4390；均与 (2183) 的展开相等，且小于递推上界。对 $b=2,8,32$、分界 251，核了 497 个非空组的起点部分，包括前十个素因子至六次的系数（不足十个时全取）。这是对程序的样本检验，组内全部素数的上界依据 §3.2。另取 $R=15015,P=251,b=8$ 跑过完整范围，所有 32 个 $H$ 的上界均高于主表。这里 $P$ 仅表示模 $R$ 的完整递推做到哪个素数。
* [sharedlimits.py](code/sharedlimits.py) 从两份上界和 NEARGCD 的收据重算每种余价。验算用有理数，余价向下到 $10^{-5}$。汇总的 (2180) 才使用 §3.2 指明的 RH。

### 4.2 重放

在本目录，先按 NEARGCD §3.3 重放 $A$ 表。主表前段 CPU 50.374 秒以内，后段 Python 在本次计时约 20.07 CPU 秒。

~~~sh
set -euo pipefail
for r in '15 41 2' '15015 251 8' '15015 997 32';do
   set -- $r
   f="$1_$2_$3.txt"
   bash code/sharedpart.sh "$@"
   cmp ".work/sharedpart_$f" "code/receipts/sharedpart_$f"
   if (( $1==15015 ));then
      python3 -I -B -S code/sharedpart.py .work "$@" | cmp - "code/receipts/sharedprice_$f"
   fi
done
python3 -I -B -S code/sharedverify.py code/receipts | cmp - code/receipts/sharedverify.txt
python3 -I -B -S code/sharedlimits.py code/receipts | cmp - code/receipts/sharedlimits.txt
~~~

## 5. 余价在模型中的核验（P-GRH-70 续，CONDITIONAL）

沿用 [BRIDGEMODEL §§1.1、3.3](BRIDGEMODEL.md) 的独立行模型及 $D\le300001$ 时有限段取零向量的约定。$Z(H,a)\le\mathfrak G_{\rm ax}\le\mathfrak G_*$。第二矩上界只在该文列明的位置用第一族 $(1,1,1)$ 的 RH。用 [INVERSE (2165)](INVERSE.md) 的第二种无穷段上界，(2182) 中任一条件在模型内失败的概率不超过
$$
       \frac{3.176615\cdot10^{-9}}{(.00516-.004552321)^2}+2^{-145}
                 < .008602331 .                                    \tag{2188}
$$
$H=15$ 的 same 行类似小于 $.001829555$。这里没有用 $2D+1$ 真正为素数的额外信息，模型中也不把 $C=1$ 强制为通过筛选的行。某些余价已经不超过这份模型的均值上界，收据用横杠表示此法无结论，不能据此判定相应行不够。形式表 [INVERSE (2164)](INVERSE.md) 对 (2182) 的第二项依然适用。这些结果没有把 (2182) 的真实版本推出来。

## 6. 真有序异对上已付了多少（P-GRH-84 续，FINITE COMPUTATION）

限于 $2^{41}<p,p'\le2^{43}$、$q=q'\le997$ 的八个低片。仅取 $C=C'=1$、$p\ne p'$。此时 $D=M$，两阶不同且各自对应唯一一颗 $C=1$ 的素数，其它 $C$ 的位置不妨仍存在。所以 $b_d=b_{d'}=1$、$V_{\rm same}=0$。又 $F_{dd'}\ge1$，故相对只取 $V_{\rm same}$，(2181) 在这些不同有序阶对上确切少付
$$
 \sum_{q\le997}\kappa_q\sum_{\operatorname{rad}(u)\mid H}j(u)
 \left[\left(\sum_{p:\ q_p=q,\ u\mid r_p} a_p\right)^2
                     -\sum_{p:\ q_p=q,\ u\mid r_p}a_p^2\right],
 \qquad a_p=I(r_p)/D_p.                                             \tag{2189}
$$
内和只用上面的区间与 $C=1$。这是 (2183) 去掉对角。$H=255255$ 也可按此计算，但含 17，没有计入 (2180)。共 319363696 条标签，287365087 颗满足 $C=1$，形成 673243161485490 个符合条件的有序异对。

|$H$|下界 $\times10^{18}$|上界 $\times10^{18}$|
|---:|---:|---:|
|1|34034000241|34034000760|
|3|76684194630|76684195906|
|5|61644801637|61644802636|
|15|136780810542|136780812939|
|105|216839849582|216839853529|
|1155|304716342146|304716347858|
|15015|410792057640|410792065539|
|255255|525222077804|525222088137|

这些是已算四倍区间的真实值包围，不能用来上界未算区间。特别地，$H=105$ 的下界仅约 $2.17\cdot10^{-7}$，远低于 [NEARGCD §5](NEARGCD.md) 同一范围内同阶首单位的实际值。需要考虑更大的共同约数。

### 6.1 整数核验

用 [FOLD §4](FOLD.md) 的 4096 块、[FRONT §6](FRONT.md) 的选择器和 AXISCOUPON 中的计数表。对固定 $q$ 先按 $r$ 的 17-smooth 部分 $z$ 分组，把个数 $n$、$x_p=\lfloor 2^{64}a_p\rfloor$ 的和 $s$、平方和 $t$ 累计到每个 $u\mid z$。两因子的有序异项下取 $s^2-t$，上取 $(s+n)^2-t-2s-n$，没有用同一方向上整的平方和作下减项。乘 $4^6j(u)$ 再按 $q$ 乘 4 或 3，公分母为 $3\cdot2^{140}$。对 $\ell\mid255255$，$4j(\ell)=3\ell-4$，$v\ge2$ 时 $4j(\ell^v)=3(\ell-1)\ell^{v-1}$。六个位置无因子时各乘 4。程序检验 $s+n<2^{62},\ n\le319363696$，用 128 位作上述平方及差，累加校验进位。整数因子 $\le4096u<2^{54}$，最后用 GMP 乘加。计时 CPU 193.987 秒，峰值 96640 KiB。

逐片对照 diagcheck 的总数及 $C=1$ 数；对 $q\le31$ 的 20960 颗从独立的逐颗表验 SHA 后直接展开约数；对 $q\le13$ 再用真实 gcd 逐对验七种支撑，共 588784 次。均吻合。此处不用 GRH。

~~~sh
set -euo pipefail
bash code/sharedtrue.sh 4096
cmp .work/sharedtrue4096.txt code/receipts/sharedtrue4096.txt
python3 -I -B -S code/sharedtrue.py 4096 | cmp - code/receipts/sharedcredit4096.txt
~~~
