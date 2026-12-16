# 同时幂在 $X=0$ 能有多高的接触阶

取 $A=1-X,\ B=1+X$，则 $X=4$ 给 $A=-3,B=5$。给定正整数 $d$，令
$$
 F(X)=\sum_{i+j\le m} c_{ij}(X) A^{di} B^{dj},
 \qquad i,j\ge0,\quad \deg c_{ij}\le r,\qquad
 h=\ln\sum\|c_{ij}\|_1 .
$$
系数均为整数，$m\ge1$，至少一个 $i+j=m$ 的系数非零。只读研究提出在虚轴上固定相位读最高层，能处理 $h$ 小于 $d$ 的情形。下文同时读多个径向层，对固定 $r$ 可将 $h$ 放宽到 $d^2$ 的常数倍，$m$ 足够大时这个量级不能再提高。

## 1. 多层抽取（P-NTAIL-730 · PROVED）

取实数 $0<\delta\le1/4$ 和整数 $1\le b\le m$，记 $\ell=r\ln(2d/r)$（$r=0$ 时取零）。若
$$
    300 b(r+1)\le d\delta^2,\qquad
    h+\ell+\ln4\le b d\delta^2/4,                              \tag{PH1}
$$
则 $F\ne0$ 且
$$
 T=\operatorname{ord}_{X=0}F,\qquad
 T\ln2\le h+\ell+\ln2+dm\ln(1+4\delta),\qquad T\le6dm\delta . \tag{PH2}
$$

### 1.1 固定相位的离散点

对 $X=\mathrm i\tan\theta$ 有 $A^{-d}=e^{\mathrm i d\theta}(\cos\theta)^d$ 和 $(B/A)^d=e^{2\mathrm i d\theta}$。选一个模长为 1 的 $z$，令
$$
 P_a(X)=z^a\sum_{j=0}^{m-a}z^{2j}c_{m-a-j,j}(X),\quad 0\le a\le m ,
$$
使 $P_0$ 有一个系数模至少 1。只需先选出整系数表某个非零的 $X$ 次幂，该项作为 $z$ 的多项式在单位圆上的模平方均值至少为 1。

设 $L=\lceil1/\delta\rceil,\ \alpha=2\pi L/d$。给 $0\le a<b,\ 0\le t\le r$ 取
$$
 \theta_{at}=\theta_0+[12(b-1-a)(r+1)+t]\alpha,\qquad
 x_{at}=\mathrm i\tan\theta_{at},\quad y_{at}=(\cos\theta_{at})^d .
$$
选 $\theta_0\in[\arctan\delta,\arctan\delta+\alpha]$ 使 $e^{\mathrm i d\theta_0}=z$。全体角都在 $[\arctan\delta,\arctan(2\delta)]$，因为区间长度至少 $4\delta/5$，而 $12b(r+1)\alpha\le96b(r+1)/(d\delta)<\delta/2$。在每一点有
$$
       F(x_{at})/A(x_{at})^{dm}=\sum_{u=0}^m y_{at}^u P_u(x_{at}).
$$
$u\ge b$ 的尾项合计模至多 $e^{h-bd\delta^2/4}$，因 $|x_{at}|\le1/2$ 且 $\ln(1+\delta^2)\ge\delta^2/2$。

### 1.2 分开径向层

每两个相邻组，后一组最小的 $\ln y$ 比前一组最大的 $\ln y$ 至少大
$11(r+1)\alpha d\delta\ge66(r+1)$，由 $-d\tan\theta$ 的导数公式（即 $\ln y$ 的导数）即得。在组 $j-1,j$ 之间取两端 $\ln y$ 的中点为 $\ln w_j$，置
$$
   \lambda_0=1,\qquad \lambda_u=(w_1\cdots w_u)^{-1},\qquad
       Q_u=P_u/\lambda_u \quad(0\le u<b).
$$
对组 $a$ 的每个 $y=y_{at}$ 有
$$
   \lambda_a y^a\ge1,\qquad
   \frac{\lambda_u y^u}{\lambda_a y^a}\le
                       e^{-33(r+1)|a-u|}\quad(u\ne a).
$$
这来自逐个换相邻项的比。记 $M=\max_{a,t}|Q_a(x_{at})|$。组 $u$ 内同一多项式用 $r+1$ 个点插值，到组 $a$ 的距离至多 $26s(r+1)\alpha$，$s=|u-a|>0$，因 $\sec^2\theta\le2$。组内两点相隔至少其编号差乘 $\alpha$。于是
$$
 |Q_u(x_{at})|\le M\,[26s(r+1)]^r 2^r/r!
                       \le M(300s)^r .
$$
用 $r!\ge(r/e)^r$，$r=0$ 时直接为常数。又 $Q_0=P_0$，从首组到其系数的 Lagrange 插值损失至多
$(3/\alpha)^r/r!\le e^\ell$，因为各线性分子一范数至多 $3/2$。故 $M\ge e^{-\ell}$。

取达到 $M$ 的那一点，各项除以 $\lambda_a y^a$。其它组的总模至多 $M/4$，由于
$2\sum_{s\ge1}e^{-33(r+1)s}(300s)^r\le 2\sum_{s\ge1}16^{-s}<1/4$。尾项按 (PH1) 也至多 $M/4$。还原后 $|A|\ge1$，故该点 $|F(x_{at})|\ge e^{-\ell}/2$。这同时证明了非零性。

半径 $4\delta\le1$ 的圆上 $|F|\le e^h(1+4\delta)^{dm}$。对 $F/X^T$ 用最大模原理，$|x_{at}|\le2\delta$，得 (PH2) 第一界。第二界用 $b\le m$ 和 $4+1/16<6\ln2$。

## 2. 量级和算术解释（P-NTAIL-731 · NEGATIVE STRUCTURAL）

任取 $0\le r<d$，若 $m\ge m_0=\lceil8d/(r+1)\rceil$，存在**非零系数表**使 $F$ 恒等于零、表的最高层恰为 $m$，且
$$
                       h\le 50 d^2/(r+1).                         \tag{PH3}
$$
在 $m_0$ 层以下（含本层）有 $L=(r+1)(m_0+1)(m_0+2)/2$ 个整数未知量，输出仅 $N=m_0d+r+1$ 个坐标，$L\ge2N$。各输入取 $0,\ldots,B_0-1$，$B_0=2^{m_0d+\lfloor\log_2 L\rfloor+3}$，每一输出至多 $1+B_0 L2^{m_0d+1}<B_0^2$ 种。两个表同像，相减得解。令 $z=d^2/(r+1)\ge d$，则 $m_0d\le9z,\ L\le55 z$，$\log_2 L\le6+\log_2 z\le 6+2z$。由 $\ln(LB_0)$ 得 (PH3)。最后将全表的 $i$ 同加一个非负整数以达到指定的 $m$，不会改变高度。此结论只用于不能单靠表的短小和非空保证复合非零。

现在令 $G$ 为 $\gcd((-3)^d-1,5^d-1)$ 的奇部。取 $d=2D$ 即覆盖共同阶整除 $D$ 的全部惰性素数及相应匹配重数。假设有 $u\ge1$，在 $\mathbb Z[U,V]$ 中
$$
       \sum c_{ij}(4) U^i V^j\in(U-1,V-1)^u,\qquad F(4)\ne0 .
$$
必有 $u\le m$，且 $G^u4^T\mid F(4)$。若最高层有某个 $c_{ij}(4)\ne0$，采用逐项三角界
$$
           S=\sum|c_{ij}(4)|3^{di}5^{dj},
$$
则 (PH1) 和 $\delta\le1/16$ 给
$$
    \frac{\ln S-T\ln4}{u}\ \ge\
       \frac{dm}u (\ln3-6\delta\ln4)\ \ge\ d/2 .                  \tag{PH4}
$$
所以用这份上界估 $\ln G$，即使 $u$ 一起增大也不会给 $o(d)$。若整层在 4 已消，或知道实际 $F(4)$ 有额外消去，(PH4) 不作判断。没有给真实 $G$ 的下界。

## 3. 核查

本目录 `python3 -I -B -S code/phase_layers.py`。以有理数检查 4160 组径向交叉项界，按整二项式展开 259 个满足条件的大 $d$ 例子（其中 223 个 $b>1$，一例低层有超过 $2^{d/3}$ 的系数），最大实际接触阶 37。另核 248 个小例的真实整数整除，112 个 $G>1$，核了 210 组计数与 36 个准确恒等式。本篇只估算术手段的性能，未对任何 parity、targets、先前历史、P-z0 或 P-proj 另设条件。
