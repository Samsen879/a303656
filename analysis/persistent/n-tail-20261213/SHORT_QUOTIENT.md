# 短于商环生成长度的极小递推与指定点分离

[JET_RECURRENCE](JET_RECURRENCE.md) 的一个限制是需要次数够大，能表示有限商环的每个元素。这里完全去掉该条件。目标是在重数趋于无穷而对数指数只线性增长时，把**不在指定点消失的最低次数**求到首项。该增长情形的算术构造见 [DIGIT_POWER](DIGIT_POWER.md)。

## 1. 截短后的局部指数（P-NTAIL-570 · PROVED）

设 $I\subset\mathbb Z[X]$ 是理想，$A=\mathbb Z[X]/I$ 有限，$U=\ln|A|$。容许零环。把次数 $<n$ 的整数多项式模 $I$ 的像记为加法群 $A_n$，$U_n=\ln|A_n|$，$A_0=0$。对非零本原整数多项式 $C$，$k=\deg C\le n$，设
$$
    g(C)=\ln|A/CA|,\qquad
    g_n(C)=\ln|A_n/CA_{n-k}|,\qquad \Delta_n=U_n-U_{n-1}\quad(n>0).
$$
若 $B$ 也本原，$b=\deg B$，$b+k\le n$，则
$$
\begin{split}
 &0\le\Delta_{n+1}\le\Delta_n\le U/n,\\
 &g(BC)-g(B)\ \le\ g_n(BC)-g_n(B)\\
 &\hspace{25mm}\le g(BC)-g(B)+U_{n-b}-U_{n-b-k}
 \ \le\ g(BC)-g(B)+\frac{kU}{n-b-k+1}.                 \tag{SQ1}
\end{split}
$$
加法商的定义中如 $C=1$ 则 $g_n(1)=0$。有 $g(BC)-g(B)\le g(C)$。特别地，若 $a\in\mathbb Z$，$g_n(X-a)$ 是 $I$ 中次数 $<n$ 的所有 $F(a)$ 的 gcd 的对数（$n\ge1$），$g(X-a)$ 是不限次数时的同一量。

**证明。** 乘 $X$ 给 $A_n/A_{n-1}\to A_{n+1}/A_n$ 的满射。两者各由最高幂的像生成，故有第一行及 $n\Delta_n\le U_n$。在 $A/CA$ 中，次数 $<k$ 的像已生成全加法群。事实上，任给素数 $p$，模 $p$ 后 $C$ 不是零多项式，次数可以降到 $k$ 以下，但已足以消去所有更高幂。除掉所说子群后得到的有限群 $H$ 满足 $H=pH$ 对所有素数成立。若 $H$ 非零，取一个非零元素的阶的一个素因子 $p$，乘 $p$ 有核，不能满射。故 $H=0$。

现在将 $A$ 换成商环 $A'=A/\operatorname{ann}(B)$，下标也指幂的加法生成群。乘 $B$ 把 $A'$ 与 $BA$ 对应，故
$$
 \begin{aligned}
 g_n(BC)-g_n(B)&=\ln|A'_{n-b}/CA'_{n-b-k}|,\\
 g(BC)-g(B)&=\ln|A'/CA'|\le g(C).
 \end{aligned}
$$
前者所用的商满射到后者。令 $j=n-b$。乘 $C$ 在 $A'$ 中的核大小为 $|A'/CA'|$，限制到 $A'_{j-k}$ 时不会更大，于是两行之差至多 $\ln|A'_j/A'_{j-k}|\le U_j-U_{j-k}$。这也说明只知道 $g_n(C)\ge g(C)$ 后，不能随意将两个下界相减。最后，整点求值的核由 $X-a$ 生成，次数 $<n$ 时恰用次数 $<n-1$ 的乘式，给出 gcd 解释。

**上边界。** 令 $I=(p,X^m-1)$，$p$ 奇，$m$ 奇，$C=X+1$。对 $1\le n\le m$，$g(C)=0,\ g_n(C)=\ln p$，$\Delta_n=\ln p$。所以 (SQ1) 中不能无损删去截断项，即使 $X$ 可逆且 $C$ 首一。

## 2. 无生成长度项的极小式（P-NTAIL-571 · PROVED）

以下要求 $X$ 在 $A$ 中可逆。任取整数 $W\ge2$ 与实数 $c>0$ 满足 $cW\ge8U$，再取任意整数 $N\ge2W$。存在
$$
        N\le n<N+W,\qquad Q\in\mathbb Z[X]\text{ 本原},\quad
        Q(0)\ne0,\qquad r=\deg Q\le U/c\le W/8
$$
满足以下三点。用 $L_n=I\cap\mathbb Z[X]_{<n}$，$h_n$ 为 P559 移位体积的对数，次数 $n$ 时约定为空体积的对数 0。

1. $L_n$ 中 $\|F\|_2<e^c$ 的式子全是 $Q$ 的倍式。$L_n$ 中 $\|F\|_1\le16n^{3/2}e^c$ 的式子在有理数上的张成包含 $Q\,\mathbb Q[X]_{<n-r}$。
2. 在次数 $\le n$ 的本原式 $C$ 中，$Q$ 最大化 $g_n(C)-h_n(C)-c\deg C$。其它极大者均整除 $Q$。
3. 对任何整数 $|a|\ge2$，写 $H_a=\ln|a|$。有
$$
 \begin{split}
 Q(a)=0&\quad\Longrightarrow\quad
 g(X-a)\ \ge\ c+(n-r)H_a-r\ln2-\frac{2U}{n-r},\\
 Q(a)\ne0&\quad\Longrightarrow\quad
 g(X-a)\ <\ c+\tfrac12\ln\sum_{i=0}^{n-1}|a|^{2i}.       \tag{SQ2}
 \end{split}
$$

### 2.1 两端核的代价

用 [P559 §§2.1–2.2](JET_RECURRENCE.md) 的 $f_n,V_n,\Lambda_n=L_n^*$，在每个长度 $n\ge W$ 作同一极小化。$\Lambda_n/\mathbb Z^n$ 是 $A_n$ 的加法对偶，因为 $L_n$ 是像的核。删首、删末在这两个有限对偶群间分别对应 $X A_{n-1}$、$A_{n-1}$ 的限制，前者与 $A_{n-1}$ 同构。两种限制都满射。有限群中子群上的 $\mathbb Q/\mathbb Z$ 值同态可延长，因每次加一个元素 $y$ 时若最小正整数 $d$ 使 $dy$ 已在子群中，只须为其值取一个 $d$ 分点。投影在整格间也满射。投影核在被删轴上的体积正好为 $e^{-\Delta_n}$，由核模整数的大小 $|A_n|/|A_{n-1}|$ 即得。

两空间的压缩不等式照 P559，故两端投影均送 $V_n$ 入 $V_{n-1}$。取较大维数损失 $d_n\in\{0,1\}$，用刚才的核体积得到
$$
 -U\le f_n^*\le0,\quad \dim V_n\le U/c,\qquad
 f_n^*\ge f_{n-1}^*+(c-\Delta_n)d_n\quad(n>W).
$$
因 $\Delta_n\le U/n\le c/8$，从 $W$ 以后到任意有限长度，损失次数至多 $8U/(7c)\le W/7$。总维数增长至多 $W/7$，总下降至多 $W/7+W/8$。所以任意所列区间有一个 $n$ 两个投影皆为同构。使用 P559 §2.2 的有理递推与对偶格距离界，得 $V_n^\perp=Q\,\mathbb Q[X]_{<n-r}$ 及第 1 点，二范数 $16ne^c$ 转一范数只乘 $\sqrt n$。

### 2.2 体积和线性因子

P559 §2.3 的等式 (JR5) 现在右端改为 $h_n(C)-g_n(C)$。因为在 $A_n$ 上需消去的恰是 $C A_{n-k}$，其余关于移位的饱和整格论证不变。这给出第 2 点。与 1 比得
$$
 (n-r)\ln\mathfrak M(Q)\le h_n(Q)\le U-cr .
$$
这里使用 [P560 §3](JET_RECURRENCE.md) 的 Mahler 下界。若 $Q=(X-a)B$，$B$ 本原，则 $\ln\|B\|_1\le r\ln2+U/(n-r)$。将 $Q$ 与 $B$ 比较，由同节乘 $B$ 在一维补空间上的体积损失界、(SQ1) 得
$$
 \begin{aligned}
 c+(n-r)H_a-\ln\|B\|_1
 &\le c+h_n(Q)-h_n(B)\le g_n(Q)-g_n(B)\\
 &\le g(X-a)+U/(n-r+1).
 \end{aligned}
$$
若 $Q(a)\ne0$，次数 1 的式子 $X-a$ 与 $Q$ 互素，且 $1+r\le n$。其正交直线与 $V_n$ 交为零，按 P560 已修订的 (JR6) 证明在截断版取公共因子 1，得 $g(X-a)\le g_n(X-a)<c+h_n(X-a)$。这证毕 (SQ2)。

## 3. 最低次数的极限和两侧误差（P-NTAIL-572 · PROVED）

给每个整数 $t\ge1$ 一个符合 §2 条件的 $I_t$，$U(t)\le tV$，其中 $V\ge0$ 固定。用 $g_t$ 表示该理想的全商函数。固定整数 $|a|\ge2$，定义
$$
 d(t)=\min\{\deg F:F\in I_t,\ F(a)\ne0,\ \|F\|_1\le t^2\}.
$$
空集取 $+\infty$。记 $z_t=g_t(X-a)/H_a$。对每个实数 $\epsilon>0$，取
$$
 C=1+32V/\epsilon,\quad R=V/H_a+\epsilon+1,\quad
 t\ge \max(16/\epsilon,\ 256R^3\exp(2C)).
$$
则
$$
             z_t-\frac{2\ln t}{H_a}\ \le d(t)
                           \le z_t+\epsilon t .                   \tag{SQ3}
$$
特别地 $d(t)/t-z_t/t\to0$，无需知道任何算术渐近起点。给定表格后上端点可以很大。

**证明。** 下界由 $|F(a)|\le t^2|a|^{\deg F}$。在 §2 取 $W=\lceil\epsilon t/4\rceil$，$c=C,\ N=\lceil z_t\rceil+2W$。有 $cW\ge 8tV$。因 $2U/(n-r)\le 2(cW/8)/(15W/8)< c$ 且 $(2W-r)H_a>r\ln2$，(SQ2) 排除 $Q(a)=0$。第 1 点于是给一个在 $a$ 非零的 $F$。其次数 $<n<N+W\le z_t+3\epsilon t/4+4\le z_t+\epsilon t$，一范数至多 $16(Rt)^{3/2}e^C\le t^2$。没有要求给各个 $t$ 挑相容的极小式。

## 4. 检验

本目录 `python3 -I -B code/truncated_ideal.py`，SymPy 1.14。取 $D=1,2,3,4,5,6,7,9$，取 $t=1,2$ 及前五个 $D$ 的 $t=3$。用 $P(25)=9^D-1$ 的普通数字式加最小的 $j(X-25)$ 避开 $X^D-1$ 的根，在 $(P,X^D-1)^t$ 的商用 HNF 算整像。这是**二次增长**的对照。21 个理想，240 个前缀，2034 个 (SQ1) 绝对值比较中 371 个有严格缺口。点 25 的 240 次 gcd 用对偶基再算，30 次有缺口。另有 657 个相对比较，含重复因子与非首一因子。逐项断言两侧不等式、前缀增量的整除关系、两端有限投影的像大小和总指数；未由有限样例推断极限。线性增长的试验见下一篇。
