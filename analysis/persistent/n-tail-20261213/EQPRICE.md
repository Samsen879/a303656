# 普适对角上界与真实 (9) 的距离

## 1. 同一个面板，保留所有交叉

取 [SEPARABLE.md §4](SEPARABLE.md) 的四个窗口及完全相同的筛选条件，即惰性、$P^+((p-1)/2)\le4000$、$h_p=g_p$。这里的目的在于确认先前的障碍究竟来自何处。用全组的阶做以下**不放宽**的计算。设 $q=P^+(D_p),D_p=m_p L_p$，$m_p$ 不含 $q$。用 [STAIRCAP.md (S1)](STAIRCAP.md) 的 $b(d)$ 和原 schedule C，记 $w_p=I(m_p)/D_p$。由 $\sum_{d\mid n} b(d)=n/I(n)$，(9) 恰为
$$
 \sum_q\kappa_q\sum_{P^+(d)<q}
     b(d)\left(\sum_{p:q_p=q,\ d\mid m_p} w_p\right)^2,           \tag{Y1}
$$
包含 $d=1$。两端等阶使 (E4) 分子等于 $\gcd(m_p,m_t)$，inflation 恰为 $I(m_p)I(m_t)/I(\gcd(m_p,m_t))$。这说明 (Y1) 不需要在实际低位假定任何独立性。原始对角的一项为 $\kappa_q I(m_p)/(D_p L_p)$。

将四窗分别用 [diagonal.cpp](code/diagonal.cpp) 相同的筛和排序，编译开关 `-DDIAGONAL_SPOOL` 只输出排序后的 64 位周期字，跳过代理选择及边际统计。以 $q$ 为外层循环，[eqenergy.cpp](code/eqenergy.cpp) 对同一 $q$ 先后处理四窗，不清空同一轮的约数行。这样每个前缀都含各窗之间的两个方向。

### 1.1 有向整数界

令 $W=2^{62},G=2^{84},\widehat w_p=\lceil W w_p\rceil$。每行存此前 $\widehat w$ 之和 $S$。设 $b(d)=J/2^k$。对每个 $d\mid m_p$，向桶 $E$ 加
$$
   \left\lfloor \frac{J\widehat w_p(2S+\widehat w_p)}{2^{40+k}}\right\rfloor,
$$
再将行和加 $\widehat w_p$。乘积中出现 $2S$，不会把无序项只计一次。$d$ 各素因子 $\ell$ 取 $I(\ell)=U/V$，$U=V+1$。其一次幂贡献分子 $\ell V-U$，高幂贡献 $V\ell^{j-1}(\ell-1)$，分母均为 $U=2$ 或 4。程序枚举这些素数幂组合。若本轮已处理 $n$ 个素数、$r$ 个登记项，所见最大共同阶为 $D_*$，则真实轮费在
$$
 \left[\kappa_q(1-D_*/W)^2 E/G,\quad \kappa_q(E+r)/G\right] .       \tag{Y2}
$$
理由是 $\widehat w_p/W\ge w_p\ge1/D_*$，且 $\widehat w_p/W-w_p\le1/W$，所以 $w_p\ge(1-D_*/W)\widehat w_p/W$。原始对角另按逐项乘 $G$ 后取下整得到 $E_0$，区间为 $[\kappa_q E_0/G,\kappa_q(E_0+n)/G]$。原始费用没有做差分求 gcd 的舍入。

### 1.2 存储和核对

$D\le5\cdot10^{10}$，至多十个不同奇素因子（前十一个奇素数之积超过此数）。故 $I(m)$ 的未约分分子至多 $2^{20}$，$J\le3^{10} d<2^{52}$。$m$ 因数及 $q$ 幂的分解使用所有不超过 4000 的奇素数，最后剩下的质因子可由平方根判别提前结束。$d<2^{19}$ 的行直接寻址，余下用 $2^{24}$ 个槽，乘常数的无符号 64 位余数只选起始槽，逐个比较含轮号和完整 $d$ 的 64 位键，冲突顺次后移。不同轮的旧槽第一次写入时清零。各行和用 64 位、各 $J\widehat w(2S+\widehat w)$ 和两桶用 128 位并查溢出，登记数至多 $61940779\cdot5\cdot10^{10}<2^{64}$。内存限 304 MiB，无须存下所有 pair。

[eqenergy.py](code/eqenergy.py) 另用包含全部整数的区间筛和 fibrekit 重算 $(10^4,5\cdot10^5]$、$(5\cdot10^5,850000]$、$(5\cdot10^9,5000500000]$（此处光滑上限改为 97）。各自 975、400、5 条，先核对每个 64 位字，再按 Möbius 反演独立算 $b(d)$，逐个核对余量、桶和记录数。三个前缀合计 250982 个同轮有序项直接按原 (9) 算有理数，分别落入 (Y2)；对角也单独核查。

## 2. 结果（P-NTAIL-76 · FINITE COMPUTATION）

下表每行是**从 $10^7$ 到 $Y$ 的整个等阶、光滑筛选前缀**，包括 549 个非空轮。最后两列为 (9) 的两端乘 $10^{18}$ 再向外取整。按轮的全套整数见 [eqenergy.csv](code/receipts/eqenergy.csv)。

| $Y$ | 入选数 | 约数登记数 | 有序项含自配对 | 下端 | 上端 |
|---:|---:|---:|---:|---:|---:|
|$10^{10}$|12035553|186293475|282107122251|1466920629675146|1466920632854695|
|$3\cdot10^{10}$|26432820|469100125|1353670885554|1704403032698472|1704403043783590|
|$6\cdot10^{10}$|43206127|836684011|3617388117183|1845789749480179|1845789773488890|
|$10^{11}$|61940779|1279024120|7445439379919|1944942352259824|1944942394429235|

全表最后一行中的对角部分为 $[408838329209500,408838329209504]\cdot10^{-18}$。两方向异素数项合计在 $[1536104023050320,1536104065219735]\cdot10^{-18}$。去掉 $q\le31$ 的 10 轮，余下 61932720 个素数的全费在 $[1920656454297498,1920656495943286]\cdot10^{-18}$。程序与 §1 的原始筛选在四个窗口每一个 top 上的数目均相同，单轮最多 432404 个非空行，进入大表的单轮最多 360531 个。按 (Y1) 直接计交叉用时 105.502 s，峰值 271872 KiB。

因此 P-NTAIL-73 所排除的逐素数乘性对角上界，对该有限面板的价格超过真实 (9) 的 $23.24$ 倍。仅取 $q>31$ 时，比例超过 $23.3$。这是特定实际面板的比较，没有把两个上界相减作为对其余面板的抵扣。去掉光滑筛或去掉等阶限制时都不能直接沿用表中的上端。表内第一轮只有 $p=86093443$；另一个首轮新素数 $p=258280327$ 是异阶，确实不应入表。

## 3. 重放

从本目录依次运行。四个大输出的字节数及 SHA-256 见 [LOG.md](LOG.md) 05:33–05:45。64 位周期字采用本机字节序；摘要为本次 x86-64 小端机。大窗的完备性依赖重新运行筛选步骤。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra -DDIAGONAL_SPOOL code/diagonal.cpp -lgmpxx -lgmp -o .work/eqorders
g++ -O3 -std=c++17 -Wall -Wextra code/eqenergy.cpp -o .work/eqenergy
.work/eqorders 10000 500000 97 eq > .work/eqsmall.bin
.work/eqorders 500000 850000 97 eq > .work/eqmore.bin
.work/eqorders 5000000000 5000500000 97 eq > .work/eqbig.bin
.work/eqenergy 97 .work/eqsmall.bin .work/eqmore.bin .work/eqbig.bin > .work/eqtest.csv
python3 -I -B code/eqenergy.py test .work/eqtest.csv
timeout 700 .work/eqorders 10000000 10000000000 4000 eq > .work/eq01.bin
timeout 700 .work/eqorders 10000000000 30000000000 4000 eq > .work/eq02.bin
timeout 700 .work/eqorders 30000000000 60000000000 4000 eq > .work/eq03.bin
timeout 700 .work/eqorders 60000000000 100000000000 4000 eq > .work/eq04.bin
timeout 2300 .work/eqenergy 4000 .work/eq01.bin .work/eq02.bin .work/eq03.bin .work/eq04.bin > .work/eqenergy.csv
cmp .work/eqenergy.csv code/receipts/eqenergy.csv
python3 -I -B code/eqenergy.py summary .work/eqenergy.csv
# 若已重放 SEPARABLE.md §4，再核逐轮计数
python3 -I -B code/eqenergy.py summary .work/eqenergy.csv .work/dg0*.txt
```

`.work/eqenergy.csv` 的 SHA-256 为 `ed536776c6c3179290b9cf156a37efdc514e5145c36d40e8ceeaeac6489e6549`。
