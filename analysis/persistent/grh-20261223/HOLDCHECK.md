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
