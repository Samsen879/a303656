# 相近周期的共因子下降与大幂点界的改进

在固定底数 $A=(9,25)$ 上，有理幂点方法要控制整数式在 $A^D$ 消失的代价。[P837](POWER_MULTIPLICITY.md) 给逐点界。本篇把这个问题在全部 $D=3^a5^b$ 上一起处理。主要结论是 §5 的 (DD9)。在一个对 $\sum_p1/D_p$ 可求和的例外集外，**每个次数和每个重数**都能把最坏的逐点高度界加强一个显式因子，或已经处在接近一次的区域。这对取对数间隙和取 [P402](FIXED_LOGS.md) 的较好者仍适用。没有假设这一较好者总由哪一项给出。

## 1. 不能反复施加独立的低曲线条件（P-NTAIL-842 · PROVED）

令 $D\ge1$ 为整数，$P$ 为非零二元整数式，$\deg P\le m\rho$，在 $A^D$ 消失至少 $m$ 重。$m$ 为正整数，$\rho\ge1$ 可以是实数，$h_0$ 一直表示对数 Mahler 量。设 $1+h_0(P)/m\le H$。若
$$
                    D>1000\rho(H+\rho),                           \tag{DD1}
$$
则有唯一到符号的本原有理不可约整式 $C$ 满足
$$
            C(A^D)=0,\quad e=\deg C\le4\rho,\quad h=h_0(C)\le4H. \tag{DD2}
$$
它绝对不可约，在 $A^D$ 光滑，支撑不共线，且 $C^{\lceil m/2\rceil}\mid P$。所以同一对上界 $\rho,H$ 下所有这样的 $P$ 共用它。这里只说 (DD2) 中的唯一性，未认为大次数时也没有其它过该点的因子。

**证明。** 按 [P837 §1](POWER_MULTIPLICITY.md) 对过点的不可约因子（带重复）用各自的点上阶 $t$ 加权。去掉次数比 $e/t>4\rho$ 或 Mahler 比 $h/t>4H$ 的因子，所余权至少 $m/2$。阶 $t\ge2$ 的留下者由该处的奇点 resultant 界给
$$
      D\le2(e/t)(h/t+3e/t)\le 32\rho H+96\rho^2 ,
$$
与 (DD1) 矛盾。留下者都是 (DD2) 的因子。对任一 (DD2) 中的 $C$，由 $\ln\|C\|_1\le h+2e\ln2$ 知 $2e(\ln\|C\|_1+\ln(2e))\le 2e(h+3e)<D\ln9$。故 [P409 (C29)](CURVE_MASS.md) 给绝对不可约性、光滑性、支撑结论。不同的两个 $C_1,C_2$ 对 $Y$ 的 resultant 为非零整数式，含根 $9^D$。其一范数对数由 Sylvester 行乘积至多为
$$
   e_1(h_2+2e_2\ln2)+e_2(h_1+2e_1\ln2)\le32\rho H+64\rho^2<D\ln9 .
$$
去掉零根后常数项是 $9^D$ 的非零倍数，矛盾。这也证明了重数下界。

## 2. 单位点的重数限制旋转（P-NTAIL-843 · PROVED）

在 §§2–5，$K\ge3^{16}$ 是整数，$b=\log_3 K$，$3^K\le D<3^{2K}$。用 $D_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]$，设
$$
  P_D=\prod_{\substack{p>5,\ p\equiv3\bmod4\\D_p=D}}
                   p^{\min_{x=9,25}v_p(x^D-1)},\qquad
           z_D=\frac{\ln P_D}{D\ln25}.
$$
用 $P_D$ 只是为了计质量。$P$ 是多项式。$z_D$ 可改用这些素数幂的任一子积。此节和下一节不要求 $D$ 仅有两个素因子。

若 $C(A^D)=0$，$C$ 本原有理不可约，$e=\deg C$，$h=h_0(C)$，且
$$
      z_D\ge K^{-3},\qquad e(h+e)\le D K^{-100},                 \tag{DD3}
$$
则对每个奇数 $t\ge1$，令
$$
 S_t(C)=\{\epsilon\in\mu_t^2:C(\epsilon_1 X,\epsilon_2 Y)
                       \ \text{与}\ C(X,Y)\ \text{相伴}\}.
$$
有
$$
 \boxed{\quad w=\operatorname{ord}_{(1,1)}C\ge e z_D/2,\quad
       |S_t(C)|\le 8/z_D^2,\quad h+\ln(2e)\ge e/K^{10} .\quad}   \tag{DD4}
$$

[CURVE_MASS (C26)](CURVE_MASS.md) 比较 $w/e$ 与整个 $\ln\gcd(9^D-1,25^D-1)/\ln(25^D-1)$。后者至少 $z_D$，误差至多
$$
    10\sqrt{e(h+4e+\ln(2e)+1)/\ln(25^D-1)}
                   \le 30 K^{-50}\le z_D/2.
$$
每个 $S_t(C)$ 的元素都是重数 $w$ 的奇阶扭点，集合对同时互素幂封闭，因为 $C$ 有理。由 [P455 (U3)](ANGULAR_RANK.md) 有 $w^2|S_t(C)|\le 2e^2$。最后用 [P432 (G1)](GRAM_MULTIPLE.md) 的 $w^3\le 6\cdot10^5 e^2(h+\ln(2e))$，因 $4.8\cdot10^6<K$ 即得。

## 3. 把两条曲线降到 gcd 周期（P-NTAIL-844 · PROVED）

给两个满足 (DD3) 的奇周期 $D_i$ 及曲线 $C_i$。写
$$
 L=(D_1,D_2),\quad t_i=D_i/L,\quad
     a_i=t_i e_i,\quad B_i=h_i+2a_i .
$$
这里 $e_i,h_i$ 为各曲线的次数、对数 Mahler 量。要求
$$
                    a_1 B_2+a_2 B_1<L .                          \tag{DD5}
$$
那么存在同一绝对不可约本原整式 $C_*$，过 $A^L$，且
$$
 \begin{split}
  C_* &\mid C_i(X^{t_i},Y^{t_i}),\\
  s_i=|S_{t_i}(C_*)|&\le 8/z_{D_{3-i}}^2,\qquad
   e_*=\frac{s_i e_i}{t_i},\qquad h_*=\frac{s_i h_i}{t_i^2}.       \tag{DD6}
 \end{split}
$$
$e_*,h_*$ 指 $C_*$ 的次数及对数 Mahler 量。特别地 $h_i/(D_i e_i)$ 相等。式中用的是**另一条曲线**的 $z$。

**证明。** 对每条曲线由 (DD3) 得到 (C29)。[P409 (C30)](CURVE_MASS.md) 对 $t_i I$ 给唯一的过 $A^L$ 的绝对分量 $G_i$，可取本原整式。若有 $r_i$ 个分量则 $G_i$ 的次数和对数 Mahler 量分别为 $t_i e_i/r_i,h_i/r_i$，其一范数对数至多 $B_i$。若 $G_1,G_2$ 不相伴，用 (DD5) 作 §1 同样的 resultant 即有矛盾。故二者可都取作 $C_*$。旋转群 $\mu_{t_i}^2$ 在分量上传递，稳定子的阶 $s_i=t_i^2/r_i$，给出两条等式。

设 $i\ne j$。对任一 $\epsilon\in S_{t_i}(C_*)$，$C_*$ 也整除
$C_j(\epsilon_1^{t_j} X^{t_j},\epsilon_2^{t_j} Y^{t_j})$。于是 $C_j$ 与其按 $\epsilon^{t_j}$ 旋转的曲线有无穷多公共点。事实上环面上 $C_*$ 有无穷多点，逐轴取 $t_j$ 次幂只有有限纤维。绝对不可约性给出 $\epsilon^{t_j}\in S_{t_i}(C_j)$。$t_i,t_j$ 互素，故此映射是单射。用 (DD4) 即得。特别是 $t_i$ 可包含 $3,5$ 两者，方向无须预先约束，$t_j=1$ 也无妨。

若只用两条 (DD3)，不能直接在 (DD5) 中把交叉项换成同下标之积。下一节专门分组使它成立。

## 4. 哪些周期能贴近逐点界（P-NTAIL-845 · PROVED）

现在只取
$$
 {\cal D}_K=\{D=3^a5^c: a,c\ge0\ \text{为整数},\
                             3^K\le D<3^{2K}\}.
$$
给正非降函数 $F_K(e)$，定义在 $1\le e\le 3^{2K}$ 的整数上。只需要下述性质，对所有 $1\le L\le 3^{2K}$ 的整数及所有次数 $e$ 在定义域内的本原有理不可约整式 $C$，
$$
                  C(A^L)=0\quad\Longrightarrow\quad
                         L\le F_K(e)(1+h_0(C)).                 \tag{DD7}
$$
一项无条件选择是
$$
 F_K(e)=\min\left\{10^{57} K^2 e^{48/17},
                 \frac{500K}{\Delta(3e)}\right\},\qquad
 \Delta(n)=\min_{\substack{(i,j)\ne(i',j')\\i+j,i'+j'\le n}}
           |(i-i')\ln9+(j-j')\ln25| ,
$$
指数均非负。第一项由 [P402 (F38)](FIXED_LOGS.md) 及 $\ln(2L)<3K$。第二项由 [P432 (G1)](GRAM_MULTIPLE.md)，次数 $\le3e$ 的非零整倍式在 $A^L$ 的最大单项式与其余每项的底数比至少为 $\exp(L\Delta(3e))$。首项系数绝对值至少 1，三角不等式给 $L\Delta(3e)\le110(h_0(C)+\ln(2e))$。两项均非降。下面即使用别的 $F_K$，仍单独用一次第一项。

给实数
$$
    0<\lambda\le1,\qquad \eta\ge0,\qquad U\ge 1000 b/\lambda .
$$
定义 $\mathcal B_K$ 为有以下见证的 $D\in{\cal D}_K$。存在 §1 中的 $P,m,\rho,H$，满足
$$
  \rho\ge3^U,\qquad
  \rho^{1+\lambda}(H+\rho)<D,\qquad
  F_K(\lceil4\rho\rceil)H<D\rho^\eta .                           \tag{DD8}
$$
第二个不等式给 $\log_3\rho<K$，故取值在定义域内。若 $U\ge K$ 则集合为空。非例外周期的读法是每个满足第一条件的见证都有
$$
    D\le\max\{\rho^{1+\lambda}(H+\rho),\
                         \rho^{-\eta}F_K(\lceil4\rho\rceil)H\}.
$$
例外集不随每次选的 $m$ 或 $\rho$ 改变。取更小的 $F_K$ 会扩大例外集。以下计数已经允许所有见证，不只是一种预定的构造。

**计数结论。** 有
$$
       \#\{D\in\mathcal B_K:z_D\ge K^{-3}\}
               \le 4\cdot10^8 K^2 b\,\lambda^{-3}(\eta+b/U)^2 .    \tag{DD8a}
$$

### 4.1 把任意见证压成一条曲线

对每个待计 $D$ 固定任一见证。(DD8) 给 (DD1)。取 (DD2) 的 $C$，有
$$
 e(h+e)<16D/\rho^\lambda\le D K^{-100},\qquad
               e\le4\rho,\qquad h\le4H .
$$
另一方面用 (DD7) 中无条件可用的第一项，
$$
 \rho H <D\le 10^{57}K^2 e^{48/17}(1+h)\le K^{10}e^3 H .
$$
末步用 $5\cdot10^{57}<K^8$。故 $e\ge\rho^{1/4}$，因为 $\rho\ge K^{1000}$。按 (DD4)，
$$
     h\ge e/K^{10}-\ln(2e)\ge e/K^{11}\ge\rho^{1/5}.
$$
中间一步由 $e\ge K^{250}$ 及 $\ln(2e)<3K$ 即得。这里必须保住 $h$ 的下界，否则下降后的 $1+h_*$ 中的 1 不一定买得到。

### 4.2 分组与下降

按 $R=2^jU,\ j\ge0$ 分成 $R\le\log_3\rho<2R$ 各组，只要 $R<K$，组数至多 $2b$。固定一组，置 $l=\lambda R/64$。在 $(a,c)$ 平面以边长 $l$ 作半开方格，再按 $\log_3 e$ 分长度 $4l$ 的半开区间，均从 0 起。平面格子不超过 $(3K/l)^2$，次数区间不超过 $50/\lambda$，因为 $a,c<2K$ 且 $\log_3 e<2R+2$。

若两个不同的 $D_1,D_2$ 在同一格子和同一小区间内，取 §3 记号。则
$$
 t_i\le3^{3l},\qquad a_i/a_j\le3^{7l},\qquad
       a_i(h_i+a_i)/L\le16t_i^3\,3^{-\lambda R}.
$$
第一式因 $1+\log_3 5<3$，第三式直接代 $a_i=t_i e_i,\ D_i=t_i L$。由此
$(a_1 B_2+a_2 B_1)/L\le64\cdot3^{16l-\lambda R}<1$，故可用 (DD6)。

断言 $t_i\le64 K^6\rho_i^\eta$。若 $t_i<s_i$ 已得。否则 $e_*\le e_i$，而 $h_i\ge\rho_i^{1/5}\ge t_i^2$。因此
$$
   \frac{D_i}{t_i}=L\le F_K(e_*)(1+h_*)
   \le F_K(\lceil4\rho_i\rceil)\frac{2s_i h_i}{t_i^2}
   <\frac{8s_i}{t_i^2}D_i \rho_i^\eta .
$$
用 $s_i\le8K^6$ 即得。故在同一个格子及区间内，任何两点的横纵坐标差均至多
$$
   \max_i\log_3 t_i\le 7 b+2\eta R .
$$
此处用的是 $D_i/(D_1,D_2)$，所以两个素因子的指数可以向相反方向走。不需要 $D_1\mid D_2$。

### 4.3 格点和

当前组的总数至多
$$
  \frac{50}{\lambda}(3K/l)^2(7b+2\eta R+1)^2
   \le 2\cdot 10^8 K^2\lambda^{-3}(\eta+b/R)^2 .
$$
所用数值为 $50\cdot192^2\cdot 8^2<2\cdot10^8$。代入 $R\ge U$ 并计组数，即得 (DD8a)。

## 5. 例外周期的质量（P-NTAIL-846 · PROVED）

在上述条件下，
$$
 \boxed{\qquad
  \sum_{D\in\mathcal B_K} z_D
       \le \frac9K+ 2.6\cdot10^8 K \sqrt b\,
                         \lambda^{-3/2}(\eta+b/U).\qquad}         \tag{DD9}
$$
取 [P457 (U6)](ANGULAR_RANK.md) 的 $m=2,s=2$，投影约数取 1。$K>(64ms)^2,\ J=3$，并且
$$
   \sum_{D\in{\cal D}_K}z_D^2\le9(676\cdot3+1)\binom{130}{2}<13000^2 ,
$$
因为 $\ln25>\ln3$。在 (DD8a) 上用 Cauchy，其余至多 $9K^2$ 项，各小于 $K^{-3}$。得 (DD9)。

**一个可求和的选择。** 固定 $\lambda$，在 $K=2^j$ 上取 $U=1000 b^3/\lambda,\ \eta=b^{-2}$ 及上述无条件 $F_K$。对 $J\ge26$，
$$
 \sum_{j\ge J}\ \sum_{\substack{p>5,\ p\equiv3\bmod4\\ D_p\in\mathcal B_{2^j}}}
               \frac1{D_p}
    \le 36\cdot4^{-J}
        + \frac{10^{10}}{\lambda^{3/2}\sqrt{J-1}} .              \tag{DD10}
$$
在此取 $P_D$ 全积。每个 $p>D_p$，故每一窗的内和至多是 (DD9) 右端乘 $3/K$。代 $b\ge j/2$ 和 $\sum_{j\ge J} j^{-3/2}\le 2/\sqrt{J-1}$ 得证。$2^{26}>3^{16}$。这是在**大幂点界失去改进的周期上**付 $1/D_p$ 的价格。若 $h_p=g_p=D_p$，它也是单事件上界。不能据此单独控制不同阶或共同低位的二阶矩。

## 6. 统一改进次数指数，再回到扭点（P-NTAIL-847 · PROVED）

让 $K=2^j,\ j\ge72$，仍取 $b=\log_3 K$。可只取 $F_K(e)=10^{57}K^2 e^{48/17}$。此处用 $\lambda=1/2,\ U=b^3,\ \eta=b^{-2}$ 另定义 $\mathcal B_K$。因 $3^5<2^8$，$b\ge45$，故 $b^3\ge2000b$。同一 (DD9) 给
$$
 \sum_{j\ge J}\ \sum_{\substack{p>5,\ p\equiv3\bmod4\\D_p\in\mathcal B_{2^j}}}
          \frac{1}{D_p}
       \le 36\cdot4^{-J}+6\cdot10^{10}/\sqrt{J-1}\qquad(J\ge72).   \tag{DD11}
$$
确实 $(3\cdot2.6\cdot10^8)\cdot 2^{3/2}\cdot 2\cdot 2^{3/2}\cdot 2<6\cdot10^{10}$。在其余的 **每个** $D\in{\cal D}_K\setminus\mathcal B_K$，只要求 §1 第一段中的 $P,m,\rho,H$，无须 (DD1)，则
$$
         \boxed{\quad D\le10^{60}K^3 \rho^{48/17-1/b^2} H .\quad} \tag{DD12}
$$
先看 $\rho\ge3^U$。若 $\rho^{3/2}(H+\rho)\ge D$，用 $\rho^{3/2}(H+\rho)\le2\rho^{5/2}H$ 即可。否则 (DD8) 末项必失效，用 $\lceil4\rho\rceil\le 5\rho$ 得 (DD12)。若 $\rho<3^U$，则 $\rho^{1/b^2}< K$，只需未改进的界。若 (DD1) 失效则由 $D\le2000\rho^2H$ 即得。否则用 (DD2) 和 (DD7)，$D\le10^{57}K^2(4\rho)^{48/17}5H$。因 $4^{48/17}\cdot 5<1000$，仍得 (DD12)。

例如把 [POWER_MULTIPLICITY §4](POWER_MULTIPLICITY.md) 中的 $L$ 取为这个 $D$。对所有满足其前提的 $v,M,m,F$，以 $\rho=24vM$，把 (PM5) 替换为
$$
    \operatorname{ord}_0 F\ge M m
       \quad\text{或}\quad
    D\le10^{60}K^3(24vM)^{48/17-1/b^2}(1+300v^2 E).               \tag{DD13}
$$
事实上若第一项不成立，在 (PM4) 中取出的非零 $P$ 有 $\ln\|P\|_1\le 300v^2mE$。若该上界大于 $mD$，第二项已成立。否则 (PM5) 的证明强迫 $P$ 在 $A^D$ 至少 $m$ 重，用 (DD12) 即得。对 (PM7) 的右端作相同替换也可推得 (PM8)。这里 $b=\log_3 K$ 只用于次数指数，开根的奇分母可另记为 $b'$。

改进是定量的。$\rho$ 随 $D$ 如固定正幂增长时，$\rho^{1/b^2}/K^3$ 随 $K$ 趋于无穷（直接取对数）。这不声称对小 $\rho$ 比 (PM6) 更好。即使有 (DD13)，仍缺一件低高度的扭点消失式在真点的**上**重数控制，或一种不需要这个输入的做法。

## 7. 反查

本目录运行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/degree_descent.py
```

* $L=1,3,5,9$ 时核四组共 84 个交叉 resultant，含单轴式。7139 组带重数筛选中有 1838 组确实删掉了一部分因子。
* 用 $L=1,3,5$，$a,b$ 取脚本中的七对，取通过 $A^L$ 的本原式 $c(X^a-1)+d(Y^b-1)$。以 $t=1,3,5,9$ 做 84 个像，33 次有非平凡的 $S_t$。用两个首一 resultant 在三组坐标上直接核对共 252 个范数值，另验原式在每个拉回中的整除及余因子在真点非零。逐对取互素倍率，105 次真正的多项式 gcd 找回该原式，210 次稳定子单射及其重数上界通过。
* 用 fibrekit 取 $5<p\le10^5$ 共同阶仅含 3、5 的惰性素数，19 个原生标号逐个按模幂取重，另核四个小窗的部分平方和。以 3 的对数为坐标，17725 档尺度、70900 个端点验交叉项、格点数和舍入。54 组核逆幂参数。小例验证用到的代数和算术步骤，并不满足所有理论大门槛，未从小例外推 (DD9)。
* 按准确阶分组，所有幂与单位根都在各自的环上使用。无关于先前 targets、零目标或者 parity 的假设，没有将小块结论投影到高位。特别地 (DD11) 本身不是 T 的判据。只读复核已独立反查 §§1–5 的推导。
