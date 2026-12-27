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
$M_-=(3^n+1-3^{(n+1)/2})(3^n+1+3^{(n+1)/2})$，每一因子的长度仍是本次单项的约 1.5 倍，按内存线性估计超过 9 GiB，且不涵盖 $M_+$。未启动这一版的第 21 层。下节改了内存算法。

## 5. 只取惰性所需的三个显式整数（P-NTAIL-59 · PROVED）

沿用 §2 的 $n=3^{k-1},X=3^n,V=25^n$，$k\ge1$。为避免混号，本节的下标 $j$ 表示 $M_-$ 内的分支或较低的 $h$，不再表示 §2 的 $M_\pm$。令
$$
 A_j=X+1+j\,3^{(n+1)/2},\quad j\in\{-1,0,1\},
$$
$$
 F_{\pm1}=V^3-1,\quad F_0=V^2+V+1,\quad
 T_j=\gcd(A_j,F_j),\qquad
 t_j=\begin{cases}\gcd(T_j,F_0)& j\ne0,\\1&j=0.\end{cases}
$$
写 $m^-$ 为正整数 $m$ 的全部惰性素因子幂之积。则
$$
   Q_k^-=(T_{-1}T_1T_0)^-,\qquad g_k^-=(t_{-1}t_1)^-.           \tag{D2}
$$
每个 $T_j$ 整除 $Q_k$，但右端一般不能无条件去掉惰性筛来取全部 $Q_k$。

**证明。** $A_{-1}A_1=(X+1)^2-3X=M_-$。两因子为奇数且皆为 1 模 3，差为 3 的幂乘 2，故互素，允许 $k=1$ 时 $A_{-1}=1$。§2 的 $C_-=T_{-1}T_1$，等阶部分 $e_-=t_{-1}t_1$。$A_0=X+1$ 整除 $M_0$，故 $T_0\mid C_0$。因 $F_0$ 为奇数，$X-1$ 与 $X+1$ 在其中无交。对任何惰性 $p\mid C_0$，由 [TOWER.md (9)](TOWER.md)，$-3$ 与 9 的阶相同，均整除 $n$，故 $p\mid X+1$ 且 $p\nmid X-1$。这样 $T_0$ 含 $C_0$ 的全部惰性素幂。$C_+$ 无惰性，(D1) 至此给出 (D2)。所有论证处理完整整数重数，未假定某个方向上两阶相同。

### 5.1 分块带余除法

设基数 $\beta=2^{\rm GMP\_NUMB\_BITS}$，正模数 $M=A_j$ 有 $l$ 个 limbs，$w=\lceil l/5\rceil$。大整数 $H\ge0$ 的使用长度为 $a$。若 $a<l$，已经约化。否则取 $r=\max(0,a-l-w)$，将 $H=U\beta^r+W$ 的高段 $U$ 改为 $U\bmod M$，保持 $0\le W<\beta^r$ 不变。差为 $M$ 的倍数。若 $r>0$，新长度至多 $a-w$；若 $r=0$，结果在 $[0,M)$。每步只让 GMP 对至多 $l+w$ 个 limbs 做模运算。每次覆盖高段后重新去除前导零，包括新高段为 0 的情形。

`code/split21.cpp` 先约化 $5^n$，再平方约化得到 $\bar V$。$j=0$ 时直接约化 $\bar V^2+\bar V+1$，其余两支先约化 $\bar V^2$，再乘 $\bar V$ 减 1 并约化。最后一次乘法前释放 $M$，之后同式重建；若乘积为零，改取 $M-1$。每步只操作完整非负整数。最后以 `gcd(M,R)` 得到 $T_j$，$R$ 是相应的 $F_j\bmod M$。$j\ne0$ 时再以 $T_j$ 为模计算 $t_j$。超过程序规定的输出长度会报错退出，不作截尾或跳过。受限环境中的地址空间和时间只用来决定能否完成计算，不进入整除证明。

### 5.2 小层验证

从本目录运行，Python 3.12 标准库、GCC 和 GMP。`check` 先核对 3630 个含边界的随机和构造输入，再对 $1\le k\le15$ 的三个 $j$ 逐个以完整 $F_j$ 直接检查 $R,T_j,t_j$。另重放 $k=19,j=-1$，用时 412.80 s、835764 KiB。Python 对这 46 行均用 §1 的 $Q_k$ 与 $A_j$ 取 gcd 交叉核对 $T_j$，另在 $k\le12$ 用完整整数直算。检查 `bits,Mmod,Rmod` 中最后一项只对 $k\le12$ 做独立 Python 重算。大层的短指纹不能取代原始大整数 gcd。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/split21.cpp -lgmpxx -lgmp -o .work/split
timeout 450 .work/split check 15 > .work/split15.csv
timeout 1100 .work/split -1 19 > .work/split19.csv
cmp .work/split15.csv code/receipts/split15.csv
cmp .work/split19.csv code/receipts/split19.csv
python3 -I -B code/split_check.py .work/split15.csv .work/split19.csv
```

## 6. 分裂的等阶部分用九个整数（P-NTAIL-66 · PROVED）

为把 $g_k^-$ 的计算延伸到整个 $g_k$，取 $k\ge2$，令 $m=3^{k-2}$，$U=3^m,W=5^m$。沿用 §2 的
$$
 M_+=U^6+U^3+1,\qquad F=\Phi_{3^k}(25)=W^{12}+W^6+1,\qquad
 e_+=\gcd(M_+,F).
$$
这里 $g_k=t_{-1}t_1e_+$，该等式不筛惰性。对 $\varepsilon=\pm1$，定义九个正模数
$$
 \begin{array}{c|c}
   a& N_a\\ \hline
   \varepsilon & W-\varepsilon U\\
   47\varepsilon & W^2+\varepsilon U W+U^2\\
   2\varepsilon & U^2-\varepsilon W\\
   8\varepsilon & UW-\varepsilon\\
   5 & W^2-U
 \end{array}
$$
其中 47 只是表示方向 4、7 放在一项内，5 只列一次。则
$$
             e_+=\prod_a \gcd(M_+,N_a)                        \tag{D3}
$$
且九个 gcd 两两互素。各 $N_a$ 位数由 $5^m,25^m,9^m,15^m,25^m$ 的主项控制。相比直接构造 $M_+$，每个方向只需对较短的单个 $N_a$ 取余。

**证明。** 任取 $p^b\mid M_+$，$b\ge1$。$p\ne2,3$，$U$ 为单位，$U^9=1$，$U^3\bmod p$ 是非平凡三次根。故 $U$ 模 $p$ 阶为 9。模 $p^b$ 的全体九次单位根恰为 $U^a$，$0\le a<9$。九个剩余类模 $p$ 已不同；给定一个模 $p$ 的根，模 $p^b$ 至多一个提升，因两个提升之比的九次幂为 1，且几何和模 $p$ 为 9。十八次根同理是 $\pm U^a$。

$p^b\mid F$ 当且仅当 $W=\varepsilon U^a\bmod p^b$，其中 $\gcd(a,9)=1$。正向用 $(W^6-1)F=W^{18}-1$，若 $W^6=1\bmod p$ 则 $F=3\bmod p$，不可能。反向 $W^6-1$ 是单位。方向 $a=1,2,8$ 分别等价于 $N_\varepsilon,N_{2\varepsilon},N_{8\varepsilon}$ 为零。$a=5$ 的两个符号等价于 $W^2=U$，因为 $(U^5)^2=U$ 且两个平方根模 $p$ 互异。剩余 $a=4,7$ 恰好是 $W/(\varepsilon U)$ 为非平凡三次根，对应 $N_{47\varepsilon}=0$。这些条件在模 $p$ 上已经互斥，且对每个 $b$ 成立，得到 (D3) 及整幂分离。这个方法是 [DEGREE.md §4](DEGREE.md) 按模 9 方向分组时，再利用 $h_p=3^k$ 的特殊化简。

**校验。** `code/ninth.cpp` 复用 §5 的分块取余。先将 $3^{3m}$ 模 $N_a$ 约化到 $x$，再约化 $x^2+x+1$，最后求 gcd。输入标签是表的 $a$ 列。`check` 另用完整整数验证每个余数、gcd、乘积和互素。`code/ninth_check.py` 在 9900 组 $U=3,6,\ldots,300$、$W=2,\ldots,100$ 上直接验证恒等式，另用 $p=19$ 和 $b=1,2,3,5,7$ 构造 60 组测试使各个方向都取得已知素数幂。构造对 $U$ 同时要求 $3\mid U$ 和 $U\equiv4^{19^{b-1}}\bmod19^b$，实际核对准确阶后才使用。人工样本只检验多项式恒等式。

真实 $2\le k\le14$ 共 117 项中，唯一非单位是 $k=3,a=47$ 的 109。$k=18,a=47$ 再得 1，约 81.73 s、244360 KiB。Python 对 $k\le11$ 再用完整 $M_+$ 复核，对大层用 §1 结果、$N_a$ 的位数及模 $10^9+7$ 指纹交叉验证。位数检查在 $m\ge400$ 时以 $2(3/5)^m<2^{-96}$ 包住主项相对误差，计算整数幂的高 160 位外包区间，方法同 DEGREE.md §3。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/ninth.cpp -lgmpxx -lgmp -o .work/ninth
timeout 260 .work/ninth check 14 > .work/ninth14.csv
timeout 450 .work/ninth 47 18 > .work/ninth18.csv
cmp .work/ninth14.csv code/receipts/ninth14.csv
cmp .work/ninth18.csv code/receipts/ninth18.csv
python3 -I -B code/ninth_check.py .work/ninth14.csv .work/ninth18.csv
```

## 7. 第 21 层的惰性部分

### 7.1 等阶和第一轴满阶（P-NTAIL-88 · FINITE COMPUTATION）

按 §5 的记号，$k=21,\ n=3^{20}=3486784401$。两支完整整数运算均得
$$
           T_{-1}=T_1=t_{-1}=t_1=1 .
$$
所以 $g_{21}^-=1$。更一般地无惰性素数同时满足 $h_p=3^{21},\ g_p\mid3^{21}$。确实此时 $-3$ 有阶 $3^{21}$，该素数必在 $M_-=A_{-1}A_1$ 及 $V^3-1$ 的交中。两个 $A_j$ 均为 5526422524 bits。仍须另查 $h_p\mid3^{20},\ g_p=3^{21}$，以及求完整 $g_{21}$ 时的 (D3)。本结论无素数大小限制。

沿用 §5 的编译结果，依次重放，下面的两次计时分别为 5420.62 s、5993.19 s，峰值 7089024、7089088 KiB。

```sh
timeout 7000 .work/split -1 21 > .work/split21m.csv
timeout 7000 .work/split 1 21 > .work/split21p.csv
cmp .work/split21m.csv code/receipts/split21m.csv
cmp .work/split21p.csv code/receipts/split21p.csv
python3 -I -B code/split_check.py code/receipts/split15.csv code/receipts/split19.csv .work/split21m.csv .work/split21p.csv
```

短收据逐字 SHA-256 为 `518ed2255972a53e25181794eae5c0629d1e8a064773abfd4389b27bf0e0d22c` 及 `0c206d6d5f292edcf544d19ac40056bedf38aadea293c3ac315662324742c938`。两次的模数和余数在模 $10^9+7$ 下分别为 $(120878083,425589680)$ 及 $(103262597,699279681)$。`split_check.py` 通过 48 行，21 层只独立算模数长度与指纹，余数和 gcd 的正确性仍须重放 GMP。

### 7.2 补齐全部异阶惰性项（P-NTAIL-107 · FINITE COMPUTATION）

仍取 $n=3^{20}$，$A_0=3^n+1$ 为 5526422524 bits。计算
$$
             T_0=\gcd(3^n+1,25^{2n}+25^n+1)=1 .
$$
由 (D2) 和 §7.1，$Q_{21}^-=1$，包括 $h_p\mid 3^{20},g_p=3^{21}$ 的惰性部分。与 §§1–4 合并，
$$
    \sum_{\substack{p>10^7\ {\rm inert}\\D_p\mid 3^{21}}}\frac1{H_p}
        =3^{-16}+3^{-17}=\frac4{129140163}.
$$
其中恰有 $86093443,258280327$，第二个是异阶。此处未检查 $C_0/T_0$ 和 $C_+$ 的分裂部分。用 §5 的编译结果，接在 §7.1 之后运行

```sh
timeout 7000 .work/split 0 21 > .work/split21z.csv
cmp .work/split21z.csv code/receipts/split21z.csv
python3 -I -B code/split_check.py code/receipts/split15.csv code/receipts/split19.csv .work/split21m.csv .work/split21p.csv .work/split21z.csv
```

实测 4689.73 s，峰值 7089120 KiB，模数和余数的指纹是 $112070340,285216533$，短收据 SHA-256 为 `35a16403fe079443f459408a174b1018bab8ed6d2f9165fae385a554c965277c`。Python 通过 49 行，独立性限制同 §7.1。

## 8. 余下异阶项的五个独立因子（P-NTAIL-111 · PROVED）

沿用 §6 的 $m=3^{k-2},U=3^m,W=5^m,X=U^3,V=W^6$，$k\ge2$。记 $A=X^2+X+1=M_+$，$F=V^2+V+1$。使用新的标签 $0,\pm3,\pm6$，仅在本节中表示
$$
   N_0=X-1,\qquad
   N_{3\epsilon}=W+\epsilon,\qquad N_{6\epsilon}=W^2+\epsilon W+1,
     \qquad \epsilon\in\{1,-1\} .
$$
令 $B_0=\gcd(N_0,F)$，对其余四个标签用 $B_j=\gcd(N_j,A)$。联合 (D1)–(D3) 有完整的整数分解
$$
 \boxed{\quad
       C_0=T_0B_0,\qquad C_+=e_+B_{-3}B_3B_{-6}B_6,\qquad
       Q_k=T_{-1}T_1T_0\,e_+\prod_{j=0,\pm3,\pm6}B_j .\quad}     \tag{D4}
$$
这里 $B_0$ 与 §7 使用的 $T_0$ 要分开。分裂二字专指 $p\equiv1\bmod4$，非指多项式在某数域的分解。

**证明。** $F$ 为奇数，故 $X-1,X+1$ 在 $F$ 上无交，得第一式。$V-1$ 与 $F$ 的共同素因子只能是 3，$3\nmid A$。而
$$
                 V-1=(W-1)(W+1)(W^2-W+1)(W^2+W+1).
$$
模任何 $p\mid A$，$p\ne2,3$，$W^6-1$ 是无重根多项式，故一个 $p$ 不会同时出现在其中两个因子。由此相乘保留全部重数。$X-1$ 和 $A$ 的 gcd 只可含 3，仍无交。若 $p\mid B_j,\ j\ne0$，则 $h_p=3^k$ 而 $g_p\mid3^{k-1}$，由 §2 只能分裂。若 $p\mid B_0$，有 $g_p=3^k,\ h_p\mid3^{k-1}$，$3$ 的阶也整除奇数 $3^{k-1}$。惰性时由 TOWER.md (9) 的证明，$-3$ 亦为平方，不能同时使 3 为平方，故也只能分裂。最后 $C_-=T_{-1}T_1$ 和 (D1) 给 (D4)。这些结论不对 $T_j$ 反向强加惰性。

**交叉验证（P-NTAIL-112 · FINITE COMPUTATION）。** $2\le k\le15$ 的 70 个标签全部计算。唯一非单位为 $B_0(15)=57395629$，恰好是 §1 那个异阶分裂因子。C++ 在检验模式中既用分段约化也用全整数直接核对每个余数和 gcd，再比较两种乘积。Python 逐个核对模数长度及模 $10^9+7$ 的指纹，对 $k\le11$ 再做直接完整重放，另检查 $U=3,6,\ldots,450$ 与奇 $W=3,5,\ldots,299$ 的 22350 组恒等式，并在模 $19^b,\ b=1,2,3,5,7$ 强制五个标签各出现一次。对 $j\ne0$ 取 $U$ 为九阶根，$W=1,-1,\pm U^3$；对 $j=0$ 取 $U=1$、$W$ 为九阶根。用 CRT 保持 $3\mid U$。得到 22375 组完整数值检验。收据 SHA-256 为 `02f94fb2ac46af9da24be22cc05dbf1107525bd4334a0244c7bc56b0ab4d32e0`。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/offdiag.cpp -lgmpxx -lgmp -o .work/offdiag
timeout 280 .work/offdiag check 15 > .work/offdiag15.csv
cmp .work/offdiag15.csv code/receipts/offdiag15.csv
python3 -I -B -S code/offdiag_check.py .work/offdiag15.csv
```

## 9. 第 21 层余下因子

### 9.1 四个短支（P-NTAIL-132 · FINITE COMPUTATION）

$k=21,\ m=3^{19}=1162261467$。对 (D3)、(D4) 中下列四个模数，均算 $\gcd(N,M_+)$。四个模数的长度均为 2698687554 bits。前两项是等阶，末两项是异阶。表中 $R=M_+\bmod N$，指纹取模 $10^9+7$。标签与式号共同标识支，第一项的 $-1$ 与 §7.1 的 $T_{-1}$ 不同。

|式|标签|gcd|$N$ 指纹|$R$ 指纹|墙钟秒|峰值 KiB|
|---|---:|---:|---:|---:|---:|---:|
|D3|−1|1|469991299|986386812|2605.53|3243212|
|D3|1|1|542868599|643124672|2194.43|3243220|
|D4|−3|1|506429948|52891107|2730.47|3243172|
|D4|3|1|506429950|69202051|2215.72|3243236|

各支的位数、模数指纹和所得公因数整除性均另由 Python 核过。大层上的余数、gcd 仍需用下列完整计算复验。以 §§6、8 的编译结果，每支是独立的整数运算，分别启动限时。

```sh
for j in -1 1
do
    timeout 6950 .work/ninth "$j" 21 > ".work/ninth21$j.csv"
    cmp ".work/ninth21$j.csv" "code/receipts/ninth21$j.csv"
done
for j in -3 3
do
    timeout 6950 .work/offdiag "$j" 21 > ".work/offdiag21$j.csv"
    cmp ".work/offdiag21$j.csv" "code/receipts/offdiag21$j.csv"
done
python3 -I -B -S code/ninth_check.py code/receipts/ninth14.csv code/receipts/ninth18.csv .work/ninth21-1.csv .work/ninth211.csv
python3 -I -B -S code/offdiag_check.py code/receipts/offdiag15.csv .work/offdiag21-3.csv .work/offdiag213.csv
```

### 9.2 等阶其余七支

每行的次数、$R$ 和指纹均按 §9.1，公式均为 (D3)。标签 47 表示合并的两个方向。各行仍要用单独的 GMP gcd 重放。可对每个已列标签分别令 `j=-47` 等，按下列命令重算。

```sh
timeout 6950 .work/ninth "$j" 21 > ".work/ninth21$j.csv"
cmp ".work/ninth21$j.csv" "code/receipts/ninth21$j.csv"
python3 -I -B -S code/ninth_check.py code/receipts/ninth14.csv code/receipts/ninth18.csv code/receipts/ninth21*.csv
```

|P-NTAIL（FINITE COMPUTATION）|标签|bits|gcd|$N$ 指纹|$R$ 指纹|墙钟秒|峰值 KiB|
|---|---:|---:|---:|---:|---:|---:|---:|
|151|−47|5397375108|1|185325121|841167241|4884.12|6297704|
|167|47|5397375108|1|121418150|585535755|4719.67|6297664|
|175|−2|3684281683|1|710958024|307396993|3169.59|4248584|
|192|2|3684281683|1|698098133|832698295|3322.69|4248700|
|213|−8|4540828396|1|468046519|414785443|3911.86|5257988|
|222|8|4540828396|1|468046517|59783393|3857.46|5257916|
|239|5|5397375108|1|485282214|70980462|4787.85|6334844|

**P-NTAIL-239 · FINITE COMPUTATION。** 最后一支 $N_5$ 同时处理两个平方根。上述七行加 §9.1 的两个标签已穷尽 (D3)，故 $e_+=1$。§7 的 $t_{-1}=t_1=1$。于是包括所有分裂素数在内，
$$
         g_{21}=\gcd\big(\Phi_{3^{21}}(9),\Phi_{3^{21}}(25)\big)=1.
$$
本次 §9.2 的 Python 核验在 $k=21$ 得到九个标签、乘积 1、完整标记为真。重算本行用 §9.2 中 `j=5`。此等式不代替 (D4) 的异阶计算。

### 9.3 异阶的其余长支

用 §9 的编译和 §9.1 的 offdiag 长支命令。逐一给定 $j$，顺序执行，不同时运行。

```sh
timeout 6950 .work/offdiag "$j" 21 > ".work/offdiag21$j.csv"
cmp ".work/offdiag21$j.csv" "code/receipts/offdiag21$j.csv"
python3 -I -B -S code/offdiag_check.py code/receipts/offdiag15.csv code/receipts/offdiag21*.csv
```

|P-NTAIL（FINITE COMPUTATION）|标签|bits|gcd|$N$ 指纹|$R$ 指纹|墙钟秒|峰值 KiB|
|---|---:|---:|---:|---:|---:|---:|---:|
|285|−6|5397375108|1|942413623|896860588|5908.95|6299068|
|285|6|5397375108|1|955273514|447970865|5560.64|6298908|

### 9.4 将异阶 0 支分成两个较低次的模数

$k=21$ 的 (D4) 中 $B_0$ 一次求 gcd 在 6950 秒限时退出，未用作结果。用 §8 的 $U=3^m,\ m=3^{k-2}$ 分解
$$
        B_0=\gcd(U-1,F)\gcd(U^2+U+1,F) .
$$
两模数的 gcd 整除 3，而 $U-1$ 不被 3 整除，故整数等式保留全部幂次。依次记两个模数的编号为 0 和 1。对每个模数 $N$，先算 $5^m\bmod N$，平方、再平方，再乘回第一个平方，得到 $25^{3m}\bmod N$，每次约减后复制到短数组并释放长数组。最后算 $F\bmod N$ 和 gcd。所用分块除法见 §5.1。

`check 15` 对 $2\le k\le15$ 另造完整的 $F$，验证每个模数上的余数、gcd 及二者的乘积。Python 另核 28 行，$k\le11$ 重算整数，至 15 核原 §8 的全部 0 支，含非单位样本 $k=15$ 时两个 gcd 分别为 $1,57395629$。大层的完整性仍需重放 GMP。

```sh
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/cross21.cpp -lgmpxx -lgmp -o .work/cross21
timeout 240 .work/cross21 check 15 >.work/cross15.csv
cmp .work/cross15.csv code/receipts/cross15.csv
python3 -I -B -S code/cross_check.py code/receipts/cross*.csv
```

**P-NTAIL-358 · FINITE COMPUTATION。** $k=21$ 第一个模数 $N=3^{3^{19}}-1$ 有 1842140842 bit，$\gcd(N,F)=1$。模 $10^9+7$ 的 $N,F\bmod N$ 指纹依次为 963561356、358070429。GMP 用时 2268.63 秒，峰值 2418996 KiB。程序把 $5^m$ 的余数约减后复制到紧凑数组，后续各次乘法同样及时释放旧数组。Python 核 29 行，不用指纹代替完整的大整数 gcd。此项本身未判定第二模数。

```sh
timeout 6950 .work/cross21 0 21 >.work/cross21210.csv
cmp .work/cross21210.csv code/receipts/cross21_0.csv
python3 -I -B -S code/cross_check.py code/receipts/cross*.csv
```

**P-NTAIL-377 · FINITE COMPUTATION。** $k=21$ 第二个模数 $N=3^{2\cdot3^{19}}+3^{3^{19}}+1$ 有 3684281683 bit，$\gcd(N,F)=1$。模 $10^9+7$ 的 $N,F\bmod N$ 指纹依次为 168089426、314635982。GMP 用时 3863.75 秒，峰值 4755692 KiB，收据 SHA-256 为 `d3a1b217a85595f777182feb7eaebbd1e12d4d6a074f461c06d98f847d246d4d`。两支合成 $B_0=1$。

上文 (D4) 的 **18 个整数因子** 至此齐全。§7 的 3 个 $T$、§9.1–2 的 9 个 $e_+$ 分量、§9.1 和 §9.3 的 4 个 $B_{\pm3,\pm6}$ 及 §9.4 的两个 $B_0$ 分量均为 1。因此
$$
      Q_{21}=g_{21}=1,\qquad
      G_{21}=G_{20}=674858196724448440463426920083255515361992 .
$$
在 §1 的表内把 $k\le19$ 扩展到 $k\le21$，非单位项不变。这里同时包含分裂素数与惰性素数，等阶与异阶，保留所有重数。对 T 的惰性部分数值未变（§7.2）。$k\ge22$ 并不在本计算范围。

```sh
timeout 6950 .work/cross21 1 21 >.work/cross21211.csv
cmp .work/cross21211.csv code/receipts/cross21_1.csv
python3 -I -B -S code/join21.py
```

`join21.py` 运行四套小层交叉检查并对收据作标签集合相等性和乘积检验，依次核 49、127、74、30 行。第三个程序单独报告第 21 层缺 0 号，因为该支已经另分两个模数，末行合并后应为 `k=21 branches 18 B0 1 Q 1`。全长运算复核须按 §§5–9 各段逐支重放 GMP。
