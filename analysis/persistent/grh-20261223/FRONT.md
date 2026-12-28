# 合并读入完整流和短流

## 1. 范围及数值检查

这是 [FOLD](FOLD.md) 的补充。在计算小 top 的前缀价格时，可利用第 256 块以前的完整流，直接把更大的前缀作为一个矩形，按 $(q,p)$ 归并所有素数后再算一次 (314) 或 (317)。这样保留了方向和跨窗重叠。只在定义 BRIDGE_FUSED 时，读取器以 $2^{39}$ 为分界对旧文件检查全部 35 片的完整长度，对新文件按 [FOLD §2.4](FOLD.md) 检查前 16 或 11 片的长度，只准在相应的短文件范围内提取。两边分别使用 .work/p 和 .work/lo 加块号与 .pack。

* [selplus.cpp](code/selplus.cpp) 提取 $q\le31$ 的 $(p,q,h,g)$，在 [front.py](code/front.py) 与每批 kept 计数相核对、逐行核旧标签和 fibrekit 真阶。新旧合并后按 [SELECTOR §3.1](SELECTOR.md) 的同一公式计价。放宽入口检查至 $p<2^{42}$、一轮不超过 65536 颗，仍检查单值小于 $2^{70}$ 或保留原小测试的限制。全部 signed 累积量绝对值小于 $16\cdot65536^2\cdot2^{90}=2^{126}$。最初确定 $E$ 的 $N$ 小于 $2^{84}$，根号分子小于 $2^{31}$，故 $N$ 乘它加 $2^{55}$ 小于 $2^{116}$。低侧分子先乘 $S$ 后除以 $1024nD$，再乘轴长时因轴长不超过 $D$，结果小于 $2^{82}$。计算 $w_i$ 的乘积至多 $D$，其它乘加与开根沿用原跨界检查。
* 对 $q\ge37$，按 (299) 和 (317) 使用 [low.cpp](code/low.cpp) 的编译选项，检查两套 $G$ 分子相同。方向估计合并块至多 1024 个，故按 [FOLD §2.1](FOLD.md) 的单轮限制同片有序对至多翻倍到 $2^{58}$ 以下。在 1024 块之后只允许合并前两片（$q\le31$）供 W5 使用，此时最多 2048 块，片人数至多 $2048\cdot57000000$，同轮上限 4000000，故有序对总数小于 $2^{59}$。旧前缀恰有该段的全部素数轮时才允许用旧轮数相等作检查。新旧合计必须与独立的 profile 旧人数加每批的 kept 新人数相符。对每个 $s$，新旧合计的 $G$ 分子不得低于旧的三列之和。

重放入口检查，预先执行 BRIDGE 的前 256 个整块和 FOLD 的第 256 至 271 块。已有结果来自不同的编译选项，$G$ 分子不受方向识别长度影响。

~~~sh
bash code/selplus.sh 256 3 13
cmp .work/selplus_256_3_13.rows.csv code/receipts/sel.csv
cmp .work/selplus_256_3_13.csv code/receipts/sel_3_13.csv
bash code/selplus.sh 272 3 13
cmp .work/selplus_272_3_13.csv code/receipts/selplus_272_3_13.csv
python3 -I -B -S code/front.py direct 272 | cmp - code/receipts/selplus_272.txt
bash code/fused.sh 256 0 3
cmp .work/fused0_256_0_3.csv code/receipts/fused0_256_0_3.csv
python3 -I -B -S code/front.py fused .work/fused0_256_0_3.csv
~~~

前三个命令重现旧表，两次 selector 提取的上端分别为第 255、271 块末端。增加 713 颗后核 46743 颗的 $(h,g,q)$，抽样 80 颗、408 个非重复表项，另枚举 5475 个选型。最后三步在旧的 1317663 颗上核 144267292 次约数访问及 147599905709 个有序项，三个 $G$ 分子全部一致。仅为交叉检验，不重复计价。

## 2. $2^{40}$ 端点

(256,512) 的 9 批完整流合计 10025598557 颗，其中前 16 片 775705852 颗，压缩后 1298991540 字节。总数与 [FOLD §1](FOLD.md) 的独立计数差一致，$(10^7,2^{40}]$ 因而共 20601232713 颗。各批的保存部分按系列 SHA-256 验收，重放见 FOLD §§2.3–2.4。以下费用计算从第 0 块和已核对的旧数据起，不能再加一个旧表。

~~~sh
bash code/selplus.sh 512 3 13
bash code/selplus.sh 512 17 31
cmp .work/selplus_512_3_13.csv code/receipts/selplus_512_3_13.csv
cmp .work/selplus_512_17_31.csv code/receipts/selplus_512_17_31.csv
python3 -I -B -S code/front.py direct 512 | cmp - code/receipts/selplus_512.txt
bash code/fused.sh 512 2 3
cmp .work/fused0_512_2_3.csv code/receipts/fused0_512_2_3.csv
python3 -I -B -S code/front.py fused .work/fused0_512_2_3.csv
~~~

两次提取均得同一份 54727 行，新增 8697 行。每行的惰性、$(h,g,q)$ 由 fibrekit 复算且全体旧行按原序逐个相符。90 颗抽样还检验 492 项和 8411 个选型。第 2 片的 1668232 颗合计 204535359 次约数访问，257675874802 个有序项。

~~~sh
bash code/fused.sh 512 3 5
bash code/fused.sh 512 5 6
for f in fused0_512_3_5 fused0_512_5_6
do
    cmp ".work/$f.csv" "code/receipts/$f.csv"
    python3 -I -B -S code/front.py fused ".work/$f.csv"
done
~~~

第 3、4 片共 38074902 颗，2704684903 次约数访问，30454236212742 个有序项。第 5 片 36659009 颗，1910749370 次访问，43445930216515 项。两批的主程序墙钟 2966.43 与 2356.41 秒，各批最高内存 2196604 与 2272128 KiB。

第 6、7 片也逐轮合并。

~~~sh
bash code/fused.sh 512 6 7
bash code/fused.sh 512 7 8
for f in fused0_512_6_7 fused0_512_7_8
do
    cmp ".work/$f.csv" "code/receipts/$f.csv"
    python3 -I -B -S code/front.py fused ".work/$f.csv"
done
~~~

两片分别为 30321120、49760763 颗，1391028090、2056053462 次约数访问，39985917930560、68790375173769 个有序项。墙钟 1737.03、2432.25 秒，峰值 2250112、2198140 KiB。与先前 (299) 的交叉一致性检查覆盖至第 7 片。

以下第 8–15 片只计算新增部分，在最后定价时合用旧表。

~~~sh
bash code/low.sh 256 512 8 10
cmp .work/low256_512_8_10.csv code/receipts/low256_512_8_10.csv
python3 -I -B -S code/fold.py check .work/low256_512_8_10.csv
~~~

这两片共 73052845 颗，耗时 2628.48 秒，峰值 1111536 KiB。

~~~sh
bash code/low.sh 256 512 10 11
cmp .work/low256_512_10_11.csv code/receipts/low256_512_10_11.csv
python3 -I -B -S code/fold.py check .work/low256_512_10_11.csv
~~~

第 10 片 65682570 颗，耗时 2032.94 秒，峰值 936300 KiB。

~~~sh
for s in 11 12
do
    bash code/low.sh 256 512 "$s" "$((s+1))"
    file="low256_512_${s}_$((s+1)).csv"
    cmp ".work/$file" "code/receipts/$file"
    python3 -I -B -S code/fold.py check ".work/$file"
done
~~~

第 11、12 片分别为 109807595、110031706 颗。墙钟 3128.91、2889.80 秒，峰值 817004、669808 KiB。各自只合并第 256 至 511 块的新段，交叉尚须在定价时加入。

~~~sh
bash code/low.sh 256 512 13 14
cmp .work/low256_512_13_14.csv code/receipts/low256_512_13_14.csv
python3 -I -B -S code/fold.py check .work/low256_512_13_14.csv
~~~

第 13 片 94455980 颗，墙钟 2453.40 秒，峰值 565356 KiB。

~~~sh
bash code/low.sh 256 512 14 15
cmp .work/low256_512_14_15.csv code/receipts/low256_512_14_15.csv
python3 -I -B -S code/fold.py check .work/low256_512_14_15.csv
~~~

第 14 片 149207462 颗，墙钟 3919.08 秒，峰值 501084 KiB。

~~~sh
bash code/low.sh 256 512 15 16
cmp .work/low256_512_15_16.csv code/receipts/low256_512_15_16.csv
python3 -I -B -S code/fold.py check .work/low256_512_15_16.csv
python3 -I -B -S code/front.py price 512 8 | cmp - code/receipts/front512_8.txt
python3 -I -B -S code/frontbands.py 512 8 | cmp - code/receipts/frontbands512_8.txt
~~~

第 15 片 118788530 颗，墙钟 2825.48 秒，峰值 424780 KiB。至此 2 至 7 片按完整合并流，8 至 15 片分两段，各段先求平方根再相加，16 至 34 片把原前缀和 9 批分别开方相加。不同片从不共用一轮，片间按平方相加。$q\le31$ 单独使用上述两份选型表，不重复第 0、1 片。各片先选分母相同、已向上舍入的上界。下表的 $Y$ 指 **(12) 的真实前缀平方价上界**，不指 P211 的原 (9) 核，也不包含任何旧集费用。

## 3. 在片与组的交集上只分配一次（P-GRH-127 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定原 (12)、原 schedule C、每颗一个固定目标及同一新旧全体历史。对 $c=00,01,10,11$ 可选下表的任一前缀及其对应的 $t_c$，只要求 [REPORT §3.2](REPORT.md) 的 (336) 对该前缀以后的截断成立。这里采用所有额外付款，见下。每个 parity 选择一次，前缀不与此前另一个前缀重复收费。没有改变 (12) 或 (N) 中任何阈值。

|端点|$c$|$Y$|交叉按 (337) 修正后的基本价格|含额外付款的上界|可取 $t_c$|
|---|---|---:|---:|---:|---:|
|$2^{39}$|00|.000203566260850|.016997046810358|.017052565228937|.18294743|
||01|.000775857680816|.029920451853770|.029975970272349|.17002402|
||10|.001387453491080|.039128775632001|.039184294050580|.16081570|
||11|.001105508840817|.035196146696373|.035251665114952|.16474833|
|$2^{40}$|00|.000223323277831|.017690153540040|.017745671958619|.18225432|
||01|.000844313247213|.031134343601094|.031189862019673|.16881013|
||10|.001489597461886|.040487594645938|.040543113064517|.15945688|
||11|.001188882831951|.036440094916707|.036495613335286|.16350438|

### 3.1 证明

沿用 [BLEND (337)](BLEND.md) 的 $a=.001276043$、[UNIONBANDS §1](UNIONBANDS.md) 的 $a_G,b$。在同一历史中把完整前缀按 top 分组，令 $y_s$ 为每片的平方价上界，$G(s)$ 为所有和它可能有交的组。前两片合为一项，仅交组 0。各组左端对应 $2,2^{18},2^{21},2^{24},2^{28},2^{32}$，实际 top 均为奇素数。所以只有 22、27、31、32 片跨界。若实际分组平方价为 $z_G$，可写成 $\sum_s z_{Gs}$，其中 $z_{Gs}\ge0$，不交时为 0，$\sum_G z_{Gs}\le y_s$。对于 $k=0,2$ 记
$$
 \begin{split}
   Y_k&=\sum_{s:\ \exists G\in G(s),\ G\ge k} y_s,\qquad
   A_k=\sum_{G\ge k}a_G^2,\\
   W_k&=\sum_{G\ge k} a_G x_G+
       \sum_{s:\ \exists G\in G(s),\ G\ge k}
                 y_s\max_{G\in G(s),\ G\ge k} a_G/x_G .
 \end{split}
$$
正有理数 $x_G$ 可分别选择。由 $2\sqrt{z_G}\le x_G+z_G/x_G$ 得
$2\sum_{G\ge k}a_G\sqrt{z_G}\le W_k$。故用于同一检验向量的前缀与原已付各项之和至多
$$
     \boxed{\quad a+\sqrt{Y_0+A_0+W_0+b^2+2b\sqrt{Y_2+A_2+W_2}}\ .\quad} \tag{550a}
$$
从 (337) 推导时先保留真实 $\sqrt{z_G}$，再按上述两个不等式放宽。给定前缀与余项在分界处的交叉由三角不等式处理，不依赖独立。将原有各付费项限在更大前缀以外时仍可按同一上界和原参数估计，所以 (336) 的证明仍成立，低端从 39 换为 40。

程序在四个边界先作 12 轮坐标更新。固定两组的其余分配为 $l,r$，若本片平方上限为 $z$，将
$((r+z)a_i^2-l a_j^2)/(a_i^2+a_j^2)$ 截到 $[0,z]$，下整至 $10^{-32}$ 后分给组 $i$，余下给 $j$。用分配后的各组合计开方上整至 $10^{-24}$ 得 $x_G$。**只凭 (550a) 即有效**。另按同一份分配的根号下界作核验，对 $k=0,2$，$W_k$ 距该可行值均不超过 $10^{-20}$。所有选择均在有理数上进行。

### 3.2 GRH 使用与可选付款

计算 $y_s$、(550a) 的分组及有理数比较不使用 GRH。基本价中原有付款的 GRH 使用逐条同 [BLEND §2](BLEND.md) 及其 §1 指定的可选 (451)–(456)。额外付款统一取
$$
    .00005277+.0000011+.00000141+2^{-22}+2^{-90}.
$$
前两项分别用 KERNELPRICE (463)–(464) 和 RATIOPRICE (473)，允许 TOPPOWER (527)–(528)。第三项用 ANGLEMEAN (486)–(488)，第四项用 TWOINDICES (542)，可并用 LAYERSHAPE (606)、ORDERLOAD (727)、TOPLINES §7，合计仍小于 $2^{-22}$。第三项还可按 [TWOWINDOWS (965)](TWOWINDOWS.md) 计入 $2^{-52}$，该文已合计。用 [SMALLQUOTIENT (1048)–(1052)](SMALLQUOTIENT.md) 时将第三项内的 $2^{-52}$ 换为 $2^{-53}$、末项内的 $2^{-127}$ 换为 $2^{-96}$，两项预算仍有余。[EARLYFIFTH (1053)](EARLYFIFTH.md) 的 $.0000000032$ 用第三笔，$2^{-300}$ 用末笔，第三笔还容得下 $.00000000017$，合计见 (1065) 后。末项包括 [OUTSIDERAD (1017)](OUTSIDERAD.md)、[DENSE §1](DENSE.md)、[DENSE §3.1](DENSE.md)、[ZEROCELLS §1](ZEROCELLS.md) 各 $2^{-500}$，[PRUNE (979)](PRUNE.md) 后的 $2^{-520}$、[TWOWINDOWS (960)](TWOWINDOWS.md) 的 $2^{-127}$、[FOURGROUPS (919)–(932)](FOURGROUPS.md) 的 $2^{-200}$、[OUTERSHAPE (955)](OUTERSHAPE.md) 的 $2^{-200}$、[ACROSS (949)](ACROSS.md) 的 $2^{-4100000}$、ALIGN (500) 的 $2^{-110}$ 及 FIRSTFACTORS (389) 的 $2/X^4$（$X\ge\exp(\exp(10000))$）。按 [REPORT §4.1](REPORT.md) 明列的每个 GRH 三元组及该项的第一族或两族取用，(542) 仅在自动删除上用 (3) 的 $(m,u,v),(b,u,v),(d,d,1),(d,1,d)$ 两族。所有付款共同选取，不可在同一标签重复使用。每一行的最后两列按表中有理数相加已严格小于 $.2$，尚须检验余项。$2^{39}$ 行的 $Y$ 为便于统一格式向上至 $10^{-15}$，[BLEND §3](BLEND.md) 中的较细上界仍保留。

## 4. $2^{41}$ 的前两片与分片进度

沿用 §1 的四种定向、SELECTOR 原规则和同一 $10^7$ 分界。先按 [FOLD](FOLD.md) 生成至第 1023 块的短流。

~~~sh
bash code/selplus.sh 1024 3 13
bash code/selplus.sh 1024 17 31
cmp .work/selplus_1024_3_13.rows.csv .work/selplus_1024_17_31.rows.csv
for k in 3_13 17_31
do
    cmp ".work/selplus_1024_$k.csv" "code/receipts/selplus_1024_$k.csv"
done
python3 -I -B -S code/front.py direct 1024 | cmp - code/receipts/selplus_1024.txt
~~~

得到全前缀 64785 颗，其中 $p>2^{39}$ 的有 18755 颗，$p>2^{40}$ 的有 10058 颗。两次读取逐字节相同，按 fibrekit 重算全部阶、top 和惰性，抽样 100 行，606 个表项及 23515 个选型另行检验。这里的比较仍不依赖 GRH。首两片在 (550a) 走 SELECTOR；给 W5 的另一种计价在 BRIDGE 单列。

编号 2 至 8 的片均只算新窗的同片内积。按块 512 至 1023 运行

~~~sh
for s in 2 3 4 5 6 7 8
do
    bash code/low.sh 512 1024 "$s" "$((s+1))"
    file="low512_1024_${s}_$((s+1)).csv"
    cmp ".work/$file" "code/receipts/$file"
    python3 -I -B -S code/fold.py check ".work/$file"
done
~~~

7 片合计 129808411 颗。墙钟秒依次为 88.7915、1467.28、1507.67、2160.02、1841.26、2514.78、713.186，峰值分别为 665852、1426116、1688948、1807748、1844280、1837312、1783940 KiB。

第 9 片同上取 $s=9$。新增 71384396 颗，墙钟 1186.94 秒，CPU 964.187 秒、峰值 1673864 KiB。

对 $2^{41}$ 上方的首块另核合并读入，先准备第 1024 块，旧块同上。

~~~sh
bash code/fused.sh 1025 0 2
cmp .work/fused0_1025_0_2.csv code/receipts/tiny0_1025_0_2.csv
python3 -I -B -S code/fold.py check .work/fused0_1025_0_2.csv
~~~

两片共 64798 颗。增加的 13 颗全在第二片，与短流头部行数相符。

### 4.1 按 top 拆分长计算

[shard.sh](code/shard.sh) 与 [shard.py](code/shard.py) 用于单个 $s\ge2$ 的低片。若 $2\le d\le256$，按 $\lfloor q/2\rfloor\bmod d$ 拆成 $d$ 个部分，每次完整读流，只把属于本次的标签送给同一份逐轮内核。不要求 $q$ 分布均匀。因为每个 $q$ 的全部 $p$ 始终在同一部分，组内顺序也不变，既不拆同一轮，也不丢跨块对。合并时对两张表的 peak、Gram 的 unique 和方向表的 maxitems 取最大，其余计数和收费列直接相加。逐表核相同的未分拆人数、各自的所有非负性与内积检查，末尾再核所读总数等于入账各部分之和。原表的临时诊断信息不进入价格。

~~~sh
for v in 0 1
do
    bash code/shard.sh sign 0 256 2 2 "$v"
done
python3 -I -B -S code/shard.py .work sign 0 256 2 2 | cmp - code/receipts/sign0_256_2_3.csv
~~~

独立实测两部分为 641676、629957 颗，分别用 24.0583、27.4183 秒，峰值均低于 717000 KiB。合并后与未分拆的 [SIGNENERGY §6](SIGNENERGY.md) 整片收据逐字节相等。对其余分片给出 $(\mathrm{mode},i,j,s,d)$，用下列命令，所有部分单独运行。mode 为 low 时合并上限为 512 块，mode 为 sign 时从 0 合并至多 1024 块。

~~~sh
mode=low
i=512
j=1024
s=10
d=3
file="$mode$i"_"$j"_"$s"_"$((s+1))"
for ((v=0; v<d; v++))
do
    bash code/shard.sh "$mode" "$i" "$j" "$s" "$d" "$v"
done
python3 -I -B -S code/shard.py .work "$mode" "$i" "$j" "$s" "$d" >".work/$file.csv"
cmp ".work/$file.csv" "code/receipts/$file.csv"
python3 -I -B -S code/fold.py check ".work/$file.csv"
~~~

第 10 片按本小节的 $d=3$ 示例运行。三部分分别为 50566944、0、58167917 颗，合计 108734861 颗。墙钟和 1846.01134 秒，CPU 1380.25176 秒，峰值 1530924 KiB。中间一组仍因 $3\mid q$ 的限制而为空。可直接核整数分片

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards low 512 1024 10 3 | cmp - code/receipts/low512_1024_10_11.csv
~~~

第 11 片用 $(\mathrm{low},512,1024,11,8)$ 八部分。185010764 颗，收据的 special 列合计 10557；墙钟和 3485.854 秒，CPU 2206.300 秒，峰值 1335172 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards low 512 1024 11 8 | cmp - code/receipts/low512_1024_11_12.csv
~~~

第 12 片用 $(\mathrm{low},512,1024,12,8)$ 八部分。187794570 颗，281 轮，5068672398 次约数访问，特殊项计数 8463。墙钟和 2782.559 秒，CPU 1893.028 秒，峰值 1084416 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards low 512 1024 12 8 | cmp - code/receipts/low512_1024_12_13.csv
~~~

第 13 片用 $(\mathrm{low},512,1024,13,8)$ 八部分。162262334 颗，279 轮，3974445294 次约数访问，特殊项计数 5945。墙钟和 2513.245 秒，CPU 1595.645 秒，峰值 902272 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards low 512 1024 13 8 | cmp - code/receipts/low512_1024_13_14.csv
~~~

第 14 片用 $(\mathrm{low},512,1024,14,8)$ 八部分。259683334 颗，525 轮，5769589011 次约数访问，特殊项计数 8197。墙钟和 3791.880 秒，CPU 2273.776 秒，峰值 789640 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards low 512 1024 14 8 | cmp - code/receipts/low512_1024_14_15.csv
~~~

第 15 片用 $(\mathrm{low},512,1024,15,8)$ 八部分。209721582 颗，508 轮，4277126810 次约数访问，特殊项计数 5921。墙钟和 4441.615 秒，CPU 2006.320 秒，峰值 653316 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards low 512 1024 15 8 | cmp - code/receipts/low512_1024_15_16.csv
~~~

## 5. 至 $2^{41}$ 的全前缀价格（P-GRH-127 续）

沿用 §3 的全部假设和付款，$n\ge41$，(336) 取 $2^{41}<p\le2^n$，仍须对所有有限截断成立。[FOLD §3](FOLD.md) 的全计数为 40157995052。$.2$ 是原门槛。第 0、1 片按 §4 的全 1024 块选型表。第 2 至 7 片先用全 512 块的核，再加 512 至 1023 块的整片范数。第 8 至 15 片用前 256、接 256 和后 512 三批。第 16 片起沿用各次 FOLD 的分批，前 256 块用原值。片内范数相加，片间取平方和。额外的 GRH 删除只用 §3 的原参数和域，改变前缀端点本身不使用零点假设。

下表基础版取 (550a)，另两列先以 [TOPPAIR §5](TOPPAIR.md) 代替首两片。末列还依 [SIGNENERGY §§5–6](SIGNENERGY.md) 在第 2 片选取整批 1024 块与 512 块分批所给价格之小，在第 3 片加入 512 块的符号表。各次分批用同一实际历史，比较的是对同一片的各个充分上界，与 (550a) 合并时只取一个。

|parity|基础平方上界|基础 $t_c$|重算首两片 $t_c$|含符号表平方上界|含符号表 $t_c$|加余项后上界|
|---|---:|---:|---:|---:|---:|---:|
|00|.000264964188089|.18093638|.18093638|.000240867630145|.18163115|.199999992838977|
|01|.000985508147871|.16647903|.16647905|.000946282506653|.16709498|.199999994445598|
|10|.001715565806571|.15663275|.15663317|.001643702242418|.15749725|.199999994992671|
|11|.001373953620600|.16091864|.16091898|.001312574970706|.16174144|.199999990941321|

~~~sh
python3 -I -B -S code/front.py price 1024 8 | cmp - code/receipts/front1024_8.txt
python3 -I -B -S code/frontbands.py 1024 8 | cmp - code/receipts/frontbands1024_8.txt
python3 -I -B -S code/topsel.py 1024 bands | cmp - code/receipts/topsel_1024_bands.txt
python3 -I -B -S code/polarprice.py 1024 4 3 sign | cmp - code/receipts/signprice_1024_4_3.txt
~~~

这些数字只用于 (12)。对原 (9) 的另行计算见 [BRIDGE §11](BRIDGE.md)。

### 5.1 合并第 3 片的 1024 块历史

按前节的同一 (550a) 和 SIGNENERGY §6，再合并第 3 片。以 $d=5,\ v=0,\ldots,4$，分组条件是 $\lfloor q/2\rfloor\bmod d=v$，故 $v=2$ 在本片必空。所有要求按序重放，各自输出固定表。共 20792128 颗，1953021859 次约数访问，16963458256504 个同轮有序对。各部分墙钟和 1643.6757 秒，CPU 和 1081.93625 秒，峰值 3119964 KiB。分开取平方只因为不同 top 正交。

|parity|前缀平方上界|$t_c$|加余项后上界|
|---|---:|---:|---:|
|00|.000239311968637|.18167699|.199999999229123|
|01|.000931645776157|.16732792|.199999990816140|
|10|.001612882526278|.15787362|.199999995493684|
|11|.001288205055640|.16207327|.199999998612430|

~~~sh
for v in 0 1 2 3 4; do bash code/shard.sh sign 0 1024 3 5 "$v"; done
python3 -I -B -S code/shard.py .work sign 0 1024 3 5 | cmp - code/receipts/sign0_1024_3_4.csv
python3 -I -B -S code/front.py fused code/receipts/sign0_1024_3_4.csv
python3 -I -B -S code/polarprice.py 1024 4 4 sign | cmp - code/receipts/signprice_1024_4_4.txt
~~~

### 5.2 合并第 4 片的 1024 块历史

再加 $251\le q\le397$ 的完整分片，$d=8,\ v=0,\ldots,7$。共 34819356 颗，2456491432 次约数访问，48971545571912 个同轮有序对。墙钟和 2562.346 秒，CPU 和 1462.3715 秒，峰值 3573928 KiB。同一 (550a) 下充分阈值为

|parity|前缀平方上界|$t_c$|加余项后上界|
|---|---:|---:|---:|
|00|.000234926515999|.18180686|.199999990193755|
|01|.000914275207139|.16760665|.199999998261572|
|10|.001580884088865|.15826810|.199999997910436|
|11|.001262629711218|.16242477|.199999992414366|

~~~sh
for v in 0 1 2 3 4 5 6 7; do bash code/shard.sh sign 0 1024 4 8 "$v"; done
python3 -I -B -S code/shard.py .work sign 0 1024 4 8 | cmp - code/receipts/sign0_1024_4_5.csv
python3 -I -B -S code/front.py fused code/receipts/sign0_1024_4_5.csv
python3 -I -B -S code/polarprice.py 1024 4 5 sign | cmp - code/receipts/signprice_1024_4_5.txt
~~~

## 6. 至 $3\cdot 2^{40}$ 的完整前缀（P-GRH-127 续）

取整数 $n\ge42$，在 $3\cdot 2^{40}<p\le2^n$ 按原 (336) 检验。各 $n$ 取同一前缀上界。全部 59356747400 颗由 [FOLD §3.3](FOLD.md) 对账。重算第 0、1 片的 selector，把新 512 块在第 2 至 10 片的各片投影范数加到 §5 当片的旧范数上。更高片按批加到相应旧范数上。再按 (550a) 付款。下表 $t_c$ 逐类下取到 $10^{-8}$，最后一列是 (12) 中加入该 $t_c$ 后的同一上界。没有修改 GRH 付款、常数或假设。

|parity|基础平方上界|可取 $t_c$|加余项后上界|
|---|---:|---:|---:|
|00|.000395756411633|.17748118|.199999997128747|
|01|.001246269756155|.16260423|.199999991754528|
|10|.002059168445348|.15268678|.199999998396190|
|11|.001674851870127|.15707939|.199999993294202|

~~~sh
python3 -I -B -S code/front.py price 1536 8 | cmp - code/receipts/front1536_8.txt
python3 -I -B -S code/frontbands.py 1536 8 | cmp - code/receipts/frontbands1536_8.txt
~~~

端点变大并不要求用这版，尤其当跨段范数的三角不等式损失较大时。把 $2^{41}$ 版的额度直接接到 $3\cdot 2^{40}$ 后不可取。

### 6.1 至 1536 块的小轮重算和符号表

对 §6 的同一原价用 TOPPAIR §5 的加强。以全部 71303 颗小轮标签为输入及同一选型。两半的 CPU 分别为 .931、402.324 秒，墙钟 2.329、955.224 秒，含每次读入。另用 §5.2 前段的符号表，在第 2、3 片对前 512 和前 1024 块均试，第 4 片只试前 1024 块。每次都计足高于该端点的各批范数之和，其他片同 §6。

|parity|平方上界|可取 $t_c$|加余项后上界|
|---|---:|---:|---:|
|00|.000365366452417|.17821244|.199999998034953|
|01|.001173146413905|.16363387|.199999998274741|
|10|.001920482576141|.15422177|.199999990672571|
|11|.001560271789457|.15848191|.199999998646840|

~~~sh
bash code/topsel.sh 1536 3 13
bash code/topsel.sh 1536 17 31
for k in 3_13 17_31
do
    cmp ".work/topsel_1536_$k.csv" "code/receipts/topsel_1536_$k.csv"
done
for mode in check price bands
do
    python3 -I -B -S code/topsel.py 1536 "$mode" | cmp - "code/receipts/topsel_1536_$mode.txt"
done
python3 -I -B -S code/polarprice.py 1536 4 5 sign | cmp - code/receipts/signprice_1536_4_5.txt
~~~

### 6.2 两个完整前缀合并第 5 片

继续 §6.1 的 (550a) 及 §§3、5 的所有假设，增加 $401\le q<601$ 的完整 1024 块符号表。8 个部分合计 56112922 颗，3256964366 次约数访问，101865764632814 个同轮有序对。墙钟和 6151.792 秒，CPU 和 2682.8637 秒，最大 3759272 KiB。1536 块时另加其余 512 块在这片的整个范数。下表所有行均以 (336) 后缀从同一端点开始为条件，额外参数和 GRH 使用仍如 §3.2。

|块数|parity|前缀平方上界|可取 $t_c$|加余项后上界|
|---:|---|---:|---:|---:|
|1024|00|.000233381367971|.18185287|.199999999502594|
|1024|01|.000901877935737|.16780711|.199999994164192|
|1024|10|.001557895624513|.15855390|.199999998576586|
|1024|11|.001244642796139|.16267404|.199999992859370|
|1536|00|.000363800448272|.17825083|.199999994703495|
|1536|01|.001160158059637|.16381994|.199999996754612|
|1536|10|.001896331171363|.15449454|.199999991074567|
|1536|11|.001541369774655|.15871801|.199999993111912|

~~~sh
for v in 0 1 2 3 4 5 6 7; do bash code/shard.sh sign 0 1024 5 8 "$v"; done
python3 -I -B -S code/shard.py .work sign 0 1024 5 8 | cmp - code/receipts/sign0_1024_5_6.csv
python3 -I -B -S code/front.py fused code/receipts/sign0_1024_5_6.csv
for n in 1024 1536
do
    python3 -I -B -S code/polarprice.py "$n" 4 6 sign | cmp - "code/receipts/signprice_${n}_4_6.txt"
done
~~~

### 6.3 合并第 6 片

在 §6.1 的 (550a) 及 §§3、5 的全部条件下，前 1024 块用符号表继续至 $601\le q<751$。此片 47269613 颗，2409267774 次访问，97194683688949 个同轮有序对，8 个分片墙钟和 4318.933 秒，CPU 和 2139.360 秒，峰值 3824684 KiB。1536 块时另加最后 512 块的相应范数。每行仍以同端点后的 (336) 为条件，GRH 使用同 §3.2。

|块数|parity|前缀平方上界|可取 $t_c$|加余项后上界|
|---:|---|---:|---:|---:|
|1024|00|.000232609353890|.18187590|.199999998461743|
|1024|01|.000895154399892|.16791638|.199999997175383|
|1024|10|.001545926088675|.15870352|.199999999841489|
|1024|11|.001235241593468|.16280502|.199999997169620|
|1536|00|.000363017881417|.17827004|.199999991561337|
|1536|01|.001153084215124|.16392170|.199999997030419|
|1536|10|.001883707844710|.15463779|.199999998275238|
|1536|11|.001531451397478|.15884246|.199999991897758|

~~~sh
for v in 0 1 2 3 4 5 6 7; do bash code/shard.sh sign 0 1024 6 8 "$v"; done
python3 -I -B -S code/shard.py .work sign 0 1024 6 8 | cmp - code/receipts/sign0_1024_6_7.csv
python3 -I -B -S code/front.py fused code/receipts/sign0_1024_6_7.csv
for n in 1024 1536
do
    python3 -I -B -S code/polarprice.py "$n" 4 7 sign | cmp - "code/receipts/signprice_${n}_4_7.txt"
done
~~~

### 6.4 合并第 7 片

在 §6.1 的 (550a) 及 §§3、5 的全部条件下，前 1024 块用符号表继续至 $751\le q<1001$。此片 78674875 颗，3604420633 次访问，171977769811117 个同轮有序对，8 个分片墙钟和 5744.405 秒，CPU 和 3022.251 秒，峰值 3725616 KiB。1536 块时另加最后 512 块的相应范数。每行仍以同端点后的 (336) 为条件，GRH 使用同 §3.2。

|块数|parity|前缀平方上界|可取 $t_c$|加余项后上界|
|---:|---|---:|---:|---:|
|1024|00|.000231997006101|.18189419|.199999998088592|
|1024|01|.000887729366199|.16803750|.199999996320095|
|1024|10|.001532903425335|.15886694|.199999997557247|
|1024|11|.001225007878990|.16294814|.199999996532657|
|1536|00|.000362397564138|.17828529|.199999998980012|
|1536|01|.001145246909496|.16403479|.199999995091611|
|1536|10|.001869933131031|.15479463|.199999996050193|
|1536|11|.001520622076654|.15897879|.199999994482132|

~~~sh
for v in 0 1 2 3 4 5 6 7; do bash code/shard.sh sign 0 1024 7 8 "$v"; done
python3 -I -B -S code/shard.py .work sign 0 1024 7 8 | cmp - code/receipts/sign0_1024_7_8.csv
python3 -I -B -S code/front.py fused code/receipts/sign0_1024_7_8.csv
for n in 1024 1536
do
    python3 -I -B -S code/polarprice.py "$n" 4 8 sign | cmp - "code/receipts/signprice_${n}_4_8.txt"
done
~~~
