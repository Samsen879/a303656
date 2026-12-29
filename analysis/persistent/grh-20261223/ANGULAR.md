# 无需选权的单角度检验

## 1. 结论（P-GRH-60 续，CONDITIONAL）

> 对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这是 [TOEPLITZ §1](TOEPLITZ.md) 的同一子假设。这里不用矩阵、校准带或随素数数据选权。每个位长 $b$ 有一个显式实三角多项式 $P_b$，**系数只用远处惰性素数上的单轴分裂位**及有限有理逼近。下文 $T_b$ 指 $(10^7,2^b]$ 内全部惰性素数在 [GRH §2](GRH.md) 的原价（包括全部有序交叉）乘 $250/11$。取 $b\ge64$ 的整数。

**定理。** 在上述 GRH 下，
$$
 \boxed{\quad
   |P_b(\theta)-T_b|\le 2^{-10b}
       \quad\text{除去总长至多 }1/(4b^4)\text{ 的角度集合}.
        \quad}                                                       \tag{2677}
$$
角度单位为整圈，$\theta\in\mathbb R/\mathbb Z$。在 $n$ 等分点上也只须去掉相同比例，$n$ 见 (2679)。因此几乎每个**固定**角度都使同一角度下的检验最终处处有效。允许每列的有限有理逼近同时任取，例外集合不用改变。

另有无需例外集合的算术命题
$$
 \boxed{\quad\mathbf S_{\rm GRH}^{\rm circ}\colon\qquad
       \prod_{k=0}^{n-1}\big(1+P_b(k/n)^2\big)
              \le 2^{n+18n/b^2}\quad
                  \text{对无穷多个 }b\ge64 .\quad}                     \tag{2678}
$$
(2678) 在开头假设下与 T **等价**，也可改成每个 $b\ge64$。这是一个有理数比较。§4 给可替代的 Mahler measure 形式与误差。两者均未证得。若成立，按 [TARGET §§2–3](../n-tail-20261213/TARGET.md)、[P04](../n-tail-20261213/RESERVE.md) 和 [REPORT §4.2](REPORT.md)，有 (N)、LP，附加 A2、V 得原密度结论。

## 2. 系数

### 2.1 一批不相交的移位区间

取
$$
 \begin{gathered}
  Y=2^b,\quad s=3b,\quad T_0=512s,\quad H=256s\log 2,\quad
   Z=Y^{384},\qquad \beta=1/(Z+Z^{-1}),\\
       r=2^{17}Y^2 b^3,\quad n=16rb^4,\quad m=16b,\qquad
       L=m(n-1)+1\le Y^4 .                                          \tag{2679}
 \end{gathered}
$$
最后一个不等式用 $2^{25}b^8\le2^{2b}$，在 64 验首项和相邻比。取 [TOEPLITZ §2](TOEPLITZ.md) 相同的候选 $10^7<N=2M+1\le Y$、$M$ 奇、$N$ 非完全幂，不按素性筛选。相同的测试是 $t=1$ 或 $t=\ell^a\mid M$，后者分别在 $A=9,25$ 两轴使用。相同的 $G$ 现在用 (2679) 的卷积参数 $s$。

对每个测试和 $1\le j\le L$，以有理数 $v_j$ 逼近
$$
  \left|v_j-\frac{\sqrt N}{\log N}
        \sum_{\substack{Z^{2j}/(2Y)<p<2YZ^{2j}\\p\equiv3\bmod4}}
         \frac{\log p}{\sqrt p}\lambda_t(p)G(\log p-jH)
             \right|\le Y^{-30}.                                    \tag{2680}
$$
只取素数，$\lambda_t$ 按 (2332)。例如以宽度 $Y^{-30}/2$ 的有理区间定位后取最近的 $2^{-30b}$ 格点。此处近似的是**每条带的整个和**，逐项计算的精度按总数分配，细节同 (2669)。$G$ 使 $|\log p-jH|\le1/4$ 完全不用。小素数、$p^2$ 及更高次幂均不输入。

### 2.2 对所有测试都用相同的实系数

令 $\mathrm e(x)=\exp(2\pi i x)$。归一到常数 Fourier 系数等于 1，
$$
  D(x)=\frac{|n^{-1}\sum_{u=0}^{n-1}\mathrm e(ux)|^{2m}}{d_0}
          =\sum_{|j|<L} a_j\mathrm e(jx).
$$
这里 $a_{-j}=a_j$，范围外取零，$0\le a_j\le a_0=1$。确实若 $c_k$ 是 $(1+z+\cdots+z^{n-1})^m$ 的系数，取范围外为零，则 $d_0=n^{-2m}\sum c_k^2\ge1/L$，且 $a_j=\sum c_{k+j}c_k/\sum c_k^2$，均由 Cauchy 得到。

对 $|j|\le L$ 令 $u_j=a_j\cos(2\pi j\theta)$，$q_j=u_j-\beta(u_{j-1}+u_{j+1})$。这些系数的整个多项式是
$$
 Q_\theta(x)=\sum_{|j|\le L}q_j\mathrm e(jx)
      =(1-2\beta\cos(2\pi x))\frac{D(x+\theta)+D(x-\theta)}2 .        \tag{2681}
$$
$q_j$ 与 $M,A,t$ 无关，且 $q_0$ 只在证明中用。置
$$
                     \widehat\lambda_t(\theta)
                            =-2\sum_{j=1}^L q_j v_j .               \tag{2682}
$$
将 (2670) 中 $B_d^\flat$ 换成 (2682) 的标量 $\widehat\lambda_d(\theta)$。即先取
$\widehat I_t=t^{-1}\sum_{d\mid t}\varphi(d)\widehat\lambda_d$，再按每个 $\ell\mid M$ 在相应轴取要求的幂次指示减去高一层的指示（在最高层不减），两轴所有因子相乘得 $\widehat n_a(\theta)$，其中 $a=(M,x,y)$、$x,y\mid M$。不舍入、不置零负数。最后取
$$
      P_b(\theta)=\frac{250}{11}
                     \sum_{a,a'} K_{aa'}\widehat n_a(\theta)
                                                 \widehat n_{a'}(\theta).
                                                                        \tag{2683}
$$
$K$ 与 (2671) 完全相同，特别同颗只留同一指标行自配对，不取两个不同形式行。$P_b$ 是次数至多 $3bL$ 的实偶三角多项式，所有 Laurent 系数为有理数。

## 3. 所有候选共用同一角度

### 3.1 只去掉很短的圆弧

取满足 $|y|\le T_0$ 且在任一测试有 $\mathscr D_t m(y)\ne0$ 的不同实纵坐标之并集 $\Lambda$，记号如 [TOEPLITZ §3](TOEPLITZ.md)。此处使用篇首 $(M,t,1)$ 或 $(M,1,t)$ 两族的 Dedekind zeta 的 GRH，及相邻幂次 $t/\ell$（若有）。$T_0$ 换小后 (2341)–(2342) 同样适用，每测试至多 $30\varphi(M)T_0\log Y$ 个，故
$$
                         |\Lambda|\le 92160Y^2 b^3<r.
$$
去掉每个 $\pm Hy/(2\pi)$ 模 1 的开邻域，半径 $1/n$。合计长度至多 $4r/n=1/(4b^4)$，每个开弧至多含两个 $n$ 等分点，故格点比例同界。这个集合只依赖域和 $b$。

记 $\|x\|_{\mathbb T}$ 为到整数的距离。由几何和及 $|\sin\pi x|\ge2\|x\|_{\mathbb T}$，若 $\|x\|_{\mathbb T}\ge 1/n$ 则
$$
       D(x)\le L\,2^{-2m}.
$$
全部角度都有 $D(x)\le L$。因此在保留的 $\theta$ 上，
$$
  |Q_\theta(Hy/(2\pi))|\le2L Y^{-32}\quad(y\in\Lambda),\qquad
  \sup_{x\in\mathbb R}|Q_\theta(x)|\le2L .                           \tag{2684}
$$
后式对所有 $\theta$ 成立。另一方面
$$
    \sum_{j=-L}^L q_j Z^{\pm j}=0,\quad
    |1-q_0|\le 2\beta,\quad |q_j|\le2.
$$
第一个等式只须把 (2681) 的 Laurent 变量代成 $Z$ 和 $Z^{-1}$，因为 $\beta(Z+Z^{-1})=1$。不需要在 $Q_\theta$ 对 $x$ 取实轴界时同时估计极点值。

### 3.2 一次线性式恢复全体输入

把 [REMOTE (2339)](REMOTE.md) 中 $x=jH$ 的等式乘 $q_j$，从 $-L$ 加到 $L$，再乘 $\sqrt N/\log N$。这个显式公式只使用上节所列真域。由前一等式极点精确相消。归一化算术侧的零位为 $q_0\lambda_t(N)$，非零位一次素数之和与 $-\widehat\lambda_t$ 相差至多 $4LY^{-30}$。这里使用 (2680)，正负位取相同的 $G$。判别式和 Gamma 项的消去、坏素数的根表、非零位消二次幂同 TOEPLITZ §3.1，$s$ 和 $H$ 按 (2679)。三次以上幂用 (2340)，与每个 $q_j$ 相乘再求和，绝对值至多
$$
                   2^{14}Y^5 e^{-H/8}<Y^{-90}.
$$

零点侧为 $-\sqrt N/\log N$ 乘
$$
   \sum_y \mathscr D_t m(y)\,\widehat G(y)\,Q_\theta(Hy/(2\pi)).
$$
在 (2679) 的高度仍有 $8s/(T_0-2b)<1/32$，$20T_0\log Y<Y$。由 TOEPLITZ §3.1 的变换和重数界，$\sum|\mathscr D_t m(y)\widehat G(y)|<Y^4$，在 $|y|>T_0$ 部分另有 $2^{-10s}=Y^{-30}$ 的因子。故用 (2684)，在保留的 $\theta$ 同时对全部测试有
$$
 \begin{split}
     |\widehat\lambda_t(\theta)-\lambda_t(N)|
       &\le2\beta+4LY^{-30}+Y^{-90}
                    +2LY^5(Y^{-32}+Y^{-30})<Y^{-20},\\
     |\widehat\lambda_t(\theta)|&\le Y^{10}
                       \quad\text{对全部 }\theta .                   \tag{2685}
 \end{split}
$$
末行只用 $|Q_\theta|\le2L$，未舍弃例外角。各项是**有号**叠加，没有对远处大素数和逐项作三角放大。

### 3.3 原价与误差

在保留角上，每个 $\widehat I_t$ 距真值至多 $Y^{-20}$，因为系数之和为 1。每个精确层数的因子与真指示相差至多 $2Y^{-20}$。任一 $\widehat n_a$ 的因子数小于 $2b$，故按顺序改动一个因子有
$$
       |\widehat n_a-n_a|\le 4b Y^{-20}(1+2Y^{-20})^{2b}
                 \le 8bY^{-20}<Y^{-19}.
$$
中间用二项式放成几何和 $1/(1-4bY^{-20})$。真指示与 (2674) 一致。(2683) 中每个乘积的误差至多 $3Y^{-19}$。用 $K_{aa'}\le2Y^2$、有序项至多 $Y^6$，得到小于 $150Y^{-11}<Y^{-10}$ 的总误差，证 (2677)。给定 $B\ge64$，全部 $b\ge B$ 的坏角并集长度至多 $1/(12(B-1)^3)$，趋于零。

所有角度上，每个层因子至多 $2Y^{10}\le Y^{11}$，每项至多 $3b$ 个因子。由同一行数和核上界，
$$
             |P_b(\theta)|\le Y^{34b},\qquad
                      0\le T_b\le Y^{34b}.                           \tag{2686}
$$

## 4. 为什么取乘积

以 $\nu$ 表整圈 Haar 概率或 $n$ 等分点的等权概率。令 $F(x)=\log_2(1+x^2)$，有 $|F'|\le 1/\log2<2$。由 (2686)，两个 $F$ 值都在 $[0,69 b^2]$。对坏角按总长或点数比例估计，保留角用 (2677)，得
$$
        \left|\int F(P_b(\theta))\,d\nu-F(T_b)\right|
                  \le 2Y^{-10}+\frac{69}{4 b^2}<\frac{18}{b^2}.       \tag{2687}
$$
用普通均值会遇到 (2686) 中可远大于坏角比例倒数的峰值。乘积比较所保留的是对数平均。

$T_b$ 单调非减，$F$ 于非负半轴严格递增且 $F(1)=1$。用格点概率，(2687) 立即给每个 $T_b\le1$ 时的 (2678)。若无穷多个 $b$ 满足 (2678)，则沿此列 $F(T_b)\le1+36/b^2$，故所有 $T_b\le1$。严格的 T 再用 (2676) 之后的正自项补点。连续概率下也有等价式
$$
   \boxed{\qquad
      \mathrm T\quad\Longleftrightarrow\quad
      \liminf_{b\to\infty}\int_0^1
         \log_2\big(1+P_b(\theta)^2\big)\,d\theta\le1 .
          \qquad}                                                     \tag{2688}
$$
这里 $\liminf$ 实为极限，允许 $+\infty$。积分是 Laurent 多项式 $1+P_b^2$ 的对数 Mahler measure（底为 2）。它在圆上无零点。没有用任何关于该测度的外部估计。

(2678) 左边可以直接由有理系数计算。把 $1+P_b^2$ 在 $\mathbb Q[z,z^{-1}]/(z^n-1)$ 作乘法，取其对基 $1,\ldots,z^{n-1}$ 的矩阵行列式。分别代入 $n$ 个不同的单位根将它对角化，因为次数小于 $n$ 的多项式不能有这 $n$ 个不同零点。所得即是左边。右边的指数是整数。因此不依赖实数等号的判定。这里仍没有可行的 B 档规模，实际的 $n$ 和所读的最小素数都超出计算计划。

## 5. 数值核验及规模

从本目录执行

~~~sh
python3 -I -B -S code/angular.py | cmp - code/receipts/angular.txt
~~~

$b=64,\ldots,1024$ 查 (2679)、(2685)–(2687) 的整数余量，$3\le n\le50$ 在 $1/(5n)$ 格上查 6360 个开弧计数。另用 $n=3,4,5,6,9$，$m=1,2,4$ 和 $Z=2,3,128$。对 $\cos(2\pi j\theta)$ 的每个系数分别查 $Z,Z^{-1}$ 消极点。置有理模型
$$
 B_j=\frac7{11}\frac{Z^j+Z^{-j}}2
       -\sum_{h=1}^3 d_h\cos(2\pi j y_h),\quad
 (d_1,d_2,d_3)=(3/8,-2/9,7/15),\quad
 (\cos(2\pi y_h))_h=(-1,0,3/5).
$$
270 次直接核 $-2\sum_{j=1}^L q_j B_j=q_0 B_0+\sum_h d_h Q_\theta(y_h)$，检验有号项。45 个有理偶多项式另查循环行列式与单位根乘积。均 PASS。这些检查不涉及假造数域的零点。

$b=64$ 已有 $n=2^{191}$，$L=2^{201}-1023$，即使只存一条每格一字节的向量也远超本机一半内存。最早条带下端为 $2^{49087}$。未运行真实检验，也不能把少量格点的数值当作 (2678) 已核实。
