# 以圆分模数和频率的乘积为条件的轨道计数

## 1. 结论（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

对奇数 $3\le n\mid m$ 只用第二族 $(m,n,n)$，即
$\mathbb Q(i,\zeta_m,9^{1/n},25^{1/n})$ 的 Dedekind zeta 的 GRH，所有角色的零点位置按 [VERTICAL §§1–2](VERTICAL.md) 由此传下。令 $d=\varphi(n)$，实参数满足
$$
 \begin{gathered}
   X=e^\lambda,\quad \lambda/2+2\le L\le\lambda,\qquad
       L\ge e^{32}d^2,\qquad R=2^{16}T,\qquad T\ge\lambda,\\
       d\left(\ln(900mn^3)+6+\ln(3+6R)\right)\le L-4 .
 \end{gathered}                                                       \tag{3473}
$$
特别 $mT\le e^{L/d}/(2^{42}n^3)$ 足以保证第二行。这是 (3461) 的同一个数值比较。取 [ORBITCOUNT §1](ORBITCOUNT.md) 的两集合 $\mathcal B,\mathcal O$ 和计数 $N$，但**去掉** $\mathcal B$ 对取逆封闭的要求。仍须 $\mathcal B$ 中每个类为模 $4m$ 的单位，模 4 为 3，模 $n$ 为 1，且 $\mathcal O$ 是模 $n$ 两个指数在单位群同时乘法下的轨道的并。取任意
$$
           \Delta=128\lambda/R\le 1/512,\qquad
                0\le u\le v-2\Delta,\quad v\le1.
$$
用以下数据能给出实预测值 $J^*$，满足
$$
           \boxed{\quad
           N(u+\Delta,v-\Delta)\le\lfloor J^*+1/2\rfloor
                                 \le N(u-\Delta,v+\Delta).
                  \quad}                                             \tag{3474}
$$
1. 同 [ORBITCOUNT §1 第 1 项](ORBITCOUNT.md) 的角色、导子、极点和判别式数据。
2. $p\le e^{L-1}$ 的局部因子（包括坏素数）。无需其它素数的局部因子。

更强的是，对于 $|\theta|\le R,\ \lambda\le\alpha\le\lambda+1$，可由相同输入给出复预测值 $P_\theta(\alpha)$，满足
$$
   \left|P_\theta(\alpha)-
    \sum_{p} b(p) f(\ln p-\alpha)e^{i\theta(\ln p-\alpha)}
               \right|\le e^{-38T},                                 \tag{3475}
$$
$b(p)$ 为以上两个集合同时命中的指标，$f$ 为 [CIRCLEFILL (3463)](CIRCLEFILL.md) 用当前 $R$ 定义的密度。数值容差见 §2。因 $L$ 可低至 $\lambda/2+2$，支撑内可能需要的高次幂的素数底仍都属于输入。$m$ 较大时可能需要增大 $L$，最多取到 $\lambda$。整个预测不要求在所数区间读取某一颗素数的阶或确认其素性。

## 2. 不同纵向长度与算术输入长度的配合

### 2.1 分开三个量

原 [VERTICAL (3460)](VERTICAL.md) 的证明用同一个 $\lambda$ 控制导子、零点高度和后续预测的中心。这里导子使用 $L$，高度使用 $R$，目标中心仍为 $\alpha\in[\lambda,\lambda+1]$。对任一 $(\chi,w)$ 的真零点纵坐标计数测度 $\sigma$，在 $I\subset[-6R,6R]$ 有
$$
      \sigma(I)\le\frac{L-4}{2\pi}|I|+\frac{20L}{A},
                                      \qquad A=\frac18\ln(L/d).        \tag{3476}
$$
只在该计数和下一节的显式公式使用 §1 所指的 GRH。

证明按 VERTICAL §3 取同一个 $D(y-t)=\widehat g_t(y)$，以这里的 $A\ge4$ 定义。**主角色的极点需要单独处理**，因为 $\ln R$ 可接近 $L/d$。所有角色的导子项加 Gamma 平均仍至多 $(L-4)/(2\pi)$。主角色的两项极点在每个 $t$ 的绝对值和仍至多 $2 e^{4A}/\pi$。又对 $\pm i/2$ 有
$$
         |\widehat g_t(\pm i/2)|
          \le 2A e^{4A}\min\{1,(A|t|)^{-8}\}.
$$
用 $\sin z/z=\int_0^1\cos(uz)du$ 和 $|\sin z|\le e^{|\Im z|}$，再用 (3460) 证明中的归一化。极点对 $I$ 上积分的绝对值之和因此小于 $10e^{4A}$。如该文 §3.2，Euler 项逐点至多 $16dA e^{4A}/\pi$，故 $V(t)\le L$。积分时保留相位，Euler 项至多 $4d e^{4A}/\pi$。由
$$
        \frac{A}L(10+4d/\pi)e^{4A}
             \le (5+4/\pi)A e^{-4A}<1
$$
再加两端损失 $16 L/A$ 即得 (3476)。

### 2.2 同时允许 $T>\lambda$ 和 $L<\lambda$

用 (3463) 的 $M,a,Y$，但置
$$
                  N_0=\lfloor(L-2)/a\rfloor .
$$
$N_0$ 是低阶矩的最高次数，与素数计数 $N(u,v)$ 无关。对 $|\xi|\le 2R$ 使用 (3464)，$|j|\le N_0$ 时支撑只到 $L-1$。用 (3476) 在一周内补点，$B=20L/A\le5L$，因为 $2/a-1\ge2R/\pi-1>B$，总根数至多 $N_0$。现在有
$$
        B\le320L/\ln L\le320T/\ln T,\qquad
        M\le2RT,\qquad \ln(2M+1)\le3\ln T .
$$
(3458) 在 $|t|\le2R$ 的右端至多 $2L$，由 (3473) 以及 $6d\le L$。于是 (3469) 的 $4R^2\lambda$ 可换成 $4R^2 T$。在 CIRCLEFILL §§3.2–4 的 (3470)–(3472) 中，以 $N_0,T$ 代 $N,\lambda$ 的全部模长和误差界仍成立。取低阶矩形成后的绝对误差至多 $e^{-10000T}/(4N_0+4)$，按该文 §4 加对角项，所得每列对 (3463) 最后一行的误差至多 $e^{-2000T}$。所用 Gram 延拓为有限的。导子、Gamma 项和最后高次幂的扣除可用精确实数表达，近似时须另计这些步骤的误差。

## 3. 保留方向的素数投影

### 3.1 不必取互逆同余类

用 [ORBITCOUNT (3443)](ORBITCOUNT.md) 的 $C_\chi,E_w,c_*$，但 $c_{\chi,w}(j)$ 指 (3455) **不取实部**的系数。于是 $C_\chi$ 可为复数。$e_n(x)=e^{2\pi i x/n}$。对支撑内的每个一次素数 $p$ 有 $p>30m$，因为 $\ln j\in[\lambda-1,\lambda+2]$ 且 $\ln m<\lambda/2$。在这些素数上
$$
          c_*(p)=b(p)\ln p,\qquad
    \sum_{\chi,w}\frac{|C_\chi E_w|}{d\varphi(4m)n^2}
             \le\frac{4mn^2}d\le e^\lambda/d.                        \tag{3477}
$$
事实上好素数一次项在 $p\not\equiv1\bmod n$ 时为零。在 $p\equiv1\bmod n$ 时，按 (3442) 的证明，不取实部得到
$$
       c_{\chi,w}(p)=\chi(p)(\ln p)\sum_{h\in(\mathbb Z/n)^\times}
                                       e_n(h w\cdot\mathbf x_p).
$$
使用两个平方底数时的 2 已并入 $h$。正交性先给 $\mathbf1_{p\bmod4m\in\mathcal B}$，再取 $h\mathbf x_p$ 在 $\mathcal O$ 中的比例。这里没有互逆两项的平均。绝对值和由两集合大小及 (3473) 得到。

### 3.2 移去 $\ln j/\sqrt j$

对 $x=\ln j-\alpha$，$|x|\le S\le1$ 时令 $z=e^{ix/8}-1$。在 $|z|\le1/2$ 用 0 处的分支定义
$$
       b_\alpha(z)=\frac{\exp((\alpha-8i\log(1+z))/2)}
                              {\alpha-8i\log(1+z)},\qquad
                   l=\lceil32 T\rceil .
$$
它在所需 $z$ 等于 $\sqrt j/\ln j$，在半径 $1/2$ 的圆盘上模至多 $e^\lambda/\lambda$，因为 $|\log(1+z)|\le\ln 2$。截 Taylor 级数到 $l$ 次，代入 $z$ 得到 $B_l(x)$。Cauchy 估计和 $|z|\le1/8$ 给
$$
    \left|B_l(x)-\sqrt j/\ln j\right|
                         \le 2e^\lambda 4^{-l}/\lambda .
$$
$B_l$ 的频率为 $0,1/8,\ldots,l/8$，系数绝对和至多 $2e^\lambda4^l/\lambda$，因为代入 $z^j$ 使系数绝对和至多乘 $2^j$。

对 $e^{i\theta x}B_l(x)$ 的所有频率使用 §2.2，再按 (3477) 的权合并，最后减去
$$
           \sum_{p,\ a\ge2}\frac{c_*(p^a)}{a\ln p}
                   f(a\ln p-\alpha)e^{i\theta(a\ln p-\alpha)} .
$$
所得即 $P_\theta(\alpha)$。没有任何频率的绝对值超过 $2R$。支撑内 $p^a$ 的 $p\le e^{\lambda/2+1}\le e^{L-1}$，不需猜测这些高次项上的局部角色。

用 $f\le R/8,\ \sum_{j\le e^{\lambda+2}}j^{-1/2}\le2e^{\lambda/2+1}$，$|c_{\chi,w}(j)|\le d(\lambda+2)$，合并后的两项误差之和至多
$$
             2R e^{5\lambda/2+1}4^{-l}
                         +2e^{2\lambda}4^l e^{-2000T}
                    \le e^{-38T}.                                    \tag{3478}
$$
这是因为 $\ln R\le\lambda/2$，$1.38<\ln4<1.4$。得到 (3475)。先对每个角色取正半定延拓，最后才投影，故可用非实的 $C_\chi$。

## 4. 得到整数区间和可带负号的上界

令 $b=\lceil4\lambda\rceil$，$l_0=1+\lfloor R/b\rfloor$。取
$$
       G(x)=\left|l_0^{-1}\sum_{a=0}^{l_0-1}e^{iax}\right|^{2b},
       \qquad Z=\int f(x)G(x)dx .
$$
频率模至多 $R$，系数非负、和为 1。$Z$ 由这些系数乘 $h$ 的相应取值再求和。对 $\Delta\le |x|\le S$，
$$
            G(x)\le(\pi/(l_0\Delta))^{2b}\le e^{-16\lambda},
                 \qquad 1\ge Z\ge 1/(8R).                             \tag{3479}
$$
上界由几何和、$\sin u\ge2u/\pi$（$0\le u\le\pi/2$）及 $l_0\Delta\ge128/5$。下界在 $|x|\le1/(2R)$ 使用 $G(x)\ge1-R|x|\ge1/2$，由 [WIDEMOMENT (3431) 前的截面](WIDEMOMENT.md) 得
$f(x)\ge(1-|x|/S)^{2k-1}/(2S)\ge1/4$，最后一步用 $2k/S=R/4$。

将 $P_\theta(\alpha)$ 按 $G$ 的系数组合后取实部，记为 $P(\alpha)$，相应真值为 $A(\alpha)=\sum_p b(p)(fG)(\ln p-\alpha)$。把 $[\lambda+u,\lambda+v]$ 等分成 $\lceil64R(v-u)/\lambda\rceil$ 份，每份用包括两端的 $b$ 个等距点，取 [ORBITCOUNT §4.1](ORBITCOUNT.md) 的插值积分 $Q$。定义
$$
 \begin{gathered}
       J^*=Q(P)/Z,\qquad
       w(p)=Z^{-1}\int_{\lambda+u}^{\lambda+v}(fG)(\ln p-\alpha)d\alpha,\\
       \boxed{\qquad\left|J^*-\sum_p b(p)w(p)\right|<e^{-12\lambda}.\qquad}
                                                                      \tag{3480}
 \end{gathered}
$$
事实上均匀卷积滑动差分（$b\le2k-2$）及乘积法则给
$$
           \|A^{(b)}\|_\infty
                        \le e^{\lambda+2}(R/8)(5R/4)^b .
$$
与 (3450) 相同，在真值上插值，再用每份插值系数模长和至多 $(2e)^{b-1}$。由 (3475)、(3479)，两项误差除以 $Z$ 后至多
$$
          8R\left(e^{\lambda+2}(R/8)(5e/1024)^b
                        +(2e)^{b-1}e^{-38T}\right)<e^{-12\lambda}.
$$
用 $\ln(1024/(5e))>4$、$\ln(2e)<1.7$ 和 $2\ln R\le\lambda$。对预测值本身无求导要求。

$0\le w(p)\le1$，在 (3474) 内段至少 $1-8R e^{-16\lambda}$，在外段以外至多 $8R e^{-16\lambda}$，由 (3479) 及 $\int f=1$。支撑内至多 $e^{\lambda+2}$ 项，总漏量加 (3480) 误差仍小于 $1/8$。由整数性得 (3474)。即使 $J^*$ 的计算另有 $1/8$ 的认证误差，也可用近似值取整。此处没有声称能实际算出 (3473) 起点的预测。

不同的 $m,n,L$ 均可用相同的 $\lambda,R,u,v$。各自只用相应第二族 $(m,n,n)$ 的 GRH。令 $b_i,J_i^*$ 为各份指标和预测。若在 $[e^{\lambda-1},e^{\lambda+2}]$ 所有惰性素数上有 $\sum_i\gamma_i b_i(p)\ge t(p)\ge0$，且 $t$ 只在 (3474) 内段非零，$\gamma_i$ 可有正负号，便有
$$
        \boxed{\quad \sum_p t(p)
           \le\frac{\sum_i\gamma_i J_i^*
                         +e^{-12\lambda}\sum_i|\gamma_i|}
                          {1-8R e^{-16\lambda}} .\quad}               \tag{3481}
$$
确实这些指标的 $w$ 完全相同，故先合并再乘非负权。对非精确的 $J_i^*$，分子再加各自误差乘 $|\gamma_i|$。

## 5. 共同阶接近平方根时能投影哪些标签

给定 $D=3^a r$，$a\ge1$，$(r,3)=1$，$D$ 奇。这里 3 不必是 top。令 $t=\ln D$，取 $x$ 满足
$$
             2^{110}D^2 t^2\le x\le D^3,\qquad
                       \ln x-1/512\ge4e^{32}.                         \tag{3482}
$$
用 $L=T=\lambda=\ln x-1/512$，$n=3,\ m=3D$。因为 $\lambda\le3t$，$m\le e^{\lambda/2}/(2^{48}\lambda)$，故满足 (3473)。取 $u=0,\ v=\ln2+2/512$，则 (3474) 的内段恰为 $[x,2x]$。这包括 [THREECHAIN (3064)](THREECHAIN.md) 每层 $D=3^a$ 时的 $x=Y/2$ 和 $x=Y$，因为该处 $W\ge5\cdot7\cdot11\cdot13\cdot17$，$B>2^{56}$，且 $2Y<D^3$。在本节只需第二族 $(3D,3,3)$ 的 GRH。

令 $M_p=(p-1)/2,\ D_p=[\operatorname{ord}_p 9,\operatorname{ord}_p25],\ C_p=M_p/D_p$。每个 $j\in\{0,1,2\}$ 取 $\mathcal B_j$ 为模 $3D$ 等于 $1+jD$ 且模 4 等于 3 的**单类**，取
$$
       \mathcal O_0=\{(0,0)\},\qquad
       \mathcal O_1=\mathcal O_2=(\mathbb Z/3)^2\setminus\mathcal O_0 .
$$
以 $b_j(p)$ 表示同时命中。对所有支撑内惰性素数有
$$
 \begin{split}
   \mathbf1_{\{D_p=D\}}&\le\sum_{j=0}^2 b_j(p)\\
   &=\mathbf1_{\{D\mid M_p\}}
          \mathbf1_{\{\,3\mid M_p/D\ \Longleftrightarrow\ 3\mid C_p\,\}} .
 \end{split}                                                         \tag{3483}
$$
第二个指标只在 $D\mid M_p$ 后读取。此时 $3\mid C_p$ 等价于 3、5 两个指数模 3 都为零。又 $p\equiv 1+jD\bmod 3D$ 等价于 $2 M_p/D\equiv j\bmod3$，所以右式为所求的三类并。$j=1,2$ 两类互逆，分别给出 $D_p=D$ 时 $C_p$ 的两个非零余数，且 $v_3(D_p)=a$。$j=0$ 时不能删掉 $3\mid C_p$ 的一整类，也不能断言 $v_3(D_p)=a$。这部分 $v_3(D_p)$ 可以大于或小于 $a$。三类中均未自动得到 $D_p=D$ 的其它素因子条件。

例如对 [POWERDUAL (2873)](POWERDUAL.md) 的固定 $q,r_0$，把满足 (3482) 的 $D=q^b r_0$ 且 $3\mid D$ 的项放到同一 $x$，(3481) 可取 $t(p)=\sum_b q^{1-b}g_p^*\mathbf1_{\{D_p=q^b r_0\}}$ 限在内段。每个 $D$ 的三类分别收可能的 $q^{1-b}g_p^*$ 的上界（可取 $3q^{1-b}D^{1/3}$，见 ORBITCOUNT §5.2），也可按模 3 的方向细分。此时每个输入确实只读到 $e^{L-1}<x$。**不能把预测值当成分裂密度。** (3483) 可以删掉部分候选，不能给出 $g_p^*$ 的有效总重数。尤其 (3064) 的改值本就保留浅层的 3 部分，检测改值仍要用发生变化的分母；$n=3$ 只是把接近 $\sqrt X$ 的一个 $D$ 纳入同余条件。

**查核范围。** 已查本库 RAYTRACE、RAYGAUSS、ORBITCOUNT、WIDEMOMENT、VERTICAL 与圆周矩的证明。这里只使用列明的内部结果；频率截断、导子与高度的比较、插值误差均附直接计算，不用未核实的外部估计。

## 6. 数值和重放

~~~bash
python3 -I -B -S code/largeray.py | cmp - code/receipts/largeray.txt
~~~

用整数 cyclotomic 多项式取余核对 2712 个复投影，其中 34 个单类不等于逆类，68 个测试在交换正负 Fourier 方向时改变。核对极点、频率、插值、(3482) 的常数。对 $5<p\le200000$、$p\equiv7\bmod12$ 的 4516 颗，试 $3\mid D,\ D$ 奇、$3\le D\le1047$，再补所有不在此范围且被 3 整除的真 $D_p$。在 $D\mid M_p$ 中按 (3483) 排掉 6423 个候选，保留三类各 836、5145、8988 对，其中恰等于真阶的各 160、35、3970 对，所有应保留的均命中。第 0 类 $v_3(D_p)$ 高于、低于规定值各 216、37 对，例如 $(p,D,D_p)=(3079,3,513),(1531,3,85)$。这里用的都是小素数的代数投影检验，不用这些数推断 (3473) 的实际预测值。
