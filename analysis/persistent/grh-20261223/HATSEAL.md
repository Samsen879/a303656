# 对数三角权的素数因子和

## 1. 可直接相乘的两组常数（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇只用第一族 $(1,1,1)$ 和 $(f,1,1)$ 的零点假设，$f$ 为下述非主字符的导子。没有假设 Artin 全纯性。应用目标是 [TWOSIDES (1226)](TWOSIDES.md) 中 $2CD+1$ 的素性。大素因子可以在共同项、单边附加项以及 top 中出现，前两处用 $r=1$，top 用 $r=2$。

取 $g=4,8$，$h=(\log2)/g$，整数 $k\ge18g$，$Y=\exp(kh)$，$r\in\{1,2\}$。
$$
 \tau(t)=(1-|t|/h)_+,\qquad
 \mathcal P_{k,r}(\chi)=
      \frac1{kh}\sum_{\ell\ {\rm prime}}\frac{\log\ell}{\ell^r}
                      \tau(\log(\ell/Y))\,\chi(\ell) .                   \tag{1292}
$$
取奇模数 $m$，所有素因子至多 $2^{16}$。$\mathbf1$ 表示平凡字符。若 $\chi$ 是任一模 $m$ 非主 Dirichlet 字符，导子 $f$，则
$$
 \boxed{\begin{split}
    kY^{r-1}\mathcal P_{k,r}(\mathbf1)&\le
                  1+.003(r-1)+\frac{.193}{h^2\sqrt Y}=P_{k,r},\\
    kY^{r-1}|\mathcal P_{k,r}(\chi)|&\le
                   \min\left(P_{k,r},\frac{1.6\log(6f)+3.1}{h\sqrt Y}\right).
 \end{split}}                                                          \tag{1293}
$$
这里与 (1098) 的用途不同，必须能在 $Y=2^{18}$ 附近逐数代入。查基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 [WINDOWS §1.2](../n-tail-20261213/WINDOWS.md)、[SYMBOLS §3](../n-tail-20261213/SYMBOLS.md)、[P205](../n-tail-20261213/SPLITTING.md) 和本目录 [PRODUCTSIEVE §2](PRODUCTSIEVE.md)。未找到带本归一化与这些端点常数的已核原文，下面直接推导。

对每个 $2^{18}<\ell\le2^{80}$，把 (1292) 中不含字符的权加到所有 $18g\le k\le80g$，得到至少 $\ell^{-r}$。这是因为 $\tau(\log\ell-kh)$ 给出相邻两点的线性插值权，$1/x$ 凸。允许把每格的支持长度记为 $(k+1)/g$ 位，但**不允许**把 (1293) 的第二行用于截去一部分支持以后的格。嵌套上限例如 $\ell\le q$，可先升到 $q$ 所在格的完整上端，再对 $\ell$ 作同样扩张。此时要多保留最后一个邻格。已放大的位置只在估计非负和时添加。

## 2. 一个字符的零点公式

### 2.1 解析准备

下面先处理本原 $\chi\bmod f$，$f>1$。导子在各素数幂上分别取最小幂；诱导后 $L$ 函数只差有限 Euler 因子。由于 (1292) 支持的素数大于 $2^{16}$，给定的非主字符可直接换成本原字符。由 PRODUCTSIEVE §2 的有限局部因子证明，模 $f$ 各字符的 $L$ 函数之积在 $\Re s>0$ 等于 $\mathbb Q(\zeta_f)$ 的 zeta 删除 $p\mid f$ 局部后的值，非主项在此半平面全纯。用 [SPLIT §3.1](SPLIT.md) 的无零边界和 $1$ 处单极点（平凡字符也有该单极点），再用第一族 $(f,1,1)$ 的 GRH，各非主项在 $\Re s>1/2$ 无零点。

取 $a\in\{0,1\}$ 使 $\chi(-1)=(-1)^a$，
$$
 F(s)=(f/\pi)^{(s+a)/2}\Gamma((s+a)/2)L(s,\chi),\qquad
 \theta_\chi(t)=\sum_{n\in\mathbb Z} n^a\chi(n)e^{-\pi n^2t/f}.
$$
按 $n\bmod f$ 求和，沿用 WINDOWS §1.2 的
$\sum_{v\bmod f}\chi(v)e^{2\pi i jv/f}=\bar\chi(j)G$，$|G|=\sqrt f$。对每个平移格作 P205 所用的高斯 Poisson 公式；$a=1$ 由 Fourier 变换的频率求导，因高斯衰减可逐项求导。具体地 $xe^{-\pi t x^2/f}$ 在频率 $j/f$ 的变换是 $(-ij/t)\sqrt{f/t}\exp(-\pi j^2/(ft))$。于是
$$
 \theta_\chi(t)=e_\chi t^{-1/2-a}\theta_{\bar\chi}(1/t),\qquad
 e_\chi=(-i)^a G/\sqrt f.
$$
$F$ 是 $\theta_\chi(t)t^{(s+a)/2}dt/(2t)$ 在正轴上的积分，在 1 处分开反演给全纯性与 $F(s)=e_\chi\overline{F(1-\bar s)}$。故全部零点为 $\rho=1/2+i\gamma$。不要求同一字符的零点关于实轴对称。

为明确对数导数的加常数，记 $z=s-1/2$，$F_0(z)=F(1/2+z)$。在 $|z|\le R,\ R\ge4$ 上有
$$
 \log |F_0(z)|\le M(R)=10(R+3)\log(10f(R+3)).
$$
一种直接核对是 $t\ge1$ 时 $|\theta_\chi(t)|\le2e^{-t/f}\sum_{n\ge1}n e^{-n/f}\le 8 f^2e^{-t/f}$（用 $\pi n^2t\ge t+n$），反演后的两项以 $8f^2 \int_0^\infty t^{\lceil R\rceil+1} e^{-t/f}\,dt$ 为界。$|F(2)|\ge (f/\pi)^{1+a/2}\Gamma(1+a/2)/\zeta(2)>1/10$，故 SPLIT §3.1 对 Blaschke 圆盘的证明给 $N(R)\le(M(4R+2)+3)/\log2$。

此时 $F_0$ 不必为偶。使用该处的 $H_R$，从 $\log H_R(z)$ 的导数中减掉在零点坐标 $z=0$ 的值（$H_R$ 在盘内无零点），其差在 $|z|\le R/2$ 至多 $48|z|(M(R)+3)/R^2$。每个反射因子对数导数在 $z$ 和 0 之差至多 $2|z|/R^2$。这是同一 Poisson 平均和 Taylor 系数界，逐项相减免除了偶性要求。令 $R$ 沿不经过零点的半径趋无穷。若 $0$ 的重数为 $m_0$，则
$$
 \frac{F'}F(s)=i\beta+\frac{m_0}z+
         \sum_{\gamma\ne0}\left(\frac1{z-i\gamma}+\frac1{i\gamma}\right),
 \qquad
 \Re\frac{F'}F(1/2+u)=\sum_\gamma\frac{u}{u^2+\gamma^2}\quad(u>0).
                                                                         \tag{1294}
$$
常数是 $F_0(z)/z^{m_0}$ 在零点坐标 0 处的对数导数，纯虚性由反射式给出。这里的 $\beta\in\mathbb R$ 无须估值，下一步其积分为 0。

### 2.2 紧支撑反演

以 $W(s)=2(\cosh(hs)-1)/(hs^2)$ 表示 $\tau(\log t)$ 的 Mellin 变换，$W(0)=h$。对 $-\frac{L'}{L}(s,\chi)W(s-r)Y^{s-r}$ 在 $\Re s=2$ 反演（若 $r=2$，中间可去点取极限）。[SPLIT §3.2](SPLIT.md) 对单极点的推导原样适用。常数项消失，因为 $\tau(-\log Y)=0$。逐零点换序时对 $T=|\gamma|\ge4$，修正分式的模是
$|z|/(T|z-i\gamma|)$。在 $|\Im z|\le T/2$ 用 $2|z|/T^2$，在 $|\Im z|\ge 2T$ 用 $2/T$，中间用 $3/|z-i\gamma|$。乘 $(1+|\Im z|^2)^{-1}$ 后积分小于 $200\log(10T)/T^2$，按上段 $N(R)$ 可和。Gamma 对数导数由 P205 §1.3 的极限积按
$$
 \tfrac12\psi((s+a)/2)=-\gamma_E/2+
              \sum_{n\ge0}\left(\tfrac1{2n+2}-\tfrac1{2n+s+a}\right)
$$
作同样反演；在 $n\le |s|$ 用两个倒数，在 $n>|s|$ 用 $(|s|+3)/(2n)^2$，与 $W$ 相乘后绝对可积。这里 $\gamma_E=\lim(H_n-\log n)$。得
$$
 \sum_{n\ge1}\frac{\Lambda(n)\chi(n)}{n^r}\tau(\log(n/Y))
 =-\sum_\rho Y^{\rho-r}W(\rho-r)
      -\sum_{n\ge0} Y^{-2n-a-r} W(-2n-a-r).                              \tag{1295}
$$
$\Lambda(p^k)=\log p$，其余为零。平凡字符用 $\mathbb Q$ 的 zeta 及第一族 $(1,1,1)$ 的 GRH，其 (1295) 另加 $Y^{1-r}W(1-r)$，$a=0$ 但末和从 $n=1$ 起，因 $s=0$ 处相消。末和的绝对值一律小于 $.001 Y^{1/2-r}$，用 $|W(-x)|\le h e^{hx}$（$x\ge0$）与 $h e^{2h}/(512(1-2/2^{36}))<.001$。

## 3. 变换、零点与真素数

对非主字符取 $u=3/h$，$\sigma=1/2+u>17$。由 (1294) 与定义，
$$
 \sum_\gamma\frac{u}{u^2+\gamma^2}
 \le\tfrac12\log\frac{f(\sigma+1)}{2\pi}
                  +\sum_{n\ge2}n^{-16}
 \le\tfrac12\log(6f).                                                   \tag{1296}
$$
用 Gamma 密度 $t^{v-1}e^{-t}/\Gamma(v)$ 对 $\log t$ 取 Jensen 得 $\psi(v)\le\log v$，且 $\sum n^{-16}\le2^{-16}(1+2/15)<.0005$（从 2 起）。在此 $u\le24/\log 2$。

写 $b=h(r-1/2)\le.26,\ t=h\gamma,\ z=t^2$。有
$$
 |W(1/2-r+i\gamma)|
 =h\frac{2(\cosh b-\cos t)}{b^2+z}
 \le 3.2\frac{u}{u^2+\gamma^2}.                                       \tag{1297}
$$
只须 $2(\cosh b-\cos t)(9+z)\le9.6(b^2+z)$。$z\ge8$ 用 $4.07(1+9/8)<9.6$。$z\le8$ 用 $2(\cosh b-1)\le1.006 b^2$ 和 $2(1-\cos t)\le z(1-z/12+z^2/360)$。后者乘 $9+z$ 再除 $z$ 的多项式至多 $9+z/4-(7/120-8/360)z^2$，加 $1.006\cdot.26^2$ 后最大值小于 $9.6$，另有 $9\cdot1.006 b^2$。这给非主字符零点项的 $1.6\log(6f)$。

对平凡字符，$|W|\le4.07/(h(1/4+\gamma^2))$。这里有
$$
 \sum_\gamma(1/4+\gamma^2)^{-1}
       =2+\gamma_E-\log(4\pi)<.047 .                                   \tag{1298}
$$
由 SPLIT (6) 在 $s=1$ 取两倍实部即可。为核常数，$\zeta(s)-1/(s-1)$ 的常数项 $\gamma_E$ 可由对 $n^{-s}-\int_n^{n+1}t^{-s}dt$ 求和得到，$\Re s\ge1$、$|s-1|\le1$ 上一致收敛；$\psi(1/2)=-\gamma_E-2\log2$ 由 (1295) 前的级数比较奇偶调和和即得。数值用 $\gamma_E\le H_{10000}-\log10000$ 和 $\pi>3.14159$。后一个界可用 $16\arctan(1/5)-4\arctan(1/239)$，正切加法公式与所在象限给此恒等式，两项各取 8、9 项交错级数。主项 $W(1-r)\le h(1+.003(r-1))$ 直接代入。平凡字符可直接忽略所有高次幂的非负项，便得 (1293) 第一行。

非主项需要扣掉素数幂。记 $Z=e^hY\ge2^{18}$。对素数对数和 $\vartheta(v)\le2v\log 2$，给出初等核对：在 $v=2n$ 从 $n$ 后的增量用 $\binom{2n}{n}\le 2^{2n}$，在 $v=2n+1$ 从 $n+1$ 后用 $\binom{2n+1}{n}\le 2^{2n}$（两个相等的最大项），归纳即可。故
$$
 \sum_{j\ge2}\vartheta(Z^{1/j})\le
  1.39\sqrt Z\left(1+\tfrac18+\tfrac1{22}+\tfrac1{42}+\tfrac{13}{64}\right)
   <1.39\cdot1.4\sqrt Z .
$$
最后一项来自 $(\log_2 Z-5)Z^{-1/3}$ 在此递减。乘 $e^{rh}Y^{-r}$ 再加 (1295) 末和的绝对值，至多 $3.1Y^{1/2-r}$。除以 $kh$ 及用非负和界模，完成 (1293)。

## 4. 带同余检验的乘积

令 $m$ 满足 §1 的范围。在 $s\ge1$ 个完整格独立取素数，各自取正测度 $w_i$，是 (1292) 右边不含字符的单颗系数乘 $kY^{r-1}$。其质量、非平凡系数上界分别为 $P_i$ 及 $E_i$，后者取 (1293) 第二行把 $f$ 换为 $m$。若 $H\ge0$ 是单位群上的函数，$\hat H(\chi)=\sum H(x)\overline{\chi(x)}/\varphi(m)$，则对任意 $v$ 与 $m$ 互素，
$$
 \sum H(v\ell_1\cdots\ell_s)\prod_i w_i(\ell_i)
     \le \hat H(\mathbf1)\prod_i P_i+
                  \left(\sum_{\chi\ne\mathbf1}|\hat H(\chi)|\right)
                                                        \prod_i E_i .
                                                                         \tag{1299}
$$
直接作有限 Fourier 反演。也可以把右边换为 $\|H\|_\infty\prod_i P_i$，或者对两种上界取小。若某个格不是完整支持（例如其上端被另一个变量截断），(1299) 不能自动套用。若能先在非负和里放宽端点，可先做 §1 的两次正扩张再用 (1299)。取 $H$ 为同一个 $D$ 上 $2CD+1$ 必须通过若干小素数试除的候选数平方，$v$ 是已固定的其余因子。这可避免对所有 $D$ 都指定最坏的剩余类。它本身没有保证相乘后的节省足以支付桥段。

## 5. 检验

~~~sh
python3 -I -B -S code/hatseal.py | cmp - code/receipts/hatseal.txt
python3 -I -B -S code/columnprofile.py 288 40 6
~~~

首个程序以有理端点核对 §§2–3 的常数，另以浮点直接求和核 $2^{18}\le Y<2^{21}$，$g=4,8$，两个 $r$，模 $3,5,7,13,31,127$ 的全部非主字符。72 个平凡和及 12528 个非主和的上界比值分别不超过 .9949 和 .1405（数值诊断）。例如 $g=4,f\le2^{24},r=2$，在 $Y=2^{18},2^{26},2^{34}$ 时非主项系数各不超过 $.36725231,.02295327,.00143458$。主项各不超过 $1.01555326,1.00378458,1.00304904$。

第二个程序仅用于选择筛变量。按 (1230) 的放大分布，$J=288,\ m_0=40,\ y_*=6$，所有 $y_b=8$。在相应平方价中，归给共同列连同 top 的上格长度小于 $160,224,256$ 位的比例约 $.01869,.35379,.63945$，全部范数约 $.08059202$。这里小素数也按 (1229) 进入共同列。没有将这些比例当作实际素数上的概率或 (1299) 的假设。
