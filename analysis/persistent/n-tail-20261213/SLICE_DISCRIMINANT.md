# 在原曲线上控制系数和全部一参数限制

[P432](GRAM_MULTIPLE.md) 可以给不可约曲线乘上一个因子后取得低高度。若还要计算与第二条曲线在 $(1,1)$ 的相交，额外的因子也会贡献交数。这里给一条保留**原曲线**的估计。代价是一般只把对数一范数压到约 $(d^2T)^{1/3}$ 乘一个对数的立方根，恰好可以和初阶一起用。另有一个对所有斜率一致的切片估计。只读研究提出过用判别式估计近单位圆重根。本文直接在复处对无重切片折回外根，把负对数能量积分。

## 1. 一组复根的估计（P-NTAIL-884 · PROVED）

设 $f(Z)=a\prod_{i=1}^n(Z-\alpha_i)$，$a\ne0,\ n\ge1$，复根互异。置
$$
 m=\ln|a|+\sum_i\ln\max(1,|\alpha_i|),\quad
 \Delta=a^{2n-2}\prod_{i<j}(\alpha_i-\alpha_j)^2,\quad
 E=n(1+\ln(2n))+(2n-2)m-\ln|\Delta|.
$$
则
$$
 \boxed{\quad E\ge0,\qquad
       \ln|f(z)|\le m+\tfrac12+\sqrt{E\ln(2n)}
                           \quad(|z|=1).\quad}                    \tag{SD1}
$$
零值取负无穷。一元 Mahler 公式见 [P402 §5.1](FIXED_LOGS.md)。

令 $b_i=\max(1,|\alpha_i|),\ \beta_i=\alpha_i/b_i^2$。在圆上
$|z-\alpha_i|=b_i|1-\overline z\beta_i|$，并且
$$
    |\alpha_i-\alpha_j|/(b_i b_j)\le |1-\beta_i\overline{\beta_j}|.
$$
两根在圆的异侧时相等。同侧时左端为 $|\beta_i-\beta_j|$，右端平方减其平方为 $(1-|\beta_i|^2)(1-|\beta_j|^2)$。对 $0<r<1,\ |w|\le1$ 有
$r|1-w|^2\le|1-rw|^2$，两边之差为 $(1-r)(1-r|w|^2)$。

取 $r=1-1/(2n),\ S_k=\sum_i\beta_i^k$。对数级数绝对收敛，给出
$$
 \sum_{k\ge1}\frac{r^k}k |S_k|^2
   =-\sum_{i,j}\ln|1-r\beta_i\overline{\beta_j}|
   \le n\ln(2n)-\tfrac{n(n-1)}2\ln r+(2n-2)m-\ln|\Delta|\le E .
$$
这里对角用 $1-r$，异根用上述两个比较，$-\ln r\le1/(2n-1)\le1/n$。对每个 $1-\overline z\beta_i$ 作同一径向比较，合计至多多付 $-\frac n2\ln r\le1/2$。其余的对数和按 Cauchy 至多为 $\sqrt{E\sum r^k/k}$，即得 (SD1)。

## 2. 一维切片和原二元式（P-NTAIL-885 · PROVED）

设 $C\in\mathbb Z[X,Y]$，总次数 $d$，两个变量次数均为正，在 $\mathbb Q(X)[Y]$ 和 $\mathbb Q(Y)[X]$ 中均无重根。特别允许任意依赖两个变量的有理不可约式。记
$$
 h=h_0(C),\quad J=\ln(2d),\quad T=1+h+J .
$$
任取 $a,b\in\mathbb Z$ 不全零、$|\xi|=|\eta|=1$。对 Laurent 式在单位圆取对数平均，恒零时取负无穷。有
$$
 \boxed{\begin{split}
 h_0(C(\xi Z^a,\eta Z^b))&\le h+2\sqrt{dTJ},\\
 \ln\|C\|_1&\le h+9(d^2 T J)^{1/3}.
 \end{split}}                                                     \tag{SD2}
$$
第一式不要求斜率小、平移为代数数或特化后仍然无重根。

### 2.1 切片

写 $n=\deg_Y C$。在 $|x|=1$ 上，除去首项和判别式的有限个零点，以 $C(x,Y)$ 作为 (SD1) 的 $f$，记参数为 $m_Y(x),E_Y(x)$。$\Delta_Y$ 是非零一元整式，整性也见 [P848](MAHLER_BRANCH.md)。单位圆始终用总质量 1 的角测度。由 P402 有
$$
    \int m_Y=h,\qquad \int\ln|\Delta_Y|\ge0,\qquad
       \int E_Y\le 2nT .
$$
故对几乎每一 $x$ 和**所有** $|y|=1$，
$$
        \ln|C(x,y)|\le m_Y(x)+\epsilon_Y(x),\qquad
        \epsilon_Y=\tfrac12+\sqrt{J E_Y},\qquad
        \|\epsilon_Y\|_2\le2\sqrt{n TJ}.                          \tag{SD3}
$$
最后用 $1/2+\sqrt{2n TJ}\le2\sqrt{n TJ}$，因 $n TJ\ge(1+\ln2)\ln2>1$。交换轴也成立。若 $a\ne0$，则 $x=\xi Z^a$ 的分布仍为整圈。将 (SD3) 与 $y=\eta Z^b$ 一起积分即可，此步不需两坐标独立。$a=0$ 时交换轴。特别地，对每个 $x$ 都有 $m_Y(x)\le h+2\sqrt{d TJ}$，把 $C(x,Y)$ 恒零时的值按约定理解即可。

### 2.2 从圆内估回边界

令 $0<\delta\le1/2,\ R=1-\delta$。对固定的 $|y|=1$，
$$
 \ln |C(Rx,y)|\le\int P_R(x\overline z)\ln|C(z,y)|\,dz,
 \qquad P_R(w)=\frac{1-R^2}{|1-Rw|^2}\quad(|w|=1).               \tag{SD4}
$$
$dz$ 仍是归一化角测度。可直接逐根证明。核的 Fourier 展开为 $\sum_{k\in\mathbb Z}R^{|k|} w^k$，由两条几何级数相加得到。外根在取对数前提出模，再用幂级数，得到等号。内根 $\alpha$ 在边界取 $|1-\overline\alpha z|$，积分给 $\ln|1-\overline\alpha R x|$，而 $|Rx-\alpha|\le|1-\overline\alpha R x|$。圆上根按 P402 的可积控制取极限。常数或恒零的情形直接成立。因此也能对倒序式 $Z^{\deg_X C} C(R/Z,y)$ 用同一界，在 $|Z|=R$ 取值，得
$$
         \sup_{|x|=1}|C(x,y)|
                    \le R^{-d}\sup_{|x|=1}|C(Rx,y)|.
$$
由几何级数，$\int P_R=1,\ \|P_R\|_2^2=(1+R^2)/(1-R^2)\le2/\delta$。右边的圆内值用 (SD3)、(SD4)、§2.1 末尾的界和 Cauchy。于是
$$
  \ln\sup_{|x|=|y|=1}|C(x,y)|
       \le h+2\sqrt{d TJ}+\sqrt{8d TJ/\delta}+2d\delta .
$$
若 $8TJ<d$，取 $\delta=(TJ/d)^{1/3}$，三个增量之和至多 $7(d^2 TJ)^{1/3}$。逐项作 Fourier 积分，系数模均不超过该上确界。由 $J^2\le d^2 T$，再加 $2\ln(d+1)\le2(d^2 TJ)^{1/3}$ 即得。若 $8TJ\ge d$，直接用 P402 的 $h+2d\ln2$ 即可。

## 3. 核查与使用范围

本目录运行

```sh
python3 -I -B -S code/slice_discriminant.py
```

以有理复根作 121 对距离和 147 项径向检验。214 组无重根（195 组有圆上根）核对全能量的乘积界与前 20 项 Cauchy 估计。全能量通过对数乘积取向外区间，未按前 20 项近似。45 个由不同方向 $Y^b-u X^a$ 相乘的表，因斜率不同，满足两向无重根条件；其 $h=\sum\ln|u|$，两条轴取 1 后的 Mahler 对数也等于该值。另验这些表的一范数和 90 个单轴特化系数和，以及 66 组常数，24 组进入 (SD4) 的小 $\delta$ 选择。自检只用复根估计，不对模素数事件作任何概率替换。下一步使用第二式取原式本身的局部商，仍需把高接触联系到真实 gcd 的大小。
