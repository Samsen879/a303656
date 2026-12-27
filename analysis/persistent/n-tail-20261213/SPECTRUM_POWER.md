# 在整个谱上同时降低秩

沿用 [FIXED_LOGS §4](FIXED_LOGS.md) 的 (F36)，$A=(a_0,b_0)=(9^L,25^L)$，$S=U^{-1}, T=U^{-2}V$，$\mathcal R=\mathbb Z[S,T]$，$\mathcal J$ 是相应整数湮灭理想。用 $n=\dim W$，$D=D_1(\mathcal R)$，$\lambda=(\ln D)/L$，即 [TORSION_RANK §§2–3](TORSION_RANK.md) 的量。先设 $n>0$。一个联合点可以有任意多个广义特征方向。只读协作者提出用一条同时通过所有点的关系的高次幂缩小谱，用原来的指数支付其系数代价。

## 1. 乘幂后商的高度与求值（P-NTAIL-403 · PROVED）

任取非零整数多项式 $G$，总次数 $d$，$h=\ln\|G\|_1$，$G(A)\ne0$。令 $r$ 为正整数，
$$
   W'=G(S,T)^r W,\quad n'=\dim W',\quad
   \mathcal R'=\mathbb Z[S|_{W'},T|_{W'}],\quad
   D'=D_1(\mathcal R') .
$$
空空间取 $D'=1$、高度为零。若 $E$ 是全部总次数 $\le N$ 的单项式，记 $h_N,h'_N$ 为在 $\mathcal R,\mathcal R'$ 对应的饱和行格对数体积。则
$$
      D'\mid D\mid D'G(A)^r,\qquad h'_N\le h_{N+rd}+n' r h .        \tag{P20}
$$
若 $G$ 通过 $(S,T)$ 的所有不同联合点，则
$$
         n'\le\frac{2(D_U+D_V)}r\le\frac{12\lambda L}{r\ln I},
                                                                    \tag{P21}
$$
其中 $D_U,D_V$ 是 (Z3) 的 Jordan 费用。

**证明。** $\mathcal J'$ 包含 $\mathcal J$，且 $G^r\mathcal J'\subseteq\mathcal J$，用整数理想求值即得整除。把 $\mathcal R'$ 作为整数模，乘以 $G^r$ 是到 $\mathcal R$ 的单射，因核恰由在 $W'$ 作用为零的式组成。故求 $h'_N$ 可在原环取 $G^r E$ 的像。

具体地取大表 $E_{N+rd}$ 在原环的饱和行阵 $V_0$，秩 $u$。用矩阵 $Q$ 将小表系数列变成乘 $G^r$ 后的大表系数列。$Q$ 的 Euclidean 算子范数至多 $e^{r h}$，因为它是单项式平移等距嵌入的加权和。令 $k=\operatorname{rank}(V_0Q)\le n'$。固定 $u-k$ 个大表中的标准列，使在 $V_0$ 下的像与 $V_0Q$ 列空间互补。按 [JET_INDEX §2](JET_INDEX.md) 的互补列论证，任取 $k$ 个小表列，乘 $V_0Q$ 后补齐的行列式是相应饱和小表子式的同一个非零整数倍。其平方和开方至多
$$
                   e^{h_{N+rd}}\,\|Q\|_{\rm op}^{k}.
$$
确实先取 $V_0$ 的最大子式向量，固定互补列只删去部分并换符号，随后应用 $Q$ 的 $k$ 阶外幂。后者算子范数至多 $\|Q\|_{\rm op}^k$，把 $Q$ 沿 $Q^{\rm tr}Q$ 的正交特征基表示即可。这样得到 (P20)，特别允许小表降秩。

在 $(U,V)$ 的每个联合广义空间上写成 $\zeta+u,\eta+v$，其中 $u,v$ 为交换幂零算子。逆由有限几何级数给出。$G$ 的消失使 $G(S,T)^r$ 每个非零项含 $u,v$ 的总次数至少 $r$。故其像包含于 $u^k W_\theta+v^k W_\theta$，$k=\lceil r/2\rceil$。块长 $d_0$ 对一个像贡献 $(d_0-k)_+\le\binom{d_0}2/k$，由 $\sum_{i=1}^{d_0-1}i\ge k(d_0-k)$。合计并用 (Z3) 即得 (P21)。这里可同样以 $(S,T)$ 两算子的 Jordan 量证明第一界，第二界使用的是 $(U,V)$。

### 1.1 反查

`python3 -I -B -S code/spectrum_power.py`。取
$$
 \mathbb Z[X,Y]/((X^h-1)^s,(Y-1)^t),\qquad
 G=(X^h-1)+w(Y-1),
$$
$h,s,t=1,2,3$，$w=-1,0,2$，$r=1,2,3,4$。在 $X^i(X^h-1)^j(Y-1)^k$（$i<h,j<s,k<t$）基上，逐列算出 $G^r$ 的像，用最大子式 gcd 比值算其中 $(X-a_0,Y-b_0)$ 子模的指数。324 项像秩以 $X,Y$ 的 Jordan 量核对，含 189 个零像。$L=1,2,3$ 的 972 次整除均合格，805 次 $D'<D$。188 项饱和高度按 Gram 行列式及子式 gcd 直接算，23 项小表降秩。测试的商只要求 (P20) 和 (P21) 的第一界所需的有限自由模和扭性。

## 2. 指数对不同扭点数的限制（P-NTAIL-404 · PROVED）

记 $m$ 为不同联合点的个数（每个复点只数一次），$b=\lceil\sqrt m\rceil$。在 (F36) 全部范围，
$$
         \boxed{\quad
         \lambda\le 10^{21}\frac{(bL)^{48/65}}{(\ln L)^{16/65}} .
          \quad}                                                   \tag{P22}
$$
更一般地，若有任一实数 $b\ge1$ 和一个非零整数多项式 $G$ 同时通过所有联合点，且
$$
                    \deg G\le4b,\qquad \ln\|G\|_1\le20\ln L,
                                                                    \tag{P23}
$$
则 (P22) 对这个 $b$ 成立，不预设 $G(A)\ne0$。特别地全部点重合于 $(1,1)$ 时，可取 $b=1$，允许局部代数有任意形状。空谱取 $\lambda=0$，以下证非空情形。

### 2.1 构造短 $G$

取 $b=\lceil\sqrt m\rceil$，$N=\binom{4b+2}2$，在总次数 $\le4b$ 的单项式上用 $m$ 个联合点逐点求值，得 $m\times N$ 复阵。行空间有理，因为全部共轭置换这组行，在共同圆分域内取唯一行阶梯形即可。若其秩 $k\le m$，从原阵取 $k$ 条独立行。它们各 $k$ 阶子式恰是相应饱和整行格的最大子式乘同一个非零代数整数 $\gamma$。确实比例取决于换基行列式，且饱和子式 gcd 为 1，故 $\gamma$ 是原阵子式的整线性组合。$\gamma$ 的某个共轭模至少为 1，因范数为非零整数。在该嵌入下每行长 $\sqrt N$，故饱和行格体积至多 $N^{k/2}$。由 [JET_INDEX §2.1](JET_INDEX.md) 的正交格等体积及方盒抽屉，存在非零整数核向量的对数一范数至多
$$
     \left(1+\frac{k}{2(N-k)}\right)\ln N\le1.1\ln N<20\ln L,
$$
因为 $8m<N\le60m\le60L^{10}$。这就给出了 (P23)。

### 2.2 分开真点消失和小指数

记 $X=L/\lambda$。由 (Z5) 及 $I\ge L^{215}$，
$$
             \lambda\le4\cdot10^4 L/\ln L,\qquad
                 X\ge(\ln L)/(4\cdot10^4).                       \tag{P24}
$$
若 $\lambda^2\le10^{10}bL$，则 (P22) 成立，用 $\ln L\le\sqrt L$ 即足。其余情形 $\lambda>10^5$ 且 $\lambda\ge200 b$，后者由 (P24) 知若 $\lambda<200b$ 则 $\lambda^2<8\cdot10^6 bL$。

若 $G(A)=0$，用 [FIXED_LOGS (F38)](FIXED_LOGS.md)，有
$$
     L\le10^{55}(4b)^{48/17}(21\ln L)(2\ln L)^{32/17}
                    \le10^{60} b^{48/17}(\ln L)^{49/17}.
$$
把 (P24) 的第一式取 65 次方，再对其中 $L^{17}$ 用这一界，得 (P22)，因为 $(4\cdot10^4)^{65}10^{60\cdot17}<10^{21\cdot65}$。

### 2.3 在剩余空间上重新取低次关系

以下 $G(A)\ne0$。取
$$
             r=\lfloor\lambda/(100 b)\rfloor,\qquad
             k=\lfloor\lambda/500\rfloor .
$$
按 (P20)–(P21)，$\ln|G(A)|\le4bL\ln25+20\ln L<14bL$，故
$$
  \ln D'>0.86\lambda L,\quad
  1\le n'\le\frac{12\lambda L}{r\ln I}\le\frac{2400 b L}{\ln I}.
                                                                    \tag{P25}
$$
对于 $N=2k+3$，$N+r\deg G\le0.045\lambda<n$，其中 $\lambda\le n\ln(a_0+1)/L<3n$ 由 $S$ 的特征式。由 [DUAL_SPECTRUM §2.3](DUAL_SPECTRUM.md) 的小表行高及 (P20)，
$$
 h'_k\le h'_N\le\lambda L+n'r\cdot20\ln L
                     \le(1+240/215)\lambda L<3\lambda L.
$$
若 $\mathcal J'$ 中有总次数 $\le 2k$ 的成员在 $A$ 非零，则对 $\mathcal R'$ 用 (J3) 的 $t=4$（$S-a_0$ 在有理化可逆），得到
$$
   4\ln D'\le h'_N+10(NL\ln25+3\ln N+\tfrac12\ln\binom{N+2}2)
         \le3\lambda L+40NL .
$$
这与 $N\le0.00403\lambda$ 和 (P25) 矛盾。故全部此类成员在 $A$ 消失。

现在 $k\ge\lambda/501$，由 $\lambda^2>10^{10} bL$ 得
$n'/k^2\le2400\cdot501^2/(10^{10}\ln I)<0.001$。
对 $\mathcal J'$ 用 [JET_INDEX (J6)](JET_INDEX.md) 的共同因子论证。这里未假设含某个原点的极大理想幂，只在其证明中需要一个在 $A$ 非零的理想成员，可用 $S|_{W'}$ 的特征式替代 $(X-1)^s$，仍在理想且求值非零。故有非常数整式 $C$，满足 $C(A)=0$ 及
$$
             d_C=\deg C\le 2 n'/(k+2)
                         \le 2.4\cdot10^6 bX/\ln I .
$$
在对数高度处使用 (J6) 证明中**提取共同因子以前**的抽屉整式 $P$。其次数 $\le k$ 且被本原的 $C$ 整除。用 (F38) 的因子估计，
$$
 \begin{split}
  h_0(C)&\le \ln\|P\|_1
    \le\frac{3\lambda L}{0.49 k^2}+\ln\binom{k+2}2
      \le2\cdot10^6 X ,
 \end{split}
$$
其中 $\ln\binom{k+2}2\le4\ln L$ 由 (P24)。再用 (F38) 于 $C$，由 $1\le4\cdot10^4 X$ 得
$$
 L\le 10^{55}
     \left(\frac{2.4\cdot10^6 bX}{215\ln L}\right)^{48/17}
        (4\cdot10^6 X)(2\ln L)^{32/17}
    \le10^{75} b^{48/17}X^{65/17}(\ln L)^{-16/17}.
$$
代回 $X$，$75\cdot17<21\cdot65$，即 (P22)。

### 2.4 数值检验与限制

`python3 -I -B -S code/spectrum_power.py` 的 `constants` 逐项核上述常数和取整、199 个初段 $m$ 及 600 个 Jordan 块不等式。整数商及秩的独立检验见 §1.1。此处 $b$ 衡量通过联合点的低次条件，不是原问题的阶 $H_p$。即使 $b=1$，(P22) 的 $L^{48/65}$ 仍大于平方根量级，不能据此宣称 $\ln\gcd(9^L-1,25^L-1)$ 有次线性上界。

## 3. 把曲线接触阶分配到各联合点（P-NTAIL-405 · PROVED）

取有限维有理空间 $E$ 上两个交换的可逆算子 $U,V$，特征值全是单位根。设 $S=U^{-1},T=U^{-2}V$。以下联合点 $\theta$ 指 $(S,T)$ 的复特征对，对应的广义空间记 $E_\theta$。在这个空间内对 $U,V$ 的 Jordan 块长各取二项式 $\binom j2$，合计为 $D_\theta$。取不可约 $C\in\mathbb Q[X,Y]$，$d=\deg C>0$。假定整数 $k\ge16d$ 满足

* $\deg H\le k$ 的任意有理式 $H\in\mathbb Q[X,Y]$ 若 $H(S,T)=0$，则 $C\mid H$。
* 存在非零 $G_0\in\mathbb Q[X,Y]$，$\deg G_0\le k/16$ 且 $G_0(S,T)=0$。

写 $m_\theta=\operatorname{ord}_\theta C,\ M_C=\sum_\theta m_\theta,\ Z_C=\sum_\theta\sqrt{m_\theta D_\theta}$。则
$$
 \boxed{\qquad M_C>0,\qquad
   d^2\le \max\{4 M_C,46 Z_C^2/k^2\}
      \le M_C\max\{4,46\textstyle\sum_\theta D_\theta/k^2\} .\qquad} \tag{P26}
$$
因此大 Jordan 块若全在曲线以外，不能提高第二项。此处不需要 $C$ 绝对不可约。过局部截断商选低次式的思路来自只读研究，以下给各点独立配阶。

### 3.1 在曲线模局部幂上插值

写 $G_0=Q_0 C^a$，$C\nmid Q_0$，$1\le a\le k/(16d)$。若 $M_C=0$，则 $C(S,T)$ 可逆，$Q_0(S,T)=0$ 与第一条冲突。以下只证 $0<M_C\le d^2/4$ 的情形。对 $m_\theta>0$，若 $Z_C>0$ 令
$$
     l_\theta=1+\left\lfloor\frac{d^2}{4Z_C}
                              \sqrt{D_\theta/m_\theta}\right\rfloor ,
$$
否则全部取 1。于是 $\sum m_\theta l_\theta\le d^2/2$。在 $\theta$ 点的极大理想记 $\mathfrak m_\theta$。要求 $\deg P\le d-1$，且
$$
             P\in (C)+\mathfrak m_\theta^{l_\theta}
                           \qquad (m_\theta>0).
$$
每点所需的标量条件数至多 $m_\theta l_\theta$。事实上模 $\mathfrak m_\theta^l$ 后乘 $C$ 的像维数是 $n_{(l-m_\theta)_+}$，$n_j=j(j+1)/2$，用初阶相加即可。方程合计少于 $d(d+1)/2$ 个。条件在共同圆分域上且随共轭置换，因为各联合空间的两算子块长在共轭下不变。故有理零空间中能取非零的 $P$，于是 $C\nmid P$。

### 3.2 对同一个像秩作上下估计

置 $s=\lfloor k/(2d)\rfloor,\ h=\lfloor7k/16\rfloor$，取
$E_1=Q_0(S,T)P(S,T)^s E$。若 $H$ 次数至多 $h$ 且在 $E_1$ 上湮灭，则 $Q_0P^s H$ 的次数至多 $k$，由第一条必须 $C\mid H$。因此两算子在 $E_1$ 上生成的代数维数至少为
$$
       \binom{h+2}2-\binom{h-d+2}2=d(h+1)-\binom d2
                  \ge13dk/32.                                   \tag{P27}
$$
而两个交换算子生成的代数维数至多为空间维数。这里给一个直接证明，避免假定有循环向量。扩域至复数不改变矩阵列的秩。固定第一个算子，在其每个 Jordan 块上取相同的幂零部分、各块改用互异特征值，得到与它交换的 $B$。$B$ 有循环向量 $v$，每块取一个生成元后求和即可，因各块最小多项式两两互素。把第二个算子 $A_2$ 换成 $A_2+tB$。向量 $v$ 的逐次幂张成行列式最高系数非零，故除有限个 $t$ 外该新算子仍有循环向量。因此其交换子空间维数至多为 $\dim E_1$，因任意通勤矩阵由它在 $v$ 的值确定。两个算子仍交换，生成的每个单项式都在该空间。把任一批单项式按系数拉直，阶数大于 $\dim E_1$ 的子式是关于 $t$ 的多项式，故在 $t=0$ 时也为零。空空间的情形直接。这样 (P27) 亦为 $\dim E_1$ 下界。

上界逐点求。在 $m_\theta=0$ 处，$Q_0$ 直接湮灭该块。其它点在展开 $Q_0P^s$ 时含 $C$ 至少 $a$ 份的项均消失，其余项有至少 $s-a+1\ge7k/(16d)$ 个 $\mathfrak m_\theta^{l_\theta}$ 因子。按 (P21) 的 Jordan 块论证，
$$
 \dim E_1\le
  \sum_{m_\theta>0}\frac{2D_\theta}{l_\theta(s-a+1)}
           \le\frac{128 Z_C^2}{7dk}.
$$
$Z_C=0$ 时第一上界已为零。结合 (P27) 和 $4096/91<46$ 得 (P26)，第二界是 Cauchy。

### 3.3 有效推论

对 §2.3 的情形，即 $\lambda^2>10^{10} bL,\ G(A)\ne0$，取 $E=W'$。从 $\mathcal J'_{\le k}$ 公因子中任选一个在 $A$ 消失的有理不可约因子 $C$，均有
$$
 \boxed{\qquad
       \lambda\le10^{30}(M_C L)^{24/41}(\ln L)^{8/41} .
       \qquad}                                                    \tag{P28}
$$
此处 $M_C$ 只计 $W'$ 上各点。确实 $n'<0.001k^2,\ d\le2n'/(k+2)<k/16$，且 $\binom{\lfloor k/16\rfloor+2}2>0.001 k^2$。作用在 $W'$ 上的两算子代数维数至多 $n'$，故有 $G_0$。每个 Jordan 费用都等于对应去特征值后各正次幂的秩和，限制到不变子空间只减。代入 (Z3)、$X=L/\lambda\ge\ln L/(4\cdot10^4)$、$k\ge\lambda/501$ 得
$$
 d^2\le M_C\max\{4,46\cdot6\cdot501^2 X/(215\ln L)\}
                \le 2000^2 M_C X/\ln L .
$$
仍有 $h_0(C)\le2\cdot10^6X$，因为取因子不增加 Mahler 量。用 (F38) 给
$$
 L\le10^{72} M_C^{24/17} X^{41/17}(\ln L)^{8/17}.
$$
这就是 (P28)。在只剩一个点且 $C$ 在它光滑时，$M_C=1$。若高重奇点集中则不能用这一特例。这里没有将 (P28) 的条件扩张至所有 $G$，其幂次仍高于 $1/2$。

### 3.4 反查

`python3 -I -B -S code/contact_degree.py`。第一组用
$(X,Y)=(1+z^m,1+z^d)$ 截断至 $z^{dk+1}=0$，$1\le m<d\le29,\ (m,d)=1$，$C=(Y-1)^m-(X-1)^d$，在 $(1,1)$ 上有重数 $m$。代入次数至多 $k$ 时截断不丢项，按 $Y-1$ 幂低于 $m$ 作除法后各项 $z$ 次数不同，故核恰为 $C$ 的倍数。$U=X^{-1},V=YX^{-2}$ 去特征值后均从 $m$ 次开始。以 $P=(Y-1)^{d-1}$ 核像秩，共 1076 例含 964 个奇点。第二组用 $Y=X^d$，$X$ 在 $1,-1$ 两点截断，长度和为 $dk+1$，由一元根数含重数得核。按实际 Jordan 费用算 324 次配阶与秩夹界，244 次分到不同阶。另核取整和 (P28) 所有数值常数。
