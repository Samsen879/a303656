# 扭点幂行加一个局部商，所有根支同时计算

[P632](MIXED_PLACES.md) 给低次数的扭点求值指数。[P635](PUNCTUAL.md) 把短式的附加条件化为有限个局部商。这里先在一个**任意**有理局部商上计算相对高度，再看相对高度很低时共同方向要有多高的精度。也处理整数点同时开根所得的全部分支。只读复核提出需把扭点格自身的高度消去，并用多个根支区分局部秩与真匹配的重数。

## 1. 设置

给有限非空共轭稳定扭点集 $\Theta\subset\mu_Q^2$，无重复，$Q\ge1$。给整数 $A=(a,b)$，$B=|b|\ge\max(2,|a|)$。要求
$$
             (Q,M_A)=1,\qquad M_A=\gcd(a^Q-1,b^Q-1).
$$
$G$ 取 [P526](TORUS_INTERPOLANT.md) 的准确匹配积，即 $M_A$ 中所有模 $p$ 落到 $\Theta$ 上的全部 $p^e\Vert M_A$ 之积，$W=\ln G$。混合 $3,5$ 阶且 $A=(9^m,25^m)$ 时自动满足最大公因数条件。这里不删去 $p=2$ 或非惰性素数。记 $E_j$ 为总次 $\le j$ 单项式在 $\Theta$ 的幂行张成的有理子空间，见 P527 §2.1。取 $w\ge0$ 使 $\dim E_w=N=|\Theta|$，$a_w$ 为 P525 §1.2 的整数像商群 exponent。

令 $x,y$ 为局部变量，$\mathfrak m=(x,y)$。在 $\mathbb Q[x,y]$ 取真理想 $\mathfrak b\supset\mathfrak m^s$，$s\ge1$ 取最小可能值。记
$$
 L=\dim\mathbb Q[x,y]/\mathfrak b,\quad
 n_s=s(s+1)/2,\quad
 h_0=h((\mathfrak b\bmod\mathfrak m^s)^\perp) .
$$
这里 $h$ 为 P512 的饱和格对数体积，$h_0$ 取次数 $<s$ 的标准系数坐标。令 $\mathfrak b_{\mathbb Z}=\mathfrak b\cap\mathbb Z[x,y]$，$\mathcal A=\mathbb Z[x,y]/\mathfrak b_{\mathbb Z}$，是秩 $L$ 的自由模，因它是有限生成无挠模。包含 $\mathfrak m^s$ 的有理局部理想由此完全表示，因为有非零常数项的式子已在截断中可逆。

给 $q\ge1,\ (q,Q)=1$。在 $\mathbb Z[X,Y]$ 取由下列式子生成的理想
$$
          F(X^q-a,Y^q-b),\qquad F\in\mathfrak b_{\mathbb Z}.
$$
其商 $\mathcal B$ 在 $\mathcal A$ 上自由，基为 $X^uY^v,\ 0\le u,v<q$，由按指数取余和首一除法即得。记 $l=q^2L$。在 $ab\ne0$ 时对应全部 $q^2$ 个复根分支，分支处局部商同构于原商的复化。只用这整个自由模，不需要根式的域次数。总次 $\le j$ 的整数式组记为 $\mathcal P_j$，当
$$
                j\ge j_0=q(s-1)+2(q-1)
$$
时，$\mathcal P_j\to\mathcal B$ 已满。$J_j$ 为该映射在有理数上的行空间，$U_j=E_j+J_j$。

若 $p^e\Vert G$，取唯一的 $Q$ 次单位根对 $\theta_p$ 在 $\mathbb Z_p$ 中模 $p$ 等于 $A$，见 P526。记
$$
 \Delta_p=\theta_p-A,\qquad
 m_p=\min_{F\in\mathfrak b_{\mathbb Z}} v_p F(\Delta_p),\qquad
             \Xi=\prod_{p\mid G}p^{m_p}.
$$
按简单根唯一提升，$\min_i v_p(\Delta_{p,i})=e$，故 $e\le m_p\le se$。特别 $m_p$ 不依赖 $q$。

## 2. 有限处的夹逼（P-NTAIL-642 · PROVED）

以下要求 $j\ge w+qs$。在 $j\ge j_0$ 且满足此式时，$E_j,J_j$ 直接相加。记
$$
             C_j=[(U_j)_{\mathbb Z}:(E_j)_{\mathbb Z}+(J_j)_{\mathbb Z}].
$$
则
$$
                 \boxed{\qquad \Xi\mid C_j\mid \Xi\,a_w^l .\qquad} \tag{LQ1}
$$
真匹配处的指数上限为 $sW$，即使 $l$ 是 $L$ 的 $q^2$ 倍也不再多付。

### 2.1 两个像的接合

用 P525 的 $R_*=\prod_O\mathbb Z[\xi_{d_O}]$ 及幂基，记 $R_j$ 为 $\mathcal P_j$ 在此环的像（作为模），$V_j$ 为还要求在 $\mathcal B$ 中为零时的像。记 $\mathfrak d$ 为 $R_*$ 中所有 $F(X^q-a,Y^q-b)$ 的取值生成的理想，$F\in\mathfrak b_{\mathbb Z}$。则
$$
          a_w\mathfrak d\subset V_j\subset R_j\cap\mathfrak d .     \tag{LQ2}
$$
事实上 $F$ 可只用次数 $\le s$ 的，先取次数 $<s$ 的截断，再加全体 $s$ 次单项式生成。任一 $R_*$ 乘子乘 $a_w$ 后能以次数 $\le w$ 表示。$\mathfrak d$ 满秩，因为 $(Y^q-b)^s$ 在每点非零。这证明直和性。商 $R_j/V_j$ 是 $\mathcal B$ 的商，因为 $\mathcal P_j$ 映满后者，模去其核再映满前者，故至多需 $l$ 个生成元。其阶是 $C_j$。具体地，$\mathcal P_j\to R_j\oplus\mathcal B$ 的像指数为 $[R_j:V_j]$，因第二分量已满。取两个目标自由模的整基后，映射矩阵的两组行各自是饱和整基，联合后的 Smith 指数就是 $C_j$。

### 2.2 逐素数

对 $p\mid Q$，至少一个坐标的 $Q$ 次幂在模 $p$ 不等于 1，所以相应 $(X^q-a)^s$ 或 $(Y^q-b)^s$ 在 $R_*\otimes\mathbb Z_p$ 可逆。用 $Q$ 次幂差分解即得。

对 $p\nmid Q$，把 $Q$ 次单位根在剩余域中全部分开，逐个提升，幂基分块 Vandermonde 的行列式全为单位，见 P525 §1.2。可在该处构造的非分歧整环内作此运算，Smith 对角元的赋值不变。$\theta\mapsto\theta^q$ 在整张表上是置换。除 $\theta^q\bmod p=A\bmod p$ 外，有一个坐标差是单位，因而该分量的理想是全环。若存在这样的点，则唯一，$p\mid G$，且 $\theta^q=\theta_p$。这里也允许 $p\mid q$，没有在非零特征对 $q$ 次映射求导。在这唯一的分量上，$\mathfrak d$ 的指数恰为 $m_p$（即理想由 $p^{m_p}$ 生成）。因此 $[R_*:\mathfrak d]=\Xi$。同时 $R_j$ 映满 $R_*/\mathfrak d$，因为每处的匹配剩余坐标在 $\mathbb Z_p$ 中，整数常数已映满，合用中国剩余定理即可。

于是 $R_j/V_j$ 映满阶为 $\Xi$ 的商，核由 (LQ2) 被 $a_w$ 消掉，又是至多 $l$ 生成的有限交换群的子群，故阶整除 $a_w^l$，得 (LQ1)。这里只对至多 $l$ 个方向付公共分母。

## 3. 投影的精确主项（P-NTAIL-643 · PROVED）

设 $v$ 为非负整数，$qv\ge w+q$，$j\ge j_0+qv$，则 $j\ge w+qs$。若 $I$ 为复系数式满足
$$
 I|_\Theta=0,\qquad \deg I\le j-j_0,\qquad
            I\equiv b^v\bmod (X^q-a,Y^q-b),\qquad \ln\|I\|_1\le M ,
$$
置 $d=\lfloor j/q\rfloor$。有
$$
\boxed{\begin{split}
 h(U_j)-h(E_j)+\ln C_j
 &\ge q^2 h_0+l\left(v\ln B-M-(s-1)\ln(1+B)-\tfrac12\ln n_s\right),\\
 h(U_j)-h(E_j)+\ln C_j
 &\le q^2 h_0+l\left(d\ln B+\ln(j+1)+\ln\sum_{i=0}^{s-1}\binom di\right).
\end{split}}                                                       \tag{LQ3}
$$
总可用 $I=Y^{qv}-(Y^q-b)H$，按 $H(\theta)=\theta_2^{qv}/(\theta_2^q-b)$ 插值，$\deg H\le w$。在 (MP0) 下取 $w=32T$，可取 $M=M_{\rm MP5}+6K$，因为 (MP5) 给移成非负的中心盒上的右逆二范数至多 $\sqrt N \exp M_{\rm MP5}$，数据二范数至多 $\sqrt N/(B-1)$，一范数至多再乘 $16T+1$，且 $(1+B)/(B-1)\le3$。$a_w$ 在 (MP2) 下满足 $\ln a_w\le T/H_{\rm MP0}$，由 (MP3) 及扩大次数。

**证明。** 左端是 $(J_j)_{\mathbb Z}$ 的基向量正交投影到 $E_j^\perp$ 后的对数体积，取外积并用 (LQ1) 前的指数定义。取 $\mathcal A$ 的整基，将 $<s$ 次单项式送入该基的矩阵记为 $D$，行格饱和且对数体积为 $h_0$。以 $\mathcal B$ 上述整基和 $\mathcal A$ 整基写出 $(J_j)_{\mathbb Z}$ 的基。

把 $l$ 行向量作用于以下多项式的系数列
$$
 I X^uY^t (X^q-a)^i(Y^q-b)^k,\qquad
           0\le u,t<q,\quad i+k<s .
$$
因它们都消去 $E_j$，可先投影。按剩余指数分块，在乘 $I$ 之前，列算子的二范数至多 $\sqrt{n_s}(1+B)^{s-1}$，由各块独立、块内每列一范数界。乘 $I$ 的卷积算子至多再付 $e^M$。输出是 $q^2$ 份 $D$ 的块对角阵左乘 $\mathcal B_\mathbb C$ 中的乘 $I$ 矩阵。该矩阵减去 $b^v$ 倍恒等矩阵后幂零，因为落入 $\mathfrak m\mathcal B_\mathbb C$，故行列式为 $b^{vl}$。用外积给下界。

反向直接用未投影的行。每个单项式先取两个指数模 $q$，再按 $X^q=a+x,Y^q=b+y$ 展开到次数 $<s$，该列一范数至多 $B^d\sum_{i<s}\binom di$。全部列数开平方至多 $j+1$，左乘 $q^2$ 份 $D$ 后取外积即得。

## 4. 哪些局部商能持续降低高度（P-NTAIL-644 · PROVED）

在上节条件下设有实数 $c,\epsilon$ 满足
$$
            h(U_j)-h(E_j)+cl\le \epsilon .
$$
定义
$$
       R=\epsilon+l\big(W/q^2-c-v\ln B+
                  M+(s-1)\ln(1+B)+\tfrac12\ln n_s+\ln a_w\big).
$$
那么
$$
 \boxed{\qquad (L-s)W+q^2 h_0+
                \sum_{p^e\Vert G}(se-m_p)\ln p\ \le R .\qquad}   \tag{LQ4}
$$
这是 (LQ1)、(LQ3) 的直接合并。这里是对指定子空间 $U_j$ 的条件。若 $U_j$ 是所有含 $E_j$ 的空间中使 $h(V)+c\dim V$ 最小者，可以取 $\epsilon=0$。只知道 $U_j$ **包含于**极小者还不够，另有分量时需估从中分离 $U_j$ 的代价。

对 $0\le i<s$ 令 $H_i$ 为 $\mathfrak m^i/\mathfrak m^{i+1}$ 的维数，在 $\mathbb Q[x,y]/\mathfrak b$ 内算。它们都是正数，和为 $L$。若 $s\ge2$ 且 $s\ge2(L-s)+3$，则存在
$$
             1\le t\le L-s+1,\qquad H_i=1\quad(t\le i<s).
$$
实则只须 $t\le s-2$ 存在即可用下式。取最小的正 $t$ 使 $H_t=1$。在某个互素整数对 $(u,r)$ 上，该段各层的对偶线均由
$$
                      (u^i,u^{i-1}r,\ldots,r^i)
$$
生成。置
$$
     \alpha_p=\min\{e,v_p((r\Delta_{p,1}-u\Delta_{p,2})/p^e)\}.
$$
则
$$
 \boxed{\begin{split}
 (L-s)W &+q^2\sum_{i=t}^{s-1} i\ln\max(|u|,|r|)\\
                 &+(s-t)\sum_{p^e\Vert G}(e-\alpha_p)\ln p\le R .
 \end{split}}                                                       \tag{LQ5}
$$
完整匹配的情形 $\alpha_p=e$ 给的是 $r\Delta_{p,1}=u\Delta_{p,2}\bmod p^{2e}$。即使所有 $e=1$，也需要第二位。不能由有一个方向直接认定方向很小，或已得到高于这个精度的匹配。

### 4.1 连续的一维层

在次数 $i$ 取该层首项组成的有理子空间 $D_i$，即 $\mathfrak b\cap\mathfrak m^i$ 模 $\mathfrak m^{i+1}$。$H_i$ 是 $D_i$ 的余维。由于首项理想是齐次理想，按次数内字典序作消元，保留下来的单项式对整除向下封闭。首个缺项后各层长度非增，见 P635 §2.2 的下影计数。若 $H_i=0$，以后全为零，与 $s$ 最小矛盾。故 $\sum(H_i-1)=L-s$ 给出所称 $t$ 界。若某相邻两层都是一维商，较高层非零对偶向量去尾、去首后均在较低层对偶线，因为分别对应乘 $x,y$。两个片段遂成比例，或其中一个为零。前者给等比数列，后者只剩首项或末项，均为所写的本原幂行的有理倍数。连续两层延续同一方向，因次数至少 1。

### 4.2 首项的整数损失

令 $D_i^\circ$ 为 $\mathfrak b_{\mathbb Z}$ 中次数最低为 $i$ 或更高者的 $i$ 次项整格，$c_i=[(D_i)_{\mathbb Z}:D_i^\circ]$。则
$$
               h_0\ \ge\ \sum_{i<s}(\ln c_i+h(D_i)).              \tag{LQ6}
$$
事实上有理子空间与其正交补的饱和高度相同。最大子式向量取互补下标及相应符号就是正交补的外积坐标，因子式公因子为 1，故两本原向量的范数相同。对截断的整理想，逐层提升 $D_i^\circ$ 的基成为整基，按次数分块三角。只取每层列数恰为其秩的最大子式，平方和等于各层平方和的积，不能超过全部平方和。由此得 (LQ6)。在一维尾段 $h(D_i)$ 至少为 $i\ln\max(|u|,|r|)$，因对偶线已有所写本原向量。

对每个 $p$，选 $Z=x$ 或 $y$ 使 $v_p Z(\Delta_p)=e$。在 $t\le i<s$，
$c_i Z^{i-1}(rx-uy)$ 为某一整式的最低次项，式子属于 $\mathfrak b_{\mathbb Z}$，因为该项在 $D_i^\circ$ 中。若 $v_p(c_i)+\alpha_p<e$，它在 $\Delta_p$ 取值的赋值严格低于后面各项，故 $m_p\le ie+v_p(c_i)+\alpha_p$。于是无论是否发生严格不等式，
$$
             e-\alpha_p\le v_p(c_i)
                      +\max(0,\min(e,(i+1)e-m_p)).
$$
最后各项在 $i=t,\ldots,s-1$ 上的和至多 $se-m_p$。按 $\ln p$ 加权合并，利用 (LQ6) 与 $q^2\ge1$ 即从 (LQ4) 得到 (LQ5)。这一论证容许某层整首项不饱和。

## 5. 小规模反查

本目录 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/local_quotient.py`。以 $y=(r/u)x+x^2/c$ 截断成弧，并允许加上低阶所有偏导数，生成局部行空间。用 Smith 的整基变换饱和，逐层从整核算出 $c_i$，以 Teich 提升到 $p^{se}$ 后的整核值读出 $m_p$。用列 Hermite 格指数求 $C_j$，用 Gram 的整数行列式和有理插值直接核 (LQ3) 两侧。72 次整表加局部商，其中 30 次 $q=2,3$，全部通过。逐处有 61 次 $m_p<se$ 和 44 次等号，69 次检验方向费用，有 46 层 $c_i>1$。角度检验包括 2 上的高精度，实际扭点表含 $p=7,11$ 的 fibrekit 原生方向。小表选 $w$ 为首次模一个大素数满秩的次数，$\exp M$ 用实际有理解的一范数上界，不要求达到 (MP0)。

另试 $Q=45$，轨道 $(9;1,1),(15;1,13)$，$A=(2,2),q=s=L=1$。匹配积是 $\Phi_9(2)=73$，另一个轨道上两坐标不相等。在 $w=5,6,7$ 得 $a_w=5,5,1$，$C_{w+1}=365,365,73$，确有两次必须付额外指数。搜索时先在 $j=w=5$ 作联合指数，矩阵秩不足，改按 (LQ1) 在 $w+1$ 取值。这三项只核有限处。

以上针对轨道表本身，与 parity、targets 及全部先前历史无关。没有利用零目标删项或从某次投影倒推原概率。这里控制的是某个指定局部商与扭点表的相对代价。仍需排除单点低代价、其它分量共同造成的损失，以及 (LQ5) 中底数实际出现共同方向的可能，未得到 T。
