# 三角权的绝对变换与原点公式

## 1. 新常数（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只取第一族 $(1,1,1)$ 与 $(f,1,1)$ 的假设，$f$ 为下文非主 Dirichlet 字符的导子。沿用 [HATSEAL (1292)](HATSEAL.md) 的 $g=4,8$，$h=\log(2)/g$，整数 $k\ge18g$，$Y=e^{kh}$，$r=1,2$，模数奇且素因子至多 $2^{17}$。目标是压低 [PAIRGUARD (1380)](PAIRGUARD.md) 的 $e_*$。与 (1293) 相同，本篇各格必须保留完整支撑。可以改取
$$
 \begin{split}
 kY^{r-1}\mathcal P_{k,r}(\mathbf1)&\le
       1+(r-1)W_g+\frac{U_g}{h\sqrt Y}=P,\\
 kY^{r-1}|\mathcal P_{k,r}(\chi)|&\le
       \min\left(P,\frac{B_g(\log f+M_g)+C_g}{h\sqrt Y}\right)
                                    \quad(\chi\ne\mathbf1),\\
 \begin{array}{c|rrrrrr}
 g&D_g&B_g&M_g&U_g&C_g&W_g\\\hline
 4&6&1.012&.428&.717&.45&.00251\\
 8&11.62&1.003&1.069&1.218&.27&.00063
 \end{array}
 \end{split}                                                      \tag{1382}
$$
文献核对沿用 HATSEAL §1、基线 P205 §1.3 和 [SPLIT §§3.1–3.2](SPLIT.md)。此处需要复字符、不同的实移位和给定格宽。以下从 (1294) 的已证展开直接给出，不引用未核定量版 explicit formula。

## 2. 绝对值恰是自相关变换

设 $\alpha=r-1/2$，$F$ 为 $x\mapsto e^{\alpha x}\mathbf1_{|x|\le h/2}/\sqrt h$ 的自相关。用 $\widetilde F(z)=\int F(x)e^{zx}\,dx$，则
$$
 F(x)=\frac{\sinh(\alpha(h-|x|))}{\alpha h}\mathbf1_{|x|\le h},
 \qquad
 \widetilde F(i\gamma)=
       \frac{2(\cosh(h\alpha)-\cos(h\gamma))}{h(\alpha^2+\gamma^2)}
       =|W(1/2-r+i\gamma)|,                                        \tag{1383}
$$
$W$ 为 (1295) 的三角权变换。第一式通过在两个区间的交上积分得到。第二式将指数在半宽区间的积分取模平方，末式由 $\left|\cosh(x+it)-1\right|=\cosh x-\cos t$ 得出。

对本原 $\chi$，$a$ 表示其奇偶指标。真平凡情形取 $f=1,a=0,L=\zeta$。次数和 Euler 因子处理如 HATSEAL §2。对相应 $\mathbb Q(\zeta_f)$ 的 Dedekind zeta 采用上述零点假设，包括 $f=1$。则计重数
$$
 \begin{split}
 \sum_\gamma\widetilde F(i\gamma)
  =&\, F(0)(\log(f/\pi)-\gamma_E)+2\mathbf1_{f=1}\widetilde F(1/2)\\
    &+\sum_{n\ge0}\left(\frac{F(0)}{n+1}
                    -2\int_0^h F(x)e^{-(2n+1/2+a)x}\,dx\right).
 \end{split}                                                       \tag{1384}
$$
特别地，同一个非实字符的零点不必有共轭配对。证明是将 $-L'/L(s,\chi)$ 乘以 $\widetilde F(s-1/2)$ 在 $\Re s=2$ 作 Mellin 反演，取实部。所有 $n\ge2$ 的系数因 $\log n>h$ 消失。对常数项给 $F(0)$，对 $1/(s-\rho)$ 给 $\int_0^hF(x)e^{(\rho-1/2)x}dx$，后一结论由写成半轴 Laplace 积分后用 Fourier 反演得到。按 (1294)，各虚常数实部为零，每个非平凡零点的实部贡献为负的半个 (1383)。在 $f=1$，先用已补入 $s(s-1)$ 的 (6)，扣除这两个因子时得到两个正的半轴积分，其和为 $\widetilde F(1/2)$。Gamma 对数导数项用 (1295) 前的级数。等式乘 2 即得。逐项换序可照 (1295)，因 $F$ 连续分段二次可微且一阶导数分段有界，在该竖线上其变换按 $(1+|\Im s|^2)^{-1}$ 衰减（分部积分两次）。对修正过的对数导数项先积分再取实部。

## 3. Gamma 项和极点

在 $[0,h]$ 上 $F$ 凸，$F(0)\le B_g$，$-F'(0+)/F(0)=\alpha\coth(\alpha h)\le D_g$，最后一式因 $\sinh(2t)\ge2t$ 可取最大 $\alpha=3/2$。因此下界为 $F(0)(1-D_g x)_+$，上界为端点弦。记 $z_n=n+1/4+a/2$，(1384) 右边扣除极点并除以 $F(0)$ 后，至多 $\log f$ 加
$$
 -\log\pi-\gamma_E+
 \sum_{n=0}^{31}
 \left(\frac1{n+1}-\frac1{z_n}
       +\frac{D_g}{2z_n^2}(1-e^{-2z_n/D_g})\right)+\frac{D_g}{64}.
                                                                    \tag{1385}
$$
对 $n\ge32$ 将积分内 $z_n$ 增至 $n+1$，余项至多 $\sum_{n\ge32}D_g/(2(n+1)^2)$。对极点有 $\widetilde F(1/2)\le h F(0)\cosh(h/2)$。用 $\pi>3.14159$（HATSEAL §3），$\gamma_E\ge H_{10000}-\log10001>.577$，(1385) 对 $a=0,1$ 分别向上取到 $.358049,.427175$ 或 $1.038430,1.068653$。采用 $a=0$ 的两个界，补上 $2h\cdot1.01$ 再乘 $B_g$ 得 $U_g$。两种奇偶都适用 $M_g$。于是 (1295) 中的零点项绝对值至多
$$
           Y^{1/2-r}\begin{cases}U_g& f=1,\\
                    B_g(\log f+M_g)&f>1.
                 \end{cases}                                      \tag{1386}
$$

## 4. 真素数

平凡时上界可省略高次幂和 (1295) 中负的末和，用 $W(1-r)\le h(1+(r-1)W_g)$。对非主字符，(1295) 末和只需 $.001Y^{1/2-r}$。取 $\vartheta$ 同 HATSEAL §3，若 $k\ge33g$，写 $Z=Ye^h,\ t=\lg Z$。所有 $e\ge2$，$p^e$ 在支撑内的 $\log p$ 之和除以 $\sqrt Y$，至多
$$
 2\sinh(h/2)+.9e^{3h/8}2^{-33/8}
 +1.39e^{h/2}\left(2^{-t/6}+2^{-t/4}+(t-4)2^{-3t/10}\right).          \tag{1387}
$$
平方一项来自 [DYADIC (121)](DYADIC.md) 两端的 $\psi$ 之差，端点 $\sqrt Y e^{-h/2}>2^{16}$，恰好相等的支撑端点权为零。此处再次用第一族 $(1,1,1)$。其余用 $\vartheta(v)\le1.39 v$ 逐幂求和，$e\ge5$ 用共同上界。代 $t=33$ 即可。乘 $e^{2h}$ 加 $.001$ 分别小于 $.443694,.263645$。$18g\le k<33g$ 时直接枚举 $p\le2^{17}$、$2^{k-1}\le p^{eg}\le2^{k+1}$，每个 $\log p$ 用 $.693148\lceil64\lg p\rceil/64$，总和乘 $2^{(4-k)/(2g)}$ 加 $.001$，分别小于 $.314061,.138644$。均为 $C_g$ 所包。结合 (1386) 即得 (1382)。

~~~sh
python3 -I -B -S code/autohat.py >code/receipts/autohat.txt
for b in 18 24 14 28
do
    VARIANT=2 bash code/guard.sh 236 40 6 8 "$b" 4 2
done
~~~

常数比较用分数和向外舍入，素数幂支撑用整数比较。另按 HATSEAL §5 实测 72 个平凡格、12528 个非主格，最大比低于 $.9966,.3796$（仅诊断）。变体 2 的完整表放 .work/auto，四个试算对应 PAIRGUARD §4 的同一组参数。
