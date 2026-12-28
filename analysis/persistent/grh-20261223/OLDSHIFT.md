# 旧集有序项逐行删去重项

## 1. 同一轮、同一次目标选择（P-GRH-112 续）

沿用 [PAST §§1–2](PAST.md) 的反例历史、原 schedule C、同一 parity、每颗一个预先固定的目标。以下为 (419) 取 $\rho=0$ 的另一笔旧集付款。不用 GRH。只动 $q>31$ 的行，$\kappa_q=1$。在旧集这一轮的真实低位点上，令 $s=\sum_i\tau_i$，$o$ 为并集比例。D-CRIT §2 (1) 给 $0\le\tau_i\le1/L_i\le1/q$，且 $o\le s$。给定整数 $k\ge0$ 及 $y=k/q$，在每行选择至多 $k$ 个列号 $E_i$。则
$$
             o(o-y)_+\le s(s-y)_+
              \le\sum_i\sum_{j\notin E_i}\tau_i\tau_j .            \tag{829}
$$
因为每行至多去掉 $y\tau_i$，其余各项非负。这里删的是**计价式的有序项**，原历史和坏点集均不变。列号可用目标决定，取定后不随实际低位点变化。无须 $j\in E_i\Leftrightarrow i\in E_j$。

在 [PASTFIX §§1–2](PASTFIX.md) 的任一轮用 $M_{ij}(a,b)$ 表示两端指定类型的价格，含低位 Haar 放大及该处全部上整。用 $L_i(a)$ 记以下多重集
$$
 \{M_{ii}(a,a)\}\ \cup\
 \big\{\max_{b\in B_j}M_{ij}(a,b):j\ne i\big\},
$$
$B_j$ 由非零型和该 parity 可活跃的零型构成。对 $L_i(a)$ 去掉 $k$ 个最大值，不足则去空，余和记为 $T_i(a,k)$。取行类型为 $a$ 时就用该删除，故
$$
 \mathbb E[o(o-y)_+]\ \le\ \sum_i\max_{a\in B_i}T_i(a,k).           \tag{830}
$$
亦可与原未删上界取小，$k\ge1$ 时还可用统一去自项的 (314) 价格。各方案均是对同一 $o(o-y)_+$ 的独立上界。计算只在 $k=1$ 用去自项方案。对 (653)，先取能给第一笔全价的删除方案。第二笔仅含该方案余项中两端都不读 3 的项，可用全价、或用**不删除的**原不读 3 子表价。按段取小成立。这里沿用 THREE §6.1 的核验，且 [oldparam.py](code/oldparam.py) 又对所有被改的轮检查原价低于逐点截顶候选。$q>4999$ 完全沿用原账。

## 2. 删项的另一面是动作加价（P-GRH-112、129 续）

设 $h=1-1/r,\ 1<m<\infty,\ w=m/(m-1),\ \lambda=\sigma/(1+w\sigma)$，$\sigma\ge0$。在 (419) 用 $\sigma o(o-y)_+$，在 (417) 用
$$
 \frac{\Phi(wx)}w-Q_y(h-wx),\qquad
 Q_y(z)=
 \begin{cases}
 0&z\le y,\\
 (z-y)^2/w& y<z\le(1+w\sigma/2)y,\\
 \lambda(z-y/2)^2-\sigma y^2/4&z>(1+w\sigma/2)y.
 \end{cases}                                                       \tag{831}
$$
先固定 $o$，用 PAST §2.1 的 $s=1$、$h'=(h-o)_+$，确有 $h'\le t_0+a$。于是支付 $2ta+2d+mb^2$ 后余项至多 $\Phi(wx)/w-(h-o-wx)_+^2/w$。再支付旧项，由
$$
 Q_y(z)=\min_{o\ge0}\{(z-o)_+^2/w+\sigma o(o-y)_+\}
$$
即得 (831)。具体可取 $o=y$ 及 $o=(z+w\sigma y/2)/(1+w\sigma)$ 中的较大者，在 $z<y$ 时取 $y$ 即可。两段在截点处导数相等，$Q_y'$ 非负非降、斜率介于 0 和 $2/w$。故 (831) 对 $x$ 非降凸，增量对 $r$ 非降，$r=1$ 时非负，足够执行 PAST §2.2。$y=0$ 就是原式。

在 $q>97$ 可继续用 [TANGENT §1](TANGENT.md) 的两支，即把 (567) 的 $w\lambda(h-z)_+^2$ 换成 $wQ_y(h-z)$。在 $z\ge v/2>1/2$ 处罚项为零，同一支撑线仍适用。第一支对 $z$ 的导数不小于 $F'_{v/2}(z)$，不大于 $v$。这两个界及其随 $r$ 非降保证 (568)、(575)、(823) 全部适用。组内 $k$ 不变，沿 [OFFSET §3](OFFSET.md) 将轮素数从组首 $l$ 增至 $p$ 时，$k/p$ 和 $a_p y_l$ 都不增，其中 $y_l$ 是 (426) 的记录量。由最小值表达式，$pQ_{k/p}(h-a_p y_l)$ 不减。因此 (826)、(827) 保持原式，$37\le p\le97$ 的单颗轮只用 (831)。

### 2.1 整数动作界

对 $1/2\le\eta\le1$，
$$
 Q_y(z)\ \ge\ \lambda(z-\eta y)_+^2-\sigma(1-\eta)^2y^2 .          \tag{832}
$$
确实 $o(o-y)_+\ge(o-\eta y)_+^2-(1-\eta)^2y^2$。在 $o\le y$ 右边非正，$o\ge y$ 时差为 $(2\eta-1)y(o-y)$。加上 $(z-o)_+^2/w$ 取最小即得。代码在 $m_0<M,\ \tau=2^{m_0},\ S=2^{48}$ 的格上取 $\eta=1,1/2$。对 (429) 的同一 $D$ 及罚率向下的同一个整数，分别令横坐标、额外付款为
$$
 \left\lceil4096(w\tau y_l+\eta k)/l\right\rceil,\qquad
 \left\lceil S\sigma(1-\eta)^2 k^2/(l\tau)\right\rceil.            \tag{833}
$$
先分别**最大化**再取小，最后与上端支撑线的价格取大。若额外付款不小于 $SD$，第二个最大值加付款至少是 $2SD$，可略；两横坐标截于 2048 后相同也可略。合并层沿用无罚项上界。$k\le6$、$\sigma\le1.8$、$l\ge37$ 在 $k>0$ 时成立，代码逐格查额外付款 $\le S$，加至 $2SD<8192S$ 亦在 64 位内。动作上界始终不超过原无罚项的 $2SD$，后续位宽不变。

## 3. 参数和独立检验

10、(425) 采用 OFFSET 的全部参数。以下第一行是段的含端点右界，左界开，从 31 起。

|$q\le$|47|67|97|151|199|251|397|499|601|997|1999|4999|以后|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$k$|1|1|2|2|2|3|3|4|4|5|6|6|0|

每段原始未加权整数见 [oldparam.txt](code/receipts/oldparam.txt)，末行才乘 $\sigma$。前十二段 141407 颗、658 轮、50578861 个有序项，全价加权和从上整 .003069097612426 到 .001424248347954，**两份整数上界的精确差**向下至 $10^{-15}$ 为 .001644849264472。还要另计 $W_*$ 的上升和首轮核分支。逐行插入排序用至多六个有符号 128 位整数，界沿用 PASTFIX §2。

在本目录先按 PASTFIX §2 重放旧集，再运行

~~~sh
bash code/oldshift.sh 4999
cmp .work/oldshift_4999.csv code/receipts/oldshift_4999.csv
python3 -I -B -S code/oldparam.py | cmp - code/receipts/oldparam.txt
python3 -I -B -S code/pastfixed.py 32768 test shift | cmp - code/receipts/oldpanels.txt
python3 -I -B -S code/oldaction.py | cmp - code/receipts/oldaction.txt
~~~

每轮未删价均与 PASTFIX 对应列整数相同。独立 Python 在 25 组各取首尾五颗，共 5500 个无序项与 parity 的组合，直接枚举 3585 次类型选择，核对 1750 个行与 $k$ 组合及 13272 次完整选择后的余项。另以有理数比较 (831) 的 14994 个直接值、2142 次 (832) 和 58212 个动作点，其中按各段最大值的两种上界比较，417 组严格以 $\eta=1/2$ 为优。

## 4. 动作表比较（P-GRH-129 续）

在本目录按 [OFFSET §4](OFFSET.md) 及上节重放后，执行

~~~sh
bash code/oldfee.sh 24 1 16 test
python3 -I -B -S code/firsteight.py .work/combined_old_24_1_16_test.txt | cmp - code/receipts/oldtest.txt
bash code/oldfee.sh 45 3 38
cmp .work/combined_old_45_3_38.txt code/receipts/combined_old_45_3_38.txt
python3 -I -B -S code/firsteight.py .work/combined_old_45_3_38.txt | cmp - code/receipts/pricecombined_old_45_3_38.txt
~~~

独立重算合成小表的 712 次转移，14592 个输出格、164178 次非均匀选择及 28774 次初始分配完全相同。10 的 $J=45,u=3,B=38$ 取 (833) 得
$$
               W_*\le .035799550597774 .                            \tag{834}
$$
和 (828) 的两个上整值差 .000377035812183。合成小表与粗表的 CPU 各 1.48097、108.561 秒。两份 pricecombined 文件内的 pay 行用**原有的** PAST 未扣价 $O_o$ 交叉检查，尚未计 (830) 的节省。该行 $W_*$ 列可直接用于 (831)，后续定价才改动旧集表。

## 5. 原 (12) 的同一首轮核（P-GRH-116 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仅按 [ROUNDMASS §1](ROUNDMASS.md) 所列两族 $(Cd,C,C),([u,v],u,v),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,v],u,v),(\ell d,\ell,1),(u,u,1)$ 及互换两根分母的域，另用第一族 $(1,1,1)$；零点使用位置和范围同该节。其余皆为有限整数核算及局部不等式。

固定原假设、10、$2^{39}$ 前缀和该文 $R',R_M$ 两种余表。在 (808)、(809) 中，改到 [SIGNENERGY §6](SIGNENERGY.md) 的 $n=256,t=10$ 并用 [SIGNVAR §3](SIGNVAR.md) 的非零价，$k$ 按本篇 §3。前缀 (797) 先在同一个 Haar 有序项上估计每端（对二阶矩作 Cauchy），故可在 (653) 之后只用于全表，另一笔仍用 (654) 与全表上界取小。对旧集按 §1 计算 $O_f,O_r$，仍有 $0\le O_r\le O_f$。对缩小后的 $D_d$，用与 ROUNDMASS 完全相同的单调上界；(831) 只在 $q>31$ 用，不影响 (805) 或 (807) 中首轮保留的负项。$W_0=0$，(418) 无指标值仍为 0，首轮上 $h_d$ 作用于整个新动作表。(831) 保证给定 $r$ 的到期价和 $r$ 之间的递增差，故同样支持首轮的重排。所有新旧项始终为同一批目标、同一历史。

以 $m=16$ 在 $T=0$ 比较上端。$R'$、$R_M$ 同列各用自己的删除，未相加。

|$J$|$u$|$B$|动作|$R'$ 总价|$R_M$ 总价|
|---:|---:|---:|:---|---:|---:|
|45|3|38|(828)|.043204242105394|.043187573419614|
|45|3|38|(834)|.042056383894017|.042039726362067|

两行都未过门槛；(834) 的 $R_M$ 上整值较 (828) 下降 .001147847057547。重放如下。负的 $T$ 栏为未通过的标记，显示的是 $T=0$ 的检验。

~~~sh
bash code/rotmean.sh 2 45
cmp .work/rotmean_2_45.csv code/receipts/rotmean_2_45.csv
python3 -I -B -S code/price45.py 10 16 combined_shift_45_3_38 combined_old_45_3_38 | cmp - code/receipts/prices_coarse45.txt
~~~

### 5.1 同一下端的细表对照

未作 (823) 和 (831) 的 $J=45,u=12,B=50$ 行，CPU 1867.6 秒，(597) 下 $W_*\le .033784721964827$。同样按 $t=10,m=16$ 且暂置 $T=0$，$R',R_M$ 的上界各为 .041721410436071、.041704780830959。它和上表使用不同的 $u,B$。

~~~sh
bash code/combined.sh 45 12 50
cmp .work/combined_45_12_50.txt code/receipts/combined_45_12_50.txt
python3 -I -B -S code/firsteight.py .work/combined_45_12_50.txt | cmp - code/receipts/pricecombined_45_12_50.txt
python3 -I -B -S code/rotprice.py 2 45 combined_45_12_50 | cmp - code/receipts/rot_combined_45_12_50.txt
python3 -I -B -S code/price45.py 10 16 combined_45_12_50 | cmp - code/receipts/total_combined_45_12_50.txt
~~~

### 5.2 用 (857) 重算两种余表

仍按 §5 假设。01 的 (809) 取 5 行，10 取 7 行。新小 top 范数仅在 (808) 的非负上界中用，(805) 对首轮的独立上界原样保留。所有 $U_s$、$W_0$ 及 $O_f,O_r$ 仍按各原表。令 $m=128$，$t=10$，$B=50$，除首行用 (823) 以外，10 的两行用 (597)，01 用 [THREE §8](THREE.md)。本表**尚未**用 (831)。

|$c$|$J,u$|$R'$ 可取|$R'$ 总价|$R_M$ 可取|$R_M$ 总价|
|:---|---:|---:|---:|---:|---:|
|10|45,14|无|.040099472072979|无|.040082878034265|
|10|46,12|.0031|.039974837742388|.0031|.039959334882877|
|10|47,12|.0095|.039978312348993|.0095|.039963825048305|
|01|38,15|.0053|.039979135234117|.0046|.039988299671740|

上表与 §5.1 同样的“无”表示置零仍不通过。第一行 $W_*\le.032180795997449$，CPU 2472.77 秒，339 组、586302 个初始点。未改 (857) 前，$m=16$，两个置零总价是 .040269350594501 和 .040252732741858。检查时先以原 $z_0,z_1$ 复原五个旧价格才允许传入更小值。命令如下，其他输入为 ROUNDMASS §4 已有表。

~~~sh
bash code/offset.sh 45 14 50
cmp .work/combined_shift_45_14_50.txt code/receipts/combined_shift_45_14_50.txt
python3 -I -B -S code/firsteight.py .work/combined_shift_45_14_50.txt | cmp - code/receipts/pricecombined_shift_45_14_50.txt
python3 -I -B -S code/rotprice.py 2 45 combined_shift_45_14_50 | cmp - code/receipts/rot_combined_shift_45_14_50.txt
python3 -I -B -S code/price45.py 10 16 combined_shift_45_14_50 | cmp - code/receipts/total_combined_shift_45_14_50.txt
python3 -I -B -S code/nativeprice.py 64 10 16 combined_shift_45_14_50 combined_46_12_50 combined_47_12_50 manyline_38_15_50 | cmp - code/receipts/nativeprice_64.txt
python3 -I -B -S code/nativeprice.py 128 10 128 combined_shift_45_14_50,-1,-1 combined_46_12_50,31,31 combined_47_12_50,95,95 manyline_38_15_50,53,46 | cmp - code/receipts/nativeprice_128.txt
~~~

### 5.3 用 (831) 越过 45 位的价格门槛

**结论（P-GRH-116、129 续，CONDITIONAL）。** 假设、所用各域和同一历史完全如 §5。取 parity 10，$J=45,u=14,B=50$，余表依然分别用 §5 的 $R'$ 或 $R_M$。即对 $C=1,q>97$ 的活跃零型从 $D\ge 2^{45}$ 起按相应余表支付，较低共同阶是否可删须依其余逐条规则。若每个有限截断上相应余表左侧都 $\le.0026$，此 parity 即通过 (12)。不假设任意余表都达到该值。

证明沿用 §§1–5.2。将 (831) 的 $k$、(833) 的两项与 (823) 一起在 339 组上重算；与 §5.2 第一行相比，$W_*$ 从上整 .032180795997449 增至 .032539000587959，旧集两笔 $O_f,O_r$ 各不超过 .001486288740031、.000555104439268。注意 (809) 仍取 7 种第一轮状态，按各自的 $h_d,l_d$ 同时计价，不能把 $W_*$ 的变化直接当净变化。§5 的有理数和上根核验给

|用 (857)|$m$|所检 $T$|$R'$ 总价|$R_M$ 总价|
|:---|---:|---:|---:|---:|
|否|16|.0022|.039992388213784|.039975595045831|
|是|16|.0026|.039986241672451|.039969416618532|
|是|256|.0026|.039978892922324|.039962151840876|

末行最坏点分别在从 0 计的第 23、22 个区间，第 6 个状态。每个总价都是对连续 $0\le u_3\le A$ 的上界，$u_3$ 表示 (805) 的首轮量。严格小于 .04，且 $.001276043+.0026<.2$。由 (808) 得证。最后一行的两种选择是不同的充分条件，只需其中一个。

~~~sh
bash code/oldfee.sh 45 14 50
cmp .work/combined_old_45_14_50.txt code/receipts/combined_old_45_14_50.txt
python3 -I -B -S code/firsteight.py .work/combined_old_45_14_50.txt | cmp - code/receipts/pricecombined_old_45_14_50.txt
python3 -I -B -S code/rotprice.py 2 45 combined_old_45_14_50 | cmp - code/receipts/rot_combined_old_45_14_50.txt
python3 -I -B -S code/price45.py 10 16 combined_old_45_14_50 | cmp - code/receipts/total_combined_old_45_14_50.txt
python3 -I -B -S code/nativeprice.py 128 10 16 combined_old_45_14_50 | cmp - code/receipts/oldnative_16.txt
python3 -I -B -S code/nativeprice.py 128 10 256 combined_old_45_14_50,26,26 | cmp - code/receipts/oldnative_256.txt
~~~

动作表 CPU 2970.96 秒。两份细表的初始质量、455008137 次约数访问及 320938559 条有效记录一致，未计初始尾的分子和加价后分子见原始 upper 行。
