# 不要求短群有小生成元的非零目标交点估计

## 1. 单个移位的导数秩（P-NTAIL-421 · PROVED）

这条路径对非零目标工作。同一长、短阶的不同素数各自有其目标和陪集，不假定目标来自同一个小整数。用只读研究提出的单移位归一化，先在特征零上作秩估计，再对全部素数只构造一组小系数多项式。

设 $H,f,A,B,R$ 为正整数，$M=AB\ge R$。下标 $0\le a<A,\ 0\le b<B$，写
$$
 P_{ab}(T)=T^{fb}(1-T)^{Ha},\qquad
 \Omega=T(1-T),\qquad P=\operatorname{diag}(P_{ab}).
$$
输入为多项式列 $c=(c_{ab})$，各次数 $<R$，输出为
$$
 Q_l(c;T)=\Omega^l [u^l]\sum_{a,b}
       c_{ab}(T+u) P_{ab}(T+u)/P_{ab}(T),\qquad 0\le l<R .        \tag{J1}
$$
这是多项式。单项 $c_{ab}=T^i$ 的贡献为
$$
    \sum_{v=0}^l(-1)^{l-v}\binom{i+fb}{v}\binom{Ha}{l-v}
                      T^{i+l-v}(1-T)^v .                         \tag{J2}
$$
对 $\mathbb C\setminus\{0,1\}$ 中 $n$ 个互异点，按 $t^f$ 相同分簇。若各簇至少有 $4A$ 点且 $n\le R/100$，则
$$
  \operatorname{rank}_{\mathbb C}\big(c\mapsto
             (Q_l(c;t))_{t,\,0\le l<R}\big)\ \ge\ nR/100 .        \tag{J3}
$$

### 1.1 由核模生成常子空间

设秩 $E<nR/100$。写行 $\lambda_t=(1/P_{ab}(t))_{ab}$。在所有次数上取 $\mathbb C[T]$ 子模
$$
      \mathcal L=\{c:\ (T-t)^R\mid\lambda_t P c\text{ 对所有 }t\}.
$$
在次数小于 $R$ 的列上这正是核，因为 $\Omega(t)\ne0$。由低至高选择首项系数向量线性无关的列，次数记 $d_i$。最后一定选满 $M$ 列，因每个坐标向量乘 $\prod_t(T-t)^R$ 都在模中。任一模中列可用次数不超过自己的已选列逐次消首项，所以构成自由基，且任一多项式线性组合的次数是非零项中系数次数加对应 $d_i$ 的最大值。故
$$
               E=MR-\sum_i(R-d_i)_+=\sum_i\min(R,d_i).
$$
保留 $d_i<R$ 的列，弃去 $a_0\le E/R$ 列。对已留列用算子
$$
  \mathscr D=\Omega\partial_T+\operatorname{diag}(\Omega P'_{ab}/P_{ab}),
                    \qquad P\mathscr D c=\Omega(Pc)' .
$$
它将多项式列次数增加至多 1，令各 $\lambda_t P c$ 的初阶下降至多 1。只要有一列的导列未落入已有列在 $\mathbb C(T)$ 上的张成空间，就把该导列加入。至多加 $a_0$ 次停止。终止后列矩阵记作 $C$，其列次数和
$$
               L_*\le E+a_0(R+2a_0)\le3E .
$$
每个 $\lambda_t P C$ 的分量在 $t$ 仍至少有 $R-a_0$ 阶。$PC$ 的列空间在 $\partial_T$ 下稳定，因积法则、导列关系和 $\Omega$ 在域中可逆。取一个主元行子矩阵为单位阵的基，求导后主元行全零而各列仍在该空间，故导数为零。于是该空间是一个常子空间 $W$ 的标量扩张。令 $V$ 是消去 $W$ 的常行空间，$w=\dim V\le a_0$。

当 $\lambda_t\notin V$ 时，将其在 $W$ 上的限制取作一个对偶基的第一行。此常基下 $PC$ 的坐标矩阵行列式在 $t$ 至少有 $R-a_0$ 阶，故所有满列子式均如此。$P(t)$ 的对角元皆非零，故 $C$ 的满列子式也有此性质。取一个非零子式，其次数 $\le L_*$，从而这样的坏点至多 $3E/(R-a_0)<n/4$ 个。

### 1.2 两种首尾权的比较

至少有 $s\ge n/(2f)$ 个簇各含 $2A$ 个或更多好点。否则这些簇容纳少于 $n/2$ 点，其余各簇中至少一半是坏点。固定这样的一个簇，写 $\gamma=t^f$。同一 $(1-t)^{-H}$ 值在该簇最多出现两次，因为 $|t|$ 和 $|1-t|$ 均固定，两个圆心不同。由 Vandermonde 行列式非零，$\lambda_t\in V$ 迫使
$$
            e_a\otimes(\gamma^{-b})_{0\le b<B}\in V
                          \qquad(0\le a<A).
$$
由不同 $\gamma$ 再用 Vandermonde 得 $s<B,\ As\le w$，否则 $V$ 全空间。投到任何连续 $s$ 个 $b$ 上的秩也至少为 $As$。

坐标先按 $b$ 后按 $a$ 排。取 $V$ 一个具有不同首主元的行基，按起点由后向前处理各行，若末主元与已处理行重复，则用该行消去末主元。这不改变首主元，故最终首主元彼此不同且末主元也彼此不同。给每行的非零项取最小至最大的 $b$ 区间，宽度为右端减左端。最大与最小非零满行子式的 $b$ 权（所选坐标 $b$ 之和）的差，恰为宽度和。事实上非零行列式有至少一个非零乘积，其权逐行受限；全取首或末主元时三角子式分别取得两个端点。每个连续 $s$ 段至少与 $As$ 个区间相交，一个宽度 $k$ 的区间至多与 $k+s$ 段相交。因此宽度和至少为
$$
       As(B-s+1)-w s\ \ge sM/2 ,
$$
用 $w\le a_0<n/100\le M/10^4$。

另一方面，$PC$ 的非零满列子式都等于同一非零有理函数乘相应常数子式，列基取为 $W$ 的常基即可。其非零下标正是 $V$ 非零满行子式的补集，因为投到该组行上为同构等价于补集坐标向量的张成空间与 $W$ 交为零，亦即 $V$ 在补集上满秩。$P_{ab}$ 在 0 处的赋值是 $fb$。因此 $C$ 非零满列子式在 0 处赋值的最大最小差为 $f$ 乘上述宽度和。每个赋值在 $[0,L_*]$ 内，故
$$
             3E\ge fsM/2\ge nR/4,
$$
矛盾。证明没有要求不同簇的 $(1-t)^{-H}$ 互异。

### 1.3 代数核验

`python3 -I -B -S code/cluster_jets.py` 的 `ranks` 对八个小矩阵在有限域消元，秩和 794，另核 60 组参数。小矩阵取两个完整的同 $f$ 次方簇，保留每簇 $\ge4A$，有意不要求 $n\le R/100$，只检验公式和秩现象。定理范围由以上证明保证。

## 2. 同一对阶的全部高密度素数（P-NTAIL-422 · PROVED）

给定正整数 $H,f,d,R$，$H\ge3,\ 0<\rho\le1$。用 §1 的 $A=d+1,\ B=\lceil R/A\rceil,\ M=AB$，置
$$
     \tau=\lfloor\rho f/100\rfloor,\quad \ell=\ln(20H),
                  \qquad B_0=20R\ell.
$$
要求
$$
  \tau\ge32A,\quad 10^4 f\le R\le H,\quad
           H d^2\le fR\le4Hd^2,\quad R^3\ge10^{13}H^2 d .        \tag{J4}
$$
对任意有限批不同素数 $p$，$f,H\mid p-1$，每个指定任意 $t_p,C_p\in\mathbb F_p^\times$。写
$$
 T_p=\{t\in\mathbb F_p:t^f=t_p^f,\ (1-t)^H=C_p\},
 \qquad U=\sum_p\ln p .
$$
若 $U\le4H$ 且各 $|T_p|\ge\rho f$，则
$$
 \boxed{\displaystyle
    \rho f U\le fB_0+3\ell(10^{12}Hf/d+10RB_0)
                   +\tau U+\sqrt{27 f RB_0 U}.}                   \tag{J5}
$$
固定长阶为 9 或 25 的实际乘法阶时，$U\le4H$ 自动成立，因为这些不同素数的积整除相应的 $9^H-1$ 或 $25^H-1$。不要求 $f\mid H$。

### 2.1 同时产生整数多项式

对 $1\le n\le4R$，置
$$
               C(n)=\left\lceil10^{12}H^2d/(nR)\right\rceil .
$$
使用 §1 的所有整数系数列 $c$，各系数绝对值 $\le\exp C(n)$，并施加各素数上的多项式恒等式
$$
       \sum_{a,b} c_{ab}(S)P_{ab}(S)t_p^{-fb} C_p^{-a}
                                      =0\quad\bmod p .           \tag{J6}
$$
若 $t\in T_p$，两个归一因子之积正是 $P_{ab}(t)^{-1}$。所以 **每个** (J1) 在 $t$ 模 $p$ 为零，即使在不同素数使用完全不同的 $t_p,C_p$。要求的是整个多项式系数为零，能取全部 Hasse 导数。

有 $M\le2R,\ f(B-1)< fR/A\le4Hd$，(J6) 左端次数小于 $6Hd$，所有系数模 $p$ 的联合输出数对数至多 $28H^2d$。设有一批复点如 §1 分簇，每簇至少 $4A$ 点，共至少 $n/4$ 点。则满足 (J6) 的上述所有 $Q_l$ 不可能在这批点上同时消失。确实，可取完整若干簇使点数 $n'$ 介于 $n/800$ 与 $R/100$ 之间。如总数不足 $R/200$ 全取，否则取到首次达到 $R/200$，每簇至多 $f\le R/10^4$。由 (J3) 损失秩至少 $nR/10^6$。在每个系数只取 $0,\ldots,\lfloor\exp C(n)\rfloor$ 的盒中，若同时消失则每个 (J6) 的同像纤维之差在此核中。取自由坐标计数，联合输出数对数至少
$C(n)nR/10^6>28H^2d$，矛盾。

由 (J2)，$\deg Q_l\le 3R$，一范数至多 $MR\exp(C(n))(24Hd)^R$。取 $n=R$，人造足够多的复数完整簇，避开 0 和 1，得到一个非零多项式 $Q_*$（下标 $l$ 未指定）。其一范数对数至多 $B_0$，因为 $C(R)\le R$，$d\le H$。设首系数 $q$。$p\mid q$ 者至多收取 $f B_0$ 的 $\sum |T_p|\ln p$。下文仅看 $p\nmid q$。

将 $Q_*$ 取全部不同根并去掉 0 和 1。任一共轭稳定的子集对应首一有理因式 $F$，$qF$ 为整式。后者由两个本原整式相乘仍本原可知。按 [FIXED_LOGS §5.1](FIXED_LOGS.md) 的 Mahler 计算，
$$
    \ln|q|+\sum_{\alpha\ {\rm in}\ F}\ln^+|\alpha|\le B_0,\qquad
                   \ln\|qF\|_1\le B_0+3R\ln2\le2B_0 .           \tag{J7}
$$
使用共轭稳定性也可只在有理数上对多项式做 gcd 和因式分解，分簇大小在共轭下不变。$p\nmid q$ 时，模 $p$ 的成功点皆为去重去 0,1 后多项式的根。因各首一因式系数的分母都与 $p$ 互素，模 $p$ 后可相乘。

### 2.2 长簇的反复删根

每步把当前根中同 $f$ 次方的簇大小 $<\tau$ 者留至最后，剩余长簇根数记 $n$。若 $n>0$，用本 $n$ 的 (J6)。全部 $Q_l$ 的公共零点在这些根中少于 $n/2$ 个。否则再按 $f$ 次方分簇，丢去其中不足 $4A$ 者至多丢 $4An/\tau\le n/8$ 个，余下仍至少 $n/4$，与 §2.1 矛盾。

删去不是公共零点的根。这是共轭稳定子集。取所有现用 $Q_l$ 张成空间中至多 $3R+1$ 个原多项式作基，在系数 $0,\ldots,n$ 中取线性组合 $Q'$ 在每个新删根都非零。每个根只排一个超平面，盒计数足够。由上面的一范数界以及 $n\le4R,\ M\le2R,\ R,d\le H$，
$$
   \ln\|Q'\|_1\le C(n)+B_0 .
$$
删根因式 $qF$ 与 $Q'$ 互素。两整式所有模 $p$ 不同共同根个数乘 $\ln p$ 后的总和不超过其 resultant 的对数绝对值。因为 Sylvester 映射模 $p$ 的像在每一共同根求值为零，评价行按 Vandermonde 独立，余秩为 $k$ 时行列式被 $p^k$ 整除（按模 $p$ 行消元，提取 $k$ 个 $p$）。降次也成立，这里 $qF$ 首项不降。上一层的所有成功点仍满足 $Q'=0\bmod p$。因此落在删根因式的点收费至多
$$
       n(C(n)+B_0)+6RB_0\le 10^{12}Hf/d+10RB_0 ,
$$
由 $n\le3R,\ Hd^2\le fR$。长簇根数每轮至少减半，至多 $1+\log_2(3R)\le2\ell$ 轮。变短的簇会整簇留下，以后不会与其他保留簇有相同的 $f$ 次方。模 $p$ 有新重合也无妨，以上按上界收费。

### 2.3 末尾短簇

令 $F$ 为全部留下根的首一因式，$n=\deg F\le3R$，若为空则不必计。$qF,(qF)'$ 互素，用同一 resultant 界，成功点中的模 $p$ 重根贡献至多 $15RB_0$。对其余模 $p$ 简根中的成功点记数 $w_p$。写 $F$ 的复根为 $\alpha_i$，$1\le i\le n$。定义整式
$$
 \begin{split}
    B_*(Z)&=\operatorname{Res}_X(qF(X),
                  \operatorname{Res}_Y(qF(Y),Z+X^f-Y^f))\\
           &=q^{2nf}\prod_{i,j=1}^n(Z+\alpha_i^f-\alpha_j^f).
 \end{split}
$$
这个等式由首一式模下乘法的行列式或逐根计算得出，内层在 $X$ 的次数为 $nf$。取最低次非零系数 $C$。用 (J7) 得
$$
       \ln|C|\le n^2\ln2+2nf B_0\le3nf B_0.
$$
因为每个非零常项的模至多 $2\max(1,|\alpha_i|)^f\max(1,|\alpha_j|)^f$，首系数 $q$ 的费用已计入。

在任一 $p\nmid q$，每个上述简根逐位提升为 $\mathbb Z_p$ 中一个准确根，因导数是单位。此处只用到模 $p^j$ 逐位兼容的整数序列，解下一位时为线性方程。$F$ 可在此环中逐一提出对应首一线性因子，因其余简根与它的差为单位。故 $B_*$ 含有所有这些提升根两两组成的 $w_p^2$ 个首一线性因子的乘积，商仍在 $\mathbb Z_p[Z]$ 中（或用首一除法）。常项皆被 $p$ 整除，因所有成功根有相同 $f$ 次方模 $p$。对每个提升根，其准确 $f$ 次方相等的根数小于 $\tau$，因为 $\prod_i(V-\alpha_i^f)$ 是有理多项式，在特征零任何扩域上的最大根重数不变，由连续求导取 gcd 即可。故
$$
               v_p(C)\ge w_p(w_p-\tau).
$$
这里从线性因子中略去所有准确零常项，再取剩余积和商的最低非零项，不会有抵消。合计并用 Cauchy 得
$$
     \sum_p w_p\ln p\le\tau U+\sqrt{9 fRB_0 U}.
$$
加回重根的 $15RB_0$，可放入 (J5) 中长簇预留的最后 $\ell$ 份，得 (J5)。

## 3. 显式幂节省（P-NTAIL-423 · PROVED）

取
$$
 0<\varepsilon\le1/6,\quad \ln H\ge10^5/\varepsilon^2,\quad
          f\ge H^{1/3+\varepsilon},\quad \delta=\varepsilon/100.
$$
对 $H,f\mid p-1$ 的不同素数，设 $\sum\ln p\le4H$。若每个素数各自存在一对陪集和非零目标，使
$$
    \#\{x\in\mu_f:\ z-cx\in e\mu_H\}\ge H^{-\delta} f ,
        \qquad c,e,z\in\mathbb F_p^\times ,
$$
则
$$
                       \sum_p\ln p < H^{1-\delta}.                \tag{J8}
$$
这里 $\mu_k$ 是 $\mathbb F_p^\times$ 的 $k$ 次单位根群。证明中 $f$ 的上限可完全去掉。

**中段。** 先设 $f\le H^{2/3}$，用 $t_p=c/z,\ C_p=(e/z)^H,\ t=cx/z$，置
$$
   \rho=H^{-\delta},\qquad R=\lceil\sqrt{Hf}\,H^{-10\delta}\rceil,
        \quad d=\lfloor\sqrt{fR/H}\rfloor .
$$
有 $H^\delta\ge10^{100}\ell$。事实上 $\delta\ln H\ge1000/\varepsilon$，$x\mapsto\delta x-\ln(x+3)$ 在 $x\ge10^5/\varepsilon^2$ 递增，代左端用 $\ln(2\cdot10^5/\varepsilon^2)\le13+2/\varepsilon$ 即可。直接代入得
$$
 \frac12 H^{70\delta}\le d\le2H^{1/4},\quad
 \frac R f\ge H^{90\delta},\quad R\le 2H^{1-100\delta}\le H,
 \quad \frac{R^3}{H^2 d}\ge (f^3/H)^{1/4}H^{-25\delta}
                        \ge H^{50\delta}.
$$
例如 $d$ 的取整前下界为 $(f^3/H)^{1/4}H^{-5\delta}$，$\rho f/d\ge H^{1/12-\delta}/2$，故 (J4) 全成立。又 $RB_0\le80\ell H f H^{-20\delta}$。若 $U\ge H^{1-\delta}$，将 (J5) 右边除以 $\rho f U$ 至多为
$$
  80\ell H^{-17\delta}
 +6\cdot10^{12}\ell H^{-67\delta}
 +2400\ell^2 H^{-17\delta}+0.01
 +\sqrt{2160\ell}\,H^{-7.5\delta}<0.1 .
$$
这里首项用 $R\le2H^{1-100\delta}$，$\tau$ 项仅除以 $\rho f$。矛盾。

**其余。** 当 $f>H^{2/3}$，用 [COSETS (C1)](COSETS.md) 的 $s=1$，
$$
 H^{-\delta}\le1/f+4\max((H/f^2)^{1/3},H/p).
$$
因 $1/f+4H^{-1/9}<H^{-\delta}/2$，必有 $p\le8H^{1+\delta}$。又 $p\equiv1\bmod H$，故总对数至多 $8H^\delta\ln(8H^{1+\delta})<H^{1-\delta}$，由起点及 $H^\delta\ge10^{100}\ell$ 即得。

### 3.1 对实际低位的含义

若某批素数的某一轴阶为同一个 $H$，另一轴在已给定的低位状态下仍有恰好 $f$ 个可能值，且长轴未截短，则非零目标在剩余均匀环面上的条件密度为 $|T_p|/(Hf)$。所有能在**某个**这样的截面超过或达到 $H^{-1-\delta}$ 的素数之积对数小于 $H^{1-\delta}$，任一 parity 都适用。因为每个素数只需一组见证，所有见证可以彼此不同。若也截短长轴，应使用截短后的阶并另核 $U\le4H$，没有自动继承。未在 distortion 后的历史里假设独立。非零限制不可删，当 $z=0$ 且两群嵌套时整个短陪集可能逐点有解。

对于固定 $H$ 且 $f$ 只遍历 $H$ 的约数，这个结果还要乘可能的约数数目。对于一般的 $f$ 或很多不同的 $H$，(J8) **没有**给出相同的合并预算。例如对每个 $H$ 把这个上界除以 $H\ln(H+1)$ 后对所有 $H$ 求和仍发散。低于 $H^{1/3+\varepsilon}$ 的剩余短群也是缺口。

### 3.2 数值反查

`python3 -I -B -S code/cluster_jets.py`。`syzygies` 构造 30 张 (J6) 系数表，以 fibrekit 的阶与实际多点命中核验 10544 个 (J2)。`short` 核 63 个互素 resultant，21 个含同幂、异幂、模素数重根的最低非零系数，17 个在略去重复后仍有正的额外整除。`scales` 在中段两端及 $\sqrt H$ 共 12 组核指数，另 12 组有向界核常数。实测矩阵只核代数，显式起点用不等式证明。
