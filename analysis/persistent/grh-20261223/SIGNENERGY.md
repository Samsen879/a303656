# 非零目标的有序差、符号和逐分母能量

## 1. 适用范围和互异点对（P-GRH-25 续）

这里不用 GRH。用 [CENTER](CENTER.md) 和 [SELECTOR](SELECTOR.md) 的原 (12) 记号。固定一颗 $p>5,\ p\equiv3\bmod4$ 的素数，固定 parity $c$ 和一个非零目标 $z\bmod p$。令
$$
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad n=(h,g),\quad k=D/n,\quad C=M/D,\quad
 q=P^+(D),\quad Q=q^{v_q(D)},\quad r=D/Q .
$$
在 $L=\mathbb Z/h\times\mathbb Z/g$ 上记
$$
 F=\{(x,y): X+Y=z\},\qquad X=3^{c_1}9^x,\qquad Y=5^{c_2}25^y,\qquad
 E=\#F,\qquad b=E/n .
$$
对每个 $e\mid D$，置
$$
 u=(e,h),\quad w=(e,g),\quad v=(e,n),\quad
 H=h/u,\quad G=g/w,\quad T=(H,G)=n/v.
$$
这里 $uw=ev$，逐素因子取最小指数和最大指数即可。将 $F$ 按模 $u,w$ 分格，$R_e$ 是同格的**有序互异**点对数。$\eta_{p,e}$ 是给定两坐标模 $e$ 时的 Haar 命中率，在 $e\nmid h$ 或 $e\nmid g$ 时也照此读。因每格有 $HG=Dn/(ev)$ 个可能点，条件命中率为该格命中数除以 $HG$，因此
$$
   P(e)=\int(D\eta_{p,e})^2=\frac{ev}{n^2}(E+R_e),\qquad
   W_p(e)=\frac{P(e)}e,\qquad V_p(e)=\frac{P(e)-b^2}e.             \tag{791}
$$
后两项对应 [CAPPED (184)](CAPPED.md) 与 (106)。在 (12) 中仅用 $e\mid r$。

令 $\chi$ 为模 $p$ 的二次特征，$\chi(0)=0$。记
$$
    \epsilon=\mathbf1_{\chi(3^{c_1}),\,\chi(5^{c_2}),\,\chi(-z)
                       \text{ 不全相同}}.
$$
则
$$
 \boxed{\quad
 R_e\ \le\
   \frac{(H-1)(G-1)-(T-1)^2}{2}
               +\frac{T^2-1}{4}-\epsilon(T-1)\ \le\ \frac{HG}{2}.
       \quad}                                                       \tag{792}
$$
当 $H=G$ 时末项可取 $HG/4$；当 $h=g=M$ 时第一个不等号必为等号，**对所有** $e\mid D$ 同时成立。

**证明。** 两点给出 $a=X'/X\in\langle9^u\rangle,\ a'=Y'/Y\in\langle25^w\rangle$，两群分别有 $H,G$ 元。若有一项为 1 两点就相同。若 $a=a'$ 则 $az=z$ 亦不可能。反过来任意 $a,a',1$ 两两不同，联立两个命中方程，得到
$$
          (X,Y,-z)\ \parallel\ (a'-1,\ 1-a,\ a-a').
$$
比例由非零的第三坐标唯一确定。因而这一对比值至多给一个有序点对。必要条件是两边三个特征值相同至多相差一个总符号，而左端三个符号已固定。若 $h=g=M$，这也充分，因为两轴的原群都是全部非零平方，且两比值保证同格。

设上述两群的交为 $U$，大小为 $T$。在去掉 1 的两个群的积中，先去掉 $(U\setminus\{1\})^2$。余下区域没有对角线。$a\mapsto a^{-1}$ 保持该区域，把 $\chi(a-1)$ 翻号，因为 $\chi(-1)=-1,\ \chi(a)=1$。因此恰有一半满足
$\chi(XY)=-\chi(a-1)\chi(a'-1)$，给出第一项。

在交群的方块内再去掉对角线。将三列 $(a,a',1)$ 任意置换再同除以末项，是这个集合的双射，且上述平行式右边的三个相对符号作相应置换。因而三个「恰有一个不同」的类等大。第一、二符号不同的点数是 $(T-1)^2/2-(T-1)$，因为去对角线前 $\chi(a-1)=\chi(a'-1)$ 恰占一半，且包含全部对角线。这两个类各有 $(T-1)(T-3)/4$ 个。余下全同的类有 $(T^2-1)/4$ 个。计数也覆盖 $T=1$。最后 $(T^2-1)/4\le(T-1)^2/2$，因 $T$ 是正奇数。证毕。

### 1.1 方差与共同阶

将 (792) 代回 (791)，用 [SELECTOR (313)](SELECTOR.md) 的单个非平凡 Fourier 系数上界 $\sqrt p/n$，得
$$
 \begin{split}
 W_p(e)&\le\min\left\{\frac{b v}{n}+\frac{\rho k}{e},
                 \frac{b^2}{e}+\frac{(ev-1)p}{en^2}\right\},\\
 V_p(e)&\le\min\left\{\frac{b v}{n}+\frac{\rho k-b^2}{e},
                       \frac{(ev-1)p}{en^2}\right\}
       \le b k\frac eD+\frac{\sqrt{\rho p k^3}}D ,\qquad
 \rho=\begin{cases}1/4&H=G,\\1/2&H\ne G.\end{cases}             \tag{793}
 \end{split}
$$
第二个 $W$ 上界来自投影保留 $ev$ 个频率，含常数项 $b$。最后一步用 $v\le e$，舍去 $-b^2/e$ 后以几何平均控制 $\min\{\rho k/e,pe/n^2\}$。在 (105) 的 $T_D$ 内每一项可乘 $2^{-1/4}$，$k=1$ 的项可乘 $2^{-1/2}$。若只知道 $b\le b_p$，在带 $-b^2/e$ 的式子中**不能**直接把它也换成 $-b_p^2/e$。可保留真值、弃去负项，或最大化区间 $[0,b_p]$ 上的二次式。由此在 [BLEND (334)](BLEND.md)、[NONZERO (435)](NONZERO.md) 的方差中可直接改进常数，没有变动均值或 inflation 的使用顺序。

### 1.2 何时 (184) 只收均值

令 $q\mid n$。任取覆盖该目标实际均值的 $b_*\ge b$。以下两套条件任一成立时，**对全部 $e\mid r$ 都有 $W_p(e)\le b_*^2$**：
$$
 \begin{array}{c|c|c}
       &\text{均值下限及 top}&\text{大小}\\ \hline
       \mathrm I  & b_*\ge 1/2 & 24kp\le n^2\\
       \mathrm {II}& b_*\ge 1/(2C),\quad q\ge4C &16 C^4 kp\le n^2 .
 \end{array}                                                       \tag{794}
$$
这里的「均值下限」约束的是取作上界的数 $b_*$。证明是在 I 取 $d_0=6k$，在 II 取 $d_0=4C^2 k$。小于 $d_0$ 的 $e$ 有 $(ev-1)p\le(e-1)d_0 p\le(e-1)b_*^2 n^2$。其余 $e$ 因 $q\mid n,\ q\nmid e$，有 $v/n\le1/q$。在 I 用 $b_*/3+1/12\le b_*^2$，在 II 用 $b_*/(4C)+1/(8C^2)\le b_*^2$，分别套 (793)。

在 I 若 $C=1$，$D\ge49k^3$ 就够，因为 $p=2D+1,\ D\ge24$。特别覆盖 $p>10^7,\ C=1,\ k\le31,\ q>97$，此时 $q\nmid k$ 保证 $q\mid n$。在 II，$D\ge34 C^5 k^3$ 就够，因为 $D\ge8$。两行都可先取 $b_*$ 为 [SELECTOR](SELECTOR.md) 的 $E^+/n$ 与该行下限的较大者，再与 (104) 的第三支取小。若用 I 而 $C>1$，与第三支取小后还须抬到 $1/2$。该结果仅替换非零型的单颗界；活跃零型照原价。

## 2. 两轴都生成全部平方时的精确谱

取 $f=D\mathbf1_F$，$\widehat f$ 按 $L$ 的均匀概率归一化。记
$$
 \mathfrak E_e=\sum_{\operatorname{ord}\psi=e}|\widehat f(\psi)|^2,\qquad
 J_2(e)=e^2\prod_{\ell\mid e,\ \ell\ \mathrm{prime}}(1-\ell^{-2}).
$$
这里阶是两坐标字符阶的最小公倍数。$P(e)=\sum_{d\mid e}\mathfrak E_d$，因为模 $u,w$ 取条件期望保留的正好是阶整除 $e$ 的字符。

当 $C=k=1$，即 $h=g=M=D$ 时，对每个 $e\mid D$ 有
$$
 \boxed{\begin{split}
      4E&=p+1-4\epsilon,\qquad
      4D^2 P(e)=p e^2+D^2-4\epsilon D e,\\
      4D^2\mathfrak E_e&=pJ_2(e)-4\epsilon D\varphi(e)\qquad(e>1),\\
      V_p(e)&=\frac{p(e-e^{-1})}{4D^2}
                          -\frac{\epsilon(1-e^{-1})}{D}.
 \end{split}}                                                     \tag{795}
$$
因此 $W_p(e)\le W_p(1)$ 对 $e\mid r$ 全部成立。按给定 parity、所有非零目标取的最小统一 (184) 系数是
$$
 \gamma_p=\max_{z\ne0} E/n
    =\begin{cases}
       (p+1)/(4D)&\chi(3^{c_1})=\chi(5^{c_2}),\\
       (p-3)/(4D)&\chi(3^{c_1})\ne\chi(5^{c_2}).
     \end{cases}                                                 \tag{796}
$$

**证明。** 记前两符号为 $s,t$。在 $x\ne0,z$ 上将 $(1+s\chi(x))(1+t\chi(z-x))$ 求和得
$4E=p-2-(s+t)\chi(z)+st$。末项用了 $\sum_x\chi(x(z-x))=1$，这是因为 $x/(z-x)$ 在 $x\ne z$ 时恰好遍历 $\mathbb F_p\setminus\{-1\}$。代入 (791) 及 (792) 的等式，$T=D/e,\ v=e$，即得第二式。取 Möbius 反演，常数项在 $e>1$ 时消失，得第三式。最后减 $P(1)$ 再除 $e$。由 $pe\le pD/3\le D^2$ 得 $W_p(e)-W_p(1)=(e-1)(p/D^2-1/e)/4\le0$。$z$ 可让 $\chi(-z)$ 取任一符号，故 (796) 可达，含 $p=7$。

## 3. 任意两轴的逐分母上界（P-GRH-95 续）

取 $e>1,\ e\mid D$，记 $l^a\Vert e$ 表示一个不同素因子及其整次幂。令
$$
  m_l=l^{1+\mathbf1_{l^a\mid n}},\qquad
  \tau=\prod_{l\mid e,\ l\ {\rm prime}}(1-1/m_l),\qquad
  J_e=ev\tau,\quad \omega=\omega(e).
$$
$\omega(e)$ 是不同素因子个数。对 $e\mid r$，$\gamma_p$ 为任意满足 (184) 的非零型界。下式中仅第一项要求 $e\mid r$：
$$
 \boxed{\quad
 \frac{\mathfrak E_e}e\le\min\left\{
       \gamma_p^2,\quad
       \tau\frac{p v}{n^2},\quad
       \frac{vE}{n^2}+\frac{k}{2e},\quad
       \tau\left(\frac{vE}{n^2}+\frac{2^\omega k}{4e}\right)
                                      \right\}.
       \quad}                                                      \tag{797}
$$
若 $C=k=1$，第二项再除以 4，见 (795)。在 (797) 中 $E$ 均可替为 $E^+$。这四个界和 (791)–(795) 的任何适用上界开根后乘 $a_p\Lambda(e)$，都能替换 [ORIENT (316)](ORIENT.md) 中 $e>1$ 的右边。$e=1$ 仍取均值界。这样 [POLAR (783)–(790)](POLAR.md) 与 (317) 可原样套用。

**证明。** 第一项用 $\mathfrak E_e\le P(e)$。阶整除 $d$ 的字符有 $(d,h)(d,g)$ 个，所以阶恰为 $e$ 的有 $J_e$ 个，逐素因子从 $a$ 降到 $a-1$ 时个数比为 $1/m_l$。第二项用 (313) 逐个上界。第三项用 (793)。

最后一项保留精确阶。对 $\Delta\in L$ 令
$$
 K_e(\Delta)=\sum_{\operatorname{ord}\psi=e}\psi(\Delta)
   =\sum_{d\mid e}\mu(e/d)(d,h)(d,g)
          \mathbf1_{(d,h)\mid\Delta_x,\ (d,g)\mid\Delta_y}.
$$
这是逐字符正交再反演，故 $K_e$ 为实数，对任一坐标单独取负不变。按 $l^a\Vert e$ 分解，局部因子为 $B\mathbf1_A-B'\mathbf1_{A'}$，其中 $A\subseteq A'$ 是上述 $d=l^a,l^{a-1}$ 的整除条件，$B,B'$ 为条件概率的倒数，$B'/B=1/m_l$。局部绝对值均值为 $2(1-1/m_l)$。不同素数独立，且 $\sum_{\Delta}K_e(\Delta)=0$，故正部之和为 $hg\,2^{\omega-1}\tau$。

展开
$$
        n^2\mathfrak E_e=J_e E+
              \sum_{\xi,\xi'\in F,\ \xi\ne\xi'}K_e(\xi'-\xi).
$$
不同点的差由两比值唯一标号，每个差最多出现一次。先去掉两坐标中至少一个为零的差，余下只计正部。$\Delta_x\mapsto-\Delta_x$ 使 $\chi(a-1)$ 翻号，保持 $K_e$，每对至多一个通过 $\chi(XY)$ 条件。因此异对项不超过 $hg\,2^{\omega-2}\tau$。除以 $en^2$ 得 (797)。这一步只舍弃负项和不可能的差，没有把投影上界直接作带负号的 Möbius 反演。

### 3.1 按素因子逐层扣除不可能的正项

这里给出 (797) 第四项的进一步改进。取 $\delta=\mathbf1_{\chi(X)\ne\chi(Y)}\le\epsilon$。令 $\mathcal P$ 是 $e$ 的素因子集，$\mathcal B=\{l\in\mathcal P:v_l(h)=v_l(g)\}$，对 $z_0=h,g,n$ 记
$$
 t_l(z_0)=l^{\mathbf1_{l^a\mid z_0}},\qquad
 \sigma_{z_0}=\sum_{\substack{S\subseteq\mathcal P\\ |S|\ {\rm even}}}
                    \prod_{l\in S}\frac{t_l(z_0)-1}{m_l-1},\qquad
 \sigma_{\mathcal B}=\sum_{\substack{S\subseteq\mathcal B\\ |S|\ {\rm even}}}
                    \prod_{l\in S}\frac{1}{l+1}.
$$
令 $N(A)$ 为 $A$ 的偶数大小子集个数，包括空集。若 $A$ 非空，该数为 $2^{|A|-1}$。则
$$
 \begin{split}
 U_1&=\frac{N(\mathcal P)HG-H\sigma_h-G\sigma_g+1}{2}
                            -\delta(T\sigma_n-1),\\
 U_2&=\frac{N(\mathcal B)T^2-4T\sigma_{\mathcal B}+3}{4}
                            +(\epsilon-\delta)(T\sigma_{\mathcal B}-1),\\
 \mathfrak E_e/e&\le \boxed{\frac{J_e}{en^2}(E+U_1-U_2)} .
 \end{split}                                                      \tag{798}
$$
$U_1\ge U_2\ge0$。统一覆盖所有 $z\ne0$ 时可取 $\epsilon=\delta$。若 $k=1$，则
$$
             U_1-U_2=\frac{2^{\omega-1}T^2-1}4
                                        -\epsilon(T\sigma_n-1).
$$
特别地 (797) 第四项中的 $2^\omega k/(4e)$ 在 $k=1$ 时可改成 $2^\omega/(8e)$，无需 $C=1$。

**证明。** 非零核的各个局部因子只有两种位置。令 $S$ 是落在 $A'\setminus A$ 的素因子集合，其余都在 $A$。于是正项对应偶数大小的 $S$，核值为 $J_e/\prod_{l\in S}(m_l-1)$。对任意 $d\mid e$ 以下标 $d$ 表示把 §1 的 $e$ 换成 $d$。满足 $d$ 的整除条件且 $a,a',1$ 两两不同并通过 $\chi(XY)$ 条件的差数恰为
$$
                 \tfrac12(H_d-1)(G_d-1)-\delta(T_d-1).
$$
因为未去对角线前恰过一半，且对角线只在 $\delta=1$ 时通过。要求恰好落在上述位置的差数，取 $d=e/\prod_{l\in V}l,\ V\subseteq S$，把此式乘 $(-1)^{|S|-|V|}$ 后求和。每放松一个 $l$，$H_d,G_d,T_d$ 分别乘 $t_l(h),t_l(g),t_l(n)$，前两个乘数的积为 $m_l$。遂得到 $J_e U_1$。

对于 $S\subseteq\mathcal B$，在放松后的两群交集的方块内，还能扣去仅通过 $\chi(XY)$、但三个符号不合的差。由 (792) 的交群计数，对 $d$ 这部分恰有
$$
             (T_d^2-4T_d+3)/4+(\epsilon-\delta)(T_d-1)
$$
个。此时同一容斥仍然精确，因为 $l\in\mathcal B$ 处两群的局部阶相同，在交群方块中重新施加较严格的两轴条件等于缩到较小的交群方块。故只有 $S\subseteq\mathcal B$ 的这些位置就可扣 $J_e U_2$。不同位置不交，所得差非负。每项都是先筛选不可能的差再逐个用正权计算，故严格遵守 (797) 的舍弃方向。

## 4. 在不等轴上补回第三个符号（P-GRH-25 续）

(792) 在交群方块外只保留两个符号。以下在 $HG$ 大时也可用三个符号。写 $\mathcal H=\langle9^u\rangle,\ \mathcal G=\langle25^w\rangle,\ U=\mathcal H\cap\mathcal G$，$\mathcal A=\mathcal H/U,\ \mathcal D=\mathcal G/U$。令
$$
 i=\chi(X)\chi(-z),\quad j=\chi(Y)\chi(-z),\qquad
 f(tU)=\sum_{a\in U}\chi(t-a),\qquad
 \lambda=\max\left(\frac{\sqrt{H/T}-i}{2},\frac{\sqrt{G/T}-j}{2}\right).
$$
$f$ 定义在 $\mathbb F_p^*/U$ 上，因为 $U$ 全为平方。令 $R_e^{\rm s}$ 为两比值通过 (792) 证明中全部三个相对符号测试且与 1 两两不同的数目。则
$$
 \begin{split}
    4 R_e\le 4 R_e^{\rm s}
      &= (H-1)(G-1)+(ij-1)(T-1)+i(G-1)+j(H-1)\\
      &\hspace{4mm}-\sum_{\alpha\in\mathcal A,\ \beta\in\mathcal D}
                         \big(i f(\beta)+j f(\alpha)\big) f(\alpha\beta)\\
      &\le (H-1)(G-1)+(ij-1)(T-1)+i(G-1)+j(H-1)+\lambda(p-2T).
 \end{split}                                                       \tag{799}
$$
特别可用 $4R_e\le HG-1+\tfrac12(1+\sqrt{\max(H,G)/T})(p-2T)$，再与 (792) 取小。并不要求交群在两群中的指数小。

**证明。** $f(1)=0$，且任意平方代表元 $t$ 有 $f(t^{-1}U)=-f(tU)$，直接把 $a$ 换成 $a^{-1}$ 即得。三个相对符号的指示函数乘 4 是常数 1 加三对符号乘积与指定乘积的积之和。常数项求和给 $(H-1)(G-1)-(T-1)$。第一二个符号乘积和为 $T-1$，因包含对角线时总和为 0，对角线上各为 $-1$。第一三个符号乘积和为
$$
       \sum_{a,a'}\chi(a'-1)\chi(a-a')
        =G-1-\sum_{\alpha,\beta} f(\beta) f(\alpha\beta).
$$
左边只计两两不同者。补入 $a=1$ 得 $-(G-1)$ 的补项，另两类相等情形均为零。对每个 $a'$，按 $a$ 所在的陪集 $\alpha$ 求和，得 $-\sum_\alpha f(a'\alpha^{-1})$，且 $\sum_{a'\in\beta}\chi(a'-1)=f(\beta)$，最后把 $\alpha$ 取逆。第二三个符号乘积同理交换两群。得等式。

记 $x^2=\sum_{\alpha\ne1} f(\alpha)^2,\ y^2=\sum_{\beta\ne1} f(\beta)^2$，$Z^2$ 为两者均非单位时 $\sum f(\alpha\beta)^2$。由于两商群相交平凡，所有乘积互异。因而
$$
 x^2+y^2+Z^2\le \sum_{\gamma\in\mathbb F_p^*/U} f(\gamma)^2=p-2T .
$$
确实，把全域上的 $\sum_t(\sum_{a\in U}\chi(t-a))^2$ 展开，相同 $a$ 的对给 $p-1$，不同的给 $-1$，后者以 $(t-a)/(t-b)$ 换元即可。再扣去 $t=0$ 的 $T^2$，除以 $T$。

(799) 右边的带负号求和至多为
$$
          -i y^2-j x^2
            +Z\sqrt{(H/T-1)y^2+(G/T-1)x^2}.
$$
因为对两个非单位下标用 Cauchy，交叉内积含 $\sum_{\alpha\ne1} f(\alpha)=\sum_{\beta\ne1} f(\beta)=0$。由 $4\lambda(\lambda+i)\ge H/T-1,\ 4\lambda(\lambda+j)\ge G/T-1$，最后一项不超过 $\lambda Z^2+(\lambda+i)y^2+(\lambda+j)x^2$。$\lambda=0$ 时两商群都平凡，结论直接成立。证毕。

### 4.1 一例

取 $p=499,\ (h,g)=(83,249),\ e=1,\ c=(1,0),\ z=-1$。$\chi(3)=-1$，故 $(i,j)=(-1,1)$，$H=83,\ G=249,\ T=83$。在 (792) 得 8446；(799) 的四个初等项合为 20006，$\lambda=1,\ p-2T=333$，故 $R_1^{\rm s}\le\lfloor20339/4\rfloor=5084$。枚举给 $R_1^{\rm s}=5042$。这是全部相对符号通过者的数目，仍要满足原陪集才是实际差。实际 $E=41,\ R_1=1640$。

## 5. 检验与整数实现

在本目录运行

~~~sh
python3 -I -B -S code/signenergy.py
python3 -I -B -S code/signstrata.py
~~~

第一条对 $p\le499$ 的 49 颗惰性素数跑四个 parity 与所有非零目标。按 fibrekit 的 46072 个 fibre，直接求投影各格有序差，反演 196320 项并检查全部 150248 个非常数频率层。其中 62688 项适用 (795)。$p\le299$ 另枚举 175986 个可用差，核交群及其补的 1388 个符号测试。第二条另外直接计算 (798) 每个正核位置的三个符号、(799) 的整条等式及带根号上界，根号用两边符号及平方比较。

**样本重放勘误。** 在 signenergy.py 的两处 $e\mid r$ 检查中，$r$ 现按 $q=P^+(D)$ 逐一取 $D/q^{v_q(D)}$。初稿用了 fibrekit.top_prime_power（所有素数幂中数值最大者），在 $p=127,271,379$ 取的 $r$ 不同。修正后重放两次，计数与原收据完全相同。下面的整数计算始终按 $q$ 本身取幂，见 orient.cpp。

在整数程序中只使用 (797)，(798)、(799) 不计入下文的数值。当编译开关 BRIDGE_SIGN、BRIDGE_POLAR 同时开启时，沿用 [POLAR §6](POLAR.md) 的 $A,G$ 和 (316) 的放大过程。递推整数 $\mathrm{density}$ 始于 $2^{30}$，每个新素因子用
$$
       t\ \longleftarrow\ t-\lfloor t/m_l\rfloor
$$
保留，从而永远不低于 $2^{30}\tau$，也不超过 $2^{30}$。其中 $l^2$ 只在 $l^a\mid n$ 时用，这里 $e\mid r,\ l<q$，故 $l^2<lq\le D<2^{40}$，用 64 位即足够。按商余分拆，用无符号 128 位整数计算 $\lceil zt/2^{30}\rceil$，结果不超过 $z$，低 30 位的乘积小于 $2^{60}$。各候选均向上取整，再取小。计算第二、四支的中间数若超位宽就舍去该支，第二支另要求放大后的 $\sqrt p/n$ 整数小于 $G$。舍去只会放宽上界。常数项与 Gram 原价的程序没有变动。

第二份检验也遍历 $p\le499$ 的全部惰性素数，在全部子群上实算 (799) 的 2628 种符号组合。对两轴实阶及 $p\le199$ 的各子群共检查 2188 项 (798)，其中 384 个等轴等式，另有 480 项右侧严格大于实际符号正权。实例见 §4.1。以下与 Python 逐项比较所有整数方向费用，共 710 颗、13 组、三个 cutoff，各 21636 格。旧版不开 BRIDGE_SIGN 时也另核原 POLAR 512 片 2–3 的总表不变。

~~~sh
g++ -std=c++17 -O3 -DBRIDGE_POLAR -DBRIDGE_SIGN -Wall -Wextra code/orient.cpp -o .work/signdetail -lzstd
python3 -I -B -S code/polartable.py sign | cmp - code/receipts/signdetail.txt
python3 -I -B -S code/polarprice.py 512 4 | cmp - code/receipts/polarprice_512_4.txt
~~~

## 6. 原 (12) 的前缀（P-GRH-127 续）

仍按 [FRONT §3.2](FRONT.md) 的 (550a) 和付款所用的逐行 GRH，仅变前缀界。先按 FOLD 和 FRONT 准备短流，在本目录运行。表中 $n$ 是宽为 $2^{31}$ 的块数，$t$ 表示各自使用第 2 至 $t-1$ 片。每片单独运行，最后合并。可用旧收据做最后一行的部分重放。总价已经计入表中余量，(336) 仍待证。

~~~sh
n=256
s=2
t=3
bash code/signfold.sh "$n" "$s" "$((s+1))"
file="sign0_${n}_${s}_$((s+1)).csv"
cmp ".work/$file" "code/receipts/$file"
python3 -I -B -S code/front.py fused ".work/$file"
python3 -I -B -S code/polarprice.py "$n" "$t" sign | cmp - "code/receipts/signprice_${n}_${t}.txt"
~~~

与所有可比的旧整片检查未加符号的 Gram 表逐列相同，非零型方向表平方价不增。新的逐方向整数上界可能改变哪些素数进入零型候选，故其它列不用相等性假设。每片仍与适用的 POLAR 和原价取小。

|$n$|$t$|全前缀平方价最大值|00 余量|01 余量|10 余量|11 余量|含余量最大总价|
|---:|---:|---:|---:|---:|---:|---:|---:|
|256|3|.001357077005643|.18335058|.17032904|.16121952|.16514245|.199999997635466|
|512|3|.001459726647693|.18264101|.16910059|.15984003|.16388033|.199999998748540|
|256|4|.001327495977362|.18368201|.17062457|.16161700|.16551462|.199999998161955|
|512|4|.001429887637544|.18295943|.16938589|.16022659|.16424194|.199999993704143|
|256|5|.001317179144870|.18380145|.17073175|.16175664|.16564417|.199999997026443|
|256|6|.001312222222618|.18383900|.17077680|.16182392|.16570372|.199999998146424|
|256|7|.001309975909894|.18385917|.17079840|.16185445|.16573097|.199999999175722|
|256|8|.001307976911195|.18387435|.17081686|.16188164|.16575486|.199999999829740|
|256|9|.001306180737939|.18389038|.17083425|.16190608|.16577653|.199999996121345|
|256|10|.001304752891419|.18390495|.17084872|.16192553|.16579395|.199999996127573|

以上 $256,512$ 块第 2 片的墙钟分别为 47.5248、58.4735 秒，峰值 716448、1011472 KiB。$1024$ 块同片也通过，2179552 颗，墙钟 92.1168 秒，峰值 1470420 KiB。其余片齐备后才可用作该端点的总价。

$256$ 块第 3 片新增 10282022 个标签参与重算，约数访问 767590759 次，墙钟 367.36 秒，峰值 1277000 KiB。收据为 sign0_256_3_4.csv 和 signprice_256_4.txt，按上节命令取 $s=3,t=4$。

$512$ 块第 3 片同样是 14651233 个标签，先按 [FRONT §4.1](FRONT.md) 取 $(\mathrm{sign},0,512,3,3)$，核整表再按上节 $n=512,t=4$ 重放合计。三部分是 7516051、0、7135182 颗；中间一部分为空，因为 $q>3$ 为素数。墙钟相加 567.78102 秒，CPU 相加 456.898042 秒，峰值 1980636 KiB。仅复核合并可执行

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards sign 0 512 3 3 | cmp - code/receipts/sign0_512_3_4.csv
python3 -I -B -S code/polarprice.py 512 4 sign | cmp - code/receipts/signprice_512_4.txt
~~~

第 4 片用 $(\mathrm{sign},0,256,4,2)$。两部分合计 15685757 颗、884377304 次约数访问。墙钟相加 425.585 秒，CPU 360.117 秒，峰值 1384056 KiB。合并后的整片和 (550a) 同上。原始平方价上界按 $00,01,10,11$ 各为 $177517614393,735870453777,1317179144870,1045608282867$ 个 $10^{-15}$。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards sign 0 256 4 2 | cmp - code/receipts/sign0_256_4_5.csv
python3 -I -B -S code/polarprice.py 256 5 sign | cmp - code/receipts/signprice_256_5.txt
~~~

第 5 片用 $(\mathrm{sign},0,256,5,4)$。23850387 颗，1115648702 次约数访问。四部分墙钟之和 594.8008 秒，CPU 457.0824 秒，峰值 1424244 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards sign 0 256 5 4 | cmp - code/receipts/sign0_256_5_6.csv
python3 -I -B -S code/polarprice.py 256 6 sign | cmp - code/receipts/signprice_256_6.txt
~~~

第 6 片用 $(\mathrm{sign},0,256,6,4)$。19374248 颗，799414311 次约数访问。四部分墙钟之和 607.969 秒，CPU 429.2432 秒，峰值 1397360 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards sign 0 256 6 4 | cmp - code/receipts/sign0_256_6_7.csv
python3 -I -B -S code/polarprice.py 256 7 sign | cmp - code/receipts/signprice_256_7.txt
~~~

第 7 片用 $(\mathrm{sign},0,256,7,4)$。31349512 颗，1167452524 次约数访问。四部分墙钟之和 953.356 秒，CPU 588.070 秒，峰值 1357552 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards sign 0 256 7 4 | cmp - code/receipts/sign0_256_7_8.csv
python3 -I -B -S code/polarprice.py 256 8 sign | cmp - code/receipts/signprice_256_8.txt
~~~

第 8 片用 $(\mathrm{sign},0,256,8,4)$。47434457 颗，1576899227 次约数访问。四部分墙钟之和 1179.349 秒，CPU 810.652 秒，峰值 1276148 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards sign 0 256 8 4 | cmp - code/receipts/sign0_256_8_9.csv
python3 -I -B -S code/polarprice.py 256 9 sign | cmp - code/receipts/signprice_256_9.txt
~~~

第 9 片用 $(\mathrm{sign},0,256,9,4)$。68402398 颗，2019890515 次约数访问。四部分墙钟之和 1594.045 秒，CPU 1057.784 秒，峰值 1159024 KiB。

~~~sh
python3 -I -B -S code/shard.py code/receipts/shards sign 0 256 9 4 | cmp - code/receipts/sign0_256_9_10.csv
python3 -I -B -S code/polarprice.py 256 10 sign | cmp - code/receipts/signprice_256_10.txt
~~~
