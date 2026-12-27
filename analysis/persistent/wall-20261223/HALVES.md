# 低于 1/3 的正比例光滑窗

## 1. 定理（P-WALL-35 · PROVED）

这是为了把 [MOMENTS §2](MOMENTS.md) 中**任意高次共享阈值**的必要测试推过 $2/3$。素数和阶仍是原生的，不使用相对模型。

设
$$
                        b_*=\tfrac12 e^{-1/2}=.30326532985\ldots .
$$
对每个固定 $b>b_*$，存在常数 $c_b>0,Q_b$ 使下式成立。取 [P193](../n-tail-20261213/SMOOTH.md) 允许的整数 $Q\ge\max(10^8,Q_b)$，正整数 $X$ 满足 $Q^8\le V=\log X\le Q^{12}$，奇整数 $1\le d\le e^{Q/100}$，该文的同一例外数 $f(Q)\nmid d$。$S_b(X,d)$ 按 [WALL §2](WALL.md) 更换光滑指数。则
$$
                 \boxed{\quad
           |S_b(X,d)|\ge c_b\frac{X}{\varphi(4d)V}.\quad}         \tag{R5}
$$
不要求换例外数。无须对 $d$ 固定后才取极限。本文用来作必要条件，**未给出 $Q_b$ 的数值起点**，不把它当作有限付费常数。不宣称文献最优。端点 $b=b_*$ 未断言。

**思路。** 用平均分布能数出在平方根左边不远的两类除数，第一类所有素因子小，第二类至少有一个很大。第一类与第二类的已知平均之差为正。在有大素因子的 $p-1$ 上，第一类除数的补数属于第二种形状，但落在平方根右边，无法直接按同一个平均定理计算。把这个误差移到可作双式上筛的大素因子上，剩下的就是 [REFLECTION (R1)](REFLECTION.md) 的绝对差。证明不假设 $p-1$ 的素因子相互独立。

## 2. 左侧的两种已知平均

由包含关系只需 $b_*<b<1/3$。使用 REFLECTION §1 的 $K,\Delta,\alpha,g_\pm,x_M$。先固定 $K\ge100$，取 $X\to\infty$，最后再让 $K\to\infty$。记
$$
   \mathcal P=\{X<p\le2X:p\text{ 为素数},\
                            p\equiv 1+2d\bmod 4d\},\qquad
   n=(p-1)/(2d),\qquad W=X/(\varphi(4d)V).
$$
$n$ 为奇，$p$ 惰性。由 P193 (P1)，$|\mathcal P|=(1+o(1))W$。设 $\mathcal M$ 是所有无平方因子、素因子均大于 $X^\alpha$、且 $x_M\in[1/2-3\Delta,1/2-\Delta]$ 的整数。对每个 $p\in\mathcal P$ 计算有符号的量
$$
 Z_p=\sum_{\substack{M\in\mathcal M\\M\mid n}}
 g_-(x_M)\begin{cases}
           2x_M,&P^+(M)\le X^b,\\
          -2(1-x_M),&P^+(M)>X^b.
         \end{cases}                                               \tag{R6}
$$
两种系数都非负地接近 1 后再取相反的符号。第二种的 $1-x_M$ 便于后文保持 (R1) 的准确权。每个 $p$ 统一有
$|Z_p|\le B_K=2^{1+1/\alpha}/\Delta$，因为 $n\le X$。

**平均定理的适用性。** 对这些 $M$，$M\mid n$ 等价于 $p\equiv1\bmod M$，因为 $(M,2d)=1$。有
$$
 \sum_{M\in\mathcal M}
 \left|\sum_{p\in\mathcal P}\log p\,
           ({\bf1}_{M\mid n}-1/\varphi(M))\right|
                  \le X^{1-\alpha/11}                              \tag{R7}
$$
对充分大的 $X$ 成立，固定 $K$ 时对 $d$ 一致。核对 [NARROW §2](NARROW.md)、[SUPPLY §2](SUPPLY.md) 各自用到的范围如下。

* $M\le X^{1/2-\Delta}<X^{1/2-\alpha}$。因子数至多 $1/\alpha$，每个非平凡导子 $l\mid M$ 有 $\varphi(l)\ge l(1-\alpha^{-1}X^{-\alpha})\ge l/2$。无平方因子 CRT 收集后每个本原字符前的系数至多 $2(1+V)^2/l$，即对剩余模数用 $\sum_{k\le X}\tau(k)/k\le(1+V)^2$。
* $B=4d\le X^{\alpha/1000}$ 对固定的 $K$ 最终一致成立。分 $D<l\le2D,\ X^\alpha\le D\le X^{1/2-\alpha}$，令 P194 (P5) 的 $U=X^{\alpha/2}$，用该文的 $1/l$ 权与 [WINDOWS (A4)](../n-tail-20261213/WINDOWS.md) **全本原**均方。换 von Mangoldt、(P6)、长段每矩形的绝对误差依次不超过
  $$
     40D\sqrt X V^2,\quad 100BD^2 X^\alpha V^2,\quad
      10^7 V^5(X/D+X^{1-\alpha/4}+\sqrt X D).
  $$
  因而连外权的其余因子和全部区间、矩形计入后，误差至多 $8\cdot10^{12}V^{12} X^{1-\alpha/4}$，给 (R7)。这不是把 P194 的单素数模数等式直接套给任意 $M$。

乘上 (R6) 的固定有界系数，用 $1/V$ 去权所需的差至多 $O(B_K W/V)$，因逐颗 $|Z_p|\le B_K$。由 (R7) 和 P193，
$$
 \frac1W\sum_{p\in\mathcal P}Z_p
      =\sum_{M\in\mathcal M}\frac{g_-(x_M)}M
         \big(2x_M-2{\bf1}_{P^+(M)>X^b}\big)+o(1).
                                                                    \tag{R8}
$$
把 $\varphi(M)$ 换成 $M$ 时相对误差 $O(\alpha^{-1}X^{-\alpha})$，绝对权总和对固定 $K$ 有界，用 $\prod_{X^\alpha<q\le X}(1+1/q)\to1/\alpha$ 即可。

## 3. 计算主项的符号

对 $s\le1$，把 $dt/t$ 限于 $[\alpha,1]$，记为 $\nu$。把常数 1 的乘积（空素数集）算在零点，则 $\sum_{k\ge0}\nu^{*k}/k!$ 在 $s\le1$ 是 $\delta_0$ 加一段密度 $w_\alpha(s)$。这里 $*$ 指加法卷积。由 [REFLECTION §2](REFLECTION.md) 对不同大素数组成的乘积作有序求和再除 $k!$，此测度正是 $\sum 1/M$ 所用的 $x_M$ 极限。一切区间边界在连续部分均为零测度。$k\le1/\alpha$。在 $s>b$、$s<2b$ 的范围，大于 $b$ 的分量至多一个，故含此分量的密度为
$$
             w_\alpha^{\rm bad}(s)=
               \frac1s+\int_b^{s-\alpha}w_\alpha(s-t)\frac{dt}t        \tag{R9}
$$
（积分上下限颠倒时为空）。首项是唯一的素因子。没有将大素因子只在某个固定位置上计一次再误乘排列数。

给乘积中的一个因子以其坐标 $t$ 加标记，$t\,d\nu(t)=dt$，得到
$$
    s w_\alpha(s)=1+\int_\alpha^{s-\alpha} w_\alpha(v)\,dv
                       \qquad (\alpha<s\le1).
$$
这是 Buchstab 函数在这里的直接来源，不需引用任何关于粗糙整数个数的一致渐近。写 $w_\alpha(s)=\omega(s/\alpha)/\alpha$，则 $\omega(t)=1/t$ 于 $1\le t\le2$，且 $t\omega(t)=1+\int_1^{t-1}\omega(v)dv$ 于 $t\ge2$。它有极限 $C\in[1/2,1]$。确实对 $h\ge2$ 整数和 $h\le t\le h+1$，
$$
         t\omega(t)=h\omega(h)+\int_h^t\omega(v-1)\,dv.
$$
新段的值落在上一段的值域中。并且相对于 $\omega(h)$，上下变化各至多为上段相应极差的 $1/(h+1)$（向两端分别取差）。故这些嵌套值域长度趋零。

在 $g_-$ 支撑上令 $K\to\infty$。$\alpha w_\alpha(s)\to C$ 一致，$\alpha w_\alpha^{\rm bad}(s)\to C\log((1/2)/b)$ 也一致。对后者，先删 $s-t\le\sqrt\alpha$ 的长度，误差 $\le\sqrt\alpha/b$，再用 $\omega$ 的极限。$\int g_-=1$。由 (R8) 得
$$
        \lim_{K\to\infty}\lim_{X\to\infty}
             \frac{\alpha}W\sum_{\mathcal P} Z_p
         = C\big(1-2\log((1/2)/b)\big)=:\sigma_b>0.               \tag{R10}
$$
右端严格为正的门槛正是 $b_*$。以上先平均的是左半，完全在 $1/2$ 以下。

## 4. 不光滑时的逐点互补

先删去 $n$ 有 $t^2\mid n$、$t>X^\alpha$ 素数的标签。至多 $O(X^{1-\alpha})=o(W)$ 颗，乘 $B_K$ 后仍可忽略。若 $P^+(n)>X^b$ 且 $Z_p>0$，有一项正价 $M\mid n$。因 $2b+1/2-3\Delta>1$，只能有**一个**大素因子 $w>X^b$。唯一写成
$$
   n=wTU,\qquad T\in\mathcal T_X,\quad P^+(T)\le X^b,\qquad
   P^+(U)\le X^\alpha .                                         \tag{R11}
$$
此处 $\mathcal T_X$ 与 (R1) 相同，1 的最大素因子可记为 1。$T$ 与 $w$ 互素。

将 $g_-$ 在整个实线上按定义使用。正项的 $M$ 遍历 $T$ 的全部除数。每个负项的除数必含 $w$，可且只可写成 $wT/M,\ M\mid T$。令 $z=x_{wT}$，则
$$
 Z_p=\sum_{M\mid T}
        \left(2x_M g_-(x_M)-2(1-z+x_M)g_-(z-x_M)\right).
$$
如果 $z=1$，这恰是 $L_X(T)$，因为 $g_-(1-x)=g_+(x)$。实际
$0\le1-z\le(\log(4d)+\log U)/V$，用 $X/2\le(p-1)/2\le X$。函数 $2(1-x)g_-(x)$ 在全实线上是 $4\Delta^{-2}$-Lipschitz。于是
$$
         (Z_p)_+\le |L_X(T)|
                 +4\Delta^{-2}\tau(T)\frac{\log(4d)+\log U}{V}.     \tag{R12}
$$
**右边与 $w$ 无关。** 有两个大素因子时 $(Z_p)_+=0$，无需按某一个大素因子对同一笔正项重复收费。本步没有假设可把所有素数的 $z$ 先统一取 1。

## 5. 转移绝对差时所需的上筛

要对允许增大的 $d$ 一致，只能损失一次 $d/\varphi(d)$。列出对 [P135 (A11)](../n-tail-20261213/WINDOWS.md) 的必要修改。对任一偶数 $B>0,\ Y\ge e^{16}$，
$$
  \#\{1\le i\le Y:i,\ Bi+1\text{ 都是素数}\}
             \le 1024\frac B{\varphi(B)}\frac{Y}{(\log Y)^2}.     \tag{R13}
$$
取其 §2.1 的 $z=Y^{1/8}$，容许所有 $\le z$ 的无平方因子筛数。每个素数 $t$ 上，禁止的类数 $w_t$ 在 $t\mid B$ 时为 1，否则为 2，均小于 $t$。因此 $g(t)=w_t/t,\ h(t)=w_t/(t-w_t)$，乘法延拓。原平方权恒等式只用乘法性与 $1/g(t)=1+1/h(t)$，包括 $|\lambda_i|\le1$、误差与小素数共 $z^4+z$，均能照用。变化在于
$$
    \sum_{\substack{r\le z\\r\ {\rm sf}}}h(r)
      \ge \sum_{\substack{l,j\le\sqrt z\\(l,B)=1,\ (l,j)=1}}\frac1{lj}
      \ge \frac12\,\frac{\varphi(B)}B\log^2\sqrt z .
$$
只对 $l$ 要求与 $B$ 互素。按 $lj$ 的根基分组，$t\mid B$ 处只有 $j$ 可含 $t$，局部总权 $1/(t-1)=h(t)$。其余两边任选一边，给 $2/(t-1)\le h(t)$。未要求 $(l,j)=1$ 时给两个调和和的乘积。再对 $t\nmid B$ 扣去同时为 $t$ 倍数的比例，至多 $\sum_{k\ge3}1/k^2\le1/2$。这样主项常数 $512$，其余 $z^4+z$ 由 $Y\ge e^{16}$ 得到上述常数。

对 (R11) 固定 $T,U$，取 $B=2dTU,\ Y=X/(dTU)$。若有贡献则 $Y\ge w>X^b$，可用 (R13)。$T/\varphi(T)\le2$ 对固定 $\alpha$ 和充分大 $X$ 成立，因为这里 $T\le X$，$\omega(T)\le1/\alpha$。故贡献的 $w$ 数至多
$$
     \frac{2^{14}}{b^2}
          \frac{X}{\varphi(4d)V^2}\frac{1}{T\varphi(U)}.           \tag{R14}
$$
这里用了 $B/\varphi(B)\le2(d/\varphi(d))(T/\varphi(T))(U/\varphi(U))$、$\varphi(4d)=2\varphi(d)$，允许 $d,U$ 不互素。即使以后放宽了 $T$ 集合，(R14) 也是先在有贡献的原集合上用完再扩大右端之和。

## 6. 合并，先取哪一个极限

下面的绝对常数不随 $K$ 增大。记 $y=X^\alpha$。对 $y\ge e^2$ 有
$$
   \sum_{P^+(U)\le y}\frac1{\varphi(U)}\ll\log y,\qquad
   \sum_{P^+(U)\le y}\frac{\log U}{\varphi(U)}\ll(\log y)^2 .
                                                                    \tag{R15}
$$
首项 Euler 乘积的素数 $t$ 处局部因子 $1+t/(t-1)^2$，对数至多 $1/t+6/t^2$。由 GROWTH §2 的有界误差作分部求和，$\sum_{t\le y}1/t\le\log\log y+20$（$t=2$ 单取，余项用 $1/v$ 权）。故首式可用 $e^{26}\log y$。取对数因子后，按各个素数额外乘的总和至多
$\sum_{t\le y}(\log t)t^2/(t-1)^3\le8\sum_{t\le y}(\log t)/t\le40\log y$。
又 $\sum_{\mathcal T_X}\tau(T)/T\to\alpha^{-2}$，见 [REFLECTION §2](REFLECTION.md)。

以 $\alpha/W$ 归一化，(R12)–(R15) 给出
$$
 \frac{\alpha}W\sum_{\substack{p\in\mathcal P\\P^+(n)>X^b}} (Z_p)_+
   \ll_b
    \alpha^2\sum_{T\in\mathcal T_X}\frac{|L_X(T)|}{T}
     +\Delta^{-2}\left(\frac{\log(4d)}V+\alpha\right)+o(1).
                                                                    \tag{R16}
$$
例如第一项的常数用 $2^{14}e^{26}/b^2$，第二项用 $2^{24}e^{26}/b^2$，$o(1)$ 含已删重幂。两种归一化正好相配，第一项一个 $\alpha$ 来自 (R10)，另一个来自 (R15) 的 $\log y$。先 $X\to\infty$，$\log(4d)/V\to0$ 一致。再 $K\to\infty$，由 (R1) 及 $\alpha/\Delta^2=\Delta^4$ 右端趋零。

因为 $d\le e^{Q/100}<X^b$，$p-1$ 的大素因子都来自 $n$。排除 $p-1$ 有 $t^a>X^b$、$a\ge2$ 的损失，按 P195 §3.2 的整数尾和至多 $O(V^2 X^{1-b/2})=o(W)$。每颗贡献至多 $B_K$。由 (R10)、(R16)，先选固定的 $K=K(b)$ 使两个极限有余量，再取 $Q$ 充分大，得到
$$
     \frac{\alpha}W\sum_{p\in S_b(X,d)} Z_p\ge \sigma_b/2 .
$$
因此 (R5) 中可取 $c_b=\sigma_b/(2\alpha B_K)$。这是一条固定正比例，非 $X^{-o(1)}$ 的比例。本证明既不调用任何外部的 shifted smooth primes 定理，也不需要改变 P193–196 原来的状态。

## 7. 常数与真实窗口的检查

本目录 `python3 -I -B -S code/halves.py`。用 19、20 次交错 Taylor 和得到 $.30326532985631<b_*<.30326532985632$。取 $b=.304$，以 $x=(.5-b)/(.5+b)$ 展开 $2\operatorname{arctanh} x$ 并用几何尾，有 $1-2\log(.5/b)>.0048$。用 10 个偶数 $B$、6 个筛限检查 (R13) 的单根、双根混合平方权，分数核对 60 组主项、权模、调和下界及 900 个 CRT 根数。

$d=1,3,5,21,105$、$\log_2 X=12,15,18,20,22$ 全部 25 窗由 fibrekit 素数和分解，按**整数幂**逐个核真光滑性。下表列两种主要进程，其他行由脚本直接输出。

|$\log_2 X$|$d$|总数|$.304$|$.310$|$.333$|$.370$|$.399$|$.453$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|12|1|231|0|2|2|6|18|36|
|12|3|114|0|2|2|5|16|29|
|15|1|1519|10|16|37|78|135|257|
|15|3|750|7|12|28|59|94|172|
|18|1|10204|105|129|236|564|949|1845|
|18|3|5114|74|89|170|396|638|1163|
|20|1|36759|461|593|1005|2275|3657|6697|
|20|3|18359|333|426|730|1535|2402|4173|
|22|1|134241|2035|2390|4259|9228|14080|25454|
|22|3|67052|1451|1681|2928|6094|8966|15474|

独立检查 (R11)–(R12) 的互补公式时，在 $n$ 上把 $>5$ 作为大段、$>X^{1/3}$ 作坏素因子门槛、$\Delta=1/32$，使用 $\lfloor256\log_2 t\rfloor/(256\log_2 X)$ 在各素因子上相加，给出严格可复算的有理代数检查。$\log_2 X=22,d=1$ 的单大因子情形 101408 颗，多大因子 21406 颗，单大因子中仍有 6709 颗 $Z_p>0$。故没有逐点断言坏数上的有符号量必为负。小参数检查不验证 (R1) 或 (R7) 的极限速率。
