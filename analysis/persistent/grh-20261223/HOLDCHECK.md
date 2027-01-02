# 对 (1532)、(1595) 的预留区间核算

## 1. 所核的量（P-GRH-84 续，FINITE COMPUTATION）

选取 (1594) 的 $128$ 及 $G=4$ 以前只使用了到 $2^{39}$ 的逐档表。更高区间已有的 (12) 前缀价格不充当人数表。本篇单独筛 $p$，按 (1593) 合计。新数据只检验截断后的量，不认证 $J\ge226$ 处的假设。

每块 $i$ 对应 $2^{31}i<p<2^{31}(i+1)$ 的全部 $p\equiv3\bmod4$ 素数，$128\le i<4096$。记 $j=31+\lfloor\lg i\rfloor,\ X=2^j,\ M=(p-1)/2,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ D=[h,g],\ n=(h,g)$，用 $d=\lfloor\lg D\rfloor,\ f=\lfloor\lg n\rfloor,\ C=M/D,\ P=M^2/(hg)$。只保留以下两个集合的并集，每个 $(d,f)$ 格单独合计：
$$
        \mathcal B=\{3(d+f)<5j\},\qquad\mathcal L=\{10^4P^2>M\}.
$$
含义从左到右依次为并集、$\mathcal B$、$P^3>M$、$P^3>X$、$C^6>X$、$\mathcal L$、$\{C^6>X\}\cup\mathcal L$ 的人数，以及在 $P^3>X$ 时的 $C^2$、$P^{3/5}$、$\max\{C^2,P^{3/5}\}$ 三个和。$P^3>M$ 等价于 $(hg)^3<M^5$，故属于 $\mathcal B$。第三至五列没有遗漏。

最后两和的分数幂用以下**逐项上界**。取最小的非负整数 $e$ 使 $P<2^{20+5e}$，$u=\lceil P/2^{5e}\rceil$，以 $2^{3e}\lceil u^{3/5}\rceil$ 代 $P^{3/5}$。后一个上整可由 $a^5<u^3$ 的最大非负整数 $a$ 加 1 得到，$a<4096$。$P<2^{84}$，每颗上界不超过 $2^{84}$，每批即使逐个整数计也少于 $2^{38}$ 项，总和不溢出 unsigned 128 位。大次幂比较在超过足够小的阈值时先用短路判定。

## 2. 为什么可以提前停止算阶

按 $p=4a+3,\ M=2a+1$ 筛 $p$ 至区间上端平方根，也给每颗 $p$ 的 $M$ 筛至相应平方根，最后至多余一个素因子。所有不同奇素因子按降序走，至多 11 个，因为前 12 个奇素数的积为 152125131763605。对 $\ell^s\Vert M$，由两阶都整除 $M$，
$$
      9^{M/\ell}\ne1\bmod p\iff \ell^s\mid h,\qquad
     25^{M/\ell}\ne1\bmod p\iff \ell^s\mid g .
$$
已证实的素数幂分别相乘，再乘两结果，积 $A$ 整除 $hg=Dn$。首次有 $A\ge2^t,\ t=\lceil5j/3\rceil+1$ 即可排除。确有 $2^{d+f+2}>Dn\ge2^t$，故 $d+f\ge t-1$；又 $P<2^{2j-t}$，$j=38,39,40,41,42$ 的上界分别为 $2048,4096,4096,8192,8192$，各自满足 $10^4(2^{2j-t})^2<2^{j-1}\le M$。不能排除的每颗都按 [BRIDGE](BRIDGE.md) 同一算法从 $M$ 逐素因子剥离重算两个实际阶。

向量分支以 $R=2^{52}$，数 $x$ 表示其乘 $R^{-1}\bmod p$。平方时令 $k=(x^2p^{-1}\bmod R)$，返回
$$
            p+\lfloor x^2/R\rfloor-\lfloor kp/R\rfloor
            =p+(x^2-kp)/R .
$$
低位相同，故等号精确。输入 $0\le x<10p<R$，$100p<R$，返回值在 $(0,2p)$。从 $R\bmod p$ 起，按指数的二进制位从高向低平方并视该位乘以 3 或 5，再平方一次即为 9 或 25 的相应幂。返回值对 1 的判定只需比较 $R\bmod p$ 和它加 $p$ 两种。没有 IFMA 时按 64 位标量分支计算。每条入选记录还检查 $A\mid hg$。

## 3. 独立小窗

每个指定块仅在本节取自下端起 $2^{22}$ 个连续整数。在 C++ sample 分支中对全部幂判断逐次与标量比较，对每颗提前停止者另完整计算两阶和排除条件，并重做全体的逐格统计。Python 独立按全整数筛素数和 $M$，以普通模幂计算每颗两阶，在每 601 颗中的首颗用基线 fibrekit 复核。三路核对每次停止的人数和每个非空格的全部十项。数据见 [holdsample.txt](code/receipts/holdsample.txt)。

|块|素数|其中 fibrekit 复核|未提前排除|非空格|保留人数|
|---:|---:|---:|---:|---:|---:|
|128|79661|133|1737|38|316|
|256|77639|130|917|32|161|
|512|75495|126|912|33|184|
|1024|73964|124|928|36|179|
|2048|72414|121|633|31|96|
|4095|70519|118|260|20|36|

共 449692 颗，另核 752 颗。三路一致。重放在本目录，需要 g++ 和 Python 3 标准库，第二个编译命令适用于 x86-64。

~~~sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -march=native code/holdout.cpp -o .work/holds1
g++ -O3 -std=c++17 -mno-avx512ifma code/holdout.cpp -o .work/holds2
for i in 128 256 512 1024 2048 4095; do
  j=$((i+1))
  for e in .work/holds1 .work/holds2; do
    "$e" "$i" "$j" sample | cmp - "code/receipts/holdout_$i""_$j""_sample.txt"
  done
done
python3 -I -B -S code/holdcheck.py samples | cmp - code/receipts/holdsample.txt
~~~

## 4. 同时记录无穷段收费的缩小检验

### 4.1 价格和误差

每颗按 [BARE (1609)](BARE.md) 的第二和，**仅在本次测量**把远端的 $p$ 区间换成各个小窗 $(2^j,2^{j+1}]$，仍要求 $p>10^7$。称参与 $P^3>M$ 的这一份为 $R_j^{\rm test}$。另对 $\mathcal B,\ P^3>X,\ \{C^6>X\}\cup\mathcal L$ 给同一非负函数求和，作定义差别的对照。没有用 $j<256$ 的测量值去证明 (1610)。

用 [holdcharge.hpp](code/holdcharge.hpp) 与保存的最大素因子 $q$ 先求 $\kappa_q I(r)=a/b$。所有 $\ell\mid r$ 只乘一次。在
$$
     5\,\frac a{bD}\max\bigl(1,2.1(D/n^2)^{1/3}\bigr)
$$
中若 $2688^3D>1280^3 n^2$，记 $v$ 为满足 $v^3 n^2\ge2688^3D$ 的最小整数，以 $(v-1)/1280,\ v/1280$ 作最大值的两界。否则两界都取 1。逐项在 $2^{-64}$ 格上外取整。$n,D<2^{42}$，比较两支时右端小于 $2^{115}$。若需求根，对 $\lfloor(2688^3D-1)/n^2\rfloor$ 作立方下根再加 1，$v\le 2^{26}$。$\kappa$ 与 $I$ 合计至多 10 个小素数因子和总共 11 个因子，$a\le2^{22}, b\le59049$。最大中间乘积 $5\cdot2^{64}a v\le 5\cdot2^{112}$。每颗价格不超过 $5\cdot 2^{11}\cdot 2.1$，每批少于 $2^{39}$ 项，$2^{64}$ 倍的和用 unsigned 128 位足够。

收据每行依次为 $j$、集合号（0 为 $\mathcal B$，1 为 $P^3>M$，2 为 $P^3>X$，3 为 $\{C^6>X\}\cup\mathcal L$）、人数、第二支严格胜出的人数、下端和、上端和。六个样本逐颗用 Python 从 $h,g$ 和 $M$ 的素因子求价，不读 C++ 给的 $q$。按原分数先三次方后比较，外层用倍增及二分找上格，24 份整数合计逐字一致。

### 4.2 已有表的对照

从 [BRIDGE](BRIDGE.md) 的两种格式读取 256 块，共 10575634156 颗。分别与 [ORDSCALE §5](ORDSCALE.md) 的逐档人数及 [PLAINPOWER §4](PLAINPOWER.md) 的 $P^3>X$ 人数核对，逐窗的 $\{C^6>X\}\cup\mathcal L$ 也与 ordbins 的三类之和相等。详表见 [fees0.txt](code/receipts/fees0.txt)。给定区间两端均向外取整。

|$j$|$P^3>M$ 颗数|其中第二支|$R_j^{\rm test}$|$2^{j/6}R_j^{\rm test}$|
|---:|---:|---:|---|---|
|24|5651|739|[.036109188868,.036110302629]|[.57774702,.57776485]|
|30|91902|5708|[.016549050231,.016549269466]|[.52956960,.52957663]|
|34|595293|21879|[.010111159189,.010111222449]|[.51361487,.51361809]|
|35|945962|30939|[.008972192936,.008972241244]|[.51157217,.51157493]|
|36|1513893|43885|[.007994136563,.007994171422]|[.51162474,.51162698]|
|37|2416226|60841|[.007108263076,.007108288447]|[.51064035,.51064218]|
|38|3855425|86765|[.006293895797,.006293915088]|[.50750795,.50750952]|

这些价格以单颗上界计算，包含一般的整数放大，不是 (W5) 的增量。$j=38$ 的 $\mathcal B$ 全收费用至多 $.012363767424$，接近相同窗只收 $P^3>M$ 的两倍，故实测时分列。

~~~sh
set -euo pipefail
for i in 128 256 512 1024 2048 4095; do
  j=$((i+1))
  bash code/holdprice.sh "$i" "$j" sample
  n="holdprice_$i""_$j""_sample"
  cmp ".work/$n.fees" "code/receipts/$n.fees"
  cmp ".work/$n.txt" "code/receipts/holdout_$i""_$j""_sample.txt"
done
python3 -I -B -S code/holdcheck.py pricing | cmp - code/receipts/holdpricing.txt
for a in 0 32; do
  b=32
  if ((a==32)); then b=256; fi
  bash code/oldprice.sh "$a" "$b"
  n="oldprice_$a""_$b"
  cmp ".work/$n.fees" "code/receipts/$n.fees"
done
python3 -I -B -S code/feeaudit.py 0 | cmp - code/receipts/fees0.txt
~~~

旧表需要 libzstd 和 BRIDGE 的本地原始块。feeaudit 的整数复核只需已提交的收据与 Python 3 标准库。

## 5. 两个完整窗口，含首个未参与选参的窗口

按 §2 的提前停止法另筛 $2^{38}<p\le2^{40}$ 的 15168416458 颗，149803566 颗走到完整求阶。第一窗与旧 ordbins 按全部 286 个非空格比较 $\mathcal B,\{C^6>X\},\mathcal L$ 和后二者并集的人数，另核整窗 $P^3>X$ 的人数及其 $C^2$ 和。第二窗逐块与 FOLD 的 256 个素数总数相同。在这两窗合计从 [FRONT §6](FRONT.md) 另取已逐阶验证的 16204 颗 $q\le31$ 记录，按 §1 规则入账的 865 颗在 139 格，每格十项都小于等于所算全集的对应项。子集比较只保证兼容。沿用看此表之前选的 $G=4$。

|$j$|全部|$\mathcal B$|$P^3>M$|$P^3>X$|$C^6>X$|$\mathcal L$|
|---:|---:|---:|---:|---:|---:|---:|
|38|5142817901|12359637|3855425|3540927|245411|4863380|
|39|10025598557|14006476|6161469|5624058|378543|7032305|

$j=39$ 的 $|\mathcal B\cup\mathcal L|=14007106$，比 $|\mathcal B|$ 多 630。不能只取第一种筛选。两窗的 $P^3>X$ 上 $\sum\max(C^2,P^{3/5})/X$ 依次至多 .07563580 与 .10507691。后一窗仅由两个阶的档下端给 [JOINTCASH §4](JOINTCASH.md) 的 $X^{5/32}S_j,\ X^{1/6}S_j$ 的上界 .438167485、.580675607。

按 (1593)–(1595) 对每个整数 $23\le J\le39$，取 $p>\max(10^7,2^J)$ 至 $2^{40}$、$3(d+f)<5j$。合计人数最多 43289786。全部逐档人数除以 $V_z(J)$ 的最大值在 $J=38,z=15$，落在 $(3.74816983,3.74816984]$。这两颗分别落在 $(d,f)=(37,0),(36,0)$，各一颗。只取 $J=39$ 时最大比在 $z=15$，至多 2.65073522。由 [ordscale.py](code/ordscale.py) 的 volume 以 $2^{-80}$ 格外取开方与开五次方，遍历用分母下端，胜出的一项用分母上端确认下界。这里未减 $U_z$。首窗上端旧对照在 [hold256.txt](code/receipts/hold256.txt)，延长的数见 [hold512_3072.txt](code/receipts/hold512_3072.txt)。计算没有检查 $p>2^{40}$ 的人数，也没有断言 (1595) 对任何正式起点成立。

重放用前文小窗核过的程序。每次 64 个块。第一轮 128、256、320、384 开头用 holdout，其余两批用 holdprice，其输出的计数部分相同格式。wall 3110.05 至 3374.74 秒，CPU 856.855 至 915.007 秒，峰值不超过 10528 KiB。原始文件按 FRONT §6.9 重建。带 3072 参数的一项另需上述小 top 行表，其余 Python 重放只需已提交收据。

~~~sh
set -euo pipefail
for i in 128 192 256 320 384 448; do
  j=$((i+64))
  prog=holdout
  if ((i==192 || i==448)); then prog=holdprice; fi
  bash "code/$prog.sh" "$i" "$j" run
  p="${prog}_${i}_${j}_run"
  cmp ".work/$p.txt" "code/receipts/holdout_${i}_${j}_run.txt"
  if [[ $prog == holdprice ]]; then cmp ".work/$p.fees" "code/receipts/$p.fees"; fi
done
python3 -I -B -S code/holdcheck.py check 128 512 3072 | cmp - code/receipts/hold512_3072.txt
python3 -I -B -S code/holdcheck.py check 128 256 0 | cmp - code/receipts/hold256.txt
for n in 256 512; do python3 -I -B -S code/jointcash.py "$n" | cmp - "code/receipts/jointcash$n.txt"; done
~~~

## 6. 用原阶重算现金权与分裂权

在 §5 的独立筛上增加 [SPLITROWS §1](SPLITROWS.md) 和 [FIRSTCAP §5](FIRSTCAP.md) 的逐行量。重算 $j=38,39$ 的六批全部与 §5 计数逐字节相等，两批原有 fees 也逐字节相等。对 $j=38$ 另与全阶表按整窗对照所有 rows、cash、fees。第一轮 wall 3476.55–3692.09 秒，CPU 905.838–963.767 秒。下表各端点均**只取上界**，$T_j$ 是分裂权，末四列依 FIRSTCAP 的两个筛选各算各的集合，不扣交叠。$R_j$ 是 fees 中按 (1609) 稀有条件实测的一次费用，详见 §4.1 的定义。所有标准门槛均从远大于这些窗的位置开始，此处只作量级检查。

|$j$|$R_j$|$T_j/X^{5/6}$|$\sum C/X^{5/6}$|$\sum\sqrt P/X^{11/12}$|$X^{1/6}\sum 1/D$|$X^{1/12}\sum 1/\sqrt{hg}$|
|---:|---:|---:|---:|---:|---:|---:|
|38|.006293915088|.253423419|.011484799|.024632864|.015946489|.034454026|
|39|.005620129105|.251071727|.011241698|.022387933|.015600453|.031322263|

重放以 512 为例。各个 64 块可分开运行。末三项仅依赖小收据。

~~~sh
set -euo pipefail
for ((i=128;i<512;i+=64));do
  j=$((i+64))
  bash code/rowsrun.sh "$i" "$j" run
  t="_${i}_${j}_run"
  cmp ".work/rowsrun$t.txt" "code/receipts/holdout$t.txt"
  cmp ".work/rowsrun$t.fees" "code/receipts/holdprice$t.fees"
  for s in rows cash;do
    f="rowsrun$t.fees.$s"
    cmp ".work/$f" "code/receipts/$f"
  done
done
for n in 256 512;do
  python3 -I -B -S code/feeaudit.py "$n" | cmp - "code/receipts/fees$n.txt"
  python3 -I -B -S code/firsttest.py "$n" 1 | cmp - "code/receipts/firsttest${n}_1.txt"
  python3 -I -B -S code/rowaudit.py "$n" | cmp - "code/receipts/rowaudit$n.txt"
done
~~~

### 6.1 继续到 $2^{41}$（P-GRH-84 续，FINITE COMPUTATION）

$j=40$ 的八批共 19556762339 颗，独立于 fold 从头筛选。$\mathcal B\cup\mathcal L$ 与 $\mathcal B$ 同为 27328626 颗，稀有条件有 9839200 颗，active 8993117 颗。$C^6>X$ 有 574040 颗，high 和两者并集均 10168983 颗。$P^3>X$ 上 $\sum\max(C^2,P^{3/5})/X\le.08885897$。§6 的六列按同一顺序为
$$
   .004985627241,\quad .249032830,\quad .010801230,\quad
   .020309048,\quad .015011280,\quad .028408410 .
$$
其中 $R_{40}^{\rm test}\ge .004985616945$，按 (1609) 试算的第 40 窗一次价夹在相对宽度 $2.1\cdot10^{-6}$ 内。分裂权涉及 20140155 个分母项。逐档 (1593)–(1595) 对照从最早处到 $2^{41}$ 合计 70618412 颗，最大比仍在 $J=38,z=15$，至多 3.74816984。对新增窗单独取 $J=40$，最大比在 $z=33$，至多 1.06528253。仍是较小窗替值，不能推得原无穷段的条件。

~~~sh
set -euo pipefail
for ((i=512;i<1024;i+=64));do
  j=$((i+64))
  bash code/rowsrun.sh "$i" "$j" run
  t="_${i}_${j}_run"
  cmp ".work/rowsrun$t.txt" "code/receipts/holdout$t.txt"
  cmp ".work/rowsrun$t.fees" "code/receipts/holdprice$t.fees"
  for s in rows cash;do
    f="rowsrun$t.fees.$s"
    cmp ".work/$f" "code/receipts/$f"
  done
done
python3 -I -B -S code/holdcheck.py check 128 1024 3072 | cmp - code/receipts/hold1024_3072.txt
python3 -I -B -S code/feeaudit.py 1024 | cmp - code/receipts/fees1024.txt
python3 -I -B -S code/firsttest.py 1024 1 | cmp - code/receipts/firsttest1024_1.txt
python3 -I -B -S code/rowaudit.py 1024 | cmp - code/receipts/rowaudit1024.txt
python3 -I -B -S code/jointcash.py 1024 | cmp - code/receipts/jointcash1024.txt
~~~

每批最后一块的时间记录分别在 3349.22–3813.02 秒、CPU 942.964–1025.52 秒之间，最大峰值 10276 KiB。完整 128–1024 另验 768 个块的 fold 计数和 784 个非空格。

### 6.2 继续到 $2^{42}$（P-GRH-84 续，FINITE COMPUTATION）

$j=41$ 的 16 批共 38172244080 颗。$\mathcal B\cup\mathcal L$ 与 $\mathcal B$ 同为 53349839 颗。稀有条件有 15740211 颗，active 14377575 颗。$C^6>X$ 的 895362 颗与 high 的 14706591 颗合并为 14725733 颗，不能照前几窗假定前者都在后者中。$P^3>X$ 上 $\sum\max(C^2,P^{3/5})/X\le.08278131$。沿用 §6 的列序，各上界为
$$
  .004433515246,\quad .246921232,\quad .010572449,\quad
  .018454014,\quad .014677002,\quad .025806145 .
$$
又 $R_{41}^{\rm test}\ge .004433507667$，相对区间宽度小于 $1.71\cdot10^{-6}$，分裂权用 32238811 个分母项。对合计 123968251 颗，按 (1593)–(1595) 作逐档替值，最大比仍在 $J=38,z=15$，第 41 窗单独取 $J=41$ 时最大比在 $z=34$，至多 1.07543599。按 JOINTCASH 的两种幂分别缩放，第 41 窗两个上界为 .518148796、.696657613。后一列比之前的窗都大，此处仍不作统一外推。在 128–2048 的独立筛区间中核 1792 个块的 fold 和 1078 个非空格，合计 72897422877 颗。

~~~sh
set -euo pipefail
for ((i=1024;i<2048;i+=64));do
  j=$((i+64))
  bash code/rowsrun.sh "$i" "$j" run
  t="_${i}_${j}_run"
  cmp ".work/rowsrun$t.txt" "code/receipts/holdout$t.txt"
  cmp ".work/rowsrun$t.fees" "code/receipts/holdprice$t.fees"
  for s in rows cash;do
    f="rowsrun$t.fees.$s"
    cmp ".work/$f" "code/receipts/$f"
  done
done
python3 -I -B -S code/holdcheck.py check 128 2048 3072 | cmp - code/receipts/hold2048_3072.txt
python3 -I -B -S code/feeaudit.py 2048 | cmp - code/receipts/fees2048.txt
python3 -I -B -S code/firsttest.py 2048 1 | cmp - code/receipts/firsttest2048_1.txt
python3 -I -B -S code/rowaudit.py 2048 | cmp - code/receipts/rowaudit2048.txt
python3 -I -B -S code/jointcash.py 2048 | cmp - code/receipts/jointcash2048.txt
~~~

每批为独立调用。回放附加对角价时，正在重放的两批另行计时。其余 14 批当下保存的末块 wall 3394.31–3878.8 秒，CPU 984.311–1074.61 秒，最大峰值 10484 KiB。

### 6.3 第 42 窗的前半（P-GRH-84 续，FINITE COMPUTATION）

在 $2^{42}<p\le 3\cdot2^{41}$ 共 37490021918 颗惰性素数。按本篇原来的检验，box 有 34627693 颗，rare 有 13254391 颗，active 有 11537212 颗。$C^6>X$ 和 high 依次为 698057 和 11477062 颗，并集 11490495 颗。此处 **$X=2^{42}$ 固定**。半窗的原数只用来复算对角价，完整窗才能进入本篇逐窗归一化比较。与 [FOLD](FOLD.md) 的块数比对从第 256 块起，至这里共 2816 块。另对 [FRONT](FRONT.md) 的 selplus_3584 低 top 表核 2159 颗在全部 336 个非空格中的逐项上界。

~~~sh
set -euo pipefail
for ((i=2048;i<3072;i+=64));do
  j=$((i+64))
  bash code/rowsrun.sh "$i" "$j" run
  t="_${i}_${j}_run"
  cmp ".work/rowsrun$t.txt" "code/receipts/holdout$t.txt"
  cmp ".work/rowsrun$t.fees" "code/receipts/holdprice$t.fees"
  for s in rows cash extra;do
    f="rowsrun$t.fees.$s"
    cmp ".work/$f" "code/receipts/$f"
  done
done
python3 -I -B -S code/holdcheck.py check 128 3072 3584 | cmp - code/receipts/hold3072_3584.txt
~~~

16 批独立调用，末块计时 CPU 1021.72–1107.45 秒，wall 3388.09–4071.75 秒，峰值不超过 11892 KiB。

### 6.4 第 42 窗的前三段（P-GRH-84 续，FINITE COMPUTATION）

保持 $X=2^{42}$，从 $2^{42}$ 至 $7\cdot2^{40}$ 共 56064958063 颗。box、rare、active 分别为 45885444、19324967、17247642 颗，$C^6>X$ 和 high 分别 1043008、16521779 颗，并集 16567152 颗。与前缀核对到 3328 块。低 top 表含 2245 颗在 348 个格中。上端仍不完整，hold3584_3584.txt 末行仅是部分窗的读数。八批的末块计时 CPU 1097.76–1226.65 秒，wall 3949.09–4456.55 秒，峰值至多 83896 KiB。本次同一计算中另写出了后续使用的分裂命中记录，所以内存高于 §6.3。

重放 §6.3，循环从 3072 至 3584（仍步长 64），其中每批的五个文件可从 rowsrun.sh 重放，也可用下式同时生成 CENSUS 的输入。用其他脚本已经生成的记录时，保持原名即可。对角部分独立重算 3072–4096 块，以包含本小节的全部位置。结合 [RANGESQUARE §5](RANGESQUARE.md) 的前文输入，核对 $2^{41}$ 之后 94237202143 颗的 2000 组和 738 个峰值。100 个可与独立对角程序对照的格中共有 39850 颗 $\Gamma>1$，取整合计差 19805 个 $2^{-64}$ 单位。

~~~sh
set -euo pipefail
for ((i=3072;i<3584;i+=64)); do
  j=$((i+64))
  bash code/census.sh "$i" "$j" run
  sha256sum --quiet -c ".work/rowsrun_${i}_${j}_run.census"
done
python3 -I -B -S code/holdcheck.py check 128 3584 3584 | cmp - code/receipts/hold3584_3584.txt
bash code/diagcheck.sh 3072 4096 0 8
cmp .work/diagcheck_3072_4096_0_8.txt code/receipts/diagcheck_3072_4096_0_8.txt
python3 -I -B -S code/rowextra.py 3584 | cmp - code/receipts/extra3584.txt
~~~

### 6.5 第 42 窗收齐（P-GRH-84 续，FINITE COMPUTATION）

区间 $2^{42}<p<2^{43}$ 的 74550310560 颗惰性素数按 §1 和前文各列合计如下。每颗 $p$ 都在筛的范围中，已足以排除的无需再分解全阶。

|box|rare|active|$C^6>X$|high|后两者的并|分裂权的分母项数|
|---:|---:|---:|---:|---:|---:|---:|
|55218847|25121358|22927854|1386264|21237392|21326910|51452483|

$R_{42}^{\rm test}$ 在 $[.003939325253,.003939330907]$。按 $2^{42/6}$ 归一化后夹在 $.50423363$ 与 $.50423436$ 之间。按 (1595) 原来的分档检查，$J=42$ 只看该窗，最大比在 $z=34$，上界 $1.04288991$。此窗 (1635) 的两笔未含右侧常数的左边除以各自 $X$ 的幂为 $.010323809$ 至 $.010323810$、$.016715315$ 至 $.016715316$。按 [JOINTCASH §4](JOINTCASH.md) 两种幂归一化的上界是 $.428695270$ 和 $.580562948$。

从第 38 窗至第 42 窗，147447733437 颗惰性素数，1376 个非空格，逐块与 3840 个 fold 比较。对 selplus_4096 中相应位置的低 top 表检查了 350 格 2322 颗。对角审计的 1024–4096 块有 112722554640 颗，2400 组、882 个峰值，另有 120 个可核对的格和 45063 颗 $\Gamma>1$，合计上整差 22398 个 $2^{-64}$ 单位。复用 §6.4 的 diagcheck_3072_4096_0_8.txt。至此 20 个低窗共检验 179187098 颗 box 中的标签和 67181478 颗 rare 上的 137498823 个分母项。不能将这些低窗比例用作正式 $J$ 以上的上界。

继续 §6.4 的逐批比较，将起止改为 3584、4096。每批 64 块的末块 CPU 1172.71–1213.62 秒、wall 4257.48–4728.16 秒，峰值至多 84340 KiB。所用 [FRONT](FRONT.md) 的低 top 表可独立于整份费用生成。

~~~sh
set -euo pipefail
for ((i=3584;i<4096;i+=64));do
   j=$((i+64))
   bash code/census.sh "$i" "$j" run
   t="_${i}_${j}_run"
   sha256sum --quiet -c ".work/rowsrun$t.census"
   cmp ".work/rowsrun$t.txt" "code/receipts/holdout$t.txt"
   cmp ".work/rowsrun$t.fees" "code/receipts/holdprice$t.fees"
   for s in cash rows extra;do
      f="rowsrun$t.fees.$s"
      cmp ".work/$f" "code/receipts/$f"
   done
done
for ab in '3 13' '17 31';do bash code/selplus.sh 4096 $ab;done
python3 -I -B -S code/front.py direct 4096 | cmp - code/receipts/selplus_4096.txt
python3 -I -B -S code/holdcheck.py check 128 4096 4096 | cmp - code/receipts/hold4096_4096.txt
python3 -I -B -S code/feeaudit.py 4096 | cmp - code/receipts/fees4096.txt
python3 -I -B -S code/firsttest.py 4096 1 | cmp - code/receipts/firsttest4096_1.txt
for s in rowaudit jointcash;do
   python3 -I -B -S "code/$s.py" 4096 | cmp - "code/receipts/${s}4096.txt"
done
python3 -I -B -S code/rowextra.py 4096 | cmp - code/receipts/extra4096.txt
~~~
