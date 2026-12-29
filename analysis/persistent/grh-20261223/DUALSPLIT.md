# 只在原分裂域上的两种一次权

**(1612) 用域补记。** 涉及该笔预算时，继承的基本付款和圆分域等调用按 [USEFIELDS](USEFIELDS.md) 的完整清单；下文简表中个别分支的“只用”限该分支自身。逐字 GRH 不变。

## 1. 充分条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

使用原 schedule C 和原 D-CRIT §10 (12)，每颗素数的目标一次选定，固定 parity，取新旧合并的一份历史。遵循 [BARE (1608)–(1613)](BARE.md) 的端点和记号，特别是有限段 $2^{41}<p\le 2^{256}$ 的 $\mathfrak G$。对每个整数 $j\ge256$ 写 $X=2^j,\ V=\log X$，只取惰性素数 $X<p\le2X$。记
$$
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 A=M/h,\ B=M/g,\ C=(A,B),\ P=AB,\ D=[h,g].
$$
对正奇整数 $u,v$ 且 $m=[u,v]\le X$，取
$$
    H_j(u,v)=\sum_{\substack{p:\ m\mid M\\
                    9^{M/u}=25^{M/v}=1\bmod p}}\frac Xp .           \tag{1646}
$$
这等价于 $u\mid A,\ v\mid B$。按 [SPLITROWS §1](SPLITROWS.md) 对基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98 (Z1)–(Z2) 的用法，惰性及两幂条件合起来正是两族 $(m,u,v)$ 完全分裂指示之差，两族次数是 $b=uv\varphi(m)$ 与 $2b$。这里没有辅助除数 $d$，也不需要 $p<2(uv)^3$。令 $U=X^{11/64}$，取
$$
 \begin{split}
   Z_{0j}&=\sum_{X^{1/6}<u\le U}u H_j(u,u),\quad
   Z_{1j}=\sum_{U<u\le X}u H_j(u,u),\\
   T_j&=\sum_{20000(uv)^2>X}\sqrt{uv}\, H_j(u,v),\\
   \mathcal W_j&=Z_{1j}+X^{-1/16}T_j .                             \tag{1647}
 \end{split}
$$
$T_j$ 中取上述全部**有序**对。两种价格允许同一颗出现多次。

**定理。** 在开头 GRH 下，以下条件蕴涵原 (12)、(N)、LP，再加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。
$$
       \boxed{\quad\mathfrak G\le.0081,\qquad
          \mathcal W_j\le X^{27/32}/6
                 \quad\text{对每个整数 }j\ge256 .\quad}              \tag{1648}
$$
有限段及 $\mathcal W_j$ 的假设均为 OPEN。在 $\mathcal W_j$ 的每个 $H_j$ 处代入 $X/(2jb)$，记所得的数为 $\mathcal M_j^*$。后者是基于分裂密度的整窗积分上界，因 $\int_X^{2X}X\,dt/(t\log t)<X/j$。可把第二个假设换为
$$
   \mathcal W_j\le(j/2)X^{1/64}\mathcal M_j^* .                     \tag{1649}
$$
以下不假定 GRH 给出了这项比较。与 (1625) 的权不同，(1648) 在 $a_{256}$ 之后按实际目标分类支付，不需要先证 (1610) 的无穷和上界。

## 2. 能用 GRH 去掉的部分

记 $J(t)=t/\varphi(t)$。用 [LOGSPLIT (1144)](LOGSPLIT.md) 第二行，**仅在这里**对两族 $(u,u,u)$，$X^{1/6}<u\le U$，使用开头的零点假设。因 $\log p>V,\ b\le u^3,\ c=3^{1-1/u}5^{1-1/u}<15$，
$$
 \begin{split}
 Z_{0j}
 &\le \frac{.351X}V\sum_{u>X^{1/6},\ u\ {\rm odd}}\frac{J(u)}{u^2}
        +2.221\sqrt X\left(\frac{33}{64}+\frac{10}{256}\right)
                          \sum_{u\le U,\ u\ {\rm odd}}u\\
 &< .311 X^{27/32}.                                                \tag{1650}
 \end{split}
$$
第一项用 $1/(2X)+.35056<.351$，再用 [SPLITROWS (1631)](SPLITROWS.md) 的 $.64804/X^{1/6}$ 与 $V>256\cdot.693$。第二项用 $\log960<10\log2,\ (U+1)^2/4<.251U^2$ 及 $1/2+22/64=27/32$。两项分别至多 $.001282140827923$ 与 $.309222195312500$ 倍 $X^{27/32}$。

其余 GRH 用域同 [FIRSTCAP §1](FIRSTCAP.md)。精确地，在有限付款中取两族 $(m_b,Cb,Cb)$ 及第一族 $([60,m_b],Cb,Cb)$，其中 $b,m_b$ 依 [EXACTSIEVE](EXACTSIEVE.md) 的 $a,m_a$，此处 $b$ 是该文除数，与本节次数记号独立。在 $a_{256}$ 中取两族 $(C,C,C),(Cb,C,C)$ 和第一族 $([60,Cb],C,C)$，除数 $b$ 按 [PLAINPOWER (1526)](PLAINPOWER.md)。所用虚质量、素数高幂等处还取第一族 $(1,1,1)$，详见 [BARE §2.3](BARE.md)。下两节仅用正权估计。

## 3. 剩余次数与主项

$\mathcal W_j$ 中的所有次数 $b$ 都满足
$$
        b>\frac{X^{33/64}}{1.296(1+V/2)} .                         \tag{1651}
$$
在 $Z_{1j}$ 中，$u^3>X^{33/64}$。展开 $J(u)=\sum_{a\mid u}\mu^2(a)/\varphi(a)$，用 $1/\varphi(a)=J(a)/a$ 再展开一次，将内层奇数倒数和放为 $1+V/2$，外层为 (1631) 证明中的 $1.296$。在 $T_j$ 中，$m\ge\sqrt{uv}$，奇数的逐素数幂比较给 $\varphi(m)\ge\sqrt m$。故 $b\ge(uv)^{5/4}>X^{5/8}/2^{10}>X^{33/64}$。

分别记 $Z_{1j},T_j$ 换成整窗主项后的量为 $M_Z,M_T$。前者由 (1631) 至多 $.32402 X^{53/64}/j$。后者用 $\mathbf 1_{20000(uv)^2>X}\le(20000/X)^{1/6}(uv)^{1/3}$，取 $c=(u,v), k=uv/c^2$，则 $m=ck$，固定 $c,k$ 有 $2^{\omega(k)}$ 个有序对。放开上端后
$$
 M_T\le \frac{5.22 X^{5/6}}{2j}
      \left(\sum_{c\ {\rm odd}}\frac{J(c)}{c^{4/3}}\right)
      \left(\sum_{k\ {\rm odd}}\frac{2^{\omega(k)}J(k)}{k^{7/6}}\right)
      <228 X^{5/6}/j .                                             \tag{1652}
$$
此处用了 $J(ck)\le J(c)J(k),\ 5.22^6>20000$。展开 $J$，第一和至多 $2.5\cdot1.296$。第二和的 Euler 积除以 $(\sum_{n\ {\rm odd}}n^{-7/6})^2$ 后，记 $x=\ell^{-7/6}$，各奇素数上的因子为
$$
     1+\frac{2x}{\ell-1}-\left(1+\frac2{\ell-1}\right)x^2
                      \le\left(1+\frac1{\ell(\ell-1)}\right)^2 .
$$
故第二和至多 $16\cdot1.296^2$。两个奇整数和的常数 $2.5,4$ 均按首项加步长 2 的积分。于是
$$
 \mathcal M_j^*=M_Z+X^{-1/16}M_T
 \le \left(.32402+228X^{-11/192}\right)X^{53/64}/j
       < X^{53/64}/(3j) .                                          \tag{1653}
$$
这就证明了 (1649) 够用。

## 4. 收费与边界

如 [FIRSTCAP §2](FIRSTCAP.md)，在 BARE (1612) 的付款中已经保留 $a_{256}$，对全体有限面板一致，另有 $.0943$ 可用。假设 (1648)，$\sqrt{\mathfrak G}$ 用 $.09$。在每个剩余窗中：

* 零目标、以及 $10000P^2\le M$ 的非零目标，未付的必须有 $C^6>X$，每颗至多用 $5\kappa_q I(r)/D$，其中 $q=P^+(D), D=q^a r$。每颗取 $u=v=C$ 就出现一次，且 $D<X^{5/6}<X/4096$。由 (1650)、(1648)，
$$
        E_j=\sum_{C^6>X}\frac1D
          \le \frac{2(Z_{0j}+Z_{1j})}{X-1}
          \le .957 X^{-5/32}.
$$
  这里 $p/(p-1)\le X/(X-1)$。像 [JOINTCASH (1643)–(1644)](JOINTCASH.md) 那样，用 $\kappa_q I(r)\le I(D)/2+18$ 和权 $1/D$ 的 Hölder。所得上界为 $(5/2)(2^{149/2}X)^{1/14}E_j^{13/14}+90E_j$，不需限制 $hg$。
* 其余非零目标付 $16.65/\sqrt{hg}=16.65\sqrt P/M$。此时 $20000P^2>2M\ge X$，所以 $u=A,\ v=B$ 一定被计入。合计至多 $33.3T_j/(X-1)$。两次都可只取实际目标中的一个子集，其余项皆为正。

记 $Q(t)=2^{-256t}/(1-2^{-t})$。于是未付部分（不含 $\sqrt{\mathfrak G}$）所需至多
$$
 \begin{split}
  &\frac52\cdot2^{149/28}(.957)^{13/14}Q(33/448)
    +90\cdot.957 Q(5/32)
    +\frac{33.3\cdot2^{256}}{6(2^{256}-1)}Q(3/32)\\
  &\hspace{12mm}\le .004065369109398 < .00407 .                     \tag{1654}
 \end{split}
$$
三项以 $10^{-15}$ 为单位分别上整为 4060110465627、763159、5257880613，展示的总数只对和上整一次。这里在两处各用了全额 $\mathcal W_j$。由 (1612) 的同一单位检验和 (1241) 的矛盾即得 (12)，其余传递见 REPORT §3.1。

**为什么现有分裂估计不够。** 采用 [FIRSTCAP §4](FIRSTCAP.md) 同一批域的 GRH 和 [PAIRPROJECTION (1501)–(1503)](PAIRPROJECTION.md) 同一张改动表，(1650) 仍由这些保留的 (1144) 数值结论给出。改动处 $\widetilde D<X^{3/8}$，故 $\widetilde C>X^{5/8}/2$。若两窗都满足 (1648) 的第二式，单用第一笔即可在改动位置付全部零目标，小于 $.00407$。这和 FIRSTCAP §4 从 (1503) 得到的平方费下界矛盾。事实上在这里甚至不用 $T_j$ 及 $Z_{0j}$，改动处均落在 $Z_{1j}$。这只排除依赖那些区间和所保留代数约束的论证，不能断言真实底数的 GRH 在逻辑上不蕴涵 (1648)。

## 5. 验证

~~~sh
set -euo pipefail
python3 -I -B -S code/dualcaps.py | cmp - code/receipts/dualcaps.txt
bash code/dualrows.sh 0 1 10500000
cmp .work/dualrows_0_1_10500000.txt code/receipts/dualrows_0_1_10500000.txt
python3 -I -B -S code/dualcheck.py sample | cmp - code/receipts/dualtest.txt
~~~

常数重放用有理数和整数根外取整，包括 (1650)、(1652)–(1654) 的各次放宽和幂端点的两侧核验。小窗从 $10^7$ 到 10500000 的 15546 颗，Python 逐颗枚举 $M$ 的所有除数，按 (1646) 以模幂判断，另用 fibrekit 阶比较，三个和的人数、项数和上下端都与 [dualrows.cpp](code/dualrows.cpp) 相同。输入块见 [ORDSCALE §5](ORDSCALE.md)。

### 5.1 十六窗的全部三种和（P-GRH-84 续，FINITE COMPUTATION）

把 (1646)–(1647) 原样用于 $23\le j\le38$，首窗另要求 $p>10^7$。三种和共 38005724 个正项。对每颗惰性素数取 $A,B$ 的全部正约数，对 $Z$ 只取 $(A,B)$ 的约数。比较 $u^6>X$ 时 $u\ge128$ 必满足。比较 $20000(uv)^2>X$ 时 $uv\ge10^6$ 必满足。$U$ 的下整整数表用 64 次方两侧核对。$X/p$ 下整至 $2^{-32}$ 倍数，$\sqrt{uv}$ 下整至 $2^{-20}$ 倍数，独立各加一个单位作上端。非负乘积先对同一颗合计再乘有理权。单颗约数和至多 $C(1+\log C)<2^{44}$；$uv\le X^2$，所以 $2^{40}uv<2^{116}$ 合于整数根入口。有序对数至多 $4\sqrt{AB}\le4X$。乘外层价格前有 128 位容量断言，累加时逐项核对不回绕。各窗和人数与 [FIRSTCAP §5.2](FIRSTCAP.md) 两个标志及 ordbins 人数有交叉检验。

|$j$|$Z_{0j}/X^{27/32}$|$Z_{1j}/X^{27/32}$|$T_j/X^{29/32}$|$\mathcal W_j/X^{27/32}$|
|---:|---:|---:|---:|---:|
|23|.001537138|.007236626|.134494657|.141731283|
|24|.000990040|.009932496|.153877661|.163810157|
|25|.000810784|.010062193|.151155568|.161217761|
|36|.000736929|.006133156|.059186232|.065319388|
|37|.000829109|.005818622|.053708651|.059527273|
|38|.000831655|.005631106|.049459248|.055090354|

展示每窗上端。第 24 窗的合计上端 .163810157 最大，离 $1/6$ 很近。缩小测试**不**说明大窗满足 (1648)。读 [dualall.txt](code/receipts/dualall.txt) 可见每个量的下整和上整值，单位为 $10^{-9}$。两批 wall 为 137.461、927.294 秒，CPU 为 36.4999、254.774 秒，峰值 1792 KiB。

~~~sh
set -euo pipefail
for b in "0 32" "32 256"; do
  set -- $b
  bash code/dualrows.sh "$1" "$2" 0
  f="dualrows_$1_$2_0.txt"
  cmp ".work/$f" "code/receipts/$f"
done
python3 -I -B -S code/dualcheck.py full | cmp - code/receipts/dualall.txt
~~~
