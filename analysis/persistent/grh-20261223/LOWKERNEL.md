# 有限支撑的低位核与同阶平方和

## 1. 共同阶不超过 $X$ 时的损失（P-GRH-45 续 · PROVED）

不使用 GRH。沿用 [PRIMARY §1.1](PRIMARY.md) 的 schedule C 和 [ROWENERGY (859)](ROWENERGY.md) 的记号。对所有奇 $1<D\le X$ 写 $D=q^a r$，$q=P^+(D),\ a\ge1,\ q\nmid r$。令 $B_D\ge0$，未列入支撑者置 0。记
$$
 \begin{split}
 V&=\log X,\quad L=\log V,\quad Z=\sqrt{V/L},\quad L\ge180,\\
 b_q(r)&=\sum_{a\ge1}B_{q^a r}/q^a,\\
 {\cal D}(B)&=\sum_q\kappa_q\sum_{r:\,P^+(r)<q} I(r)b_q(r)^2/r,\\
 {\cal E}(B)&=\sum_q\kappa_q\sum_{r,s:\,P^+(rs)<q}
                   \frac{I([r,s])}{[r,s]}\,b_q(r)b_q(s) .
 \end{split}                                                               \tag{966}
$$
$r,s$ 为正奇数，$P^+(1)=1$，对 $D$ 的和也只取奇数。$\mathcal E$ 即 P33 (G2)。有
$$
 \boxed{\begin{split}
 \mathcal D(B)&\le\mathcal E(B)\le
          \exp(2.96 Z)\mathcal D(B),\\
 \mathcal D(B)&\le\sum_D \frac{\kappa_q I(r)}{D q^a} a(a+1) B_D^2 .
 \end{split}}                                                              \tag{967}
$$
若能按同一 $q,r$ 直接分组，不需要第二行。第一行的左界只为非负列声称。更精确地，令 $\Lambda(X)$ 是这些非零列中 $\mathcal E/\mathcal D$ 的上确界，$T=L-\log L$。有
$$
 \boxed{\quad 2\sqrt2(1-16/L)
   \ \le\ \frac{\log\Lambda(X)}Z
   \ \le\ 2\sqrt2(1+1.6/T)\sqrt{L/T}+8/T<2.96 .\quad}                           \tag{968}
$$
特别地两边趋于同一常数。这是**数值支撑受限**时的结论，[PRIMARY §1.1](PRIMARY.md) 则对固定 $q$ 的所有次数均适用。下界只用数学上的非负列，没有断言这种列来自真实标签，亦没有把 $\mathcal E$ 的下界当成 T 的下界。

按 (859)，对 (12) 可取 $B_D=G_D$，只用零型可取 $B_D=N_D$，对 T 的 (W1) 取 $B_D=A_D$。右侧的 $q^a$ 是真实 top 幂，保留率在竖直合并时用 $\sum_{a\ge1}1/(a(a+1))=1$ 作 Cauchy，得到 (967) 第二行。第一行左式是取 $r=s$。余下证明其余各式。

## 2. 改变大素数上每层的权

固定 $q$，按 $x_r=\sqrt{I(r)/r}\,b_q(r)$ 归一。局部核在奇素数 $\ell<q$ 的两个指数 $i,h$ 处为
$$
 K_{ih}=\rho^{|i-h|}I(\ell)^{\mathbf1_{\min(i,h)=0<\max(i,h)}/2},
               \qquad \rho=\ell^{-1/2}.
$$
令 $Y=V/L=e^T$，$\alpha=\sqrt{VT/2}$。若 $\ell\le Y$，按 PRIMARY §1.1 用 $w_0=I(\ell)^{-1/2},\ w_i=1$（$i>0$），行和至多 $(1+\rho)/(1-\rho)$。其余取
$$
    w_0=I(\ell)^{-1/2},\qquad w_i=(\alpha\rho/\log\ell)^i\ (i>0),\qquad
    z_\ell=\frac{\alpha}{\ell\log\ell},\quad d_\ell=\frac{\log\ell}{\alpha}.
$$
则 $z_\ell\le L^{-2}$。对全部 $i\ge0$ 有
$$
   \sum_{h\ge0} K_{ih}\frac{w_h}{w_i}
       \le \frac{1+z_\ell}{1-z_\ell}(1+d_\ell)^i .                            \tag{969}
$$
在 $i=0$ 用 $I(\ell)\le2$。其余行向上和为 $z_\ell/(1-z_\ell)$，向下连同原位为 $\sum_{h=0}^i d_\ell^h$，因第零列额外因子恰被 $w_0$ 抵消。用二项式即得。这个下行和允许 $d_\ell>1$。

对乘积权和固定行 $r$，限制 $s\le X$ 时的加权行和至多为上述局部行和的乘积。这里去掉了对列 $s$ 的约束，仍对行 **$r\le X$** 使用
$$
     \prod_{\ell>Y}(1+d_\ell)^{v_\ell(r)}
                      \le e^{V/\alpha}.
$$
所以整体对数上界为
$$
 \sum_{\ell\le Y}\log\frac{1+\ell^{-1/2}}{1-\ell^{-1/2}}
     +\frac V\alpha+
       \sum_{\ell>Y}\log\frac{1+z_\ell}{1-z_\ell}.                             \tag{970}
$$
素数和限奇素数。由 $2x_r x_s\le x_r^2 w_s/w_r+x_s^2 w_r/w_s$ 的乘积权版本，对每个 $q$ 得同一上界，再用 $\kappa_q$ 汇总。

### 2.1 素数和

首和至 $Y^{.9}$ 的部分，逐项用 $2\rho/(1-\rho^2)\le3/\sqrt\ell$，合计 $\le6 Y^{.45}$。更大的 $\ell$ 逐项用 $2.02/\sqrt\ell$，插入 $\log\ell/(.9T)$。由基线 [EXCESS §3](../n-tail-20261213/EXCESS.md) 的 $\theta(y)\le1.6 y$ 分部求和，$\sum_{\ell\le Y}(\log\ell)/\sqrt\ell\le3.2\sqrt Y$。因此首和小于 $8\sqrt Y/T$，用 $T\ge174$ 和 $6T e^{-T/20}+2.02\cdot3.2/.9<8$。

再由 [EARLY (65)](EARLY.md)，对 $s>t>0$，
$$
 \left|\sum_{e^t<\ell\le e^s}\frac1{\ell\log\ell}
                       -\left(\frac1t-\frac1s\right)\right|\le3.11/t^2.        \tag{971}
$$
这里取全体素数。对 $A_0(e^x)-x$ 作分部求和，减去它在 $t$ 处的值后绝对值至多 $3.11$，权为 $x^{-2}$。让 $s$ 趋于无穷取上界。$1/(1-z_\ell)\le 1+1/T^2$，因 $T^2+1<L^2$。故 (970) 后两项至多
$$
 \frac V\alpha +\frac{2\alpha}{T}(1+3.11/T)(1+1/T^2)
        \le 2\sqrt{2V/T}(1+1.6/T).
$$
加首和即得 (968) 的右边。$L/T$ 随 $L\ge180$ 递减，用 $180/174<1.018^2$ 即核 $2.96$。

## 3. 同一支撑下的形式下界

取素数 $e^{L^2}<q\le e^{L^2+4}$，由 (65) 两端之差为正可取。只用 $a=1$，在
$$
      \mathcal P=\{\ell:V<\ell\le e^{L^2},\ \ell\text{ 素}\}
$$
上取平方自由低位。先不限制其乘积。置 $A=(1-8/L)\sqrt{VL}$，在 $x_r$ 坐标上取各素数两项 $(1,u_\ell)$ 的乘积，
$$
          u_\ell=\frac A{\sqrt\ell\log\ell},\qquad
          t_\ell=\sqrt{2/\ell}\,u_\ell .
$$
因为 $I(\ell)=2$，未截断时二次型与平方范数之比恰为
$$
                  \prod_{\ell\in\mathcal P}
                   \left(1+\frac{2t_\ell}{1+u_\ell^2}\right).                  \tag{972}
$$
有 $u_\ell^2\le1/L,\ 2t_\ell\le1/L$。用 $\log(1+x)\ge x/(1+x)$、(971)，(972) 的对数下界为
$$
 2\sqrt2 A (1-2/L)\frac{1-4.11/L}{L}
       \ge 2\sqrt2 Z(1-15/L).
$$

现在只保留 $\log r\le V-L^2-4$，于是 $qr\le X$。在未截断的**二次型各有序项**上按非负贡献归一取概率。第一端在各素数独立，其出现概率为
$(u_\ell^2+t_\ell)/(1+u_\ell^2+2t_\ell)$。故
$$
 \mathbf E\log r
  \le \frac{A^2}{L}(1+3.11/L)
         +\sqrt2 A\sum_{\ell\in\mathcal P}1/\ell
  \le V(1-10/L).
$$
最后一步中，按 (65) 以 $(L^2+.61)/L$ 放大倒数和（也可放宽到 $2L$），$\sqrt2 A\cdot 2L\le V/L$，用 $e^L>L^8$。又
$\operatorname{Var}(\log r)\le L^2\mathbf E\log r\le L^2V$。截点离均值至少 $V/L$，所以两端任意一端被去掉的概率至多 $2L^4/V<1/2$。保留项的分子至少是原值的一半，分母没有增大。$\log 2<2\sqrt2 Z/L$，得到 (968) 的左界。最后按定义把 $x_r$ 还原成 $B_{qr}=q\sqrt{r/I(r)}\,x_r$。这并不指定任何局部底数或素数重数。

## 4. 重放

~~~sh
python3 -I -B -S code/lowkernel.py | cmp - code/receipts/lowkernel.txt
~~~

程序在 $L=180$ 核有理外界，验证 4200 个加权行。另用 8 颗素数、4 个整数截点逐项枚举 (972) 的保留项和边际，完整 256 行的比值介于 3.24977298 与 3.24977299 之间。对 $j=8,10,12,14$ 真标签以及 $7\le p\le2^{16}$ 的混合窗，以 fibrekit 计算 (W1)，逐个 $q$ 和 (966) 的合并值对账。混合窗有 3283 颗、49463 个有序项，3250 个 $D$，3211 个 $(q,r)$。同时检验 (967) 的左界和第二行。在这些小窗未用 $L\ge180$ 的常数。

文献检索范围见 LOG。未使用未核过原文的 GCD sums 渐近定理。
