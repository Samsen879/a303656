# 用支撑的实际面积控制长截断

目标是把 [P888](COMMON_DENOMINATOR.md) 中 $M^3=d^2 T$ 的方形代价换成支撑差在其本身格中的面积。需要对**原式**同时控制系数和消失阶。只读复核提出把平行切片分给互不相交的 Fourier 射线。这里再用两个轴的 Poisson 核保留宽度，去掉主项中的对数损失，并处理细长的情形。

## 1. 按方向同时限制（P-NTAIL-899 · PROVED）

设非零整式 $F(X,Y)$ 在 $\mathbb Q(X)[Y]$ 和 $\mathbb Q(Y)[X]$ 均无重根，
$$
       a=\deg_X F\ge1,\quad b=\deg_Y F\ge1,\quad d_0=\max(a,b),
 \quad h=h_0(F),\quad J=\ln(2d_0),\quad T=1+h+J .
$$
$L=\ln|F|$ 在两个单位圆上取值，$\widehat L(m,n)$ 是用负指数的 Fourier 系数。角测度各自归一。令 $r_D=1-1/(2D)$。对本原整数方向 $(u,v)$，以整体变号为同一个方向，置 $R=\max(|u|,|v|)$，
$$
 \Delta_{u,v}=\left(
    \sup_{|\xi|=|\eta|=1}h_0(F(\xi Z^u,\eta Z^v))-h-\tfrac12
                       \right)_+.
$$
仍用 [P885](SLICE_DISCRIMINANT.md) 的 Laurent 约定，特化成零的对数平均取负无穷。则
$$
 \boxed{\begin{gathered}
   \sum_{m,n\in\mathbb Z}\left(
      \frac{|m|}{a}r_a^{|m|}+\frac{|n|}{b}r_b^{|n|}
      \right)|\widehat L(m,n)|^2\le2T,\\
     \sum_{(u,v)/\pm}
       \frac{R\Delta_{u,v}^2}{-\ln(1-r_{d_0}^{\,R})}
           \le4d_0T .
 \end{gathered}}                                                   \tag{SE1}
$$
第二个和只遍历本原方向。因分母至多 $J$，对任意 $A,E>0$，$R\ge A$ 且 $\Delta_{u,v}\ge E$ 的方向数至多 $4d_0TJ/(A E^2)$。上确界对每个方向单取。

**证明。** 用 [P884–885](SLICE_DISCRIMINANT.md) 的单位圆根展开。先取 $x$，写 $F(x,Y)$ 的根为 $\alpha_i(x)$，置 $\beta_i=\alpha_i/\max(1,|\alpha_i|)^2$，$S_j(x)=\sum_i\beta_i^j$，首项或判别式为零的有限集合略去。对 $D=b$ 或 $d_0$ 有
$$
       \int\sum_{j\ge1}\frac{r_D^j}{j}|S_j(x)|^2\,dx\le2bT.         \tag{SE2}
$$
确实 (SD1) 的根差积估计在 $r_D$ 上给对角 $b\ln(2D)$，异根径向代价 $-\binom b2\ln r_D\le b/2$，余项积分至多 $(2b-2)h$。这里 $F$ 的判别式是非零整式。由外根折回后的对数级数，$L$ 在 $Y$ 频率 $-j<0$ 的系数为 $-S_j(x)/(2j)$，单位圆上的根可按 [P402 §5.1](FIXED_LOGS.md) 取极限。$L$ 的正部有界，总积分为有限的 $h$，故绝对可积，可以逐轴计算。对 $x$ 用 Bessel 不等式（减去有限个 Fourier 分量后平方积分非负），并计入共轭频率，得 (SE1) 第一式的纵轴项 $\le T$，交换轴即得全式。

若 $|u|\ge|v|$，取 $u=R$。给定 $x=\xi Z^u$，$y=\eta Z^v$ 条件均匀分布于 $y^u=\eta^u(x/\xi)^v$ 的 $u$ 个根，由本原性。每个 $|1-\overline y\beta_i|$ 按 (SD1) 改用 $r=r_{d_0}$ 倍的 $\beta_i$，作上界时多付 $-(b/2)\ln r\le1/2$。新级数绝对收敛，只余 $j=ul$ 的频率，故
$$
 \Delta_{u,v}\le\sum_{l\ge1}\frac{r^{ul}}{ul}
                     |\widehat{S_{ul}}(vl)|,\qquad
 \frac{u\Delta_{u,v}^2}{-\ln(1-r^u)}
          \le\sum_{l\ge1}\frac{r^{ul}}{ul}|\widehat{S_{ul}}(vl)|^2.
$$
不同本原方向与 $l$ 给出的 $(ul,vl)$ 两两不同，故合计至多 $2bT$。余下 $|v|>|u|$ 交换轴，合计至多 $2aT$。此处没有从几乎处处的二重 Fourier 收敛直接取曲线限制。

## 2. 同时界定系数和环面初阶（P-NTAIL-900 · PROVED）

沿用 §1，令
$$
         M_0=\max\big\{(ab T)^{1/3},\sqrt{d_0TJ}\big\}.
$$
对所有 $|\xi|=|\eta|=1$ 有
$$
 \boxed{\qquad
         \ln\|F\|_1\le h+8M_0,\qquad
            \operatorname{ord}_{(\xi,\eta)}F\le256 M_0.
              \qquad}                                              \tag{SE3}
$$
特别 $d_0\gg TJ^3$ 且 $a=b=d_0$ 时，主项没有 [P885 (SD2)](SLICE_DISCRIMINANT.md) 的 $J^{1/3}$。

**双轴平滑。** 对 $A\ge1$，在两轴用 (SD4) 的 Poisson 核，半径分别为 $\exp(-A/a),\exp(-A/b)$。在 $(\xi,\eta)$ 得到 $L$ 的加权平均记为 $L_A$。写 $\lambda=|m|/a+|n|/b$。因 $r_a\ge\exp(-1/a)$ 及其纵轴版本，(SE1) 第一式中权至少 $\lambda e^{-\lambda}$。由 Cauchy
$$
  |L_A-h|^2\le2T
    \sum_{(m,n)\ne(0,0)} e^{-(2A-1)\lambda}/\lambda
           \le 2T(4ab/A+4d_0J).                                 \tag{SE4}
$$
确实对正象限和 $c=2A-1\ge A$ 有
$$
    \sum_{m,n\ge1} e^{-c\lambda}/\lambda
        =\int_c^\infty\frac{ds}{(e^{s/a}-1)(e^{s/b}-1)}
        \le ab/c .
$$
正半横轴给 $-a\ln(1-e^{-c/a})\le a\ln(1+a/c)$，其余相同。核的 Fourier 级数绝对一致收敛，只须 $L$ 可积。取 $A=M_0\ge1$ 得 $|L_{M_0}-h|\le4M_0$。

在圆内点评估 $\ln|F|$，逐轴用 (SD4) 得不超过 $L_{M_0}$。分别用 (SD4) 后的倒序式论证回到两圆边界，代价至多 $2M_0$。因此 $\ln\sup |F|\le h+6M_0$。每个系数由 Fourier 积分可界，另加 $\ln((a+1)(b+1))\le2J\le2M_0$ 即得。

**从下方反查根。** 反设在某个单位点有阶 $r\ge256M_0$。以弧度为单位，两角从该点偏移至多 $r/(16a),r/(16b)$ 时，每个单项式沿此线段的频率模不超过 $r/8$。前 $r$ 项消失，实参数 Taylor 余项至多
$$
        \|F\|_1(r/8)^r/r!\le \exp(h+8M_0-r),
$$
用了 $\exp(2)<8$。若半宽 $w=r/(16a)<\pi$，则 $t=M_0/a\le w/16<1$。此轴 Poisson 核在 $0<|\theta|\le\pi$ 上满足
$$
  \frac{\sinh t}{\cosh t-\cos\theta}\le\frac{\pi^2t}{\theta^2},
$$
用 $\sinh t\le2t,\ 1-\cos\theta\ge2\theta^2/\pi^2$。故窗口外归一化权至多 $\pi t/w\le16\pi M_0/r$，半宽达到 $\pi$ 时为零。两轴合计漏掉小于 $1/2$。在窗口外用 $\ln\|F\|_1$ 得 $L_{M_0}\le h+8M_0-r/2<h-4M_0$，与 (SE4) 冲突。

## 3. 在支撑差格中选取两轴（P-NTAIL-901 · PROVED）

令 $C$ 为本原有理不可约整式，总次 $d$，支撑差生成秩二格 $\Gamma$，格指数为 $s$。令 $V$ 为全部支撑差，定义
$$
     B_C=\max_{v,w\in V}\frac{|\det(v,w)|}{s},\qquad
     T=1+h_0(C)+\ln(2d),\qquad
     M=\max\big\{(B_C T)^{1/3},\sqrt{d T\ln(6d)}\big\}.
$$
$1\le B_C\le2d^2/s$。有
$$
 \boxed{\quad \ln\|C\|_1\le h_0(C)+24 M,\qquad
       \operatorname{ord}_{(\xi,\eta)} C\le768 M
                        \quad(|\xi|=|\eta|=1).\quad}               \tag{SE5}
$$
这里 $B_C$ 无须等于支撑凸包面积。取 $d$ 很大，支撑 $(0,0),(1,0),(d-1,1),(d,1)$ 时 $s=1$ 而 $B_C\le2$，可以和 $d^2/s$ 相差很大。此行只举几何关系。

**证明。** 取最长支撑差 $v$，长度 $l$，沿它及其垂线分别除以 $l$ 和 $s B_C/l\le l$。新平面中每个支撑差在 $[-1,1]^2$ 内，格的行列式为 $1/B_C$，所有非零格向量长度至少 $1/l$。取最短非零格向量 $g$，其本原性使其可扩成一组基（整数 Bézout）。另一基向量 $f$ 按 $g$ 约到沿 $g$ 分量模至多 $|g|/2$，由 $|f|\ge |g|$ 得两向夹角正弦至少 $\sqrt3/2$。把每个差写成这组基的整数坐标，两坐标最大绝对值 $a,b$ 分别至多
$$
      \frac{\sqrt2}{|g|\sin\angle(g,f)},\qquad
      \frac{\sqrt2}{|f|\sin\angle(g,f)}.
$$
于是 $a,b\le 2l\le3d,\ ab\le (4/\sqrt3)B_C\le3B_C$。

返回原平面，按同一组格基作指数代换，扣掉单项式，把两个最小指数各移到 0，得两轴次数正好为 $a,b$ 的整式 $F$。若 $F$ 可约，则代回格基单项式给 $C$ 的 Laurent 分解。$C$ 不含坐标因子，代换对指数单射且非单项式仍非单项式，矛盾。故可用 §2。一范数相等，Mahler 量不变，因整指数矩阵行列式非零，角环面上的像测度仍为均匀测度（两个整数可逆基变换及对角整数倍增）。在环面上局部对数坐标中代换可逆，故初阶也不变。§2 的 $T$ 此时至多 $2T$，$M_0\le3M$。得到 (SE5)。

## 4. 大质量与短曲线要求支撑面积超过周期（P-NTAIL-902 · PROVED）

采用 [P888 (CD1)](COMMON_DENOMINATOR.md) 的所有假设，含 $z_D\ge K^{-3}$，记 $d,T,B_C$ 如 §3。则
$$
  \boxed{\quad
    d^3 B_C T>D^3/K^{24},\qquad B_C>D K^{76}.
                          \quad}                                  \tag{SE6}
$$
而且 P888 的 $S$ 和 P889 的分母 $k$ 满足
$$
 \deg S\le K^4(B_C T)^{1/3},\quad
     D/d<1+h_0(S)\le K^8(B_C T)^{1/3},\quad
             k^3D\le K^{34}(B_C T)^{5/3}.                         \tag{SE7}
$$

**证明。** 先按 §3 取 $M$，暂保留平方根项。由 (CD2)，$d/T\ge D^{.007},\ K<D^{.000001}$，$\ln(6d)<4K$。故 $T\le M\le2(d^2T)^{1/3}\le2D^{17/36}$，因为 $\ln(6d)<(d/T)^{1/3}$。以 $H=10000KM$ 重用 [P887 (CL3)](CONTACT_LENGTH.md)，仍取 $\epsilon=D^{-.01}$。逐项检查：

* $C(1,1)$ 被 $P_D$ 整除，(SE5) 给其绝对值小于 $P_D$，所以 $1\le r\le768 M$。有 $\ln\|C\|_1+r(3+\ln(d/r))\le(25+768(3+3K))M<H$。
* $g\ge K^{-3}$，而 $d/M\ge D^{.007/3}/2$，故 $4r/g<d$。又 $10^6rH/g^5<K^{20}M^2<D^{.97}$，够用。

因此所得因子 $S'$ 的次数至多 $4r/g\le K^4 M$，$U'=1+h_0(S')\le1+8H/g^2\le K^8M$。它和 P888 原来的 $S$ 一样，两项均至多 $D^{.473}$。若不同则 (MB3) 给 $2D\ln9\le 2D^{.473}(\ln(2D^{.473})+4D^{.473})$，矛盾。故 $U'>D/d$，从而 $M>D/(dK^8)$。但
$$
        d^3T\ln(6d)\le4D^2/K^{99}<D^2/K^{16} .
$$
所以 $M$ 必等于 $(B_C T)^{1/3}$。立方即得第一式，用 (CD1) 的 $d^3 T$ 上界得第二式。最后 (SE7) 的分母项由 P889 在 $S$ 上的 $k^3 D\le9\cdot10^{54}K^2(\deg S)^4 U'$ 得到。

## 5. 核查

本目录运行

```sh
python3 -I -B -S code/shape_energy.py
```

* 42 个 $c-X^v-X^w$（$X^v$ 此处表示两个变量的单项式）取独立的 $v,w$，$c=3,6$。按对数级数取前 24 层，两种符号共 27216 项，检验 (SE1) 的有限能量和 7602 条射线 Cauchy。另验六个由不同斜率本原二项式构成的积，在平行切片上恰有 $\ln2$ 的正向增益。核 48 组象限积分比较。
* 660 个支撑逐个作整基约化，核 $ab$ 上界和全部差向量的还原，其中 516 个格指数大于 1，448 个 $8sB_C<d^2$。另查四个 $K$ 起点或更大的样本。小例不用来断言存在 (CD1) 的关系。

这里的面积界可以在已有候选关系的支撑上先做检验。未推出所有高质量周期都能生成这种关系，也未从面积推断非零系数个数。仅使用底数，四个 parity、固定 targets 和所有历史共同适用，不涉及 P-z0 或 P-proj 的概率外推。
