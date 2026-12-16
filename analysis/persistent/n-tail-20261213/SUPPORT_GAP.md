# 支撑格控制真幂点高度，第一步无须大 gcd

本篇给 [DEGREE_DESCENT](DEGREE_DESCENT.md) 的加强。§§1–4 在取出曲线和估计例外数时，完全不需要素因子质量。§5 才用 [P457](ANGULAR_RANK.md) 从数目转到所需的算术权。只读研究给出把支撑格同时放入权距和同权面，以及在插值中放宽列数的思路。下面逐层用 Mahler 量，避免为整个多项式的绝对系数和付费。

正文保留一切实常数 $a_0\ge0,\ \mu\ge1$ 满足
$$
        |k\ln9-u\ln25|>\exp(-a_0)k^{-\mu}
                 \quad(k\ge u\ge1\ \text{为整数}).                 \tag{SG0}
$$
下文无条件版本用 $a_0=1010,\ \mu=34350/2191$。理由是 [P396 §2.3](FIXED_LOGS.md) 的 (F28)、(F32) 相减实际给 $89.23-1.02\cdot66=21.91$。其取整步可改取 $n=2\lceil(\ln k+19)/43.82\rceil$，取 $K=k$ 和系数 $(0,k,-u)$。照原证明，某列的非零整数给 $|Q_j(k\ln3-u\ln5)|>1/2$，而
$\ln(2|Q_j|)\le\ln(2\cdot52^3)+4+343.5(2+(\ln k+19)/21.91)<1010+(34350/2191)\ln k$。所以 (SG0) 落在原证明范围内。这样写是为让今后的更好指数也能直接使用。

## 1. 两个格距（P-NTAIL-851 · PROVED）

令 $C\in\mathbb Z[X,Y]$ 总次 $e\ge1$，支撑差生成秩二子格 $\Gamma\subset\mathbb Z^2$，$s=[\mathbb Z^2:\Gamma]$，$h=h_0(C)$，$H=1+h$。取正整数 $D$，$A=(9,25)$，$C(A^D)=0$。任取
$$
  1\le u\le k\le 2e,\quad (u,k)=1,\qquad
         |k\ln9/\ln25-u|\le1/(2e).
$$
这样的数由 $2e$ 档抽屉后约分得到，因为 $0.68<\ln9/\ln25<0.69$。记 $r$ 为 $(k,-u)$ 模 $\Gamma$ 的阶，以 $w=ui+kj$ 为权，$w_0$ 为支撑最高权，$g$ 为最高权与次高**不同**权之间的差。则
$$
       s\le e^2,\qquad s/r\mid g.
$$
第一式由支撑三角形的面积。第二式因本原权给满同态 $\mathbb Z^2\to\mathbb Z$，其核为 $\mathbb Z(k,-u)$。商去 $\Gamma$ 后，该核的像大小恰为 $r$，所以权在 $\Gamma$ 上的像恰为 $(s/r)\mathbb Z$。特别是非零权差要按 $s/r$ 进位，但同权内的横指数要按 $rk$ 进位。

若
$$
                      D>100 e(H+\ln(2e)),                         \tag{SG1}
$$
则有一元整式 $R$ 满足
$$
 \boxed{
 \begin{gathered}
 c=9^k/25^u,\quad x=c^{rD},\quad R(0)\ne0,\quad
  1\le n=\deg R\le e/(rk),\quad h_0(R)\le h,\\
                |R(x)|\le\exp(-Dg/k),\qquad
                  D\le\exp(a_0) k^\mu H/r .
 \end{gathered}}                                                  \tag{SG2}
$$

**证明。** 按权写
$$
 C(Z W^u,W^k)=\sum_{j=0}^{w_0} F_j(Z)W^{w_0-j}.
$$
代换在单位圆上保持归一化二重积分，先对 $Z$ 再对 $W$ 即知。对非零 $F_j$ 由 [P402 §5.1](FIXED_LOGS.md) 的一元系数界，
$$
      h_0(F_j)\le h+\ln\binom{w_0}{j}\le h+j\ln(e k).
$$
每层均为单项式乘 $R_j(Z^{rk})$，$\deg R_j\le e/(rk)$，且 $h_0(R_j)=h_0(F_j)$。再用一元系数界，
$$
           \ln\|F_j\|_1\le h+j\ln(e k)+e\ln2/(rk).                \tag{SG3}
$$
最高层取横指数最小项的单项式值（不含系数）作分母。该层即 $R(x)$，$R=R_0$。其它层第 $j$ 层各单项式的模比至多
$$
    \exp(-(j-1/2)D\ln25/k)\le\exp(-1.5jD/k).
$$
因 $k\le 2e$ 及 (SG1)，$\ln(ek)\le D/(10k)$，而
$h+\ln2+e\ln2/(rk)\le D/(10k)$。故将 $j\ge g$ 的层用几何级数相加得 $|R(x)|\le\exp(-Dg/k)$。它不可能是非零整数常数。

若 $x\le\exp(-h)/2$ 或 $x\ge2\exp(h)$，由根模在 $[\exp(-h),\exp(h)]$ 及非零整数端系数，$|R(x)|\ge2^{-n}$。这也不可能，因为 $n\le e/(rk)$。故 $rD|\ln c|\le H$，由 (SG0) 得 (SG2) 最后一项。

## 2. 让插值列数大于真幂指数（P-NTAIL-852 · PROVED）

沿用 §1 的 $C,D,k,u$ 等，令 $\delta=\mu/(1+\mu),\ \beta=3\delta,\ C_0=10^{22}\exp(a_0/(1+\mu))$，$J_e=1+\ln e$。有
$$
 \boxed{\quad D\le 10^{20}e H J_e
    \qquad\text{或}\qquad
  D\le \frac{C_0 e^\beta H J_e^{2\delta}}
                 {g^\delta r^{1+2\delta}}
       \le \frac{C_0 e^\beta H J_e^{2\delta}}
                 {s^\delta r^{1+\delta}} .\quad}                   \tag{SG4}
$$
这里 $e$ 是次数。第一项吸收小指数。后一项也可省去两个分母，从而 (DD7) 可用只依赖次数的上界。

**插值的参数审计。** 若不满足第一项，(SG1) 成立，用 $R$ 如 (SG2)，取 $L=rD$。对 $R$ 的每个本原有理不可约因子，计重地令 $n_i$ 为次数，$H_i$ 为一加 Mahler 对数。取
$$
 B_i=\max(60,\ln(2L/H_i)),\quad U_i=\lceil10^4 n_i B_i\rceil,\quad
 J_i=10^4 n_i k U_i,\quad I_i=\lceil10^4 H_i\rceil U_i,\quad
 N_i=I_i J_i,\quad T_i=N_i/U_i .
$$
这是 [P392 §§1.2–1.4](POWER_RELATION.md) 和 [P417 §6.1](FIXED_LOGS.md) 的整数值行。以下说明为何可以不要求 $N_i<L/10^{12}$。后文去掉下标时，用 $b=n_i$ 表示本因子的次数，$H'$ 表示 $H_i$。

在 $a=1,2$ 两种情形，$z\max(60,\ln(2L/z))^a$ 对 $z>0$ 递增。因 $H_i\le H$，由 [P417 (F39)](FIXED_LOGS.md) **对原整式** 有
$$
     B_*=\max(60,\ln(2L/H))\le200 J_e
$$
（$D/H\le10^{61}e^{32/11}$，$r\le e$）。因此
$$
 \begin{aligned}
  I_i &\le 2\cdot10^8 n_i H_i B_i\le4\cdot10^{10} e H J_e <L/4,\\
  10^{16}n_i^3 &\le N_i\le 2\cdot10^{16} n_i^3 k H_i B_i^2,\qquad
  T_i<5LJ_i .
 \end{aligned}                                                     \tag{SG5}
$$
首行最后一步来自对 (SG4) 第一项的反设。还直接有 $k,H_i<N_i/10^{12}$ 和 $H_i<L$。

* 假设一根距 $x$ 至多 $\exp(-N_i)$。按 P392 §1.2，$L|\ln c|\le2H_i$，横坐标 $a+Lj$ 的互异性只用 $0\le a<4I_i<L$。纵坐标互异使用 $|\ln c|\ge\exp(-4k)$ 与 $8J_i\exp(H_i-N_i)$ 的比较，因 $J_i\le N_i$ 及上段两条小量界，这个误差的两倍小于 $\exp(-4k)$。同一半格证明给满秩。
* P417 §6.1 的行变换保留原子式。令 $D_0=5LJ_i$，清分母只需估 $\sum_{j<T_i}\ln(D_0^j/j!)\le T_i^2\ln(\exp(1)D_0/T_i)\le T_i^2 B_i$，因为 $T_i\le D_0$ 且 $I_i\ge10^4 H_i U_i$。故 (F24) 的整数值版本右端除 $N_i^2$ 后四项分别不超过
$$
 \frac{b\ln N_i}{N_i}\le10^{-8},\quad
 \frac{b B_i}{U_i}\le10^{-4},\quad
 \frac{16 U_i b k}{J_i}\le0.0016,\quad
 \frac{4 U_i H'}{I_i}\le0.0004 .
$$
这一步无须 $\ln N_i\le B_i$。
* P392 §1.3 的 Taylor 比较用
$$
  8J_i U_i H_i/N_i\le0.0008,\qquad
  8I_i U_i H_i/(L N_i)\le8U_i/J_i\le0.0008.
$$
所以单项误差仍小于 $\exp(-0.99N_i)$，而半径 2 的加权系数和至多 $\exp(T_i+20J_i U_iH_i)\le\exp(0.0021N_i)$。其余行列式比较只用 $N_i>10^{16}$ 和 $\ln N_i\le\sqrt{N_i}$。上界小于 $\exp(-0.18N_i^2)$，与上一项的下界矛盾。
* 根距既大于 $\exp(-N_i)$，P392 §1.4 的一元判别式步只用 $N_i\ge b H_i+b^2$。故每个本原因子在 $x$ 的对数模至少 $-2N_i$。

由 (SG2)、
$\sum_i n_i^3\le n^3$ 及单调性，
$$
  \frac{Dg}{k}\le2\sum_i N_i
       \le 4\cdot10^{16} k n^3 H B_*^2
       \le \frac{4\cdot10^{16}e^3 H B_*^2}{r^3 k^2} .
$$
把解出的 $D$ 上界取 $\mu$ 次方再乘 (SG2) 的最后一项。因 $4\cdot10^{16}\cdot200^2<10^{22}$，便得 (SG4)。

## 3. 无须素数输入的共因子下降（P-NTAIL-853 · PROVED）

仍用 (SG0) 和 §2 的 $\delta,\beta,C_0$。令 $0<\eta\le1/100$。称正整数 $D$ 有见证，当且仅当有实数 $\rho,H\ge1$，正整数 $m$ 及非零整式 $P$ 满足
$$
 \begin{gathered}
 \deg P\le m\rho,\quad \operatorname{ord}_{A^D}P\ge m,\qquad
                   1+h_0(P)/m\le H,\\
 D>10^8 C_0\,\rho^{\beta-\eta}H(1+\ln\rho)^2.                    \tag{SG6}
 \end{gathered}
$$
不存在见证即给出对所有这种消失式的统一上界。

设两个正整数 $D_i$ 有见证，参数记下标 $i$。对某个 $R>0$ 有
$$
       R\le\log_3\rho_i<5R/4,\qquad
       L=(D_1,D_2),\qquad t_i=D_i/L\le3^{3R/100} .
$$
那么
$$
                    \boxed{\quad t_i\le3^{10\eta R}.\quad}        \tag{SG7}
$$
此处 $D_i$ 不必为奇数，也不需要限制其素因子。

### 3.1 提取因子

$\beta\in[3/2,3)$。由 (SG6) 得 [P849 (MB4)](MAHLER_BRANCH.md)，取满足 (DD2) 的唯一过点因子 $C$，记 $e,h$ 如 §1，$e\le4\rho,\ 1+h\le5H$，其绝对不可约、支撑和光滑性允许使用 [P409 (C30)](CURVE_MASS.md)。因 $J_e\le3(1+\ln\rho)$，(SG4) 第一项不成立。故
$$
  s^\delta\le\frac{C_0 e^\beta(1+h) J_e^{2\delta}}D
       <\frac{4^3\cdot5\cdot 3^2}{10^8}\rho^\eta
       <\rho^\eta/30000 .                                        \tag{SG8}
$$
这里 $s$ 是支撑格指数，所以 $|S_t(C)|\le s$ 对每个正整数 $t$ 成立。事实上 $S_t(C)$ 的元素正是消灭所有支撑差的 $t$ 次单位根字符。有限商 $\mathbb Z^2/\Gamma$ 的字符总数为 $s$，取 Smith 对角形或依次作整基变换即可。因 $s\ge1$，$\rho^\eta>30000$，从而 $\eta R>1$ 且 $R>100$。

### 3.2 比较分量

对 $C_i(X^{t_i},Y^{t_i})$ 取过 $A^L$ 的绝对分量 $G_i$，由 (C30) 可取本原整数式。其 Mahler 对数不超过 $h_i$，其次数至多 $t_i e_i$。若二者不相伴，对它们用 [P848 (MB3)](MAHLER_BRANCH.md)。设 $E$ 是两次数之和，则
$$
 \begin{gathered}
 E\le8\cdot3^{1.28R},\qquad L>10^{30}\cdot3^{1.46R} H_i,\qquad
         2L\ln9\le E\ln E+2E(h_1+h_2)<L .
 \end{gathered}
$$
末式因 $\ln E\le2R$，$h_i\le4H_i$，且 $8(2R+16)<10^{30}\cdot3^{0.18R}$，在 $R=100$ 直接成立，以后右侧的对数导数更大。故为同一分量 $C_*$。

沿用 [P844 §3](DEGREE_DESCENT.md) 的旋转单射。它只依赖 $t_i,t_j$ 互素，不需要 (DD3)，也不要求奇阶。写 $s_i'=|S_{t_i}(C_*)|$，用 (SG8) 替代 (DD4)，则当 $i\ne j$ 时
$$
     e_*=\deg C_*=\frac{s_i'e_i}{t_i},\qquad
              s_i'\le |S_{t_i}(C_j)|<\rho_j^{\eta/\delta}.
$$
若 $t_i<s_i'$，则 $t_i<3^{(5/2)\eta R}$ 已足。否则 $e_*\le e_i$，$h_0(C_*)\le h_i$。支撑秩为二由 (C30) 证明中的多边形伸缩给出。用 (SG4) 略去分母（第一项也被此上界覆盖），
$$
 \frac{D_i}{t_i}=L\le C_0 e_*^\beta(1+h_i)J_{e_i}^{2\delta}
   <D_i\,\rho_i^\eta (s_i'/t_i)^\beta .
$$
所以 $t_i^{\beta-1}<\rho_i^\eta\rho_j^{3\eta}\le3^{5\eta R}$，给 (SG7)。

## 4. 双素数支撑上先数周期（P-NTAIL-854 · PROVED）

令 $K\ge3^{16}$ 是整数，$b=\log_3 K$。在 $3^K\le D<3^{2K}$ 中取仅有 $3,5$ 两个允许素因子的 $D$，以 $\mathcal E_{K,\eta}$ 记其中有 (SG6) 见证者。每个 $D$ 可以任取一个见证。则
$$
                   \#\mathcal E_{K,\eta}
                          \le 10^8 K^2 b\,\eta^2 .                 \tag{SG9}
$$
这包括没有任何 $D_p=D$ 的惰性素数的周期，不按 $z_D$ 划门槛。

确实，每个这样的 $\log_3\rho$ 介于 1 和 $2K$ 间，故可按 $R=(5/4)^j,\ j\ge0$ 分入 §3 的区间，至多 $6b$ 档。因为 $(5/4)^{6b-1}\ge 2\cdot3^b$，在 $b=16$ 验证后用 $(5/4)^6>3$。一档内把 $D=3^a5^c$ 的 $(a,c)$ 按边长 $R/100$ 分成半开方格，至多 $(300K/R)^2$ 个。同格内任意二点的 $t_i$ 不超过 $3^{3R/100}$，由 $1+\log_3 5<3$。故两坐标差的绝对值都至多 $10\eta R$。非空格有 $\eta R>1$，故至多 $(11\eta R)^2$ 个整数点。用 $6\cdot300^2\cdot11^2<10^8$ 得 (SG9)。

## 5. 再付真实素数的价格（P-NTAIL-855 · PROVED）

用 [DEGREE_DESCENT §2](DEGREE_DESCENT.md) 中的全积 $P_D$ 和 $z_D$。则
$$
 \boxed{\quad
    \sum_{D\in\mathcal E_{K,\eta}} z_D
             \le1.3\cdot10^8 K\sqrt b\,\eta .
   \quad}                                                        \tag{SG10}
$$
取 $K=2^j,\ j\ge J\ge26,\ \eta=b^{-2}$，有
$$
 \sum_{j\ge J}\ \sum_{\substack{p>5,\ p\equiv3\bmod4\\
                       D_p\in\mathcal E_{2^j,b^{-2}}}}
                \frac1{D_p}\le\frac{3\cdot10^9}{\sqrt{J-1}} .    \tag{SG11}
$$
即在这些周期之外，对**所有** $\rho\ge1$ 和 $P,m,H$ 如 (SG6) 第一行，
$$
       D\le10^8 C_0\,\rho^{3\mu/(1+\mu)-1/b^2}H(1+\ln\rho)^2 .     \tag{SG12}
$$
证明用 [P457](ANGULAR_RANK.md) 如 [P846 §5](DEGREE_DESCENT.md)，得平方和小于 $13000^2$。与 (SG9) 作 Cauchy 得 (SG10)。每个素数 $p>D_p$，故付 $3/K$ 乘 (SG10) 即够。再用 $b\ge j/2$，$3\cdot1.3\cdot10^8\cdot 2^{3/2}\cdot2<3\cdot10^9$。注意 $b$ 在外和中随 $j$ 改变。

这里最有用的是对任意 (SG0) 的接口。例如仅把旧的 $16$ 换成更细的舍入就能改变 $3\mu/(1+\mu)$。因此不能把只对 $16$ 改善一个趋零的指数当作独立的算术突破。(SG12) 中的 $1/b^2$ 在固定输入的指数上再扣。它没有给出没有见证的周期的 $z_D$ 上界，没有证明 T。

## 6. 检查

本目录执行

```sh
python3 -I -B -S code/support_gap.py
```

对 1605 个秩二支撑、5829 个权层逐一求格指数、步长及层宽。1347 例还枚举全部模 $s$ 旋转。251 例顶层有至少两项，其中 134 例 $r>1$，201 例 $g>1$。1308 个低层项逐个以有理数核模比。另以 264 个过 $A^D$ 的三角形核顶点与系数界。180 组插值参数中 132 组有 $N_i\ge rD$，检验新用的长度约束。五种指数取值和格宽共 11775 次核对。原先的整数值行与一元插值分别沿用 P417 和 P392 的重放。例子未声称触发巨大充分门槛。只涉及整数幂与素数准确阶，适于四个 parity、任意固定 targets 与先前状态。没有用零目标或高位投影省费用。
