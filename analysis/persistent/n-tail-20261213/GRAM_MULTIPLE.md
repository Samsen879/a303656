# 用 Mahler 量控制短倍式，再排除大 gcd 下的低曲线

## 1. 方盒平移格的体积（P-NTAIL-432 · PROVED）

令 $C\in\mathbb Z[X,Y]$ 为次数 $u\ge1$ 的有理不可约多项式，不是坐标因子，$h_0$ 为其对数 Mahler 量，$K=h_0+\ln(2u)$。则存在非零整数倍式 $G$（即 $C\mid G$）满足
$$
 \deg G\le3u,\qquad
       h=\ln\|G\|_1\le110K,\qquad
       m^3\le6\cdot10^5 u^2 K,\quad
       m=\operatorname{ord}_{(1,1)}G .                            \tag{G1}
$$
因此同一初阶上界对 $C$ 本身也成立。关键在于小高度对一个**整倍式**成立，不用把 $h_0$ 当成 $C$ 自身的一范数上界。这一方法来自只读研究对 Gram 体积的建议。

### 1.1 取出方盒行

交换变量使 $u_y=\deg_Y C\ge u/2$，记 $u_x=\deg_X C$。下文可先去整数内容，或在证明中保留内容。置
$$
    q=20u+1,\quad N=(q+1)u+1,\quad
    P_Z(t)=t^{-l} C(t,Zt^q),\quad r=\deg_t P_Z ,
$$
其中 $l$ 取最低幂次，$0\le l\le u$ 由 $Y\nmid C$。有
$$
            4u^2< qu/2-u\le r\le(q+1)u,\qquad N+r\le45u^2.
$$
在 $\mathbb Q(Z)[t]$ 上 $P_Z$ 不可约且无重根，因为代换在 Laurent 环上可逆，且去单项式后关于 $t$ 有正次数和非零常数，局部化到有理函数域保持不可约性。

取 $N$ 个行向量为 $t^s P_Z(t)$ 的系数表，$0\le s<N$，列标 $0,\ldots,N+r-1$。选行集 $I=\{i+qj:0\le i,j\le u\}$，相关列集 $J$ 取满足
$$
       k+l=i'+qj',\qquad 0\le i'\le u+u_x,\quad0\le j'\le u+u_y
$$
的列标 $k$。所选行全支撑在 $J$ 内，且 $q>2u$ 保证编码不重合。$|Z|=1$ 时，分别在行乘 $Z^j$、在列乘 $Z^{-j'}$，这部分等距变为二元方盒移位 $X^iY^j C$ 的系数表（补齐恒零列）。它们张成的平行体体积记为 $V_0$，等于行 Gram 行列式的平方根，不依赖 $Z$。

余行投到 $J$ 外后在 $\mathbb Q(Z)$ 上满行秩。若不然，存在非零 $A(t)$ 只用余行下标，使
$$
              t^l P_Z(t) A(t)=F(t,Zt^q)
$$
且 $F\in\mathbb Q(Z)[X,Y]$ 次数分别至多 $u+u_x,u+u_y$。在 $P_Z$ 的 $r$ 个不同非零根上，$C,F$ 都消失。若 $C\nmid F$，以 $Y$ 消元的非零 resultant 的 $X$ 次数至多
$u_x(u+u_y)+u_y(u+u_x)\le4u^2<r$，矛盾。这里 $C$ 在纯超越扩张后仍不可约，由本原性清分母再比较 $Z$ 次数即知。故 $F=C\cdot F_1$，后者商在各变量的次数至多 $u$，则 $A(t)=F_1(t,Zt^q)$ 只用 $I$，矛盾。

取余行在 $J$ 外一个非零最大行子式 $\beta(Z)\in\mathbb Z[Z]$。全体行的体积记为 $V(Z)$。按所选行在 $J$ 内的所有最大子式分别配上上述固定的余列，所得全子式都是两个子式的乘积。用 Cauchy–Binet（即 Gram 行列式按列集展开成子式模方和）给
$$
                         V_0|\beta(Z)|\le V(Z).                   \tag{G2}
$$

### 1.2 用互补子式求全体积上界

除去有限多个 $Z$，$P_Z$ 的首系数 $a_r$ 非零，有 $r$ 个不同根 $\alpha_i$。行矩阵的右核由 $(\alpha_i^j)_{0\le j<N+r}$ 张成。每个 $N$ 阶子式是
$$
   \pm a_r^N\,
   \frac{\det(\alpha_i^j)_{1\le i\le r,\,j\in J'}}
        {\prod_{i<k}(\alpha_k-\alpha_i)},
$$
$J'$ 是其列集的补。因为互补满秩子式成同一比例（化为 $(I\mid A)$ 和 $(-A^\top\mid I)$ 后直接展开），取末 $N$ 列给出上述归一化。按行 Euclidean 范数估分子，且
$|\operatorname{disc}P_Z|=|a_r|^{2r-2}\prod_{i<k}|\alpha_i-\alpha_k|^2$，得到
$$
 \ln V(Z)\le (N+r-1)\ln\mathfrak M(P_Z)
       +\tfrac r2\ln r+\tfrac{N+r}{2}\ln2-\tfrac12\ln|\operatorname{disc}P_Z|.
$$
这里 $\mathfrak M$ 为未取对数的 Mahler 量，子式数至多 $2^{N+r}$。判别式是非零整数多项式，因可对 $P_Z,\partial_t P_Z$ 作 Sylvester 行列式再除去首项及符号。

对 $|Z|=1$ 取平均，$\ln|\beta|$ 和判别式对数的平均非负。由 [FIXED_LOGS §5.1](FIXED_LOGS.md) 的积分，$\ln\mathfrak M(P_Z)$ 的平均是 $h_0$，对每个单位圆上的 $t$ 先将 $Z$ 旋转 $t^q$ 即可。结合 (G2)，
$$
     \ln V_0\le(N+r-1)h_0+\tfrac r2\ln r+\tfrac{N+r}2\ln2
                 \le100u^2 K .
$$
最后用了 $N+r\le45u^2,\ r\le22u^2$。

### 1.3 取整倍式与其初阶

实张成空间维数 $k=(u+1)^2$。在一组正交单位坐标上，边长略大于 $V_0^{1/k}$ 的立方体体积大于格基本平行体。按平行体取余有两点重叠（将各部分的体积相加），差给非零格点，令边长下降取极限，离散性给长度至多 $\sqrt k\, V_0^{1/k}$。格点对应上述平移的整数线性组合 $G$，一范数再乘至多 $2u+1$，有 $h\le 100K+\ln((u+1)(2u+1))\le110K$，次数 $\le3u$。

若初阶 $m>0$，记 $D=\deg G$。对 $|\theta_i|\le m/(\exp(2)D)$，考察 $t\mapsto G(e^{it\theta_1},e^{it\theta_2})$。前 $m$ 项 Taylor 系数为零，$m$ 阶导数绝对值至多 $\exp(h)(m/\exp(2))^m$。由积分余项和 $m!\ge(m/\exp(1))^m$，在 $t=1$ 至多 $\exp(h-m)$。在全单位环面至多 $\exp h$，Mahler 对数非负，故
$$
       m^3\le \pi^2\exp(4)D^2h
                  \le 550\cdot9\cdot110 u^2 K<6\cdot10^5u^2K .
$$
用 $\pi<22/7$（对 $x^4(1-x)^4/(1+x^2)$ 在 $[0,1]$ 积分得 $22/7-\pi>0$）及 $\exp(1)<2.72$（阶乘级数）。这给出 (G1)。

### 1.4 数值反查

`python3 -I -B -S code/gram_multiple.py`。29 个次数至 6 的方盒，116 个点的余行投影满秩，58 个相位下核 Gram 矩阵，8 个核 (G2) 所需子式体积不等式。另以指定互异整数根逐一验算 1510 个互补子式及 12 个 Gram 体积，35 个真点倍式的初阶，21 组体积常数。小例不代替几乎处处的单位圆积分。

## 2. 大 gcd 排除短关系（P-NTAIL-433 · PROVED）

取正整数 $L,v$ 满足
$$
         \ln L\ge10^6,\qquad 1\le v\le L^{1/2000}.
$$
记 $A=(9^L,25^L)$。则
$$
 \boxed{\begin{gathered}
   \ln\gcd(9^L-1,25^L-1)\ge L/v\\
   \Longrightarrow\ \text{不存在}\quad
   0\ne P\in\mathbb Z[X,Y],\quad P(A)=0,\quad
   \deg P\le L^{0.54},\qquad h_0(P)\le L^{0.2545}.
 \end{gathered}}                                                   \tag{G3}
$$
反过来，若能在这个盒内产生一个关系，就会得到有效的 gcd 节省。这个盒的两个指数和小于 1，普通抽屉并不保证这种关系。以下不假设 $P$ 本原或不可约。

### 2.1 由初阶和真点同余产生第二条曲线

取 $q=\gcd(9^L-1,25^L-1)$。若有这样的 $P$，选过 $A$ 的本原有理不可约因子 $C$，则 $u=\deg C\le L^{0.54},\ h_0(C)\le L^{0.2545}$。后者由整数因子 Mahler 对数非负。用 §1 的 $G,h,m,K$，有 $q\mid G(1,1)$ 而 $h< L/v$，故 $m\ge1$。由 (G1) 得
$$
   K\le2L^{0.2545},\qquad h\le220L^{0.2545},
   \quad m\le(1.2\cdot10^6 L^{1.3345})^{1/3}\le L^{0.445}.
$$
在 [INVERSE_JETS §2](INVERSE_JETS.md) 中取 $\kappa=1$，输入为 $G(1+U,1+V)$，增量取 $A-(1,1)$。两个同余都来自准确等式，按总次截断后仍成立。由 (I29) 可取的高度上界
$$
       H_1=h+m(3+\ln(3u/m))\le L^{0.446}.
$$
例如对 $z=\ln L\ge10^6$，$10^3(1+z)\le\exp(0.0001 z)$，代左端后两边对数导数比较即可。因 $10^5v^3mH_1\le10^5 L^{0.8925}<L$，可用 (I27)–(I28)。有另一过 $A$ 的本原有理不可约式 $C'$，
$$
   u'=\deg C'\le16vm\le L^{0.447},\quad
   h_0(C')\le200v^2H_1,\qquad
   \ln\|C'\|_1\le200v^2H_1+2u'\ln2\le L^{0.448}.
$$
若 $C,C'$ 不相伴，消去 $Y$ 得非零整数多项式，含根 $9^L$。一范数对数至多
$$
       u'(h_0(C)+2u\ln2)+u\ln\|C'\|_1\le 4L^{0.988}< L\ln9,
$$
不可能（先去掉最低幂）。二者都只含 $X$ 时由共享根直接矛盾。故 $C,C'$ 相伴，特别是 $u\le L^{0.447}$。

### 2.2 把次数反压到 Mahler 量

由 [CURVE_MASS (C26)](CURVE_MASS.md) 得
$$
     \operatorname{ord}_{(1,1)}C\ge u/(4v).
$$
确实归一 gcd 至少 $1/(v\ln25)$，而
$10\sqrt{u(h_0(C)+4u+\ln(2u)+1)/\ln(25^L-1)}\le20 L^{-0.053}<1/(20v)$。
因 $m\ge\operatorname{ord}_{(1,1)}C$，代回 (G1) 得
$$
       u\le 64\cdot6\cdot10^5 v^3 K\le 4\cdot10^7 v^3 K .
$$
用 [FIXED_LOGS (F39)](FIXED_LOGS.md)，$h_0(C)+1\le2K$，所以
$$
 L\le 10^{61}(4\cdot10^7 v^3 K)^{32/11}\,2K,
 \qquad K\ge 10^{-22}L^{11/43}v^{-96/43}.
$$
数值上 $61\cdot11+8\cdot32+11\log_{10}2<22\cdot43$。而
$(11-96/2000)/43-0.2545>10^{-4}$，$10^{6}\cdot10^{-4}>\ln(2\cdot10^{22})$，与 $K\le2L^{0.2545}$ 矛盾。

### 2.3 范围和自检

`python3 -I -B -S code/gram_multiple.py` 的 `params` 用有理算术核 12 组幂指数（含端点），并检查反解常数。该结论不限制 $L$ 的素因子分解，没有使用 targets 或投影。若 $D_p=L$，该素数确实在 gcd 内，但 (G3) 的逆否命题还需低高度关系，且即使得到 $L^{0.9995}$ 的对数预算也没有给出原 (9) 需要的所有节省。
