# 支撑三角形仍然容许高初阶

这里反查一种可能用于 (OD5) 的改进。能否从 [P873](PROJECTIVE_GRAM.md) 的近三角形、绝对不可约和有一个光滑真点出发，把初阶界 $(d^2 T)^{1/3}$ 的指数压低，或者用乘法列的饱和体积消掉这一项？下述构造同时否定这两个**不比较真点高度和次数**的版本。构造由只读研究提出。它的 $L$ 比目标区间小，不能用来否定 (N) 或 (GM5)。

## 1. 低高度和高重数（P-NTAIL-874 · NEGATIVE STRUCTURAL）

取任意奇整数 $n\ge3$，置 $M=(n+1)^4,\ U=(n+1)^2\ln(n+1)$。对任意整数 $1\le L\le U$，都有绝对不可约整式 $C$ 满足
$$
 \begin{gathered}
  d=\deg C,\quad 100nM\le d<200nM,\qquad
 T=1+h_0(C)+\ln(2d)\le20U,\qquad
 \operatorname{ord}_{(1,1)}C=M,\\
 \operatorname{Newt}(C)=\operatorname{conv}\{(0,0),(d,0),(0,f)\},
              \qquad |f-d\ln9/\ln25|<1 ,\\
  C(9^L,25^L)=0,\qquad C_X(9^L,25^L)\ne0 .
 \end{gathered}                                                   \tag{FT1}
$$
故在这些条件下对任何固定 $\epsilon>0,K>0$ 都不能统一得到
$\operatorname{ord}_{(1,1)}C\le K(d^2T)^{1/3-\epsilon}$。因为 $d^2 T\le 8\cdot10^5 M^3\ln(n+1)$，而 $M=(n+1)^4$。若 $\epsilon\ge1/3$ 直接由 $M$ 无界。

### 1.1 三角形

令 $d$ 是不小于 $100nM$ 的最小 2 幂，$f$ 取最靠近 $d\ln9/\ln25$ 的奇数，因对数比无理，$|f-d\ln9/\ln25|<1$。有 $.6<f/d<.8$。对 $|i|,|j|\le n$ 置
$$
  \nu_{ij}=(n+1-|i|)(n+1-|j|),\qquad
 P_c=\prod_{i,j}(X^{c_1+i}Y^{c_2+j}-1)^{\nu_{ij}} .
$$
三中心 $(3n,3n),(-10n,3n),(3n,-10n)$ 依次给 $P_0,P_x,P_y$。总权 $M$ 为偶数。置 $a=9^L,\ b=25^L$，任取 $1\le z\le10$ 整数，
$$
 C_z=z(a-X)P_0+X^{d-1}(a-X)P_x+Y^{f-1}(b-Y)P_y .
$$
虽用 Laurent 乘积，外幂足以清去负指数。三簇支撑都满足 $f i+d j\le f d$。第一簇两坐标各至多 $4nM+1$。第二簇每个非平凡位移在该线性权下至多 $-9nf+4nd<0$，第三簇至多 $4nf-9nd<0$。三顶点系数分别为 $za,-1,-1$，没有别簇贡献。

Newton 多边形在乘法下作 Minkowski 加法（每个实线性权的首部相乘不消失）。任一加项的每条边都在和中贡献相应外法向的边。非零线段会给相反两条法向，不可能。非平凡二维加项只能是同向相似三角形，整数水平、竖直边长之比 $d/f$ 已约至互素，不能再分。常数项非零排除单项式因子，故 $C_z$ 绝对不可约。

每个 $P_c$ 的 $M$ 次初式为
$g_c(U_1,U_2)=\prod((c_1+i)U_1+(c_2+j)U_2)^{\nu_{ij}}$。在 $(1,0)$ 三者都正，故 $C_z$ 恰为 $M$ 阶。在 $(a,b)$，$P_0>0$，且 $P_x>0$，因第二簇中每个幂值至多 $(25^{-9\ln9/\ln25+4})^{nL}<1$。所以 $(C_z)_X(a,b)=-zP_0(a,b)-a^{d-1}P_x(a,b)<0$。

### 1.2 用同一个乘积抵消高峰

令 $B=\prod_{(i,j)\ne(0,0)}(X^iY^j-1)^{\nu_{ij}}$，不含中心项。单位环面上 $h_0(B)=0$，因为每个非平凡单项式对 Haar 测度的像是整圈。对任意角对 $\alpha$，
$$
  \sum_{i,j}\nu_{ij}\exp(\mathrm i(i\alpha_1+j\alpha_2))
   =\left|\sum_{k=0}^n e^{\mathrm i k\alpha_1}\right|^2
     \left|\sum_{k=0}^n e^{\mathrm i k\alpha_2}\right|^2\ge0 .
$$
因此 $BP_c$ 的全部位移的余弦和（计重）不小于 $-(n+1)^2$，只需将右侧乘 $1+\cos\langle c,\alpha\rangle$ 再减中心权。

取 $\rho=1-1/M$。对 $|\zeta|=1$ 有
$|1-\zeta|\le\rho^{-1/2}|1-\rho\zeta|$。在每个 $k\alpha$ 用上述余弦下界，展开绝对收敛的对数幂级数，得
$$
 \ln|BP_c|\le -M\ln\rho+(n+1)^2\sum_{k\ge1}\rho^k/k
                    \le2+(n+1)^2\ln M .
$$
从 $h_0(C_z)=h_0(BC_z)$ 得上界 $\ln(24b)+2+4U$。再用 $d<200(n+1)^5,\ L\le U,\ n\ge3$，有 $1+\ln(2d)+h_0(C_z)\le20U$。

## 2. 饱和后的高度（P-NTAIL-875 · NEGATIVE STRUCTURAL）

当 $\ln n\ge100$，(FT1) 中可选同一个 $C=C_z$ 使以下结论对**每件**非零整数倍式 $G$ 都成立。令 $r=\operatorname{ord}_{(1,1)}G,\ s\ge2r$ 整数。在普通单项式基中取
$$
 \Lambda=\big(G(1+U_1,1+U_2)\cdot\mathbb Z[U_1,U_2]_{<s-r}
                     \bmod(U_1,U_2)^s\big)^{\rm sat}.
$$
上标指有理张成与普通整数格的交。则
$$
       \boxed{\qquad \ln\operatorname{covol}(\Lambda)
                    \ \ge\ s^2 M\ln n/16.\qquad}                  \tag{FT2}
$$
这表明仅以 (FT1) 的形状控制 (OD2) 中乘法格的体积，即使饱和也不能把 $s^2\beta$ 中的 $\beta$ 统一压到 $O(T)$。

### 2.1 控制初式内容

写 $g_z=z(a-1)g_0+(a-1)g_x+(b-1)g_y$ 为 $C_z$ 初式，这里的 $g_0,g_x,g_y$ 是 §1 三个乘积的初式。令 $m_z=\operatorname{cont}(g_z)$ 为系数 gcd。由于 $g_0(1,-1)=0$，全部 $m_z$ 整除同一正整数
$$
        B_*=(a-1)g_x(1,-1)+(b-1)g_y(1,-1)
                                    \le (a+b)(17n)^M .
$$
令 $D_*=(a-1)\operatorname{cont}(g_0)$。一元本原式乘积仍本原，逐素数取模即知，故
$$
 \begin{split}
 \ln D_*&\le L\ln9+\sum_{i,j}\nu_{ij}\ln\gcd(3n+i,3n+j)\\
  &\le L\ln9+(n+1)^2\sum_{d'=2}^{4n}(4n/d')^2\ln d'
       \le L\ln9+32M .
 \end{split}
$$
末式用 $\sum_{d'\ge2}\ln d'/d'^2<2$（自 2 起递减并作积分）。

由相减，$\gcd(m_z,m_w)\mid(z-w)D_*$。置 $m'_z=m_z/\gcd(m_z,D_*)$，逐素数有 $\gcd(m'_z,m'_w)\mid z-w$。这十个数的 lcm 整除 $B_*$，其积至多 $B_*\cdot9^{45}$，因为每个素数除最大赋值以外的总和不超过各对最小赋值之和。取 $m'_z$ 最小者，得
$$
     \ln m_z\le\ln D_*+(\ln B_*+45\ln9)/10
                    \le .1 M\ln n+35 M .
$$
末步用 $L/M\le\ln(n+1)/(n+1)^2$、$\ln n\ge100$。由 $g_z(1,0)\ge(2n)^M$ 和一元 Mahler 量不小于常数项绝对值，得
$$
  h_0(g_z(1,Z))-\ln m_z\ge\tfrac12 M\ln n.                      \tag{FT3}
$$
对任意非零整数倍式的初式 $g$，同一左端改用 $g$ 仍有此下界，因初式相乘，内容和 Mahler 量分别可乘，附加的本原整式 Mahler 对数非负。

### 2.2 分层比较

将未饱和乘法列按乘子次数从大到小作 Gram–Schmidt。在乘子总次 $j$ 时，更早的高层列在第 $j+r$ 层投影为零。因此正交余量至少为该层只对同层前列取正交余量所得的长度。令 $U_1=1,\ U_2=Z$，同层各列是 $Z^i g(1,Z),\ 0\le i\le j$，按 $i$ 递增。每个余量的长度至少 $\exp(h_0(g(1,Z)))$，因为减去较早列得到 $g(1,Z)$ 乘首一式，圆上一元均方根不少于几何均值。

余下须计饱和指数。设列数 $k=(s-r)(s-r+1)/2$。每个素数 $p$ 处，在 $g/\operatorname{cont}(g)$ 里选模 $p$ 最小非零的 $Z$ 指数 $i_0$。选取每层 $Z$ 指数为 $i_0,\ldots,i_0+j$ 的 $j+1$ 个输出。所得 $k$ 阶子式按层为块三角形。每块提出各列内容后模 $p$ 为对角非零的三角形。故子式赋值恰为 $k v_p(\operatorname{cont}(g))$，虽跨层项未必被内容整除。饱和指数整除每个满阶子式，在所有 $p$ 合计至多 $\operatorname{cont}(g)^k$。用 (FT3) 与 $k\ge s^2/8$ 即证 (FT2)。

## 3. 检验及限制

本目录运行
```sh
python3 -I -B -S code/fejer_triangle.py
```

八个 $n$ 核 24 个支撑，12 次循环群 Fejér 卷积。在 $n=3,5$ 完整计算 20 个初式、90 对内容，另用 24 个小截断及 96 个子式检查饱和论证。小样本测试的是证明的代数步骤。$\ln n\ge100$ 的不等式用解析证明。

这是对候选改进的障碍，**没有**给 $L\gg dT$ 或 $\ln\gcd(9^L-1,25^L-1)\ge L/v$ 时的反例。没有用 targets 或以前的投影。未证明 T 的真尾部发散。
