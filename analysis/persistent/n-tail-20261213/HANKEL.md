# 在 3 进端数可分辨的求值

针对 [POWER_CHORD](POWER_CHORD.md) 和 [RANK_LIFT](RANK_LIFT.md) 遇到的同一个困难，若把支撑放宽并用抽屉压低系数，无论核有多大，仍须保证所用整数值非零。这里把这一点化为二维幂表上能有多少个相互可分辨的求值。先证明在完整行上能填满所有 3 进位，再准确定位三角支撑少掉的部分。Hankel 和 3 进 determinant 的思路由只读复核提出。本篇不使用未核实的线性对数定理。

## 1. 整行小剩余不可能（P-NTAIL-348 · PROVED）

$|x|_A$ 在本篇专指到 $A\mathbb Z$ 的欧氏距离，$A$ 为正整数，素数赋值另用 $v_3$。取正整数
$$
 m\ge1,\quad w=1+\lceil\ln m\rceil,\quad J=10^{22}m^3w^2,\quad
 L\ge10^{25}m^5w^2,\quad a=9^L,\quad b=25^L.
$$
则对任意 $h\in\mathbb Z$ 有
$$
        \max_{0\le j\le J}|h b^j|_a\le a e^{-L/m}
                             \quad\Longrightarrow\quad a\mid h . \tag{H6}
$$
允许 $3\mid h$。$J$ 不依赖 $L$。

### 1.1 模 3 的几何级数给出特征零短递推

反设 $a\nmid h$。约去 $h,a$ 的最大公因数，分母记为 $q=3^e>1$，余下分子记为 $h'$。取 $z_j$ 为 $h'b^j\bmod q$ 的最小绝对值代表，非零且 $|z_j|\le q e^{-L/m}$，故
$$
                     L/m\le\ln q\le 2.2 L .
$$
矩阵 $(z_{i+j})$ 的任意 $k$ 阶子式（下标均在已知范围）被 $q^{k-1}$ 整除，因每列模 $q$ 是第一列的倍数。$k=4m$ 时绝对值至多 $k!(q e^{-L/m})^k<q^{k-1}$，用 $\ln k!\le k^2$。所以从行号 $0,\dots,k-1$ 和列号 $0,\dots,J-k+1$ 的阵得一个递推。取最小 $d<k$ 使有不全为零的本原整数系数满足
$$
    Q(Z)=\sum_{i=0}^d c_i Z^i,\qquad
    \sum_{i=0}^d c_i z_{i+j}=0\qquad(0\le j\le J-d).
$$
$d\ge1$，容许 $c_d=0$，用 $j=0$ 有 $q\mid Q(b)$。

令 $N_0=J-d+2,\ R=N_0-d$。矩阵 $U=(z_{i+j})_{0\le i<d,\,0\le j<N_0}$ 的秩恰为 $d$，否则 $d-1$ 也合格。其核有 $R$ 个独立向量，即 $Z^iQ(Z)$（$0\le i<R$）的系数行，记此行阵为 $W$。其 $R$ 阶子式的 gcd 为 1，因为在任何素域 $Q$ 都非零，移位仍独立。$U$ 的 $d$ 阶子式与 $W$ 的互补子式按列重排的符号成比例。直接看，调列使 $U$ 前 $d$ 列可逆，把两阵分别作行变换到 $(I_d,C),(-C^{\rm tr},I_R)$，两侧余子式均为同一 $C$ 子式带符号。故比例数为被 $q^{d-1}$ 整除的非零整数。用 Gram 体积平方等于全部最大子式平方和（按行列式展开，重复列相消），得
$$
       \sqrt{\det WW^{\rm tr}}\le
                 \frac{(\sqrt{N_0}q)^d}{q^{d-1}}=N_0^{d/2}q.        \tag{H7}
$$

写 $\mathfrak M(Q)=|c|\prod_\alpha\max(1,|\alpha|)$，其中 $c$ 为实际首项，$\alpha$ 为全部复根，计重。对任意多项式，该量不超过系数二范数。将 $|\alpha|>1$ 的因子 $Z-\alpha$ 换成 $1-\bar\alpha Z$，保持单位圆上的模，因而保持系数平方和（用次数以上的单位根上均方），而新首项模正是此量。$W$ 的每行与前面各行任意线性组合的差都为 $Q$ 乘首一式，故正交化每步长度至少 $\mathfrak M(Q)$。另一方面任一 $P$ 有 $\|P\|_1\le2^{\deg P}\mathfrak M(P)$，逐根相乘即得。

把 $Q$ 分解成整系数本原不可约因子 $P$，重复照列，有
$$
    \sum_P \ln\|P\|_1
      \le d\ln2+\big(\ln q+\tfrac d2\ln N_0\big)/R
      <2\ln q/J .                                                  \tag{H8}
$$
这里 $R>.99J,\ \ln N_0<60w,\ \ln q/J\ge1000m$。尤其 $Q(b)\ne0$，否则有因子 $Z-b$，违背 (H8)。$Q$ 为非零常数也与 $q\mid Q(b)$ 及本原性矛盾。从 $q\mid Q(b)$，那些 $v_3P(b)<\ln q/(2d\ln3)$ 的因子一共用去不足一半。因此存在一个非常数因子满足
$$
  M=v_3P(b)\ge\frac{\ln q}{2d\ln3}>\frac L{12m^2},\qquad
            H=\ln\|P\|_1\le5M/J .                                \tag{H9}
$$
直接按 $M$ 加权平均即可。又 $M\le(H+d\ln b)/\ln3\le14mL$。

### 1.2 用平移格排除 (H9)

取
$$
 S=10^5 m w,\quad T=\lfloor M/(4S)\rfloor,\quad N=ST,\qquad
 I=\lfloor T/(10^4m)\rfloor,\quad J_1=10^6m S.
$$
有 $T\ge L/(96m^2 S),\ M/8\le N\le M/4,\ I<L,\ IJ_1\ge50N$。取 $P$ 的一个复根 $\alpha\ne0$。在 $0\le i<I,\ 0\le j<J_1$ 的整格上取
$$
              x=i+Lj,\qquad y=25^i\alpha^j .
$$
$x$ 两两不同。$y$ 也两两不同，若相同，则清分母后 $P$ 整除 $25^{i-i'}Z^{j-j'}-1$ 所得的整二项式，特别地
$$
       M\le v_3(25^{|i-i'+L(j-j')|}-1)
          =1+v_3(i-i'+L(j-j'))\le 1+\ln(2LJ_1)/\ln3
$$
与 (H9) 相反。第二步用 [UNIT_BOX §1.1](UNIT_BOX.md) 的二项式展开。此处 $\ln(2LJ_1)\le\ln L+30w$，下端代入即足，$L/\ln L$ 递增。

行 $\binom{x}{r} y^s$，$0\le r<T,\ 0\le s<S$，列取上述格点。与 [TOWER §1](TOWER.md) 的半格证明一样有满行秩，现核实长宽不同时的细节。若否，则存在非零 $F(X,Y)$ 次数分别小于 $T,S$ 在整格消失，除尽 $Y$。取 $i<I/2,\ j<J_1/2$ 作平移参数，所有
$$
            F(X+i+Lj,\,Y25^i\alpha^j)
$$
在同一半格消失。半格点数至少 $12N$。若某不可约因子为全部平移共有，则至少 $12N$ 个逆平移均整除 $F$。任两者不可相伴。差平移的加常数非零，对乘常数须多加一条检查。当 $\alpha$ 非实，两个 $y$ 的商虽非 1，却可能是非平凡单位根。但若一个非单项式因子在此差平移下只变一个常数倍，则对**每个**非零的 $Y$ 系数比较 $X$ 的首项，该系数多项式在一个非零平移下保持，故只能是常数。因子于是只含 $Y$，在复数域中形如 $Y-\beta$，$\beta\ne0$。它变成常数倍要求乘常数为 1，仍矛盾。因 $12N>T+S$，共有因子不可能。取这些平移的一个线性组合与 $F$ 互素（用各次幂作系数，对每个因子避开有限多个标量）。若只含 $X$ 由不同 $x$ 数目即矛盾，否则如 [NEWTON_BOX §1.2](NEWTON_BOX.md) 用 resultant，次数小于 $2N$，也不可能。满秩得证。

固定一个非零的 $N$ 阶子式，将 $\alpha$ 换为 $Z$，得 $D(Z)\in\mathbb Z[Z]$，$D(\alpha)\ne0$，所以整数 $\mathcal R=\operatorname{Res}(P,D)$ 非零。

### 1.3 同一 resultant 的两侧

在 $D(b+W')$ 中看次数低于 $c=\lceil N/2\rceil$ 的系数。逐列展开，至少 $N/2$ 列取常项，这些列的行函数为
$$
    \binom xr 25^{sx}
      =\binom xr\sum_{\nu=0}^{2LJ_1}\binom x\nu(25^s-1)^\nu .
$$
这是逐点等式，因为 $x$ 是该范围内的非负整数。右边作为 $x$ 多项式的 $x^n$ 系数赋值至少 $n/2-r$。事实上 $\nu\ge n-r$，$v_3(t!)=\sum_{i\ge1}\lfloor t/3^i\rfloor\le t/2$，且 $3\mid25^s-1$。常项这些列在展开中选到的 $x$ 次数必须不同，否则系数向量相同。其它列保留整数系数。因此每个所考察的系数的赋值至少
$$
                 N^2/16-N/8-NT>N^2/32 .
$$
令 $E=\lfloor N^2/32\rfloor$，则 $D(b+W')\equiv (W')^c U_1(W')\bmod 3^E$。两个输入同时平移不改变 resultant，可由对第一多项式的复根求乘积得到。若 $\deg D<c$，直接从第二输入全系数被 $3^E$ 整除即可。其余情形以原次数写 Sylvester 行列式，低项去掉不改变模 $3^E$ 的值，乘积公式给出因子 $P(b)^c$。由于 $cM\ge E$，得 $\ln|\mathcal R|\ge E$。

反之，$\deg D\le NSJ_1$。在 $\|D\|_1$ 中每列每元的绝对系数和至多 $(2e_{\rm nat} L J_1/T)^T 25^{IS}$，这里 $e_{\rm nat}=\exp(1)$，由 $\binom xr\le(e_{\rm nat} x/r)^r$ 及单调性。行列式展开后用 Sylvester 各行的二范数上界，
$$
  \frac{\ln|\mathcal R|}{N^2}\le
   \frac{d\ln N}{N}+\frac{d\ln(2e_{\rm nat}LJ_1/T)}S
        +\frac{dI\ln25}T+\frac{J_1 H}T <0.005 .                    \tag{H10}
$$
四项分别小于 $10^{-5},0.0024,0.0014,0.00041$。用 $N\ge10^{22}m^3$、$2e_{\rm nat}LJ_1/T\le6\cdot96\cdot10^{16}m^5w^2$（对数小于 $60w$）、$I\le T/(10^4 m)$、$H/T\le40 S/J$。这与下界矛盾，故 (H6) 成立。

### 1.4 数值反查

`python3 -I -B -S code/hankel_box.py`。69 套有限递推的最小长度为 1、2、3、4 的分别有 7、6、7、49 套，验证全部 567 个互补子式的比例整除、模几何级数条件和体积型两侧。另在小格上由逐值 determinant 的前向差分恢复 $D(b+W')$，用 $Z=-1$ 的数值反查。211 个系数的整除和 16 个二次 $P(b+W')=(W')^2+3^M$ 的 resultant 下界均通过。小测试未达到 (H6) 的起点。

## 2. 填满每一行与剩下的边界（P-NTAIL-349 · PROVED）

沿用 §1。$I$ 为任意正整数，$\rho=e^{-L/m}/2$，$U=\lceil e^{2L/m}\rceil$。有以下两个结论。

1. 对每个模 $a^I$ 的余类，存在
$$
                \sum_{0\le i<I,\ 0\le j\le J} c_{ij}a^i b^j
$$
落在这个类，$0\le c_{ij}\le4m(U-1)$ 均为整数。
2. 对三角支撑则要留下一个可精确表述的例外。令
$$
 \begin{split}
   \mathcal B_I&=\{(i,j)\in\mathbb Z_{\ge0}^2:a^i b^j\le a^I\},\\
   \mathcal E_I(\rho)&=\{h\bmod a^I:\ \forall 1\le r\le I,\
       0\le j,\ b^j\le a^r,\quad |h b^j|_{a^r}\le\rho a^r\}.
 \end{split}                                                       \tag{H11}
$$
$h$ 总取整数，$r,j$ 也取整数。置 $B_I=\#\mathcal E_I(\rho)$，有
$$
     B_{I+1}\le B_I\quad(I\ge2J),\qquad B_I\le a^{2J}.
$$
在相同三角支撑取整数 $0\le c_{ij}\le C=4mI(U-1)$，至少得到 $a^I/(B_I+1)$ 个不同的模 $a^I$ 余类。

**证明。** 逐项给系数取 $4m$ 个独立均匀数字 $0,\dots,U-1$ 之和。任意 $h\not\equiv0\bmod a$，由 (H6) 有一项在该频率下单个数字的特征函数模小于 $a/(2U |h b^j|_a)\le e^{-L/m}$（第一处可取非严格），用几何级数和 $|\sin\pi t|\ge2\|t\|$，$\|t\|$ 为到最近整数距离。故全部非零频率的模之和小于 $a e^{-4L}<1$。用单位根几何和写各余类的指示函数，知每个类的概率为正。逐次表示最低一位，减去所得的实际整数后除以 $a$ 再作下一位即得 1。

对 2，$h_1,h_2$ 若在 (H11) 同时合格，且不同而模 $a^{2J}$ 相同，写 $h_1-h_2=a^s h_0$，$a\nmid h_0$，$2J\le s<I$。取 $r=s+1$，则 $b^J\le a^r$，所有 $0\le j\le J$ 有 $|h_0 b^j|_a\le2\rho a$，矛盾。于是截去任意深度到 $2J$ 均为单射，截短时保持合格，得到两个基数界。三角支撑的频率 $h\notin\mathcal E_I(\rho)$ 时取违规的 $r,j$，该项 $i=I-r$，对应单个数字的特征函数模小于 $e^{-L/m}$。改成每个系数用 $4mI$ 个独立数字的和，和式的模相乘。非例外频率的总贡献小于 1，故每个余类概率不超过 $(B_I+1)/a^I$。

`code/hankel_box.py` 附带的 24 个小行盒采用 $L=1,2$ 和自行缩短的行宽、数字集，其中 16 个能填第一位，全部可继续填满两位，另 8 个第一位已缺。不能把条件 1 中最后一列的实际大小当作仍不超过 $a^I$。
