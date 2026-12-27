# 大 gcd 迫使一个低次因子占据截断商中接近全部的维数

从 [P411](INVERSE_JETS.md) 可以得到过真幂点的另一条曲线。这里改取长截断，计算交点必须有多重，且保留实际的截断深度。单说总相交次数大，容许相交集中在一个光滑支的一条长链里。截断后该支至多贡献截断长度。证明中用 [P885](SLICE_DISCRIMINANT.md) 直接选择原曲线，避免把接触算给额外的乘子。只读研究提出使用理想商和 Hilbert 函数，下面用系数空间的比例写出无误差的下界。

## 1. 低次固定因子和实际消耗的长度（P-NTAIL-886 · PROVED）

$R=\mathbb Q[X,Y]$，$V_n$ 为总次数至多 $n$ 的子空间，$N_n=\dim V_n=\binom{n+2}2$。取理想 $\mathcal J$，$l=\dim R/\mathcal J$ 有限。设 $n\ge1,\ W_n=\mathcal J\cap V_n\ne0$。对 $W_n$ 的任一总次 $a\ge1$ 的公因子 $S$，都有 $a\le n$ 和
$$
 \boxed{\quad
 \Delta=\dim R/(\mathcal J,S)
        \ \ge\ \frac{N_n-N_{n-a}}{N_{n-a}}\dim W_n .\quad}         \tag{CL1}
$$
若有 $A\in\mathbb Q^2$，某 $F\in\mathcal J$ 满足 $F(A)\ne0$，且整数 $1\le j\le n$ 有 $N_j>l$，则
$$
    W_{n+j}\text{ 全在 } A \text{ 消失}
             \quad\Longrightarrow\quad (\gcd W_n)(A)=0 .         \tag{CL2}
$$
$(\mathcal J,S)$ 表示添入 $S$ 生成的理想。$\Delta$ 是原商再模 $S$ 后的维数。

**证明。** 写 $h_{\mathcal I}(m)=\dim(V_m/(\mathcal I\cap V_m))$，则 $h_{\mathcal I}(m)/N_m$ 非增。按总次优先，同次按 $X$ 次数排序，逐个留下模 $\mathcal I$ 线性无关的新单项式。一个被略去的单项式的所有倍单项式都被略去，因为较早的项乘同一项仍较早。在 $b$ 次项上若已略去 $c\ge1$ 个，则乘 $X,Y$ 至少略去 $c+1$ 个 $(b+1)$ 次项（横指数并上其加一）。故每层保留的比例非增，前缀比例也非增。

取 $\mathcal I=\mathcal J:S$。$W_n=S(\mathcal I\cap V_{n-a})$，所以
$$
 h_\mathcal J(n)=N_n-\dim W_n,\qquad
 h_\mathcal I(n-a)=N_{n-a}-\dim W_n .
$$
又 $\Delta=\dim\mathcal I/\mathcal J$，因这是 $R/\mathcal J$ 上乘 $S$ 的核维，等于余核维。于是
$$
 \Delta\ge h_\mathcal J(n)-h_\mathcal I(n)
       \ge h_\mathcal J(n)-\frac{N_n}{N_{n-a}}h_\mathcal I(n-a),
$$
得 (CL1)。

对 (CL2) 取 $B=\gcd W_n$。若 $B(A)\ne0$，从 $W_j$ 中取非零式除去 $B$ 得 $f$，再从 $W_n/B$ 中避开 $f$ 的全部不可约因子得 $g$，因去除 gcd 后没有公共因子，有限个真有理子空间不能覆盖全空间（各取一个非零线性式相乘即可）。$f,g$ 都在 $A$ 消失，均非常数。由 [P356 §2.1](JET_INDEX.md) 的齐次商证明，$F$ 模 $(f,g)$ 有代表 $U$，次数至多 $\deg f+\deg g-2$。故 $BU\in W_{n+j}$ 且 $BU(A)=B(A)F(A)\ne0$，矛盾。此处允许 $j$ 比 $n$ 小得多。

## 2. 长截断的接触比例（P-NTAIL-887 · PROVED）

取正整数 $L$，置
$$
  A=(9^L,25^L),\quad B=(1,1),\quad \mathfrak m=(X-1,Y-1),\quad
  D=\ln(25^L-1),\quad g=\ln\gcd(9^L-1,25^L-1)/D .
$$
本篇的 $D$ 为对数高度，$L$ 为周期。$0<g<1$。给本原有理不可约整式 $C$，总次数 $d$，$C(A)=0$，令
$$
 r=\operatorname{ord}_B C\ge1,\qquad
 H\ge\ln\|C\|_1+r(3+\ln(d/r)),\qquad 0<\epsilon\le1/8.
$$
假设
$$
       d>4r/g,\qquad
                 10^6 rH\le \epsilon^3 g^5 D.                    \tag{CL3}
$$
对下列**任一**整数 $s$ 置
$$
 \frac{10^4r}{g^2\epsilon^2}\le s\le\frac{\epsilon gD}{10 H},
 \qquad n=\lfloor(1-2\epsilon)gs\rfloor,\qquad
                  \mathcal J=(C,\mathfrak m^s).                   \tag{CL4}
$$
上端至少为下端的 10 倍。存在同一条本原有理不可约曲线 $S$（唯一到符号），$\sigma=\deg S,\ w=\operatorname{ord}_B S$，满足
$$
 \begin{gathered}
     S(A)=0,\qquad \sigma\le4r/g,\qquad h_0(S)\le 8H/g^2,\\
     |w/\sigma-g|\le\epsilon g,\qquad S\mid P
                              \quad(P\in\mathcal J\cap V_n),\\
 \boxed{\quad (1-4\epsilon)gs\sigma
    \le I_s:=\dim R/(C,S,\mathfrak m^s)
    \le N_{s-1}-N_{s-w-1}\le sw\le(1+\epsilon)gs\sigma.\quad}    \tag{CL5}
 \end{gathered}
$$
唯一性只需首行，且 $S$ 绝对不可约，在 $A$ 光滑。特别是在 $R/(S,\mathfrak m^s)$ 上乘 $C$ 的秩至多 $5\epsilon gs\sigma$。$C,S$ 不同，故 $I_s\le d\sigma$。若取最大允许整数 $s$，则 $I_s\ge \epsilon g^2 D\sigma/(40H)$。

### 2.1 全部短次数的整除

在移心坐标 $x=X-1,\ y=Y-1$ 计算。$\mathcal J$ 的余维
$$
 l=N_{s-1}-N_{s-r-1}\le rs\le\epsilon^2 (gs)^2/10^4
$$
来自乘 $C$ 初阶相加。取 $j=\lfloor\sqrt{2rs}\rfloor+1,\ b=n+j$，有
$$
  N_j>l,\quad j\le\epsilon gs/4,\quad
        n\ge(1-3\epsilon)gs,\quad b\le(1-7\epsilon/4)gs<s .
$$
这里 $1\le\epsilon gs/100$ 由 (CL4) 即得。因 $r\le d$，$H\ge3+\ln d$（函数 $r(3+\ln(d/r))$ 递增）。

把 $\mathcal J\cap V_i$ 的正交补写在移心单项式基上，饱和整格的对数体积记为 $\mathfrak h_i$。对 $i\le b$ 有
$$
 \mathfrak h_i\le s^2H,\quad
  P\in\mathcal J\cap V_i\cap\mathbb Z[X,Y]\Longrightarrow
          q^s/(q^s,c^{s-r})\mid P(A),                            \tag{CL6}
$$
其中 $q=\exp(gD)$，$c$ 为 $C$ 移心后初齐次式的整数内容。具体地按 [P356 §2](JET_INDEX.md)、[P411 §2.1](INVERSE_JETS.md) 的权取 $z=d/r$。移心式的各项乘 $z^{-\deg}$ 后，绝对和至多 $\|C\|_1 e^r$，故 $\ln c\le H$。乘法子式还原的代价至多 $l(s-1)\ln z$，乘法行数至多 $s^2$，取正交补后只需坐标投影，给 $\mathfrak h_i\le s^2(\ln\|C\|_1+r+r\ln z)$。第二式因 $P$ 是 $C$ 的有理倍式模 $\mathfrak m^s$，各次依次用本原初式乘法清分母，总乘数 $c^{s-r}$ 足够。两移心坐标在 $A$ 均被 $q$ 整除，且 $C(A)=0$。

若 $W_b$ 上在 $A$ 求值非零，按 P411 §2.2 添一行求值，可取非零最大子式，被 (CL6) 所给的数整除。两坐标模至多 $e^D$，故
$$
         s(gD-H)\le s^2H+bD+\ln(b+2) .
$$
矛盾，因为 $sH\le\epsilon gD/10$，$\ln(b+2)\le2s\le sH$，且 $b\le(1-7\epsilon/4)gs$。这里结论是有理空间 $W_b$ 全消失，没有要求它由短整式张成。

### 2.2 同一因子

用 (CL2) 取 $F=(X-1)^s$，得 $W_n$ 的 gcd 有本原有理不可约因子 $S$ 经过 $A$。维数给
$$
   \sigma\le 2l/(n+2)\le4r/g,\qquad n<d .
$$
第一式用 $N_n-N_{n-\sigma}\ge(n+2)\sigma/2$，第二式因若 $n\ge d$ 则 $S\mid C$，违背 (CL3)。

按 P356 §2.1 末尾的格方盒，若在移心坐标取短向量，则有非零整式 $P\in W_n$ 满足
$$
       \ln\|P(1+x,1+y)\|_1
              \le\mathfrak h_n/(N_n-l)+\ln N_n\le 6H/g^2+\ln N_n .
$$
末步因 $N_n-l\ge ((5/8)^2/2-1/10^4)(gs)^2>(gs)^2/6$。这里要取**原坐标**下 $S$ 的 Mahler 量，不能直接用移心后的高度，粗加 $n\ln2$ 也可能过大。改在取短向量**之前**把正交补的行送回原坐标。二项式换元每列一范数至多 $2^n$，算子范数至多 $\sqrt{N_n}\,2^n$，故对数体积增加至多 $l(\ln(n+2)+n\ln2)\le 2ls\le 2rs^2$。在 (CL6) 的高度证明中原来只用了 $H-2r$，故原坐标对数体积仍至多 $s^2 H$。同一方盒遂给一件原坐标下 $\ln\|P\|_1\le 6H/g^2+\ln N_n$ 的整式。由 $n<d$、$\ln N_n\le2\ln(d+1)\le2H$ 和 P402 的因子高度，得 (CL5) 首行。

记 $\rho=4r/g,\ T'=1+8H/g^2+\ln(8\rho)\le20H/g^2$。由 $D<4L$ 及 (CL3) 得 $L>1000\rho T'$，因此 [P849](MAHLER_BRANCH.md) 应用于该 $S$、$m=1$、次数上界 $\rho$、$1+h_0$ 上界 $1+8H/g^2$，得光滑、绝对不可约及首行界内的唯一性。因上下界与 $s$ 无关，每个 (CL4) 都给同一个 $S$。再用 [P408 (C26)](CURVE_MASS.md)，由
$$
 h_0(S)+4\sigma+\ln(2\sigma)+1\le20H/g^2,\qquad
  100(4r/g)(20H/g^2)\le\epsilon^2 g^2 D
$$
即得 $|w/\sigma-g|\le\epsilon g$。第一式可用 $\ln(2\sigma)\le\sigma$ 和 $H\ge3r$。

### 2.3 按接触长度计

此处用 $l\le rs\le\epsilon n^2/100$，$\sigma\le\epsilon n/10$，均由 (CL4) 得到。在 (CL1) 中用
$$
   N_n-N_{n-\sigma}=\sigma(n+(3-\sigma)/2),\qquad \dim W_n\ge N_n-l .
$$
所以
$$
 I_s\ge \sigma n(1-\epsilon/20)(1-\epsilon/50)
                   \ge (1-4\epsilon)gs\sigma .
$$
余下上界来自 $S$ 单独的截断商，因 $w\le \sigma<n<s$。完整的两曲线仿射交点商维数至多 $d\sigma$，见 [P437 §1](LOG_DILATION.md)，再截断不增加维数。取 (CL4) 上端的整数部分至少为该端点的一半，得最后一个界。

## 3. 如何用 Mahler 量输入

对于依赖两轴的 $C$，取 $J=\ln(2d),\ T=1+h_0(C)+J$。由 [P885](SLICE_DISCRIMINANT.md) 可在 (CL3)–(CL4) 中用
$$
    H=h_0(C)+9(d^2 T J)^{1/3}+r(3+\ln(d/r)),\qquad
                 r\le (6\cdot10^5 d^2 T)^{1/3}.
$$
第二式是 [P432](GRAM_MULTIPLE.md) 对因子本身的初阶界。若尚不知 $r\ge1$ 而已知 $h_0(C)+9(d^2TJ)^{1/3}<gD$，则 $q\mid C(1,1)$ 即得。以上原式高度的作用是使接触估计对 $C$ 自身生效。只用 $I_s\le d\sigma$，仍停在 $dH$ 与 $D$ 的比较。以 $S=y-x^e,\ C=S+y^d$（此行用移心坐标，$d>e>1$）可见，若删掉高度和真点假设，光滑相交也能给出 $I_s=\min(s,de)$，因为第一式的商中 $y=x^e$。因此不能用两条曲线自身的奇点数直接替换相交长度。

## 4. 核查

本目录运行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/contact_length.py
```

在 857 个非空低次空间中有 592 个非平凡固定因子，566 个 (CL1) 严格，349 个相交长度小于只用固定因子得到的截断长度。检查理想商在各次的 2388 个 Hilbert 比例、262 个 (CL2) 强迫点，其中 173 个 $j<n$。用 $L=1,2,3$ 的真增量核 1035 条清分母整除，291 条在真点非零。另验 108 组 (CL3) 端点和更大高度的有理参数。小例验证局部代数和整除，不满足长截断的渐近条件。全部是底数算术，对四个 parity、固定 targets 和所有历史均无附加要求，没有删去零线或按投影替代高位事件。
