# 首个改动之后的短区间

## 1. 不需要整段交替（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [WIDEMOMENT §§1–4](WIDEMOMENT.md) 的单域或单角色。前者只用该域本身的 Dedekind zeta 的 GRH，后者只用第二族 $(m,t,t)$ 的 Dedekind zeta 的 GRH。本篇仍取该文 (3421) 全部参数。两列 $c,\tilde c$ 在 $j<X$ 完全相同，在 $[X,Xe^S]$ 只在一次素数处有差，且 $(\tilde c(p)-c(p))/\ln p$ 是整数。每列均有 $|c(j)|\le d\ln j$ 的上界。真列取 §1 指定的列，比较列在 $[-\lambda-S,\lambda+S]$ 的支撑内有该文 (3422) 要求的非负测度。§2 给出更弱的有限精度替代要求。

给定非负整数 $r$，令
$$
  h=r+1,\qquad 4096h\le W,\qquad
  H=\lambda\left(\frac{1024h}{W}\right)^2,\qquad
  L_0=\lambda/W^2.                                                   \tag{3432}
$$
若 $[X,Xe^{L_0}]$ 中有改动，则 (3430) 在 **$0\le y<H$** 去零后至少变号 $h$ 次。因此在 $[X,Xe^H)$ 中至少有 $h+1$ 个改动位置。后一句只为较弱的计数解释，若跳量只取 $\pm d$，则至少有 $2h+1$ 个。结论没有要求比较表的分裂密度或变化次数的先验上界。

尤其可取 $X$ 等于首个改动的素数，只须当时仍满足 (3421) 和所需支撑。在 (3423) 下有
$$
         H\le 2^{22} h^2(\ln X) X^{-1/(8192d)} .                    \tag{3433}
$$
当右端至多 1，普通区间长度至多 $2^{23}h^2(\ln X) X^{1-1/(8192d)}$。这是**第一处改变后须在多近处出现相反的累计差**，不需要匹配结论中允许的例外集。$W$ 的选择范围比 (3117) 的频率范围窄，两个结论的适用性须分别检查。

## 2. 在起点加上一个 Chebyshev 多项式

### 2.1 一个比率

令 $T_n$ 由 $T_0=1,\ T_1=z,\ T_{n+1}=2zT_n-T_{n-1}$ 定义。于是 $T_n(\cos u)=\cos(nu),\ T_n(\cosh v)=\cosh(nv)$，直接由加法公式。设
$$
 \begin{split}
      n&=\lfloor V/512\rfloor,\qquad b=\sin(H/\lambda),\\
      z(y)&=\frac{1+b-2\sin(y/\lambda)}{1-b},\qquad
      G(y)=\left(\frac{T_n(z(y))}{T_n(z(0))}\right)^2 .
 \end{split}                                                        \tag{3434}
$$
$0<H\le\lambda/16<S$。$z$ 在 $[0,S]$ 递减，$z(H)=1,\ z(S)\ge-1$。$G$ 在此区间内介于 0 和 1。进一步
$$
 \begin{array}{ll}
    G(y)\le4e^{-7h\lambda}        & (H\le y\le S),\\
    G(y)\ge e^{-\lambda/64}/4    & (0\le y\le2L_0).
 \end{array}                                                        \tag{3435}
$$
证明如下。$z(0)=\cosh\theta_0$，$\theta_0=2\operatorname{artanh}\sqrt b\ge2\sqrt b$。因 $\sin u\ge u-u^3/6$ 对 $u\ge0$ 成立，$b\ge.99 H/\lambda$。故 $2n\theta_0\ge4(V/513)\sqrt b>7h\lambda$。在近端置 $z(y)=\cosh\theta_y$，由 $\cosh\theta_0-\cosh\theta_y\ge\cosh(\theta_0-\theta_y)-1$ 得
$$
       0\le\theta_0-\theta_y
       \le\sqrt{4\sin(y/\lambda)/(1-b)}\le4/W .
$$
下界于是由 $\cosh(n\theta_y)/\cosh(n\theta_0)\ge e^{-4n/W}/2$ 得到。

### 2.2 预测误差

(3427) 中任一 $F$，取 $F G$ 仍有 (3428) 的**同一误差上界**。也可以直接要求两列对这些 $F G$ 满足 (3428)，无需要求比较列有谱。只增加了在 (3429) 之后展开 $G$ 的步骤。按变量 $e^{iy/\lambda}$ 作 Laurent 展开，$z$ 的系数一范数至多 $(3+b)/(1-b)\le4$，递推给 $T_n(z)$ 的一范数至多 $9^n$。分母至少 1，$G$ 次数至多 $2n$，系数一范数至多 $81^n$。故最高频率
$$
       (2n+\lfloor V/128\rfloor+r)/\lambda<2W .
$$
(3429) 代去对数的误差不增加，因为 $|FG|\le1$。第二项至多
$$
       16\lambda^{-1}\exp\left[
              V\left(\frac{\ln4}{128}+\frac{\ln81}{512}
                                           -\frac1{32}\right)\right]
                       \le e^{-V/128}/2 ,
$$
其中 $\ln4<1.4,\ \ln81<4.4$。因此预测的总误差仍满足 (3428)。

本篇只需上面的递推及初等恒等式。先检索了仓库的 Chebyshev 多项式、Christoffel 与 Remez 相关材料，没有套用外部最优性定理。

### 2.3 比较信号与其余部分

反设 (3430) 在 $[0,H)$ 去零后变号至多 $r$ 次。按其在此区间内的实际变号数，取 (3427) 的符号与根，将每个根放在新符号第一次出现处。故 $AFG$ 在 $[0,H)$ 非负。令 $p$ 为首个有改动的位置。
$$
                x_p+\frac1{16p}\le y\le x_p+\frac1{8p}
$$
位于 $[0,2L_0]$ 内，因为 $x_p\le L_0$ 且 (3421) 给 $W\le e^{\lambda/8192}$。同 (3431) 的整数间隔论证，真正的符号变化只能在素数处，因而 $|F|\ge(32\lambda p)^{-r},\ |A|\ge1$。同一截面缩放给
$$
                  f(y)\ge (2S)^{-1} e^{-Wy/2}
                                      \ge (2S)^{-1} e^{-\lambda/W}.
$$
所以 $J_{\tilde c}(FG)-J_c(FG)$ 在 $[0,H)$ 的积分至少为
$$
  \frac{\exp(-\lambda/64-\lambda/W-L_0)}
       {128 S p \sqrt X}\,(32\lambda p)^{-r}
                              \ \ge e^{-2h\lambda}.                 \tag{3436}
$$
用 $\ln(32\lambda p)\le2\lambda$、$\ln p\le\lambda+L_0$，及
$\ln(128S)+\lambda/64+\lambda/W+2L_0\le\lambda/2$ 即可。反向的积分只可能在 $[H,S]$，由 $|A|\le 2dXe^S$ 和 (3435) 最多
$$
           8d\,e^{9\lambda/8-\lambda/2}e^{-7h\lambda}
                                      \le e^{-5h\lambda}.            \tag{3437}
$$
这就与总误差至多 $2e^{-V/128}\le2e^{-32h\lambda}$ 矛盾。若各步绝对值均为 $d$，首次非零需一步，每次变号至少须两步，故有 $2h+1$ 个位置。

## 3. 一个局部重数的用途

固定 §1 的第一种输入。若一张改表与真表只允许在候选集 $\mathcal V$ 变动，并要求每次变化的完全分裂指标跳量为 1，则
$$
     \#(\mathcal V\cap[X,Xe^H))\le 2h
       \quad\Longrightarrow\quad
     \text{两表在 }[X,Xe^{L_0}]\text{ 的完全分裂指标逐颗相同}.          \tag{3438}
$$
例如只替换一个共同阶 $D$ 的成员，允许旧成员消失和新成员出现。若两表在该阶都满足 $\sum_{p:D_p=D}\ln p\le D\ln9$，则 $\mathcal V$ 可取两表成员并，在 $[X,\infty)$ 中有至多 $2D\ln9/\lambda$ 个位置。故 $D\ln9\le h\lambda$ 时，通过 §1 检验的改动必须在首段保持这个指标。真表的对数上界只需这些不同的素数整除 $9^D-1$；对改表单独要求。若所要求的上界只给成员数、而允许另改任意多的非成员做补偿，就不能由此排除。对若干阶可把 $D$ 换成它们的和。这里仍未估出一张未知真表的成员数。

## 4. 核验

~~~bash
python3 -I -B -S code/firstchange.py | cmp - code/receipts/firstchange.txt
~~~

对三种 $b$、每种 48 个次数，用两个等价的有理多项式公式比较 720 个值并核验 144 个系数范数。对 $16000<p\le64000,\ p\equiv7\bmod12$ 的 1133 颗以有理区间检验对数位置间隔，fibrekit 给出 370 颗有 $3\mid M/h_p$。另对全部 12 步正负走法的 49152 个前缀核验 3496 次变号的步数限制。未在大于 (3421) 下界的真窗数值计算零点。
