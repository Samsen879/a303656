# 三幂原生桶的完整有限计算

## 1. 结果（P-NTAIL-10，FINITE COMPUTATION）

用 [TOWER.md §3](TOWER.md) 的 $G_k,Q_k$，另记 $g_k=\gcd(\Phi_{3^k}(9),\Phi_{3^k}(25))$。以下枚举 $1\le k\le19$，对素数大小不设上限。首值 $G_0=8$。表外层均为 $Q_k=g_k=1$。每个非平凡 $Q_k$ 都恰好是一个素数，下面 $h=3^i,\ g=3^j$，列 $g_k$ 是整数 gcd 而非周期。

| $k$ | $Q_k$ | $g_k$ | $i$ | $j$ | $p\bmod4$ |
|---:|---:|---:|---:|---:|---:|
|1|7|7|1|1|3|
|2|19|19|2|2|3|
|3|109|109|3|3|1|
|4|163|1|4|3|3|
|5|487|1|5|3|3|
|6|1459|1|6|5|3|
|9|39367|1|9|5|3|
|15|57395629|1|14|15|1|
|16|86093443|86093443|16|16|3|
|17|258280327|1|15|17|3|

$G_{19}=674858196724448440463426920083255515361992$。只取 $p>10^7$ 的惰性部分，有两个素数。全部质量为 $4/129140163$，由 (11) 包括两个方向的费用恰为
$$
 \frac{64}{50031545098999707}<1.279192955\cdot10^{-15}.
$$
只检查等阶 $g_k$ 会漏掉第 17 层，且不筛惰性会误收第 15 层。这是已算层的精确值，不含任何跨到未算层的 pair。适用于所有固定 targets 的 (9) 算术上界。

## 2. 两种计算及其一致性（P-NTAIL-10 的方法）

`code/tower.cpp` 逐层用 GMP 大整数直接求 $G_k$。两边各取 $\Phi_{3^k}$ 后的 gcd 整除 $G_k$，所以把两个 $\Phi$ 先模 $G_k$ 再与 $G_k$ 一起取 gcd，是精确的 $g_k$。$k\le13$ 在 C++ 内另用原多项式直接核验。`code/tower_check.py` 对 $k\le12$ 以 Python 自带整数重算 $G_k,g_k$。对每一行还查商、互素性、试除到平方根、fibrekit 的阶以及每个 $p^e$ 的赋值，最后按原 (9) 和 (11) 分别计费。检查赋值和已列因子的阶只排除错误的入选项，**完整性靠大整数 gcd**。

另有三个较小的原生 gcd，各自处理不同的算术问题。令 $n=3^{k-1}$，$X=3^n,\ V=25^n$，置
$$
 M_-=X^2-X+1,\qquad M_+=X^2+X+1,\qquad M_0=X^2-1 .
$$
定义
$$
 C_\pm=\gcd(M_\pm,V^3-1),\qquad
 C_0=\gcd(M_0,V^2+V+1),\qquad
 e_\pm=\gcd(C_\pm,V^2+V+1).
$$
则
$$
 Q_k=C_- C_+ C_0,\qquad g_k=e_-e_+.\tag{D1}
$$
事实上 $M_-M_+=\Phi_{3^k}(9)$ 且 $M_-M_+M_0=9^{3^k}-1$。$M_\pm$ 互素，因为两者之差是 $2X$，两者皆奇且与 $X$ 互素。它们的积模 $M_0$ 为 3，而 $3\nmid M_0$，故三者两两互素。$V^3-1=(V-1)(V^2+V+1)$，后两因子公因数至多为 3，在 $M_0$ 上互素。因此 $M_0$ 与 $V^3-1$ 的 gcd 恰为 $G_{k-1}C_0$。相乘后约去 $G_{k-1}$ 即得第一式。第二式直接用两个 $\Phi$ 的分解。

$C_-$ 捕获 $h=3^k$ 的全部惰性部分，另可含分裂者。由 TOWER.md (9)，对惰性者 $-3$ 与 9 同阶，故 $h=3^k$ 时 $p\mid\Phi_{3^k}(-3)=M_-$。$C_+$ 只含分裂者。$C_0$ 捕获 $h<3^k,\ g=3^k$，不分符号。`code/signed_tower.cpp` 在各自的 $M$ 内用模乘得到所需多项式剩余。$e_\pm$ 可再降到 $C_\pm$ 取模。表中 0 号的 e 字段约定为 1。交叉测试包含 $k=1,\dots,14$ 三个 gcd 的每一项、$k=17$ 的 $C_-$ 及 $k=15,\dots,17$ 的 $C_0$，另在 $k\le12$ 直接用原多项式验证。这些结果均与从大 gcd 分出的各因子吻合。

## 3. 重放

从本目录运行，依赖 GCC、GMP C++、Python 3.12 标准库及冻结的 fibrekit。单项大整数计算均在 6900 MiB 地址空间硬限内。$k=17,18,19$ 完整 gcd 分别用时约 211、940、3068 秒，峰值依次为 613624、1879944、5501072 KiB。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/tower.cpp -lgmpxx -lgmp -o .work/tower
g++ -O3 -std=c++17 -Wall -Wextra code/signed_tower.cpp -lgmpxx -lgmp -o .work/sign
.work/tower 16 > .work/tower16.csv
timeout 5200 .work/tower 18 17 2612890437932767680224545015707896 > .work/tower1718.csv
timeout 6800 .work/tower 19 19 674858196724448440463426920083255515361992 > .work/tower19.csv
.work/sign all 1 14 > .work/sign14.csv
.work/sign minus 17 17 > .work/sign17.csv
.work/sign low 15 17 > .work/low17.csv
python3 -I -B code/tower_check.py .work/tower16.csv .work/tower1718.csv .work/tower19.csv --signed .work/sign14.csv .work/sign17.csv .work/low17.csv
```

三个完整文件分别应有 SHA-256

```text
e84ff724ade3527acc65570022b5849943e7d400a60a928dc8ce3b64cf28a679  .work/tower16.csv
f255851be9f784fc4579ab37ecba820d158eaf9be94e193c1f92ef9da9877f9e  .work/tower1718.csv
c94e7f466cd6a5acb14fc6acd4e99c39e6c46189ca32e5d482319f9b9b96a7e0  .work/tower19.csv
```

## 4. 第 20 层的全部原生部分（P-NTAIL-39 · FINITE COMPUTATION）

在 §2 的 (D1) 中取 $n=3^{19}$，三个 $M_-,M_0,M_+$ 的二进长度都是 3684281683。三项均得到 $C=1$，故
$$
 Q_{20}=1,\qquad g_{20}=1,\qquad
 G_{20}=G_{19}=674858196724448440463426920083255515361992 .
$$
等阶和异阶、惰性和分裂均没有新增。§1 的惰性前缀质量和费用不变，截断点延至 $k=20$。这里的 (D1) 是整数分解，不依赖筛选到某个上限的素因子。特别地，$M_0$ 的计算不能用 $g_{20}=1$ 代替。三次独立运行的墙钟分别为 3056.06、3023.7、3160.16 秒，峰值 6542396、6542380、6542144 KiB。没有直接构造超出预算的完整 $9^{3^{20}}-1$ 与 $25^{3^{20}}-1$ 的 gcd。

重放从 §3 的 direct 和 signed 文件开始。各独立的算术任务使用同一个 `.work/sign` 可执行文件。随后 `tower_check.py` 对已有小层的 47 个 signed 分量与 direct 原生分解比较，并将第 20 层按 (D1) 合并。

```sh
.work/sign minus 18 18 > .work/sign18.csv
timeout 6950 .work/sign minus 20 20 > .work/minus20.csv
timeout 6950 .work/sign low 20 20 > .work/low20.csv
timeout 6950 .work/sign plus 20 20 > .work/plus20.csv
python3 -I -B code/tower_check.py .work/tower16.csv .work/tower1718.csv .work/tower19.csv --signed .work/sign14.csv .work/sign17.csv .work/low17.csv .work/sign18.csv .work/minus20.csv .work/low20.csv .work/plus20.csv
```

三份新增数据的 SHA-256 依次为

```text
f3ec52e97e3b4e8051a21c283d0354115188f8a6a60dfd10397c865c33967423  .work/minus20.csv
1eacca4a9b9317789ee64f4f369860610343a493e8c0b3792891c9dd9998ecf9  .work/low20.csv
988860ad4a9c64e921ccaadea9de3781f57844ef4ac2dc598a0fd5feef6d1b85  .work/plus20.csv
```

**计算范围。** 第 21 层同一 signed 方法的模数长度增至约三倍。即使单独分解
$M_-=(3^n+1-3^{(n+1)/2})(3^n+1+3^{(n+1)/2})$，每一因子的长度仍是本次单项的约 1.5 倍，按内存线性估计超过 9 GiB，且不涵盖 $M_+$。没有启动。
