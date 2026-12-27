# 公共模数上切向多项式的精度

取 $a=9^L,b=25^L,\ G(L)=\gcd(a-1,b-1)$，正整数 $L$ 不限奇偶。目的为控制 [HANKEL §2](HANKEL.md) 中一份低频同时出现于许多幂点的可能性。在 $G(L)$ 上两坐标都等于 1，因而只作一次模约化不能区别幂点。本篇先考察所有更高次的同时约化。只读复核给出了用齐次 resultant 去掉未知方向的方法。

## 1. 对所有素因子的同一齐次式（P-NTAIL-354 · PROVED）

取 $q>1,\ q\mid G(L)$，记 $g=\ln q,\ \theta=g/L$，给正整数 $s$。对每个 $p^e\Vert q$，从 $a,b$ 选取 $c_p$，并取非负整数 $\alpha_p,\beta_p$，满足其中至少一个为 1，且
$$
           a\equiv c_p^{\alpha_p},\quad b\equiv c_p^{\beta_p}\pmod{p^{se}}.
$$
总可取到。选 $a-1,b-1$ 中赋值较小者对应的底，令该赋值为 $e_0\ge e$，按 [POWER_CHORD (C6)](POWER_CHORD.md) 的二项式证明 $v_p(c_p^i-1)=e_0+v_p(i)$ 对 $i>0$ 成立（$p=2$ 有 $e_0\ge3$），故能生成模 $p^{se}$ 的所有 $1\bmod p^{e_0}$ 单位。

若非零齐次整数二元式 $P(U,V)$ 次数 $d\ge1$，$H=\ln\|P\|_1$，对所有这样的 $p$ 有 $p^{se}\mid P(\alpha_p,\beta_p)$，则
$$
        \boxed{\quad\sqrt s\le
         \frac{2^{20}d}{\theta}
             \left(1+\frac{H+d\ln(2s)}{g}\right).\quad}             \tag{H12}
$$
没有假定 $q$ 无平方因子或 $s<p$，每个 $p$ 可作不同选择。等价地，这是给定低高度共同切向关系时对 $\ln q$ 的限制，右端含 $1/g$ 及 $1/g^2$。

### 1.1 非碰撞方向的满秩

反设 (H12) 失败。记 $\tau=\sqrt s$，且
$$
 R=\lceil2048d\tau/\theta\rceil,\quad S=\lfloor s/R\rfloor,
       \qquad N=RS.
$$
因 $\theta<2.2$，有 $\tau>470000,\ R\le2048d\tau/\theta+1<0.002s,\ 0.998s<N\le s$。在 $0\le i,j<\lceil4\tau\rceil$ 取列，置 $x=Ui+Vj,\ y=a^i b^j$，行取
$$
                 x^r y^k,\qquad 0\le r<R,\quad 0\le k<S .
$$
给定使全部 $x$ 两两不同的复射影点，行秩为 $N$。事实上 $y$ 也两两不同。若有非零式 $F(X,Y)$ 次数分别小于 $R,S$ 在整格消失，除尽 $Y$，取边长 $\lceil\lceil4\tau\rceil/2\rceil$ 的半格（两半格相加仍在整格内），作平移 $F(X+x,Yy)$，共至少 $4N$ 个，全在同一个半格消失。若有公共不可约因子，至少 $4N$ 个逆平移均整除 $F$，且互异。理由为比较任意两个平移时，加常数非零，乘常数非 1，如 [HANKEL §1.2](HANKEL.md)，逐个 $Y$ 系数看 $X$ 首项及平移可知只有 $Y$ 可能相伴，已排除。与总次数小于 $R+S$ 矛盾。取平移的一个线性组合和 $F$ 互素，因可在每个因子上避开一个真线性子空间。若 $F$ 不含 $Y$，不同横坐标太多。否则消去 $Y$，非零 resultant 的 $X$ 次数小于 $2RS$，却有至少 $4N$ 个不同的根。故满秩。

从 $P$ 除尽使 $x$ 发生碰撞的所有本原线性因子，按重数计，得到 $P'$。这些因子均能写成 $\lambda U+\mu V$，两系数的绝对值均 $<4\tau$。每个被去掉的因子满足
$$
 \sum_{p^e\Vert q}\min(se,v_p(\lambda \alpha_p+\mu \beta_p))\ln p\le24L\tau
$$
（零的赋值为无穷）。清分母后的 $a^\lambda b^\mu-1$ 非零，绝对值不超过 $\exp(24L\tau)$，各处赋值至少是所列截断值，由幂同余及 (C6) 得到。重复去除后
$$
  \sum_{p^e\Vert q}\min(se,v_p P'(\alpha_p,\beta_p))\ln p
                          \ge sg-24d L\tau>0.999sg .              \tag{H13}
$$
又 $\ln\|P'\|_1\le H+d\ln2$，将 $U$ 置为 1，用 [HANKEL §1.1](HANKEL.md) 的 Mahler 两侧不等式及整因子 Mahler 量至少为 1 即得。若 $P'$ 为常数，(H13) 已矛盾，因为反设给 $H+d\ln2<\tau\theta g/(2^{20}d)<0.001sg$。

对 $P'$ 的每个相异复射影根选一个不为零的满阶子式。给这些子式各取 $1,\ldots,d+1$ 中的整数系数，使其和 $D$ 在各根均非零。每个根排除的元组不超过总数的 $1/(d+1)$。$D$ 为齐次整数式，次数 $N(R-1)/2$。故 $\mathcal R=\operatorname{Res}(P',D)$ 是非零整数。

### 1.2 低项赋值和误差列

固定 $p^e\Vert q$，取 $\alpha_p=1$ 的图，写 $(U,V)=(1,\beta_p+Z)$，另一图对换。看 $D$ 的 $Z^h$ 系数，$h<\lceil N/4\rceil$。逐列展开后有 $A>3N/4$ 列取常项。用该点的 $x=\alpha_p i+\beta_p j$，这些列中的行函数为
$$
 x^r y^k=x^r\sum_{n=0}^{s-1}\binom xn(c_p^k-1)^n
                                  +\text{一个 }p^{se}\text{ 的倍数}.
$$
对实际非负整数 $x$，二项式展开在 $n\ge s$ 均被截去，且 $y\equiv c_p^x$。右边有限和作为 $x$ 多项式，其 $x^m$ 系数赋值至少 $(m-r)e/2$。确实 $n\ge m-r$，奇素数用 $v_p(n!)\le n/2$；2 用 $v_2(n!)\le n$ 及 $v_2(c_p^k-1)\ge\max(e,3)$。

若有 $B$ 列选择了上述误差，须保留 $Bse$ 的贡献。其余 $A-B$ 个常项列在多项式中选的次数 $m$ 互异，否则取到同一个系数向量，子式为零。带正次 $Z$ 的列仍为整列。逐项赋值因此至少为
$$
 e\left(Bs+\frac{(A-B)(A-B-1)}4-\frac{(A-B)R}2\right)
 \ge e\left(\frac{9N^2}{64}-\frac{3N}{16}-\frac{NR}2\right)
 >eN^2/8.
$$
第一步用 $s\ge N$ 保证随 $B$ 不减。这样无需把单列的 $p^{se}$ 同余提升成整个行列式同样精细的逐项等式。

故在模 $p^{e\lfloor N^2/8\rfloor}$ 下，平移后的 $D$ 含因子 $Z^{\lceil N/4\rceil}$。二元齐次 resultant 在交换坐标、将一变量加另一变量的整数倍时只差符号，用系数逐次分解成线性因子后的行列式乘积即得。以给定次数写 Sylvester 行列式，在模数下删去 $D$ 低项，按乘法性得到
$$
 v_p(\mathcal R)\ge
 \min(e\lfloor N^2/8\rfloor,\ \lceil N/4\rceil\,v_p(P'(\alpha_p,\beta_p)))
                  \ge (N/10)\min(se,v_p(P'(\alpha_p,\beta_p))).
$$
上述恒等式均为系数的多项式恒等式，故在某仿射图首项为零时仍适用。合计由 (H13) 得 $\ln|\mathcal R|>0.099Nsg$。

### 1.3 大小的矛盾

$x$ 的系数绝对值和小于 $8\tau$，$\ln y\le24L\tau$。按行列式展开并用 Sylvester 矩阵各行的二范数上界，
$$
 \ln|\mathcal R|\le NR(H+d\ln2)+d\{2\ln(d+1)+N\ln N
                              +NR\ln(8\tau)+24NSL\tau\}.
$$
同除 $Nsg$。含 $R$ 的项合计 $<0.002$，因为 $16\tau<2s$，$R\le2049d\tau/\theta$ 及反设。最后一项至多 $24/2048<0.012$。剩下的两项小于 $10^{-5}$，用 $d<2.2\tau/2^{20}$、$g\ge\ln2$ 及 $\ln\tau/\tau$ 在 $\tau\ge470000$ 下降。与 §1.2 矛盾。

### 1.4 核验范围

`python3 -I -B -S code/tangent_form.py`。取 $L=1,3,5,7,9,15,21$，全部 $p^e\Vert G(L)$，用 $(R,S)=(2,5),(3,4),(2,12)$，$s=N,N+2$。以整数平移插值恢复 21 个满阶子式，逐个核对齐次代值、方向提升、含误差列的原始下界，合计 408 个 Taylor 系数、204 个二次式 resultant、1394 个碰撞线性因子的赋值，12 次需交换两轴。小矩阵未要求 $R<0.002s$，故核验的是化简前的系数下界。另验 27 组大参数的常数。

(H12) 针对**同一个**齐次关系。一个因子在若干 $p$ 处相合时可只取该子积为 $q$。每个 $p$ 分别存在不同的低次数关系，尚不能让 $q$ 取整个 $G(L)$。
