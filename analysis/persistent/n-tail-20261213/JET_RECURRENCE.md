# 将许多真实阶同时放到一元整格

[SHORT_SEPARATOR](SHORT_SEPARATOR.md) 用扭点插值的整数像，双轴情形的高度项含一个额外的 $\ln R$。只读研究提出改为给一轴逐个模数的可选值，使用一元极小空间。下面把模数条件换成不同厚度的 Hasse 条件，求出精确的极小式及因子代价。这一步使一张表能同时处理跨度任意大的周期，且仍可使用同一个指定点 $X=9$。算术比较放在 [AXIS_MASS](AXIS_MASS.md)。

## 1. 数据（P-NTAIL-558 · PROVED）

取有限多颗素数 $p$。每颗给有限多个 $t\in\mathbb Z$，模 $p$ 两两不同且都非零，给每个 $(p,t)$ 正整数 $u_{pt}$。置
$$
  \mathcal I=\bigcap_{p,t}(p,X-t)^{u_{pt}}\subset\mathbb Z[X],
 \quad m=\max_p\sum_t u_{pt},\qquad
 U=\sum_{p,t}\binom{u_{pt}+1}2\ln p .
$$
空表 $m=U=0$。取 $n\ge\max(m,1)$，在 $1,X,\ldots,X^{n-1}$ 的欧氏坐标中记
$$
 L_n=\{F\in\mathcal I:\deg F<n\},\quad
 \Lambda_n=L_n^*=\{v:\langle v,L_n\rangle\subseteq\mathbb Z\}.
$$
零多项式总包含在内。对非零本原整式 $C$ 定义
$$
       g(C)=\ln|\mathbb Z[X]/(\mathcal I+(C))|.
$$
用自然对数，商只有一个元素时取 0。

**结论。** $\ln[\mathbb Z^n:L_n]=\ln[\Lambda_n:\mathbb Z^n]=U$。删去首或末坐标，在 $n>\max(m,1)$ 时将 $\Lambda_n$ 映满 $\Lambda_{n-1}$，核是该轴上的通常整格。对任意整数 $a$，
$$
 g(X-a)=\sum_{p,t:\,t\equiv a\bmod p}u_{pt}\ln p .                 \tag{JR1}
$$
$G_a=\exp g(X-a)$ 还是 $\mathcal I$ 内所有 $F(a)$ 的正 gcd，次数 $\le m$ 已能精确取到。

**证明。** 单个理想要求 $F(t+Y)$ 的 $Y^i$ 系数在 $0\le i<u_{pt}$ 时被 $p^{u_{pt}-i}$ 整除，直接用平移坐标展开即可。这说明单商的大小；$t$ 换模 $p$ 代表不影响理想。不同中心的理想两两余素，因不同素数互素，或同一素数处两中心的差与该素数互素。若 $a'+b'=1$ 分属两个理想，展开 $(a'+b')^{r+s-1}$ 即知两幂仍余素。由逐次 CRT 得全商对数 $U$。

每个 $p$ 的首一式 $\prod_t(X-t)^{u_{pt}}$ 乘适当 $X$ 幂补到 $m$，在该素数的全部条件下为零。按 $p^{\max_t u_{pt}}$ 合并低次系数便得一个首一 $m$ 次式属于 $\mathcal I$，所以 $n\ge m$ 已代表全商。对偶的指数由基矩阵逆转置即得。$X$ 在每个局部商中可逆，因 $t$ 是单位而 $X-t$ 幂零。故 $\Lambda_n/\mathbb Z^n$ 可认作对全商取 $\mathbb Q/\mathbb Z$ 值的加法同态，坐标是同态在各单项式上的值。删末对应恒等，删首对应先乘 $X$，均为同构。再用通常整数向量即得原格上的满射及核。

在 $X=a$ 处，乘积理想映成各 $(p,a-t)^{u_{pt}}$ 的乘积，证明 (JR1) 及 gcd。可取实际整式 $G_a+(X-a)H\in\mathcal I$，把 $H$ 换成次数 $<m$ 的类代表不改变目标，故次数 $\le m$ 足够。

## 2. 极小式与整关系（P-NTAIL-559 · PROVED）

取整数 $W\ge\max(2,m,\sqrt U)$，实数 $c\ge8W$。对每个 $n\ge W$，在有理子空间 $V\subseteq\mathbb Q^n$ 上极小化
$$
             f_n(V)=\ln\operatorname{covol}(\Lambda_n\cap V)
                                          +c\dim V ,               \tag{JR2}
$$
体积在自身实张成中计算。取按包含关系最大的极小者 $V_n$。

**结论。** 此极小者存在且唯一。存在 $2W\le n\le3W$，使首末两种截断均把 $V_n$ 同构到 $V_{n-1}$。任选一个这样的 $n$。有唯一的本原整式 $Q$，首项正，常数项非零，$r=\deg Q=\dim V_n\le W/8$，使
$$
    V_n^\perp=Q\mathbb Q[X]_{<n-r}.                              \tag{JR3}
$$
这是把正交补看作有理数空间的等式。$\mathbb Q[X]_{<j}$ 表次数 $<j$ 的空间。每个 $F\in L_n$ 且 $\|F\|_2<e^c$ 都被 $Q$ 整除。反过来，$L_n$ 中一范数 $\le16n^2 e^c$ 的式子的有理张成包含右端全部空间。

对非零本原 $C,\ k=\deg C\le n-m$，记
$$
 h_n(C)=\ln\operatorname{vol}(C,XC,\ldots,X^{n-k-1}C),
$$
表示由这些系数向量张成的平行体对数体积。于是 $Q$ 最大化
$$
                      g(C)-h_n(C)-c\deg C                        \tag{JR4}
$$
且其它极大者均整除 $Q$。特别地可以直接在一元整式上检验，不必先求 $\Lambda_n$。

### 2.1 找长度

对 $V$，(JR2) 第一项介于 $h(V)-U$ 和 $h(V)$ 之间，$h$ 是 [SHIFT_MINIMUM §1](SHIFT_MINIMUM.md) 的饱和整格体积对数。只需考虑目标值 $\le0$ 的空间，由整格最大子式有界知只有有限个。对相邻长度的删首或删末 $\pi$，用 P512 的实处论证直接在两个 $\Lambda$ 格上作，不须再模素数补偿。具体地，取 $T,S$ 在大、小长度，$T'=T\cap\pi^{-1}S,\ S'=S+\pi T$。把 $T'$ 的截格基续成 $T$ 的截格基，新增向量先投影再取垂直于 $S$ 的分量，所得体积不超过原先垂直于 $T'$ 的体积，因复合投影是压缩且消去 $T'$。添到 $S$ 的截格基后张成 $S'$ 截格的满秩子格。故
$$
                f_n(T')+f_{n-1}(S')\le f_n(T)+f_{n-1}(S).
$$
维数项两边相等。同长度恒等投影同样成立，给出唯一最大极小者。取两边的最大极小者，得 $\pi V_n\subseteq V_{n-1}$。另记 $f_n^*=f_n(V_n)$。投影核截格体积至少 1（§1），取出核基再投影，得
$$
        -U\le f_n^*\le0,\qquad
        f_n^*\ge f_{n-1}^*+c\,d_n,\qquad
        \dim V_n\le U/c\le W/8 ,
$$
$d_n$ 为两种截断中损失的最大维数，中式限 $n>W$。从 $W$ 到 $3W$，$\sum d_n\le W/8$。维数的总增长至多 $W/8$，总下降至多 $W/4$，所以在 $[2W,3W]$ 有所需的长度。

### 2.2 得到一元递推

写 $V=V_n$。两个删端同构之商给出可逆有理变换 $S$，$(Sv)_i=v_{i+1}$ 对 $0\le i<n-1$。故以 $\lambda(v)=v_0$，有 $v_i=\lambda S^i v$。这些泛函张满 $V^*$。前 $r$ 个已经独立，否则第一次相关后右乘 $S$ 不能继续增秩。第 $r+1$ 个由此前唯一线性组合给出，清分母并本原化得 $Q$，常数项因 $S$ 可逆而非零。把该关系移位至边界，$n-r$ 个式子独立，故为 (JR3)。$r=0$ 时取 $Q=1$。

令 $\pi_T$ 表示正交投影。若 $u\in L_n$ 且 $\pi_V u\ne0$，取 $V\cap u^\perp$ 与 $V$ 比。截格体积比为 $\|\pi_V u\|_2/g$，$g$ 是 $u$ 与 $\Lambda_n\cap V$ 内积的正 gcd，由选取内积为 $g$ 的一个向量作最后一个基向量即得。由极小性 $\|\pi_V u\|_2\ge e^c$。反方向，$\pi_{V^\perp}\Lambda_n$ 非零向量长度至少 $e^{-c}$，否则在 $V$ 添入它的原像使目标值降低。此投影是格，因截格的基可延长为原格基。其对偶是 $V^\perp\cap L_n$。

若该对偶中长至多 $16n e^c$ 的向量不能张满，在 $V^\perp$ 取与其正交、长度为 $e^{-c}/2$ 的向量。它到投影格的距离等于自身长度，却由 [P367 (X12)](DUAL_SPECTRUM.md) 至多 $e^{-c}/4$。矛盾。转一范数至多乘 $\sqrt n$，得到上述基的断言。这里是有理张成，无须断言短向量给整格基。

### 2.3 从空间到因子

令 $V_C=(C\mathbb Q[X]_{<n-k})^\perp$。有
$$
          \ln\operatorname{covol}(\Lambda_n\cap V_C)
                                =h_n(C)-g(C).                      \tag{JR5}
$$
一方面 $\mathbb Z^n\cap V_C^\perp$ 以各移位为基。它们模每个素数仍线性独立，因 $C$ 本原，故生成的是饱和格。其体积与 $\mathbb Z^n\cap V_C$ 相等，由两个饱和基的最大子式互补成比例且各自 gcd 为 1（同 [HANKEL §1.1](HANKEL.md)）。另一方面 $\Lambda_n/\mathbb Z^n$ 中，能在 $V_C$ 取代表的类正是对全商取值的同态中消去所有移位者。向右的包含直接。反向只要代表元与各移位内积为整数，即可减去一个通常整数向量使这些内积全零，因移位可延长为整基。由于 $n-k\ge m$，移位在全商中张成理想 $(C)$ 的像，消去者个数正好为 $\exp g(C)$（有限交换群取对偶不改大小，可对整数矩阵辗转相除对角化后逐项看）。这就证明了 (JR5)。

$n-r\ge m$，因此 (JR2) 的最大极小者就在这样的 $V_C$ 中。若另一 $C$ 达到同值，则 $V_C\subseteq V_Q$，即 $C\mid Q$，证明 (JR4)。

## 3. 整数点、代数点与多重例外（P-NTAIL-560 · PROVED）

仍在 §2 的任一稳定长度。对 $C$ 如前，记 $\mathfrak M(C)$ 为绝对首项系数乘各复根模与 1 的较大值之积，按重数。记 $D=\gcd(C,Q)$ 为本原 gcd，$b=\deg D$。则
$$
 \begin{split}
   &(n-r)\ln\mathfrak M(Q)\le U-cr,\qquad
                   \ln\|Q\|_1\le W ,\\
   &1\le k=\deg C\le n-\max(m,r),\quad C\nmid Q
          \quad\Longrightarrow\quad g(C)-g(D)<h_n(C)-h_n(D)+c(k-b),\\
   &C\mid Q,\quad B=Q/C\quad\Longrightarrow\quad
       g(C)\ge ck+(n-r)\ln\mathfrak M(C)-k\ln\|B\|_1 .
 \end{split}                                                       \tag{JR6}
$$
特别地对非零整数 $a$，写 $H_a=\ln\max(1,|a|)$。有
$$
 \boxed{\begin{aligned}
 Q(a)=0&\quad\Longrightarrow\quad g(X-a)\ge c+(n-r)H_a-W,\\
 Q(a)\ne0&\quad\Longrightarrow\quad g(X-a)<c+\tfrac12
                             \ln\sum_{i=0}^{n-1}|a|^{2i}.
 \end{aligned}}                                                    \tag{JR7}
$$
第二行同时保证一个 $F\in L_n,\ F(a)\ne0,\ \|F\|_1\le16n^2e^c$，由 (JR3) 及 §2.2 的张成。第一行时 $L_n$ 内所有 $\|F\|_2<e^c$ 的式子都在 $a$ 消失。全部整数例外 $|a|\ge2$ 的 $H_a$ 之和，即使计重也至多 $U/(n-r)$。

**证明。** 逐个对 $C$ 的移位正交化，距离至少 $\mathfrak M(C)$，因与此前移位的线性组合之差为 $C$ 乘首一式，Mahler 量不超过二范数（[HANKEL §1.1](HANKEL.md) 的换根证明）。于是
$$
              (n-k)\ln\mathfrak M(C)\le h_n(C)
                                  \le(n-k)\ln\|C\|_2.
$$
用 (JR4) 与 1 比，并用 $g(Q)\le U$，得第一行；$\ln\|Q\|_1\le r\ln2+U/(n-r)\le W$，每个本原整因子也有这个上界。

若 $C$ 不整除 $Q$，则 $V_C$ 不能包含于 $V_Q$，因为否则 $Q\in V_C^\perp$。同长度的 §2.1 不等式给
$$
 f_n(V_C)+f_n(V_Q)\ge f_n(V_C\cap V_Q)+f_n(V_C+V_Q)
                         > f_n(V_C\cap V_Q)+f_n(V_Q).
$$
严格性用 $V_Q$ 是最大的极小者。在 $k+r\le n$ 下 $V_C\cap V_Q=V_D$。事实上 $V_C^\perp\cap V_Q^\perp$ 正是次数 $<n$ 的公共倍式，维数 $n-(k+r-b)$，于是 $V_C\cap V_Q$ 的维数为 $b$，且显然包含 $V_D$。代入 (JR5) 得 (JR6) 第二行。此行在 $C=X-a,\ Q(a)\ne0$ 时取 $D=1$。

若 $Q=BC$，取 $l=n-\deg B=n-r+k$。乘 $B$ 从 $l$ 项系数空间映入 $n$ 项，奇异值至多 $\|B\|_1$，因为是平移的线性组合。其全空间体积因子是 $\exp(h_n(B))$。在 $C$ 的 $l-k$ 个平移上限制，余下正交补仅 $k$ 维，体积因子损失不超过 $\|B\|_1^k$。具体取前者的正交基再补齐，对像的后 $k$ 列继续做正交化即得
$$
         h_n(Q)\ge h_l(C)+h_n(B)-k\ln\|B\|_1.
$$
另在有限环 $\mathbb Z[X]/\mathcal I$ 中，除以 $(BC)$ 后到除以 $(B)$ 后的核，是由乘 $B$ 将除以 $(C)$ 后的群映出的像。故 $g(Q)\le g(B)+g(C)$。在 (JR4) 中用 $B$ 比较遂得第三行。最后 $V_{X-a}$ 的整格由 $(1,a,\ldots,a^{n-1})$ 生成，得到 (JR7)。

### 3.1 一条模数标签在多次强制时到底贡献多少

如果在 (JR6) 中取 $C=(X-a)^j$，不能给某一次命中任意多份全深度。实际上
$$
        g((X-a)^j)=\sum_{p,t:\,t\equiv a\bmod p}
                    \sum_{i=0}^{\min(j,u_{pt})-1}(u_{pt}-i)\ln p . \tag{JR8}
$$
真命中时理想可按 $a$ 作中心，直接取前 $j$ 个系数即得。否则 $X-a$ 已是局部商的单位。由 (JR8) 和 (JR6) 第三行可逐次限制整根的重数。反向若 $j\le n-\max(m,r)$，记 $b_i=g((X-a)^i)-h_n((X-a)^i)-ci$，则
$b_j\ge\max_{0\le i<j} b_i$ 推出 $(X-a)^j\mid Q$，由 (JR6) 第二行。不需担心一颗素数的两个候选同时等于同一 $a$，一开始就取模 $p$ 不同的候选。

### 3.2 修订记录

初稿 b8140ce8e 的 (JR6) 第二行误把比较基准固定在 1。只读复核指出只应与公共部分比较。取 $11\le p<1000$ 全部素数，各给 $t=1,u=1$，$U=\sum\ln p>500$，$W=\lceil\sqrt U\rceil$，$c=8W$。任一 $2W-1\le n\le3W$，由 $X-1$ 各移位均短可得 $V_n$ 至多是常数向量直线，由 $U>c+\tfrac12\ln n$ 得恰为此线。故 $Q=X-1$。取 $C=(X-1)^2$，有
$g(C)=U>19W>h_n(C)+2c$，因 $h_n(C)\le(n-2)\ln\sqrt6<3W$。只与 1 比会误判二重。这里及全篇引用 (JR6) 用修订后的 gcd 版。原 (JR7) 两行均保留。

## 4. 端点、自检和重放

在本目录 `python3 -I -B code/jet_recurrence.py`，SymPy 1.14。5 张重数表各取 4 个长度。用整数列 Hermite 形从 Taylor 评价阵求模像，同时在对偶侧用 $B^t\Lambda_n$ 的指数复算，$B$ 的列为 $C$ 的移位。$B^t\mathbb Z^n$ 是全格，故此像模通常整格的大小乘核大小必须为 $\exp U$。总计 615 次指数、30 次截断、105 次指定点 gcd、315 次幂式（252 次有命中）、100 次乘积检验通过。

- 临界 $n=m$ 测试中 19 次 gcd 大于 (JR1) 的值，表明取遍全商与可实现指定整数值不同。最简单的实例为单点 $(p,t,u)=(7,1,1)$，指定 $a=9$。常数类 gcd 为 7，而 $(X-1)-7$ 在 9 取 1。§1 的次数 $\le m$ 无此问题。
- 再取每个 $11\le p<z$ 都给唯一的 9，重数 1，五个 $z$，六个 $c/W$。所有移位 $X^i(X-9)$ 已在 $L_n$ 内且短，故 $V_n$ 只能是零或由幂向量张成（§2.2 的短向量论证也适用于非稳定长度）。直接由 (JR2) 和有理数夹住 $e$ 比较，432 个比较处 79 个强制、353 个无根，随长度改变有两例切换。
- (JR1)–(JR8) 都只涉及预先给定的有限余数，重数可大于素数，不作一般位置假设。若表由阶产生，对四类和全部固定历史不变。这里不使用 fibre 投影，也未估算任何非零或零目标下的覆盖率。
