# 在小 top 桥段直接列出共同指标到 32767 的全部真标签

## 1. 适用范围与费用（P-GRH-98 续，PROVED）

沿用 [REPORT §§3.1.1、4.1](REPORT.md) 的 $M,h,g,D,q,r,C,k,\kappa_q,I,\Gamma$ 和同一截断上的非负单位检验向量 $F$。仍为原 schedule C、任意有限惰性面板、固定 parity 和每颗一次固定的目标。对
$$
 \mathcal L=\{p=2M+1\ \text{素数},\ M\text{ 奇}:
        2^{40}\le M<2^{60},\ q=P^+(D)\le31,\ C=M/D<2^{15}\}         \tag{4110}
$$
不限制 $P^+(M)$。这在 $2^{41}<p<2^{61}$ 包含 $q\le31,C\le M^{1/4}$ 的全部素数，允许远超过这个范围的 $C$。$D>2^{25}$。对任何这些标签的子集，记 $U$ 为原检验中的逐点见证标签占比之和。则
$$
 \langle F,U\rangle\le
       \sum_{p\in\mathcal L}5 I(D)\Gamma_p/D .                       \tag{4111}
$$
**证明。** 在同一个首次越线的历史上 $0\le F\le5$。给每颗在对应轮一个上界，先按 [D-CRIT (4)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 将已读部分的期望换成 Haar，付 $I(r)$，到期部分本已按均匀比例读。剩下全周期的均匀命中比例至多 $\Gamma_p/D$，由 [UNIFORM (173)](UNIFORM.md) 在 $d=1$ 的特例（亦见 [AXISCOUPON §2](AXISCOUPON.md)）。此处 $D>300001$。最后 $\kappa_q=4/3=I(q)$，所以 $\kappa_q I(r)=I(D)$。全程只上调非负项。该界用于内积，不能当作 $G_0$ 的平方根上界。本文这一步未用零点假设。

## 2. 枚举、证书与整数范围（P-GRH-98 续，PROVED）

先比对本库 [NATIVE §2.1](NATIVE.md) 的真阶验证。这里把 $C$ 的范围依 $D$ 截成区间，并直接检验共同阶，省去对大部分候选的单轴剥离。从小到大选择不同奇素数 $s\le31$ 以及各自的正幂。每个奇的 31-smooth $D\in[2^{25},2^{60})$ 唯一出现。取 $R=2^{40},T=2^{60}$，以 $C=2i+1$，范围为
$$
 \left\lfloor\frac{\lfloor(R-1)/D\rfloor+1}{2}\right\rfloor
 \le i <
 \left\lfloor\frac{\min(32767,\lfloor(T-1)/D\rfloor)+1}{2}\right\rfloor .
                                                                    \tag{4112}
$$
预先求 $2D(2i+1)+1\equiv0\bmod s$ 的最小非负解，以步长 $s$ 标记。这里只用奇素数 $s\le2039$，若 $s\mid D$ 就没有解。短区间还可少用几颗小素数。被标记者严格大于 $s$，可去掉。

对其余 $P=2CD+1$ 检验
$$
 3^D,5^D\in\{\pm1\}\pmod P,\qquad
 (P,9^{D/s}-1,25^{D/s}-1)=1\quad(s\mid D,\ s\ \text{素数}).          \tag{4113}
$$
真素数且共同阶为 $D$ 时两条件均必要。反过来，$P$ 的每个素因子 $w$ 上两阶都整除 $D$，对每个 $s$ 至少一轴含 $s$ 的满幂，故 $D\mid w-1$，又 $D$ 奇，$w\ge2D+1$。因 $C<D$ 得 $P<(2D+1)^2$，所以 $P$ 必为素数。分别从 $D$ 剥除满足幂仍为 1 的素因子得到 $h,g$，复查 $[h,g]=D$。此步也保证不会同一 $P$ 记入两个不同的 $D$。

[程序](code/q31range.cpp) 取 $S_0=2^{64}$，把余数 $x$ 表成 $x S_0\bmod P$。乘法用 [NATIVE §2.1](NATIVE.md) 的六步倍精度求逆及低字约乘。底数 $a=3,5,9,25$ 初始化先乘再取余时，**乘积用 128 位**。$P<2^{61}$，故两个已约乘数之积加上 $[0,S_0)$ 中某数乘 $P$ 仍小于 $2^{126}$，除以 $S_0$ 后小于 $2P$。乘 3 的快捷式只到 $3P$。求差可以取绝对值，因 $(S_0,P)=1$，gcd 仍准确。

令 $n=(h,g)$，有 $k^2/D=k/n$。$16k\le n$ 或 $\max(h,g)=D$ 时直接用 16。其它情况二分 $[0,2^{26}]$ 中满足 $a^3\ge\lceil 41^3 k/n\rceil$ 的最小整数，取它和 $16D/\max(h,g)$ 的较小值。这就是 $16\Gamma_p$，因 $41^3 k/n<2^{77}$，右端已足够。写 $s=\omega(D)\le10$，每颗实际收费
$$
  2^{-76}\left\lceil
        \frac{5\cdot 2^{76+2s}\cdot (16\Gamma_p)}{16D\,3^s}
   \right\rceil.                                                    \tag{4114}
$$
分子小于 $2^{125}$，分母小于 $2^{80}$。单价以格计小于 $2^{125}/2^{29}+1$。另算 $\Gamma=1$ 的对照列。由唯一分解及 (4112) 的下述独立整数计数，全部候选小于 $2^{42}$ 个。因 $5(4/3)^{10}<90$、$\Gamma_p\le2^{22}$，上整价严格小于 $2^{81}$ 格，总格数小于 $2^{123}$，素数之和小于 $2^{103}$。所有这些累加用 128 位，候选和记录计数用 64 位。

## 3. 两项独立检验（P-GRH-84 续，FINITE COMPUTATION）

小表改为 $2^{18}\le M<2^{24}$、$C<128$，只核算法。$D$ 小时的整数 $\Gamma$ 公式用于一致性比较。Python 反向扫描此处 $2M+1$ 的 1010312 颗惰性素数。去掉 $M$ 中所有不超过 31 的因子后剩余量须小于 128，共 11444 颗进 fibrekit。由 periods、top_prime 直接求得 2470 条记录，其中 61 条 $\Gamma>1$、3 条有 $P^+(M)>31$。与 C++ 的全部 $p,D,C,h,g,16\Gamma$ 及 130 格的计数、单元上界、素数和、两种整数价逐字或逐整数相等。

[高位检验](code/q31wide.cpp) 在 $19\le j\le60$ 每个 $[2^j,2^{j+1})$ 取 2048 组模数和正指数，以普通 128 位模乘的二进幂法独立核对 344064 组幂、正负号及 gcd。调试中的旧 64 位初始化在底数 25 有 1374 处不同，正式版均相同。

~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p .work
bash code/q31range.sh build
bash code/q31range.sh 18 24 7 11 24 1 > .work/q31toy.txt
g++ -std=c++17 -Wall -Wextra -O3 code/q31wide.cpp -o .work/q31wide
{ python3 -I -B -S code/q31range.py toy .work/q31toy.txt
  .work/q31wide
} | cmp - code/receipts/q31test.txt
~~~

### 3.1 独立的全域计数

另按 $q$ 从最大素因子开始，用素数非增序列，每次只添一个因子。用 $[(R+D-1)\mathbin{\mathrm{div}}D,\min(32767,(T-1)\mathbin{\mathrm{div}}D)]$ 所含奇数的个数重算 (4112)。[收据](code/receipts/q31u.txt) 逐行给 $t=\lfloor\lg D\rfloor,q$、该格非空 $D$ 个数和筛前候选对 $(D,C)$ 个数。350 格非空 $D$ 合计 8676395 个，筛前候选对 20463972558 个，由 Python 整数直接累加。此数远小于 §2 的保守限界。枚举顺序与生产程序不同。

~~~sh
python3 -I -B -S code/q31range.py universe | cmp - code/receipts/q31u.txt
~~~
