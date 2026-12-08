# A303656 · Wave 4 R06 S1 · D-ARITH

Lane A · A4 · 准确中间深度的首次出现因子

## 1. 固定阶层上的平方和界

**PROVED（本槽作者证明，待独立复核）**　令 $H=3^k$。在 R04 §7.2 的冻结深度窗口内，对每个准确中间深度 $s$，把两个有序分支的原生首次出现整数相乘，记为 $C_{k,s}$。定义

$$
 X_s=\frac{3^{s/2}}H\log_3 C_{k,s},\qquad
 Y_s=\frac{3^{s/2}}H\sum_{\substack{p\in\mathcal E_k\\r_p=s}}\log_3 p .
$$

$\mathcal E_k$ 是原六行删除后留下的实际素数集合，第三行即 (10c)。$X_s$ 收全原生整数中的素数幂；非惰性因子、被筛去的因子或重复重数都可能扩大这个上界。$Y_s$ 对每个符合条件的实际素数只计一次。令 $d=\min(k-1,d_k)$，$d_k$ 在 §6 定义。每个固定的 $k\ge2$ 满足

$$
 0\le Y_s\le X_s,\qquad
 \left(\sum_{s=1}^d X_s^2\right)^{1/2}\le
 \begin{cases}5/2,&k\ge78,\\16,&2\le k<78.\end{cases}                 \tag{1}
$$

从而对任意 $I\subseteq\{1,\ldots,d\}$，$\sum_{s\in I}Y_s\le(5/2)\sqrt{|I|}$（$k\ge78$）。首段可用 $16\sqrt{|I|}$。更细地，写 $X_{s,h_0}=3^{s/2-k}\log_3 E_{s,h_0}$，其中 $h_0$ 跑遍 (3) 的四个准确误差标签；$Y_{s,h_0}$ 同样只取该标签的实际素数。则 $k\ge78$ 时

$$
     0\le Y_{s,h_0}\le X_{s,h_0},\qquad
     \sum_{s=1}^d\sum_{h_0\in\mathcal D_s} X_{s,h_0}^2\le\frac{25}{16}.             \tag{1a}
$$

任意 $n$ 个标签合计的实际质量至多为 $(5/4)\sqrt n$。所有深度合计，实际质量达到 1 的标签至多有一个。各界均不依赖 $K,J,\lambda$，也没有额外降阶条件。例如，$k\ge78$ 时满足 $Y_s\ge1$ 的准确深度至多有 6 个，因为第七个将使平方和至少为 7，超过 $25/4$。式 (1) 只需要原生共同整除。冻结严格补集是它直接适用的一个子集。

**PROVED（任意深度窗口的充分条件）**　给定任意 $1\le d<k$，令

$$
 M=3^{d+1},\quad L=H/M,\quad B=78M,\qquad
 \Delta_B=\max\left(1,\max_{1\le i,j\le B}
 \left\lceil\frac{\min(3^i,5^j)}{|3^i-5^j|}\right\rceil\right).
$$

再令 $\beta=\lceil\log_2(B+1)\rceil,\ n_d=\lceil64\sqrt{3^d}\rceil$，

$$
 F_d=1+\min\{66B,\ 16+34\beta+16\beta n_d\}.
$$

把准确中间深度的全部提升写成 $\mathcal H_d=\{0\le h<M:1\le v_3(h^2+2)\le d\}$。若 $L\ge F_d\Delta_B$，则

$$
 E_h^{(M)}=\gcd\bigl(\Phi_H(9),|25^L-9^{Lh}|\bigr),\quad
 W_h=\frac{\sqrt{M/3}}{H}\log_3 E_h^{(M)},\qquad
                 \sum_{h\in\mathcal H_d}W_h^2\le25/16.                 \tag{1b}
$$

它给出 (1a)，因而 $\sum_{s=1}^d X_s^2\le25/4$。一个只含 $d,k$ 的简单充分条件是 $k\ge80\cdot3^{d+1}$。对冻结的 $d$，§6 给出较小的有效起点 $78$。按两个原生底数的对数大小选取三角形支撑，并随深度分配消失重数，给出常数 $5/2$。

**UNRESOLVED**　本文的 PROVED 为作者提交的证明。R04 S2 在附件 frontier 中为 Tier A、PENDING 0/2，R05 S2 为未接受的候选。本稿无独立 referee 票或人类审查。D-ARITH 和 A303656 仍开放。

## 2. 准确标签、实际素数与原生整数

**假设原文（与 RESULT CARD 一致）**　k≥2、K≥0、J≥1、λ≥1 均为整数，X=10^7，H=3^k；E_k 取 R04 §§2、2.1、7.2 的冻结准入及原六行删除后的实际素数，保留 (10c) 严格补集，不追加 R04 新选择式 (1) 的删除。d=min(k−1,d_k)，d_k=min(k,⌈2log₃ b₁(k)⌉)，b₁=3^9 S T² U，S=1+ln(max(k,18)/18)，T=1+ln S，U=1+ln T。只取准确 1≤r_p=s≤d；两原生阶均为 H，25≡9^{b_p} (mod p)，0≤b_p<H，r_p=min(k,v₃(b_p²+2))。

**PROVED（所用冻结接口）**　取 $X=10^7$ 及整数 $K\ge0,J\ge1,\lambda\ge1$。以附件 R04 §§2、2.1、7.2 的窗口、准入、主选项及六行删除原样定义 $\mathcal E_k$。这里不把 R04 其后的新选择式 (1) 再作一次删除。对本文所取的 $1\le r_p=s<k$，$p>X$ 为惰性素数，$p\equiv3\bmod4$，$\operatorname{ord}_p(9)=\operatorname{ord}_p(25)=H$。由 $25\equiv9^{b_p}\bmod p$ 定义 $0\le b_p<H$；$r_p=\min(k,v_3(b_p^2+2))$。两阶不等时冻结深度为零。令 $m=(p-1)/(2H)>1,\ Q=P^+(m),\ a=m/Q$。$m$ 为奇数，允许 $Q\mid a$，且第三行的严格补集是

$$
 \frac{J(a)Q}{(1+\ln Q)^2}>\frac{H\,w(k)w(a)}{100},\qquad
 J(a)=2304\left(\frac a{\varphi(a)}\right)^2+160,\qquad
 w(x)=\frac1{x(1+\ln x)[1+\ln(1+\ln x)]^2}.                           \tag{2}
$$

取 $\varphi(1)=1$。式 (1) 对这个精确集合成立，也对删去任意个实际素数后的子集成立。证明过程中放宽筛选只会提高上界；$p=1+2HaQ$、指定的两个抽象阶以及 (2) 本身不能产生一次被计入的整除。

**PROVED（单个标量 gcd）**　对 $1\le s<k$，记 $N_s=3^{s+1}$、$\Lambda_s=H/N_s$，

$$
 \mathcal D_s=\{0\le h_0<N_s: 3^s\mid h_0^2+2,\;\;3^{s+1}\nmid h_0^2+2\}.
$$

对 $n=3^\ell,\ \ell\ge1$ 记 $\Phi_n(Z)=1+Z^{n/3}+Z^{2n/3}$。设

$$
 E_{s,h_0}=\gcd\!\left(\Phi_H(9),
       \left|25^{\Lambda_s}-9^{\Lambda_s h_0}\right|\right),\qquad
 C_{k,s}=\prod_{h_0\in\mathcal D_s} E_{s,h_0}.                        \tag{3}
$$

模 $3$ 的两个单位都是 $h^2+2=0$ 的根。从模 $3^s$ 的任一根 $h$ 出发，换成 $h+t3^s$ 后，$(h^2+2)/3^s\bmod3$ 变化 $2ht$。$t=0,1,2$ 给全三个余数，因而每个分支有一个继续根和两个恰在此处离开的标签。故 $|\mathcal D_s|=4$，而模 $M=3^{d+1}$ 有 $4M/N_s$ 个准确深度 $s\le d$ 的标签。这里列全了符合条件的更高位。

**PROVED（逐素数幂）**　若 $q^e\mid E_{s,h_0}$，其中 $q$ 为素数、$e\ge1$，则 $q>5$。确实 $\Phi_H(9)$ 为奇数且模 3 为 1；若 $5\mid\Phi_H(9)$ 将有 $9^H=1\bmod5$，与 $9=-1\bmod5$、$H$ 奇矛盾。由
$(9^{H/3}-1)\Phi_H(9)=9^H-1$ 得 $9^H=1\bmod q^e$；若 $9^{H/3}=1\bmod q$ 则 $\Phi_H(9)=3\bmod q$。所以 $9$ 模 $q$ 的阶恰为 $H$。模 $q^e$ 有 $25^{\Lambda_s}=(9^{\Lambda_s})^{h_0}$，且 $3\nmid h_0$。升至 $N_s$ 次、以及模 $q$ 升至 $N_s/3$ 次，分别得 $25^H=1\bmod q^e$、$25^{H/3}\ne1\bmod q$。在域 $\mathbf F_q$ 中 $9$ 的 $H$ 个幂给出 $Z^H-1$ 的全部根，因此存在唯一 $b_q\bmod H$，使 $25=9^{b_q}\bmod q$。幂 $9^{\Lambda_s}$ 的阶为 $N_s$，故 $b_q\equiv h_0\bmod N_s$。

若两个模 $q^e$ 的 $H$ 次单位根模 $q$ 相等，则它们模 $q^e$ 也相等。理由是从模 $q^j$ 到模 $q^{j+1}$，把根 $z$ 改为 $z+tq^j$，其 $H$ 次幂模 $q^{j+1}$ 的变化为 $Htq^j z^{H-1}$，系数 $Hz^{H-1}$ 模 $q$ 可逆。每一级只有一个合格的数字 $t$。于是

$$
            25\equiv9^{b_q}\pmod{q^e}.                                 \tag{4}
$$

不同 $s$ 或 $h_0$ 上的 (3) 两两互素，因为同一 $b_q$ 有唯一的准确深度与下一位。反之，两个原生阶均为 $H$ 且 $v_3(b_p^2+2)=s<k$ 的实际素数 $p$ 满足 $p\mid\Phi_H(9)$ 及 (3) 的标签同余，故必整除唯一的 $E_{s,h_0}$。这给出 $Y_s\le X_s$，逐标签同样有 $Y_{s,h_0}\le X_{s,h_0}$，不要求模任意合数的单位群循环。

对 $s\le d$，进一步有保留全部重数的分解

$$
 E_{s,h_0}=\prod_{\substack{0\le h<M\\h\equiv h_0\bmod N_s}}E_h^{(M)}.               \tag{3a}
$$

若 $q^e\mid E_{s,h_0}$，用 (4) 得 $q^e\mid E_h^{(M)}$，其中 $h=b_q\bmod M$。反向，$q^e\mid E_h^{(M)}$ 给出 $25^L=(9^L)^h\bmod q^e$，升至 $M/N_s$ 次并用 $9^H=1\bmod q^e$ 即得原标量条件。固定 $q$ 只能取一个 $h\bmod M$，因为 $9^L$ 模 $q$ 的阶恰为 $M$。每个 $h_0$ 正好有 $M/N_s$ 个提升；恒等式并未假设素因子均匀分布在这些提升上。

**PROVED（仅给阶会失去哪一位）**　在已点名的 $\mathbf F_{163}$ 中，$\rho=77=9^3\bmod163$ 满足 $\rho^3=133,\ \rho^9=58,\ \rho^{27}=1$。两组合成坐标 $(\rho,\rho^7)$、$(\rho,\rho^{23})$ 的两个阶都等于 27，因为 $7,23$ 均与 27 互素。然而 $7^2+2=3\cdot17$，$23^2+2=9\cdot59$，它们落入不同的准确深度。固定原生坐标时，究竟哪一个 $h$ 能计入，须由 $25^L=(9^L)^h\bmod q^e$ 决定。这也是 (3a) 保留原生同余的原因。

### 2.1 与 R04、R05 的首次出现定义对接

**PROVED**　取 $t^2=-2,\ \mathcal O=\mathbb Z[t],\ \pi_\epsilon=1+\epsilon t$，$(1+t)^s=A+C t$。递推 $(A,C)\mapsto(A-2C,A+C)$ 及 norm 给出 $A^2+2C^2=3^s$。从 $s=1$ 的 $(1,1)$ 起，两系数模 3 相等且非零。取分支 $\epsilon=\pm1$，两行 $(u_i,v_i)$ 分别为 $(A,\epsilon C)$、$(-2\epsilon C,A)$，行列式为 $3^s$。两个标签 $h_i=-u_i/v_i\bmod N_s$ 满足

$$
 h_i^2+2\equiv i3^s\bmod N_s
$$

因为 $u_i^2+2v_i^2=i3^s$ 且 $v_i^2=1\bmod3$。两个标签在模 $3^s$ 下相等（行列式），分支由 $1+\epsilon h_i=0\bmod3$ 决定。两分支的这四项恰给 (3)。

为验证整数及其重数，令 $\chi(a+bt)=9^a25^b$，$g=\Lambda_s\pi_\epsilon^s$，$U=\chi(g),V=\chi(tg)$。附件四角的祖格、两父格、子格为 $g\mathcal O,\ g(1\pm t)\mathcal O,\ 3g\mathcal O$。一个格的整数 $D^*$ 是其两基值的既约分子减分母的绝对值之 gcd，再剔除 $2,3,5$。对 $q>5$，$q^e\mid D^*$ 当且仅当全格字符模 $q^e$ 为 1。父格在祖格与其三倍之间，子格也在任一父格与其三倍之间。若一个格已模 $q$ 消去，缩到这种子格后其最小赋值保持，因为 $v_q(z^3-1)=v_q(z-1)$ 对 $z=1\bmod q$ 成立（另一个因子为 $3\bmod q$）。两父格之和为祖格，因为理想 $(1+t,1-t)$ 含 $2$ 和 $3$。

把子格、祖格和两父格的整数分别写作 $D_c,D_a,D_+,D_-$。四角商 $D_cD_a/(D_+D_-)$ 只在子格已消去、两父格均未模 $q$ 消去时有新赋值。确实若只消去一个父格，其赋值与子格相消；若消去两个，祖格也已消去，四项赋值相同。子格模 $q^e$ 消去等价于 $U^3=V^3=1\bmod q^e$。父格的两组基值为 $(UV,U^{-2}V)$ 和 $(U/V,U^2V)$。若两者 $U,V$ 模 $q$ 均非平凡，则两三次根相等或互逆，必消去一个父格。若两者模 $q$ 都为 1，则两父格都消去。故新赋值达 $e$ 的充要条件为 $U,V$ 中一项模 $q^e$ 为 1，另一项模 $q^e$ 为三次根且模 $q$ 非平凡；用到三次根在 $1\bmod q$ 上方的提升唯一。

写 $x=9^{\Lambda_s},y=25^{\Lambda_s}$。若 $q^e\mid E_{s,h_i}$，则 $x$ 阶为 $N_s$，$y=x^{h_i}\bmod q^e$，故 $x^{u_i}y^{v_i}=1$；另一行的指数 $u_{3-i}+v_{3-i}h_i$ 等于 $\pm3^s/v_i\bmod N_s$，正好给非平凡三次根。反向，由两行逆变换

$$
 x^{3^s}=U^A V^{-\epsilon C},\qquad y^{3^s}=U^{2\epsilon C}V^A
$$

可知这两项模 $q^e$ 都为三次根，模 $q$ 都非平凡，因非平凡项的指数为 3 的单位。因此 $q^e\mid\Phi_H(9)$，且 $x,y$ 都为 $N_s$ 次单位根。在等于 1 的那一行中对 $v_i$ 模 $N_s$ 取逆即得 $y=x^{h_i}\bmod q^e$。所以上述四角商对 $\epsilon=+1,-1$ 分别是 $C^*_{k,k-s}$、$C^*_{k-s,k}$，且

$$
                 C_{k,s}=C^*_{k,k-s}C^*_{k-s,k}.                       \tag{5}
$$

这重新证明了所用的 R05 原生部分。对实际 (10c) 素数，直接取 (3) 的原生超集即可；无须先判断带符号平方根分量或知道各因子的分解。

## 3. 一个多项式同时承担全部准确深度的重数

**PROVED**　固定 $1\le d<k$，按 §1 取 $M,L,B$。以完整的低 $d+1$ 位读数 $h\in\mathcal H_d$ 为坐标，取任意非负实向量 $\alpha=(\alpha_h)$，$\sum_h\alpha_h^2=1$，置

$$
    m_h=\left\lceil128\sqrt{M/3}\,\alpha_h\right\rceil,\qquad
    P(X,Y)=\sum_{\substack{u,v\ge0\\2u+3v\le156M}}c_{uv}X^uY^v .
$$

$\alpha_h=0$ 给 $m_h=0$。写 $\partial^{[i,j]}$ 为 Hasse derivative，即单项式 $X^uY^v$ 映为 $\binom ui\binom vj X^{u-i}Y^{v-j}$，越界项为零。对每个 $h\in\mathcal H_d$，以及所有 $i,j\ge0,\ i+j<m_h$，要求

$$
 \sum_{2u+3v\le156M} c_{uv}\binom ui\binom vj Z^{u+hv}
                         \equiv0\pmod{\Phi_M(Z)}.                       \tag{6}
$$

左边是 $\partial^{[i,j]}P(Z,Z^h)$ 乘以 $Z^{i+hj}$。这个因子在单位根处可逆。使用同一个模 $M$；若实际标签只指定了前 $s+1$ 位，(3a) 列出所有可能的更高位。式 (6) 在原生整数点 $(9^L,25^L)$ 使用，不把一个低位标签当作唯一的提升。

令 $V_0$ 为 $u,v\ge0,\ 2u+3v\le156M$ 中的整点数。该实三角形中的任何一点向下取整，两坐标落在一个合格的整点上。以这些整点为左下角的单位方格覆盖整个三角形，故 $V_0\ge(156M)^2/12=2028M^2$。同时每个支撑点有 $u+v\le78M=B$。除以首一多项式 $\Phi_M$ 后取余式的全部系数，给整数齐次线性系统。$Z^M=1\bmod\Phi_M$；先把指数化到 $0,\ldots,M-1$，若在 $2M/3+r$ 则替换为 $-Z^{M/3+r}-Z^r$（$0\le r<M/3$）。故每个矩阵元素绝对值至多 $U_0=\min(2^B,B^{2n_d})$。第一界由 $\binom ui\binom vj\le2^{u+v}$；第二界由 $\binom ui\binom vj\le B^{i+j}$ 且 $i+j<m_h\le\lceil128\sqrt{3^d}\rceil\le2 n_d$。保留可能冗余及全零的方程，行数是

$$
 R=\frac{2M}{3}\sum_{h\in\mathcal H_d}\binom{m_h+1}{2}.               \tag{7}
$$

由 §2 的提升数目，
$|\mathcal H_d|=\sum_{s=1}^d4M/3^{s+1}=(2M/3)(1-3^{-d})<2M/3$。
置 $z_h=128\sqrt{M/3}\,\alpha_h$，有 $m_h\le z_h+1$、
$\sum_h z_h^2=128^2 M/3$ 及 $\sum_h z_h\le128(M/3)\sqrt2$，后一界用 $\sum_h\alpha_h\le\sqrt{|\mathcal H_d|}$。把 $(z_h+1)(z_h+2)/2$ 代入 (7)，得到

$$
 R\le\frac19 M^2(128^2+3\cdot128\sqrt2+4)
   =\frac49 M^2\left(64^2+\frac{3\cdot64}{\sqrt2}+1\right)
   <\frac{4\cdot4241}9M^2 .
$$

上述内积界由 $\sum(x_i-ty_i)^2\ge0$ 的判别式即得。用 $3/\sqrt2<9/4$、
$V_0\ge2028M^2$ 及 $17\cdot4\cdot4241<16\cdot9\cdot2028$，有 $17R<16V_0$。条件数随每个重数的平方增长；整个系统的规模因此由 $\sum_h\alpha_h^2$ 控制。每个准确深度的归一化系数将在归并 $M/N_s$ 个提升时恢复。

**PROVED（系数高度）**　置 $K_*=2V_0U_0,\ W=K_*^{16}$。取 $\{0,\ldots,W\}^{V_0}$ 的全部整数向量。每一行的像落在绝对值至多 $V_0U_0W$ 的整数区间中，总像数至多 $(K_*W+1)^R$。有

$$
 (W+1)^{17/16}>W^{17/16}(1+1/W)=K_*^{17}+K_*>K_*W+1.
$$

故输入数 $(W+1)^{V_0}$ 严格大于可能的像数。两个同像向量之差给非零整数 $P$，满足 (6) 且

$$
                   \|P\|_1:=\sum|c_{uv}|\le V_0W\le2^{2(F_d-1)}.           \tag{8}
$$

末步用 $V_0\le(B+1)^2\le4^B$（$B+1\le2^B$ 可逐次归纳），于是 $K_*\le2^{4B}$，给 $\|P\|_1\le2^{66B}$。另有 $V_0\le2^{2\beta}, U_0\le2^{2\beta n_d}$，代入 $V_0(2V_0U_0)^{16}$ 给指数 $16+34\beta+32\beta n_d$。这两个上界的较小者至多为 $2(F_d-1)$。这是存在一个有界高度解的证明；任意选择整数核的基向量时，不能把 (8) 自动赋给所选向量。若需定义一个确定的解，可按字典序枚举输入，输出首对同像向量之差。输入为给定整数重数及 (6) 的矩阵，至多访问 $(W+1)^{V_0}$ 个向量，每个至多 $RV_0$ 次整数乘加，至多存 $(K_*W+1)^R$ 个不同的像及其首个原像。正文的数值常数直接来自计数，无需在真实大 $M$ 上运行该枚举或分解 (3)。

## 4. 同一个整数的逐素数幂整除

**PROVED**　固定 $h\in\mathcal H_d$ 满足 $m=m_h\ge1$，以及 $q^e\Vert E_h^{(M)}$。由 (3a) 及 §2 的唯一性，有 $h=b_q\bmod M$；模 $q^e$ 的原生同余亦可直接从 $E_h^{(M)}$ 读出。$x=9^L$ 模 $q^e$ 是 $M$ 次单位根，模 $q$ 阶恰为 $M$。按 §2 的逐位提升法（将 $H$ 换成 $M$），取到模 $q^{e m}$ 的根 $\rho$，使

$$
 \rho^M=1\bmod q^{e m},\qquad
 9^L=\rho\bmod q^e,\qquad 25^L=\rho^h\bmod q^e.                     \tag{9}
$$

最后一式用 (4)。此处只要求 $9^L,25^L$ 与提升的根坐标模 $q^e$ 相同；更高模数上的精确单位根是 $\rho$。$\rho^{M/3}-1$ 模 $q$ 可逆，由分解 $Z^M-1=(Z^{M/3}-1)\Phi_M(Z)$ 有
$\Phi_M(\rho)=0\bmod q^{e m}$。代入 (6)，再除去单位 $\rho^{i+hj}$，可知全部总阶 $i+j<m$ 的 Hasse derivatives 都在 $(\rho,\rho^h)$ 模 $q^{e m}$ 为零。

以该点为中心对每个单项式使用两次二项式展开，即在 $\mathbb Z/q^{e m}\mathbb Z$ 中有

$$
 P(9^L,25^L)=
 \sum_{i,j\ge0}\partial^{[i,j]}P(\rho,\rho^h)
       (9^L-\rho)^i(25^L-\rho^h)^j .
$$

这里使用整数二项式系数，$q\le m$ 时也无须在模 $q$ 下除以阶乘。低阶系数全零。对 $i+j\ge m$，两个位移都被 $q^e$ 整除，给出 $q^{e(i+j)}$，至少达到 $q^{e m}$。因此 $q^{e m}\mid P(9^L,25^L)$。由 §2 的互素性，得到

$$
             \prod_{h\in\mathcal H_d}(E_h^{(M)})^{m_h}\ \mid\ P(9^L,25^L).         \tag{10}
$$

在 (10) 中，每个 $q$ 的指数是 $m_h v_q(E_h^{(M)})$，这里 $v_q(E_h^{(M)})$ 可以大于 1。所有 $q$ 使用同一个 $P$ 和同一对原生整数，但 $\rho,h$ 可以随 $q$ 而变。将 $9,25$ 换成只报告了乘法阶的抽象单位，以上局部展开仍可能成立；原生整数的非零性和绝对值界还需要下一节。

## 5. 整数求值的非零性与平方和的导出

**PROVED**　对任意不同的支撑坐标，$\theta=3^u5^v$ 彼此不同（分别比较 3 和 5 的指数）。若 $\theta>\theta'$，抵消公因子后，或者较小项成为 1、比值至少为 3，或者余下 $3^i,5^j$，其中 $1\le i,j\le B$。因而

$$
 \theta/\theta'\ge1+1/\Delta_B,\qquad 1\le\Delta_B\le3^B.
$$

上界因 $\min(3^i,5^j)\le3^B$，分母为非零整数，取整后仍不超过 $3^B$。非零 $P$ 的单项式在原生点的绝对基值是 $\theta^{2L}$。若只有一项则非零；否则取最大和次大的 $\theta_1,\theta_2$。由二项式展开 $(1+1/\Delta_B)^{\Delta_B}\ge2$，当 $L\ge F_d\Delta_B$ 时有

$$
 \left(\frac{\theta_1}{\theta_2}\right)^{2L}\ge2^{2F_d}>2^{2(F_d-1)}\ge\|P\|_1 .
$$

首项的非零整数系数绝对值至少为 1，其绝对值严格超过其余项的绝对值之和。这样证明的是取到的有界系数多项式在指定整数点的非零性；仅有非零多项式这一事实不足以推出它。例如 $Y-3X+2$ 在 $(9,25)$ 处为零。

另一方面，$25<27$，故 $9^{Lu}25^{Lv}\le3^{(2u+3v)L}\le3^{156ML}$。由于 $L\ge F_d$，有

$$
       1\le|P(9^L,25^L)|\le 2^{2(F_d-1)}3^{156ML}
                   <3^{(156M+2)L}\le 3^{160ML}.                     \tag{11}
$$

这里给系数留下了 $4ML$ 的对数余量。合并 (10)、(11)，取以 3 为底的对数，利用 $m_h\ge128\alpha_h\sqrt{M/3}$ 及 $H=ML$，得

$$
 \sum_{h\in\mathcal H_d}\alpha_h W_h
    \le \frac{\log_3|P(9^L,25^L)|}{128H}
    <\frac{160ML}{128H}=\frac54 .
$$

若 $W$ 非零，取 $\alpha=W/\|W\|_2$ 即得 (1b)；零向量直接成立。选择 $\alpha$ 可以依赖待估整数，上述存在证明对每个 $\alpha$ 都成立。对每个准确低标签 $h_0$，由 (3a) 及 $H=ML$ 得

$$
 X_{s,h_0}=\frac{1}{\sqrt{M/N_s}}\!
           \sum_{h\equiv h_0\bmod N_s} W_h .
$$

求和限于 $0\le h<M$。此式恰有 $M/N_s$ 项，故 $X_{s,h_0}^2\le\sum_{h\equiv h_0}W_h^2$。所有这些提升集合互不相交，得到 (1a)。再用 $X_s=\sum_{h_0}X_{s,h_0}$、$X_s^2\le4\sum_{h_0}X_{s,h_0}^2$，即得 (1) 的强界。相同内积不等式给出任意标签集合或深度集合的结论，空集同样成立。特别地，(1b) 还允许在同一 $s$ 内只取少数指定高位；每个素因子必须满足相应原生 gcd。

**PROVED（直接的整数乘积）**　对非空 $I\subseteq\{1,\ldots,d\}$，设 $n=|I|$。若只求这些深度的质量，可事先在第 $s\in I$ 深度的每个完整标签取 $\alpha_h=\sqrt{N_s/(4nM)}$，其余取零。每深度的 $4M/N_s$ 项恰贡献 $1/n$ 的平方范数。因此 (10)、(11) 给出一个无需预知任何素因子的选择：

$$
 \prod_{s\in I} C_{k,s}^{\,\lceil64\sqrt{3^s/n}\rceil}
      \ \mid\ P(9^L,25^L),\qquad 1\le |P(9^L,25^L)|<3^{160H}.         \tag{11a}
$$

这是同一平方和证明在均匀分配给 $n$ 个准确深度时的整数形式。单个深度得消失重数约 $64\sqrt{3^s}$；同时选 $n$ 个深度时，每项的重数除以 $\sqrt n$ 后向上取整，因此总代价只增长为 $\sqrt n$。无需从一个 conductor 的高度界推断多个 conductor 同时独立达到该界。

**PROVED（不依赖数值证书的范围）**　$66B+1=5148M+1<3^8M$。对 $d\ge1$，$2M\ge2(d+1)+8$，可从 $d=1$ 起归纳。若 $k\ge80M$，则
$k-(d+1)\ge B+8+(d+1)$，从而 $L\ge3^B\,3^8M\ge(66B+1)\Delta_B\ge F_d\Delta_B$。这给出 §1 的简单充分条件。R04 §7.1 的单一 conductor 高度下界允许单深度按常数付费；本文对不同准确深度使用不同重数，由 (7) 联合分配条件数，所得节省发生在深度之和。

## 6. 冻结的 $d_k$ 与有效起点

**PROVED**　按 R04 §7.2 的定义，取自然对数

$$
 \begin{split}
 S(k)&=1+\ln(\max(k,18)/18),\quad T(k)=1+\ln S(k),\quad U(k)=1+\ln T(k),\\
 b_1(k)&=3^9 S(k)T(k)^2U(k),\qquad
 d_k=\min(k,\lceil2\log_3 b_1(k)\rceil),\qquad d=\min(k-1,d_k).
 \end{split}                                                          \tag{12}
$$

函数 $S,T,U,b_1$ 单调不减。主窗口的起点由两对有理近似认证，首段短前缀另用一对。即使 $B$ 达到 $10^{18}$ 量级，这些证书仍只需有理数运算。

### 6.1 用有理区间分离 $3^i$ 和 $5^j$

**PROVED**　若正整数 $u,v$ 互素且 $v>B$，并有 $|u\ln3-v\ln5|<\eta,\ B\eta<1/2$，则对 $1\le i,j\le B$，$iv-ju\ne0$，因为否则 $v\mid j$。于是

$$
 v|i\ln3-j\ln5|
 \ge |iv-ju|\ln3-j|u\ln3-v\ln5|>1/2 .
$$

这里 $\ln3>1$；例如 $e=\sum1/n!<3$，可用 $1/n!\le2^{1-n}$（$n\ge2$，从 3 起严格）。较大幂和较小幂的比值为 $\exp(|i\ln3-j\ln5|)>1+1/(2v)$，故 $\Delta_B\le2v$，取上整不影响此整数上界。

**FINITE COMPUTATION**　下表两行用各 144 项的有理和认证。$B_*=78\cdot3^D$，每行均有 $\gcd(u,v)=1$、$v>B_*$、$B_*\eta<1/2$；最后两列表示 $2v<3^g,\ F_d<3^t$（对 $d+1\le D$）。第一行可取 $\beta\le46,n_d\le64\cdot3^{12}$，第二行取 $\beta\le62,n_d\le64\cdot3^{17}$；$17+34\beta+16\beta n_d$ 的相应上界为 $25032998445,8198850670669$。§9 的 `separation_certificate` 给出全部整数比较。

| $D$ | $u$ | $v$ | $\eta$ | $g$ | $t$ |
|---:|---:|---:|---:|---:|---:|
| 25 | 265823332237880 | 181452653224483 | $6/10^{15}$ | 31 | 22 |
| 35 | 13071407583168838018 | 8922623786922130851 | $1/10^{19}$ | 41 | 28 |

**PROVED（区间证书的误差）**　对 $a=3,5$ 令 $r=(a-1)/(a+1)$。由 $\ln a=\int_0^r 2/(1-x^2)\,dx$，将有限几何级数与余项分别积分，得

$$
 \ell_a=2\sum_{j=0}^{143}\frac{r^{2j+1}}{2j+1},\qquad
 0<\ln a-\ell_a\le\frac{2r^{289}}{289(1-r^2)} .
$$

用 $\ell_3$ 和 $\ln5$ 的上端点给差的下界，反向给上界。表中的检验是严格有理比较。若 $M\le3^D,\ k\ge D+g+t$，有 $L\ge3^{k-D}\ge3^{g+t}>F_d\Delta_B$。

### 6.2 三段覆盖

**PROVED**　当 $k\le103$ 时，$S<3$，因为 $103/18<7<e^2$（指数级数前五项和为 7，余项为正）。$T<21/10$，因为 $e^{11/10}>3$（前六项已超过 3），$U<2$ 因 $e>21/10$。所以 $ST^2U<3(21/10)^2\cdot2<27$，$b_1<3^{12}$，$d\le24,\ M\le3^{25}$。第一行证书覆盖 $78\le k\le103$，其中 $78=25+31+22$。

若 $104\le k\le3^{40}$，则 $S<60$，由 $\ln3<3/2$、$\ln18>1$；$T<6$、$U<3$，由 $e^5>60,\ e^2>6$。前者用指数级数前五项即可，$\ln3<3/2$ 也由 $e^{3/2}>3$。故 $ST^2U<60\cdot36\cdot3=6480<3^8$，$b_1<3^{17}$，$d\le34,\ M\le3^{35}$。第二行证书覆盖该段，$104=35+41+28$。

若 $k\ge3^{40}$，由上取整 $M\le9b_1(k)^2$，故 $80M\le720 b_1(k)^2$。在左端点 $720 b_1^2<720\cdot3^{34}<3^{40}$。把 $k$ 临时看成实数，这一段上 $S>8$（$\ln3>1,\ln18<4$），并有

$$
 \frac{d\ln(b_1^2)}{d\ln k}
       =2\left(\frac1S+\frac2{ST}+\frac1{STU}\right)\le\frac8S<1 .
$$

于是 $720 b_1(k)^2/k$ 递减，始终 $k\ge80M$，可用 §5 的简单充分条件。这一验证对任意大整数 $k$ 有效，未用未定阈值的渐近估计。

### 6.3 $2\le k<78$ 的同一截面

**PROVED**　这里先给出不依赖插值的逐深度上界，再在有限首段使用短前缀。对 §2.1 的一行 $(u,v)$，$E_{s,h_i}$ 整除正有理数 $(9^u25^v)^{\Lambda_s}$ 的既约分子减分母。因为任一 $q^e\mid E_{s,h_i}$ 都有 $x^{u}y^{v}=1\bmod q^e$，而分母在 $q>5$ 处可逆。差非零，由 3、5 的素因子指数以及 $u,v$ 不同时为零。对 $3^u5^v$ 记 $h(u,v)$ 为既约分子、分母较大者的 $\log_3$。都为正整数，故

$$
     \log_3 E_{s,h_i}\le2\Lambda_s h(u_i,v_i).
$$

令 $a_0=|A|,c_0=|C|,\gamma=\log_3 5<22/15$（$5^{15}<3^{22}$）。两指数同号时 $h=|u|+\gamma|v|$，异号时 $h=\max(|u|,\gamma|v|)$。将两分支四行相加，得到

$$
 (1+\gamma)a_0+(2+\gamma)c_0+
       \max(a_0,\gamma c_0)+\max(2c_0,\gamma a_0).
$$

展开两个最大值，系数逐项用 $\gamma\le22/15$ 控制；四组 $15$ 倍的系数 $(D,E)$ 为
$(52,82),(74,52),(37,104),(59,74)$。其 $D^2+E^2/2$ 分别为 $6066,6828,6777,6219$。由
$(D a_0+E c_0)^2\le(D^2+E^2/2)(a_0^2+2c_0^2)$ 和 $a_0^2+2c_0^2=3^s$，得到不依赖 $k$ 的单项界

$$
       X_s\le\frac{2\sqrt{6828}}{45}.
$$

准确地保留每个 $s$ 的两行长度，令

$$
 Z_s=37a_0+52c_0+\max(15a_0,22c_0)+\max(30c_0,22a_0),\qquad
 D_j=\sum_{s=1}^j\frac{4Z_s^2}{2025\cdot3^s},\quad D_0=0.
$$

上面的四行之和至多为 $Z_s/15$，所以 $D_j-D_i$ 是深度 $i<s\le j$ 的平方和上界（如实际 $d<j$ 则只计存在的深度）。

**FINITE COMPUTATION**　为在首段使用 $d=5$ 的前缀，沿用 §6.1 的有理区间，取 $u=140803,v=96113,\eta=4/10^6$。直接检验 $|\!u\ln3-v\ln5\!|<\eta,\ \gcd(u,v)=1,\ B=56862<v,\ B\eta<1/2$，$F_5=256049$，$2vF_5<3^{23}$。故这一前缀从 $k=29$ 起可用。§9 的 small_layer_bridge 用 24 次 $(A,C)$ 递推及有理加法给出下表；$d=2$ 的前缀证书在 §8 单列。

| $k$ | 所需最大几何深度 $j$ | 已受联合界控制的前缀 $i$ | 此截面平方和的有理上界 |
|---|---:|---:|---:|
| $2,\ldots,20$ | 19 | 0 | $D_{19}<243$ |
| $21,\ldots,28$ | 21 | 2 | $25/4+D_{21}-D_2<249$ |
| $29,\ldots,77$ | 24 | 5 | $25/4+D_{24}-D_5<249$ |

**PROVED**　第一行由 $d\le k-1$。第二行 $S<3/2$，因 $28/18<1+1/2+1/8<e^{1/2}$，故 $T,U<3/2$。于是 $(ST^2U)^2<(3/2)^8<27$，给出 $d\le21$。第三行 $d\le24$ 已由 §6.2 证明。每个用到的前缀 $i$ 都小于 $k$，在 $d<i$ 时按非负性只取其子集。各行均小于 $16^2$，这就证明了 (1) 的首段。表内每项只估一个固定 $k$ 的深度和。

## 7. 对实际 (10c) 补集的读法

**PROVED（累计深度的中间部分）**　为逐项对照 R04 §7.2，在固定 $k\ge78$ 取

$$
 A^{\rm mid}_{k,j}
   =\frac{3^{j/2}}H\!
      \sum_{\substack{p\in\mathcal E_k\\1\le r_p\le d,\ r_p\ge j}}\log_3p,
        \qquad 0\le j\le d_k .
$$

每个准确深度 $s$ 的素数参与 $j=0,\ldots,s$。其累计权重至多为准确权重的 $1/(1-3^{-1/2})$ 倍。于是

$$
 \sum_{j=0}^{d_k} A^{\rm mid}_{k,j}
 \le \frac{5\sqrt d}{2(1-3^{-1/2})}
 \le \frac{5\sqrt{19T(k)}}{2(1-3^{-1/2})}
 \le \frac{10\sqrt{19}}{1-3^{-1/2}}\,
          \frac{T(k)}{[1+\ln U(k)]^2}.                               \tag{13}
$$

第二步取 $\ln S=T-1,\ \ln T\le T-1,\ \ln U\le T-1,\ \ln3>1$，则 $d\le19+8(T-1)\le19T$。末步用 $1+\ln U\le1+\ln T$，再令 $x=\ln T\ge0$。$(1+x)^2e^{-x/2}$ 在 $x=3$ 取最大值 $16e^{-3/2}<4$，导数符号为 $3-x$，且 $e^{3/2}>4$（前四项和已超过 4）。这证明 $[1+\ln U]^2\le4\sqrt T$。式 (13) 给出 R04 式 (12) 右端的函数形式，$\epsilon=1$，左端限于所注册的准确中间深度。这里没有跨 $k$ 求和。

**PROVED（选取部分高位）**　在任一满足 (1b) 条件的窗口，给每个 $s$ 选若干完整标签 $T_s\subseteq\{h\in\mathcal H_d:v_3(h^2+2)=s\}$。置 $\eta_s=|T_s|/(4M/N_s)$，可取空集，也可由实际余因子信息选择。则

$$
 \sum_{s=1}^d\frac{3^{s/2}}H
  \sum_{\substack{p\in\mathcal E_k,\ r_p=s\\b_p\bmod M\in T_s}}\log_3p
       \le\frac52\sqrt{\sum_{s=1}^d\eta_s}.
$$

事实上每个选中的 $h$ 在左边的贡献至多为 $\sqrt{N_s/M}\,W_h$，这组系数的平方和为 $\sum_s |T_s|N_s/M=4\sum_s\eta_s$。对 (1b) 使用内积不等式即得。只知道总阶或余因子形状时，不能据此断定某个 $T_s$ 包含所有实际标签。

**PROVED（保留实际余因子时的计数形式）**　对每个实际可能的奇整数 $a\ge1$，取 $P^+(1)=1$，置

$$
 z_0=\max\!\left(3,P^+(a),1+\left\lfloor\frac{X-1}{2Ha}\right\rfloor\right),\quad
 z_1=\max\!\left(z_0,1+\left\lfloor
 \frac{Hw(k)w(a)}{100J(a)}(1+\ln z_0)^2\right\rfloor\right).
$$

合格素数必有 $Q\ge z_0$；将此下界代入 (2) 的严格不等式，得到整数界 $Q\ge z_1$。设 $n_{s,a}$ 只计 $\mathcal E_k$ 中 $r_p=s,\ m/P^+(m)=a$ 的实际不同素数，则

$$
 \sum_{s=1}^d
 \left(\frac{3^{s/2}}H\sum_a n_{s,a}\log_3(1+2Ha z_1)\right)^2
 \le\sum_{s=1}^dY_s^2\le\sum_{s=1}^dX_s^2 .
$$

每个 $k$ 上只有有限个非零项，因它们均来自 (3) 的有限正整数。即使给定 $a,Q$ 通过了这个显式下界，仍需原生共同整除、素性以及全部冻结准入和删除才能对 $n_{s,a}$ 加一。

**UNRESOLVED（范围）**　本文估计的是同一 $k$ 上的准确 $1\le r_p\le\min(k-1,d_k)$。R04 的未截断累计量还含其他深度。整层的实际因子分布、所需的一般 round-mass 预算和 covering 问题都未在本稿结清。也未证 (1) 的常数或起点最优。

## 8. 有限核验、输入和审查边界

**FINITE COMPUTATION**　§9 程序只用 Python 标准库。小矩阵核验以 $(u,v)$ 为列，按总次数递增，在明示方框内用整数消元求第一组列关系。消元保存该列关于原列的表示，按公因子约简。得到多项式后，另将每个 Hasse expression 在 $Z^M-1$ 下化成长度 $M$ 的系数表。它能被 $\Phi_M$ 整除，当且仅当三个长度 $M/3$ 的连续子表相等（把末段按 §3 的关系消去）。此步独立于消元的余式表示。方框与重数是小尺寸的核验输入；正文的无限断言由 §3 的加权三角形和 §5 的求值证明。

| $M$ | 这里实际施加的标签与重数 | 核验方框 $0\le u,v\le$ | 主元数 | 解的非零项数 | 系数绝对值之和 | 单独复核的 $(h,i,j)$ 数 |
|---:|---|---:|---:|---:|---:|---:|
| 9 | 深度 1 的全部四标签，重数 2 | 9 | 72 | 73 | 8241 | 12 |
| 27 | $7,16,25$ 重数 2，$23$ 重数 3 | 18 | 270 | 89 | 249874956 | 15 |
| 27 | 全部 12 个准确深度 1 标签取重数 1，全部 4 个准确深度 2 标签取重数 2 | 22 | 432 | 433 | 35521197436737553 | 24 |

**FINITE COMPUTATION（原生整数）**　对上表第二个多项式，同一原生公式取 $L=3^k/27$，只使用 R04、R05 已点名的两个输入。程序检验 $p=1+2H$、$9^H=1\bmod p$、$\gcd(9^{H/3}-1,p)=1$、$(H+1)^2>p$。这些检验也证素性，因为 $p$ 的每个素因子上 $9$ 的阶都为 $H$，该因子至少为 $H+1$。再核对给定离散对数、准确深度，以及 $P(9^L,25^L)\bmod p^{m_h}$。实际支撑的最大两个基值及系数范数给出的充分非零条件均为 $2L\ge28$。

| $p$ | $k$ | $b_p$ | 准确 $s$ | $h=b_p\bmod27$ | 此次验证的整除 |
|---:|---:|---:|---:|---:|---|
| 86093443 | 16 | 24212572 | 1 | 25 | $p^2\mid P(9^L,25^L)$ |
| 411782264189299 | 30 | 84686327651192 | 2 | 23 | $p^3\mid P(9^L,25^L)$ |

两者的实际 $m=(p-1)/(2H)=1$，都在冻结第一行被取走。表中是两个不同 $k$ 上分别求值。它们核对了原生整除，不构成严格补集中非空的例子。另对上表第三个多项式取 $k=4,\ L=3$，直接以整数算 $s=1,2$ 的全部八个 (3) 和两个方向的四角商，均为 1。对应 $P(9^3,25^3)$ 非零，绝对值有 439 bits。这一层的原生乘积检验是空因子的对照。

**FINITE COMPUTATION（非原生单位）**　取已点名的 $q=163$，在 $M=27$、上表第二个多项式的四个标签上，逐个取 $e=1,2,3$，把两个 lifted-root 坐标分别平移 $q^e(\delta_x,\delta_y)$，其中位移向量为 $(1,0),(0,1),(1,1),(2,-1)$。全部 48 项均有 $q^{em_h}$ 整除。另一项 Chinese remainder test 在 $163$、$487$ 上以不同标签构成同一对整数 $(x,y)$。逐个投影全部八个准确标量 gcd 到模 $163^4 487^6$，只有 $(s,h_0)=(1,7)$ 的 $163^2$ 和 $(2,23)$ 的 $487^2$ 非平凡；同一非零 $P(x,y)$ 被 $163^4 487^6$ 整除。再把第二个完整标签换成 $16$，此时两者均落在准确 $s=1,h_0=7$。原标量投影为 $163^2 487^2$，在模 27 标签 $7,16$ 的投影分别是 $163^2,487^2$，直接核对了 (3a)；新构造的非零整数求值被 $163^4 487^4$ 整除。此处的合成坐标只验证分配重数与标签互斥。

**FINITE COMPUTATION（标签与指数间隔）**　对 $M=3^D,\ 2\le D\le7$，逐一枚举 $0\le h<M$，对每个 $1\le s<D$ 均得到 $4M/3^{s+1}$ 个准确标签。以 $B=18,54$ 的全部 $324+2916$ 对纯幂为小检查，$\Delta_B$ 分别为 $13,47$。对正文参数的前两个实际窗口，再直接计算了下表。每行把 $3^i,5^i,\ 1\le i\le B$ 的 $2B$ 个整数排序，只比较相邻异底对。这一步有效，因为任意异底二元组之间必有一对相邻异底项，其较大与较小项之比至多为原二元组的比值。

| $d$ | $B$ | 最接近的 $(i,j)$（比值意义） | $\Delta_B$ | $F_d$ | 由 $L\ge F_d\Delta_B$ 得到的起点 $k$ |
|---:|---:|---|---:|---:|---:|
| 1 | 702 | $(230,157)$ | 1080 | 18117 | 18 |
| 2 | 2106 | $(1673,1142)$ | 3803 | 37289 | 21 |

**FINITE COMPUTATION（正文尺寸的行数）**　另对 $d=1,2,3$，只算 (7) 的行数，不建矩阵。每个 $d$ 取三类精确归一化权重：单个读数权重为 1、全部读数等权、读数 $h$ 的原始权重为 $h\bmod5$。用整数平方比较对重数向上取整，九项均有 $17R<16V_0$。逐行计数还核对了列数精确式 $V_0=2028M^2+78M+1$。此式可独立验证：写 $156M=6n$，先把偶数 $v$ 的 $u$ 选择数加到 $\sum_{\ell=0}^n(3\ell+1)$，再把奇数 $v$ 的选择数加到 $\sum_{\ell=1}^n(3\ell-1)$，总数为 $3n^2+3n+1$。

**FINITE COMPUTATION（重放方式）**　运行下方程序，或单独的同名脚本。默认无输入；可追加本轮附件 fibrekit 的本地路径，交叉核验两个点名素数的 inert 和 periods。输出为上述标签、区间证书、矩阵数据和整除检查，结尾为 PASS。最大消元方框含 $23^2=529$ 列，最大行数为 432；两次实际窗口间隔排序最多含 4212 个整数。另有两对主窗口对数证书和一对首段证书、一个小原生层和给定的素数幂模计算。含 fibrekit 的一次完整程序实测墙钟 22.431 秒，峰值常驻内存 35008 KiB。该时间仅指验证器。正文证明不要求构造真实大 $M$ 的矩阵。没有扩展素数池或重算 mixed $G_6$。

**FINITE COMPUTATION（输入身份）**　按附件原始字节计算 SHA-256。

| 附件 | SHA-256 |
|---|---|
| 本轮 assembled prompt | cf7249a763468aa480b0325a0f6bb5730dd6421f4ad87642969cb5df237814d0 |
| 01_PROBLEM_DOSSIER | d090ae70686b87d27ac9743966231dbce73dea2e06608d4f1e37f216e4933660 |
| A / frontier | 2ef4e864380a3039342a73c1327f6fc4c08488412b6a52c805cfba70634db3b9 |
| fibrekit | ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674 |
| W4-R04-S2 / 报告 | f2306986ae29a45b34ac79c440a33b1d1aa72fc4865461d2028b5381b459b3f6 |
| W4-R05-S2 / 报告 | 87a138555799f9054cf23f45f05fe2ffc436d39c19997ef220c37fd703386740 |
| W4-R05-S2 / 卡片 | 52312c8f3899efb8ebb98b252ac3e2f5dc5f84f9d8e1f0126c6b84a612467c51 |

**PROVED（依赖清单）**　使用附件给出的 ACP handoff 4548059e32dbbec29cc6bf597bea3591698a380c、Wave 3 integration b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 标识冻结版本。R04 §§2、2.1、7、7.2 用于定义 $\mathcal E_k,C^*,d_k$。R05 §§2–3 用于标定所问的整数，§2–§2.1 已从定义证明所用部分。§§3–7 的上界使用本稿内的线性代数计数、单位根提升、整数高度和初等分析。外部定理及 R04 争议质量界均无依赖。

**UNRESOLVED（仍缺的输入）**　要推进一般 D-ARITH，仍需本截面之外的有效实际 round-mass 输入，以及整个目标要求的有限窗口费用。本次独立复核和目标整合均未进行。所有计算都限于本槽；实际素数证据与抽象单位试验在上表中分别注明。

**计时口径**　平台 UTC 时钟从 2026-12-08 00:20:31 到 01:50:33 的两次实读相隔 90 分 2 秒。其间研究了单方向降阶、共同低位模数、整数插值、非零求值、准确重数和有限起点，并复核上述证书。平台可核实会话经过时间与可重放的计算结果，未提供独立的净数学推理计时。

## 9. 完整验证程序

以 Python 3.9 或以上运行。命令为 **python3 W4-R06-S1-verify.py**，或在末尾追加带引号的 fibrekit 附件路径。

```python
#!/usr/bin/env python3
"""W4-R06-S1: exact checks for the fixed-layer joint interpolation lemma."""
from math import comb, gcd, isqrt
from fractions import Fraction
from runpy import run_path
import sys


def column(M, orders, u, v):
    out = {}
    N = M//3
    for h, m in orders:
        e = (u+h*v) % M
        terms = [(e, 1)] if e < 2*N else [(e-N, -1), (e-2*N, -1)]
        for i in range(min(m-1, u)+1):
            for j in range(min(m-1-i, v)+1):
                a = comb(u, i)*comb(v, j)
                for r, sign in terms:
                    out[h, i, j, r] = sign*a
    return out


def difference(x, a, y, b):
    out = {t:a*c for t,c in x.items()}
    for t,c in y.items():
        out[t] = out.get(t, 0)-b*c
        if not out[t]:
            del out[t]
    return out


def primitive(row, coeff):
    g = 0
    for x in row.values():
        g = gcd(g, x)
        if g == 1:
            return row, coeff
    for x in coeff.values():
        g = gcd(g, x)
        if g == 1:
            return row, coeff
    return ({t:x//g for t,x in row.items()}, {t:x//g for t,x in coeff.items()})


def witness(M, orders, B):
    piv = {}
    for degree in range(2*B+1):
        for u in range(max(0,degree-B), min(B,degree)+1):
            v = degree-u
            row, coeff = column(M, orders, u, v), {(u,v):1}
            while row:
                t = min(row)
                if t not in piv:
                    piv[t] = (row, coeff)
                    break
                r, c = piv[t]
                a, b = r[t], row[t]
                g = gcd(a,b)
                a, b = a//g, b//g
                row = difference(row, a, r, b)
                coeff = difference(coeff, a, c, b)
                row, coeff = primitive(row, coeff)
            else:
                return dict(sorted(coeff.items())), len(piv)
    raise ValueError("no witness in this box")


def check_jets(poly, M, orders):
    """Independent test: a length-M residue array must have equal thirds."""
    n = M//3
    jets = 0
    for h, mult in orders:
        for i in range(mult):
            for j in range(mult-i):
                coeff = [0]*M
                for (a,b), c in poly.items():
                    if a >= i and b >= j:
                        coeff[(a+b*h) % M] += c*comb(a,i)*comb(b,j)
                assert coeff[:n] == coeff[n:2*n] == coeff[2*n:]
                jets += 1
    return jets


def modular_value(poly, x, y, M):
    return sum(c*pow(x,a,M)*pow(y,b,M) for (a,b),c in poly.items()) % M


def hensel_root(x, M, p, e):
    """Lift a simple residue root of Z^M-1 to p^e, one digit at a time."""
    z = x % p
    assert pow(z,M,p) == 1
    inverse = pow(M*pow(z,M-1,p), -1, p)
    mod = p
    for _ in range(1,e):
        error = (pow(z, M, mod*p) - 1) % (mod*p)
        digit = -(error//mod)*inverse % p
        z += mod*digit
        mod *= p
    assert pow(z,M,mod) == 1
    return z


def ceild(a,b):
    return (a+b-1)//b


def dominance(poly, L):
    heights = sorted((3**a * 5**b for a,b in poly), reverse=True)
    assert len(heights) == len(set(heights))
    if len(heights) == 1:
        return 0
    leading, second = heights[:2]
    block = ceild(second, leading-second)
    size = sum(abs(c) for c in poly.values())
    exponent = size.bit_length()
    assert 2*L >= block*exponent and 2**exponent > size
    return block*exponent


def controls(poly, reference):
    data = [(86093443,16,24212572,1,2),
            (411782264189299,30,84686327651192,2,3)]
    for p,k,d,s,mult in data:
        H, M = 3**k, 27
        L = H//M
        assert p == 1+2*H and p % 4 == 3
        assert pow(9,H,p) == 1 and gcd(pow(9,H//3,p)-1,p) == 1
        assert (H+1)**2 > p and pow(9,d,p) == 25 and d % 3 != 0
        if reference is not None:
            assert reference["periods"](p) == (H,H) and reference["is_inert"](p)
        assert (d*d+2) % 3**s == 0 and (d*d+2) % 3**(s+1) != 0
        h = d % M
        assert (h,mult) in [(7,2),(16,2),(25,2),(23,3)]
        mod = p**mult
        x,y = pow(9,L,mod), pow(25,L,mod)
        z = hensel_root(x,M,p,mult)
        assert (x-z) % p == (y-pow(z,h,mod)) % p == 0
        assert modular_value(poly,x,y,mod) == 0
        certificate = dominance(poly,L)
        print(f"native p={p}, k={k}, s={s}, h={h}, p^{mult} divides value, "
              f"dominance needs 2L>={certificate}, cofactor=1")


def lattice_gcd(u, v):
    # The two axes of (1+t)^u(1-t)^v Z[t], with t^2 = -2.
    a, b = 1, 0
    for sign, count in ((1, u), (-1, v)):
        for _ in range(count):
            a, b = a-2*sign*b, b+sign*a

    def difference(row, col):
        n = 9**max(row,0) * 25**max(col,0)
        d = 9**max(-row,0) * 25**max(-col,0)
        return abs(n-d)

    value = gcd(difference(a,b), difference(-2*b,a))
    for q in (2,3,5):
        while value % q == 0:
            value //= q
    return value


def native_layer(poly):
    # A single pre-named small layer, evaluated in full using integers.
    k, M = 4, 27
    H, L = 3**k, 3**k//M
    modulus = 1 + 9**(H//3) + 9**(2*H//3)
    exact = 1
    found = []
    for s,mult in ((1,1),(2,2)):
        N = 3**(s+1)
        level = H//N
        cells = [gcd(modulus, abs(25**level - 9**(h*level)))
                 for h in range(N) if (h*h+2) % (N//3) == 0
                 and (h*h+2) % N != 0]
        assert len(cells) == 4
        scalar = 1
        for cell in cells:
            assert gcd(scalar,cell) == 1
            scalar *= cell
        corners = []
        for u,v in ((k,k-s),(k-s,k)):
            top = lattice_gcd(u,v)*lattice_gcd(u-1,v-1)
            bot = lattice_gcd(u-1,v)*lattice_gcd(u,v-1)
            assert top % bot == 0
            corners.append(top//bot)
        assert scalar == corners[0]*corners[1] and gcd(exact,scalar) == 1
        exact *= scalar**mult
        found.append((s,scalar,tuple(corners)))
    x,y = 9**L,25**L
    value = sum(c*x**a*y**b for (a,b),c in poly.items())
    assert value != 0 and value % exact == 0
    print(f"native k=4: (s,C,corners)={found}, joint divisor={exact}, "
          f"nonzero integer value has {abs(value).bit_length()} bits")


def formal_prime_powers(poly, orders):
    # The prime is a named frozen control. The units below are synthetic.
    p,M = 163,27
    g = pow(9,3,p)
    assert pow(g,M,p) == 1 and pow(g,M//3,p) != 1
    total = 0
    for h,mult in orders:
        for e in (1,2,3):
            mod = p**(e*mult)
            z = hensel_root(g,M,p,e*mult)
            for dx,dy in ((1,0),(0,1),(1,1),(2,-1)):
                x,y = z+p**e*dx, pow(z,h,mod)+p**e*dy
                assert modular_value(poly,x,y,mod) == 0
                total += 1
    print(f"formal q^e -> q^(e*m) Taylor checks: {total}")


def crt_control(poly):
    # The two choices put r either at another depth or at another upper lift.
    q,r,M = 163,487,27
    assert all(p % i for p in (q,r) for i in range(2,isqrt(p)+1))
    for other_h,other_mult in ((23,3),(16,2)):
        first, second = q**4, r**(2*other_mult)
        records = [(q,first,7,3,4), (r,second,other_h,9,2*other_mult)]
        points = []
        for prime,mod,h,exponent,digits in records:
            g = pow(9,exponent,prime)
            assert pow(g,M,prime) == 1 and pow(g,M//3,prime) != 1
            z = hensel_root(g,M,prime,digits)
            points.append(((z+prime**2)%mod, (pow(z,h,mod)+2*prime**2)%mod))

        def combine(a,b):
            return a+first*((b-a)*pow(first,-1,second) % second)

        x,y = (combine(points[0][j],points[1][j]) for j in range(2))
        modulus = first*second
        scalar = 1+pow(x,9,modulus)+pow(x,18,modulus)
        raw = {h:gcd(modulus,scalar,y-pow(x,h,modulus)) for h in range(M)}
        hits = {}
        for s in (1,2):
            N = 3**(s+1)
            for h in range(N):
                if (h*h+2) % (N//3) == 0 and (h*h+2) % N != 0:
                    level = M//N
                    projected = gcd(modulus,scalar,
                                    pow(y,level,modulus)-pow(x,h*level,modulus))
                    product = 1
                    for high_h in range(h,M,N):
                        product *= raw[high_h]
                    assert projected == product
                    if projected > 1:
                        hits[s,h] = projected
        wanted = {(1,7):q**2,(2,23):r**2} if other_h == 23 else {(1,7):q**2*r**2}
        assert hits == wanted
        assert {h:t for h,t in raw.items() if t > 1} == {7:q**2,other_h:r**2}
        assert modular_value(poly,x,y,modulus) == 0
        value = sum(c*x**a*y**b for (a,b),c in poly.items())
        assert value and value % modulus == 0
        print(f"formal CRT h=(7,{other_h}): {hits}, upper splits agree, "
              f"same nonzero value divisible by 163^4*487^{2*other_mult}")


def log_interval(a, terms=144):
    # ln(a) = 2 atanh((a-1)/(a+1)); geometric bound on the positive tail.
    r = Fraction(a-1,a+1)
    acc, power = Fraction(0), r
    for i in range(terms):
        acc += 2*power/(2*i+1)
        power *= r*r
    return acc, acc+2*power/((2*terms+1)*(1-r*r))


def separation_certificate():
    # Each record proves Delta_B <= 2V for all B up to its specified cap.
    records = [
        (25, 265823332237880, 181452653224483, Fraction(6,10**15), 31,22),
        (35, 13071407583168838018, 8922623786922130851, Fraction(1,10**19), 41,28),
    ]
    l3,h3 = log_interval(3)
    l5,h5 = log_interval(5)
    for D,U,V,error,gap_power,height_power in records:
        B = 78*3**D
        lo, hi = U*l3-V*h5, U*h3-V*l5
        assert -error < lo <= hi < error and l3 > 1
        assert V > B and gcd(U,V) == 1 and B*error < Fraction(1,2)
        beta = B.bit_length()
        jet = 64*3**((D-1)//2)
        F = 1+min(66*B,16+34*beta+16*beta*jet)
        assert 2*V < 3**gap_power and F < 3**height_power
        print(f"log certificate: 144 terms; Bmax={B}, "
              f"|U*ln3-V*ln5|<{error}, layer cutoff={D+gap_power+height_power}")
    assert 17*4*4241 < 9*16*2028
    assert 156**2 == 12*2028 and 5**15 < 3**22
    assert 4*24*6828 < 18**2 * 9 * 225


def small_gaps():
    for degree, expected in ((18,(13,3,2)),(54,(47,41,28))):
        best, i, j = max((Fraction(min(3**i,5**j),abs(3**i-5**j)),i,j)
                         for i in range(1,degree+1) for j in range(1,degree+1))
        rounding = ceild(best.numerator, best.denominator)
        assert (rounding,i,j) == expected
        print(f"exact monomial gap B={degree}, maximizing (i,j)=({i},{j}), "
              f"integer bound={rounding}, (66B+1)*gap={rounding*(66*degree+1)}")


def fixed_window_gaps():
    # The closest pair of different colours are neighbours in the merged list.
    for d,expected in ((1,(230,157,1080,18117,18)),(2,(1673,1142,3803,37289,21))):
        B = 78*3**(d+1)
        powers = []
        for base in (3,5):
            n = 1
            for exponent in range(1,B+1):
                n *= base
                powers.append((n,base,exponent))
        powers.sort()
        best_n,best_d = 0,1
        for (x,a,i),(y,b,j) in zip(powers,powers[1:]):
            if a != b and x*best_d > best_n*(y-x):
                best_n,best_d = x,y-x
                pair = (i,j) if a == 3 else (j,i)
        gap = ceild(best_n,best_d)
        beta = B.bit_length()
        n = 1+isqrt(4096*3**d-1)
        F = 1+min(66*B,16+34*beta+16*beta*n)
        k = d+1
        while 3**(k-d-1) < F*gap:
            k += 1
        assert (*pair,gap,F,k) == expected
        print(f"full window d={d}: B={B}, closest pair={pair}, "
              f"Delta_B={gap}, F_d={F}, sufficient k={k}")


def root_counts():
    for D in range(2,8):
        M = 3**D
        for s in range(1,D):
            found = [h for h in range(M)
                     if (h*h+2) % 3**s == 0 and (h*h+2) % 3**(s+1) != 0]
            assert len(found) == 4*(M//3**(s+1))
    print("label counts: M=3^D, D=2..7, every exact 1<=s<D")


def dimension_controls():
    # Check theorem-size equation counts without forming a theorem-size matrix.
    for d in (1,2,3):
        M = 3**(d+1)
        labels = [h for h in range(M) if h%3 and (h*h+2)%M]
        size = sum((156*M-3*v)//2+1 for v in range(52*M+1))
        assert size == 2028*M*M+78*M+1
        examples = [[1]+[0]*(len(labels)-1), [1]*len(labels),
                    [h%5 for h in labels]]
        tallies = []
        for weights in examples:
            scale = sum(t*t for t in weights)
            multiplicities = []
            for t in weights:
                number = 128**2*(M//3)*t*t
                root = isqrt(number//scale)
                multiplicities.append(root+int(root*root*scale < number))
            R = (2*M//3)*sum(m*(m+1)//2 for m in multiplicities)
            assert 17*R < 16*size
            assert max(multiplicities) <= 2*(isqrt(4096*3**d-1)+1)
            tallies.append(R)
        print(f"theorem triangle d={d}: columns={size}, three row counts={tallies}")


def small_layer_bridge():
    # One further rational gap certificate, only for the prefix d=5.
    d = 5
    B = 78*3**(d+1)
    u,v = 140803,96113
    lo3,hi3 = log_interval(3)
    lo5,hi5 = log_interval(5)
    error = Fraction(4,10**6)
    assert -error < u*lo3-v*hi5 <= u*hi3-v*lo5 < error
    assert gcd(u,v) == 1 and B < v and B*error < Fraction(1,2)
    beta = B.bit_length()
    jet = 1+isqrt(4096*3**d-1)
    F = 1+min(66*B,16+34*beta+16*beta*jet)
    assert (B,F) == (56862,256049) and 2*v*F < 3**23
    # The recurrence gives one explicit upper bound b_s^2 per depth.
    A,C = 1,0
    partial = [Fraction(0)]
    for s in range(1,25):
        A,C = A-2*C,A+C
        a,c = abs(A),abs(C)
        Z = 37*a+52*c+max(15*a,22*c)+max(30*c,22*a)
        partial.append(partial[-1]+Fraction(4*Z*Z,2025*3**s))
    for cutoff,prefix,upper in ((19,0,243),(21,2,249),(24,5,249)):
        bound = partial[cutoff]-partial[prefix]+(Fraction(25,4) if prefix else 0)
        assert bound < upper
        print(f"early layer: depths <= {cutoff}, joint prefix={prefix}, "
              f"squared norm <= {bound} < {upper}")


def attachment_hashes(fibre_path):
    from hashlib import sha256
    from pathlib import Path

    folder = Path(fibre_path).parent
    hashes = {
        'prompt(20261208-002001).txt':'cf7249a763468aa480b0325a0f6bb5730dd6421f4ad87642969cb5df237814d0',
        '01_PROBLEM_DOSSIER(20261208-002001).md':'d090ae70686b87d27ac9743966231dbce73dea2e06608d4f1e37f216e4933660',
        'A(20261208-002002).md':'2ef4e864380a3039342a73c1327f6fc4c08488412b6a52c805cfba70634db3b9',
        'fibrekit(20261208-002002).py':'ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674',
        'W4-R04-S2_D-ARITH(1).md':'f2306986ae29a45b34ac79c440a33b1d1aa72fc4865461d2028b5381b459b3f6',
        'W4-R05-S2-D-ARITH(1).md':'87a138555799f9054cf23f45f05fe2ffc436d39c19997ef220c37fd703386740',
        'W4-R05-S2-RESULT-CARD(1).txt':'52312c8f3899efb8ebb98b252ac3e2f5dc5f84f9d8e1f0126c6b84a612467c51',
    }
    count = 0
    for name,wanted in hashes.items():
        path = folder / name
        if path.is_file():
            assert sha256(path.read_bytes()).hexdigest() == wanted
            count += 1
    print(f"attachment hashes checked by original filename: {count}")


if __name__ == "__main__":
    if len(sys.argv)>2:
        raise SystemExit("Usage: python3 W4-R06-S1-verify.py [fibrekit.py]")
    reference = run_path(sys.argv[1]) if len(sys.argv)==2 else None
    root_counts()
    separation_certificate()
    small_gaps()
    fixed_window_gaps()
    dimension_controls()
    small_layer_bridge()
    full = [(h,1 if (h*h+2)%9 else 2) for h in range(27)
            if h%3 and (h*h+2)%27]
    examples = [
        (9, [(1,2),(2,2),(7,2),(8,2)], 9, (72,73,8241,12)),
        (27, [(7,2),(16,2),(25,2),(23,3)], 18, (270,89,249874956,15)),
        (27, full, 22, (432,433,35521197436737553,24)),
    ]
    for M,orders,B,expected in examples:
        poly,rank = witness(M,orders,B)
        count = check_jets(poly,M,orders)
        size = sum(abs(c) for c in poly.values())
        assert (rank,len(poly),size,count) == expected
        print(f"M={M}: pivots={rank}, {len(poly)} monomials, "
              f"l1={size}, {count} independently checked jets")
        if M == 27 and len(orders) == 4:
            controls(poly,reference)
            formal_prime_powers(poly,orders)
            crt_control(poly)
        if orders == full:
            native_layer(poly)
    # Check the input identities too, when the full attachment set is present.
    if len(sys.argv) == 2:
        attachment_hashes(sys.argv[1])
    print("PASS")
```

=== RESULT CARD ===
Claim ID: W4-R06-S1
Lane / sub-task / target: A / A4 / D-ARITH
Headline (one sentence): 在实际 (10c) 严格补集的冻结中间深度窗口内，k≥78 时全部原生首次出现因子的归一化对数平方和至多为 25/4。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 令 C_{k,s}=C*_{k,k−s}C*_{k−s,k}，X_s=3^{s/2−k}log₃ C_{k,s}，Y_s=3^{s/2−k}∑_{p∈E_k,r_p=s}log₃p。则 0≤Y_s≤X_s，(∑_{s=1}^d X_s²)^{1/2}≤5/2（k≥78），首段 2≤k<78 可用 16。任意 I⊆{1,…,d} 在 k≥78 时满足 ∑_{s∈I}Y_s≤(5/2)√|I|。四个准确误差标签分别计时，∑_{s,h₀}X_{s,h₀}²≤25/16（k≥78）；完整提升的更细界见 (1b)。只计这些准确深度的 R04 累计量满足本稿 (13)。
Hypotheses / conditions (verbatim): k≥2、K≥0、J≥1、λ≥1 均为整数，X=10^7，H=3^k；E_k 取 R04 §§2、2.1、7.2 的冻结准入及原六行删除后的实际素数，保留 (10c) 严格补集，不追加 R04 新选择式 (1) 的删除。d=min(k−1,d_k)，d_k=min(k,⌈2log₃ b₁(k)⌉)，b₁=3^9 S T² U，S=1+ln(max(k,18)/18)，T=1+ln S，U=1+ln T。只取准确 1≤r_p=s≤d；两原生阶均为 H，25≡9^{b_p} (mod p)，0≤b_p<H，r_p=min(k,v₃(b_p²+2))。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 4548059e32dbbec29cc6bf597bea3591698a380c，Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa；W4-R04-S2 的集合、四角和 d_k 定义；W4-R05-S2 的原生整数接口由本稿 §2–§2.1 重证。未调用 R04 质量结论或外部定理。
Proof location (section numbers of this report): §2–§2.1 对接真实素数及原生四角；§§3–5 证明联合平方和；§6 验证 k≥78 及首段；§7 给出准确中间深度的累计式。
Most fragile step: 同一有界系数多项式必须在原生整数点非零，还要在每个 q^e 的正确提升上获得 q^{e m_h} 整除；分别由 §5 的单项式间隔和 §4 的逐素数幂 Hasse 展开保证。
Numerical checks done (what, code location, result): §§8–9 的标准库程序通过三对有理对数证书、三个整数插值系统（72、270、432 个主元）、两个已点名原生素数、一个 k=4 四角对照、48 个高重数试验及两个双素数 CRT 对照，输出 PASS；两个窗口外原生控制均为 m=1。
What this does NOT show: 未得到完整 R04 (12)、跨 k 的尾部预算、一般 round-mass 界或覆盖结论；未把任何候选数认定为实际 (10c) 幸存素数。
Inputs still missing for the target: 本截面以外的实际因子控制、一般 D-ARITH 所需的有效 round-mass 界与完整有限窗口费用；本槽证明仍待独立复核。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 独立复核 §§3–6 的整数插值、非零证书及全重数转移，并核对 (13) 的准确深度截面。
=== END CARD ===
