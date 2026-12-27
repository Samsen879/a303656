# 对长轴阶 H 完备截断

[SMOOTH §5.4](SMOOTH.md) 的已收费面板按素数 $p$ 和共同阶 $D$ 截断。本篇直接在原 (9) 中的分母 $H=\max(h,g)$ 上切，可处理两个阶各自小、最小公倍数却大的组合。只需四个全局 gcd，即使素数大小无上界。以下先用 $N$ 表示截止阶。

## 1. 四个整数（P-NTAIL-223 · PROVED）

$Y\ge5$ 为整数，$s,t=\pm1$，
$$
 J=2\cdot3^{[s=1]}5^{[t=-1]},\qquad
 l=\min\{q\text{ 素}:q\nmid J\},\qquad
 \mathcal A_{st}=\{i:N/l<i\le N,\ (i,J)=1\}.
$$
取
$$
 U=\prod_{i\in\mathcal A_{st}}(3^i-s),\qquad
 W=\prod_{i\in\mathcal A_{st}}(5^i-t),\qquad
 K_{st}=\operatorname{sat}\left(\gcd(U,W),\prod_{p\le Y}p\right),             \tag{A1}
$$
最后只乘素数，sat 见 [HEIGHT §2](HEIGHT.md)。则四个 $K_{st}$ 两两互素。它们的**不同惰性素因子**的并恰是所有 $p>Y,\ H\le N$ 的惰性素数。额外的分裂因子须排除。不可将 $K_{st}$ 的质因数重数当作事件重复数。

**证明。** 任一 $p\mid K_{st}$ 有 $3^i=s,\ 5^j=t\bmod p$，其中 $i,j$ 分别取自 $\mathcal A_{st}$，不要求相同。故 $h\mid i,\ g\mid j$，皆奇且与 $J$ 互素。又因 $3^h,5^g$ 各是 $\pm1$ 且 $i/h,j/g$ 奇，只能有 $3^h=s,5^g=t\bmod p$。这同时证明符号分离。在另一方向，任何奇数 $h\le N$ 与 $J$ 互素时，连续乘 $l$ 至再乘将超出 $N$ 即得到 $\mathcal A_{st}$ 中的倍数。对 $g$ 相同。因此 $\mathcal A_{st}$ 是这个整除偏序的全部极大元，所有能用的阶都已覆盖。对真实惰性 $p>Y$，$h,g$ 奇，取其唯一符号；由 HEIGHT §2 的三次、五次根论证，$3\mid hg$ 则 $s=-1$，$5\mid hg$ 则 $t=1$。故满足互素要求。没有排除任何 parity 和 targets，此处只换阶下标。

### 1.1 不重复做大 gcd 的核对

用素数筛核 $p\le Y$，对大于 $Y$ 的余因子先按 $3^i-s$、再按 $5^j-t$，沿所有奇下标 $1,3,\ldots,N$ 依次提取与它们的 gcd，取到的素数在本次分离中提取全幂。由上证首次命中的下标是阶。将余下的小整数分解成素数后重新乘回，逐个试除至平方根，用 fibrekit 在两个底数上复核阶。记 $c(n)=\#\{i\in\mathcal A_{st}:n\mid i\}$。对 $p>5$ 满足上述符号、阶条件时
$$
       v_p(U)=v_p(3^h-s)c(h)+\sum_{j\ge1} c(hp^j),                         \tag{A2}
$$
另一轴同式。因为 $i/h$ 奇，$3^i-s$ 与 $(s3^h)^{i/h}-1$ 差一个单位。在 $1+p^a u$、$a\ge1,p\nmid u$ 的幂中，取与 $p$ 互素的指数不改变差 1 的赋值，取 $p$ 次则首项赋值 $a+1$ 且其余项更高。由二项式展开和迭代得 (A2)。2 的贡献用 $v_2(3-s)c(1)$ 及另一轴相应值，因指数奇。3、5 不可能整除 gcd。

取两轴赋值之小者重建整个 gcd，核对位数和两个余数。另从极大元定义重建列表，对 $U,W$ 分别算两个余数；位数用每步上下两端保留约 160 bits 的整数区间。区间缩小精度时低端下取整、高端上取整。此核对能独立查符号、幂次和剥离错误，但余数不当作整除完备性的证明。大窗完备性仍由重放 (A1) 的整数计算提供。小窗另用 Python 直接构造整数、取 gcd 并逐位比较。

## 2. 起步窗（P-NTAIL-224 · FINITE COMPUTATION）

固定 $Y=10^7$。$N=2401$ 的四个整数全部为 1，已作上述逐位比较。$N=12345,s=-1,t=1$ 有两个分裂因子 $11227861,37095841$。$N=19999$ 的四个整数合计有 7 个不同素因子，全部一次，惰性部分如下。

|$p$|$h$|$g$|$D$|$(s,t)$|
|---:|---:|---:|---:|:---:|
|10619071|4597|13791|13791|$(-,+)$|
|81524647|15867|15781|5823189|$(-,-)$|
|103859419|14001|11127|51929709|$(-,+)$|

三轮无异素数 pair，原价 $10^{18}B\in[1005378488010,1005378488011]$。后二者均越过 $D=300001$，三者都已在 $A_{4,*}$，不另加。所有计算用 C schedule、$1/H$ 和原 (9)，无额外假设。

### 2.1 重放

自本目录，需 C++17、GMP/gmpxx 及 Python 3 标准库。脚本沿用 `split21.cpp` 的分块取余，$N\le6000$ 时另作直接取余和 gcd 比较。饱和先取 gcd 为 $d$，除去后用 $d^2$ 与剩余再取 gcd，直到 1。所有原来仍需除去的素数必整除上一步的 $d$。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/antichain.cpp -lgmpxx -lgmp -o .work/antichain
for N in 2401 19999; do
  for s in -1 1; do for t in -1 1; do
    timeout 480 .work/antichain "$N" "$s" "$t" 10000000 >".work/anti${N}_${s}_${t}.csv"
  done; done
done
timeout 480 .work/antichain 12345 -1 1 10000000 >.work/anti12345.csv
{ head -1 .work/anti12345.csv
  for f in .work/anti2401_*.csv .work/anti12345.csv .work/anti19999_*.csv; do tail -1 "$f"; done
} >.work/anti_small.csv
cmp .work/anti_small.csv code/receipts/anti_small.csv
timeout 480 python3 -I -B -S code/antichain.py code/receipts/anti_small.csv
```

## 3. 完整长轴窗 $H\le100001$（P-NTAIL-407 · FINITE COMPUTATION）

仍以 $Y=10^7$ 起算，对素数无上限。依 (A1) 取 $N=100001$，四组的大整数 gcd 及除去小素数的结果见 [anti100001.csv](code/receipts/anti100001.csv)，SHA-256 为 `24409aaac7949211631406dd436144c1f4a328b20f100f1f6ea208847b1694c2`。位数和模指纹的含义见 §1.1。下表最后两列是本次四次独立执行的墙钟秒数和峰值 KiB。

|$(s,t)$|极大元个数|不同大素因子|其中惰性|最大大素因子|秒|KiB|
|---|---:|---:|---:|---:|---:|---:|
|$-,-$|26667|43|22|1404310909|2246.18|3424300|
|$-,+$|33334|86|43|2094938071|3704.12|4235264|
|$+,-$|22858|15|12|368385827|1555.65|2517160|
|$+,+$|26667|16|9|282696251|2147.27|3076316|

共有 **86** 个不同惰性素数，其中 23 个等阶、49 个 $H<D$，最大 $D=184192913$，43 个 $D>300001$。最大素数为 $2094938071$，两阶依次是 $22873,18957$。72 个非空轮，86 个对角和 36 个有序异素数项。取 schedule C、$1/H$ 和原 (9) 有
$$
      33857650981270\le10^{18} B\le33857650981271 .
$$
此为子面板单独计价。这 86 个标号全部已含于 [SMOOTH §5.4](SMOOTH.md) 的 $A_4$。因此可在 $A_{4,*}$ 余集的每条算术条件中再限 $H>100001$，原门槛和交叉项一概不变，无须重复支付上述数值。该截断在读取 targets 以前完成，不以截面推高位。

按 §2.1 编译，四支顺序单独重放。每支完成后再运行下一支。重算表之前，§2.1 的小窗收据已在本目录。最后一个命令约一分钟，核小素数筛、极大元覆盖、两份积及整个 gcd 的位数和模指纹、全部余因子分解的乘回、试除、真实阶及精确有理费用。确认没有余因子遗漏仍需前面的大整数 gcd。

```sh
for s in -1 1; do for t in -1 1; do
  timeout 6950 .work/antichain 100001 "$s" "$t" 10000000 >".work/anti100001_${s}_$t.csv"
done; done
{ head -1 .work/anti100001_-1_-1.csv
  for f in .work/anti100001_*.csv; do tail -1 "$f"; done
} >.work/anti100001.csv
cmp .work/anti100001.csv code/receipts/anti100001.csv
sha256sum code/receipts/anti100001.csv
timeout 480 python3 -I -B -S code/antichain.py code/receipts/anti*.csv
```
