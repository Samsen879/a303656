# 跨组乘子的增长常数

## 1. 除数和的分摊（P-NTAIL-251 · PROVED）

在 [CROSS_PROJECTION §1](CROSS_PROJECTION.md) 中，余集一侧只用 $g/f=a$、$g$ 的因子和 top $q$ 即可给出一个上界。这里把它压到
$2^{(1+o(1))\log a/\log\log a}$，给出有效起点。§§3–5 构造相反方向，说明在允许投影的类别内即使只向一个原生标签估交叉也不能统一降到更小的首项常数。

用 (C1) 的 $u,v,f,g,a,I,b_x$。在本节令
$$
 b=b(q)=2+\lceil\log_2\log_2 q\rceil,\quad
 \xi=b/(b-1),\quad
 W_q(n)=b^{\omega(n)}\tau(n)^2,\qquad
 K_q(n)=W_q(n)\rho(n)^2\prod_{\ell\mid n}\frac{\ell+1}{\ell-1}.
$$
置
$$
   \Lambda_q(g,a)=\max\left(1,\max_{t\mid g}
          \xi^{\omega(t)} I(t)\min\{\sqrt{t/a},a/t\}\right).
                                                                  \tag{U1}
$$
把 (C2) 中 $K$ 改为 $K_q$，$\Delta$ 改为 $\Lambda_q$，所得记为 $\mathcal E_s^\sharp,\mathcal R_{-s}^\sharp$。对任意有限面板和非负重数、任意实数 $s$ 有
$$
 \mathcal Y(U,Z)^2\le \tfrac43 \mathcal E_s^\sharp(U)
                                  \mathcal R_{-s}^\sharp(Z),
       \qquad 1\le\Lambda_q(g,a)\le\Delta(g,a).                  \tag{U2}
$$
任给 $0<\epsilon\le1$，有效的一致比较为
$$
       \log\log a\ge 10^4/\epsilon^2
 \quad\Longrightarrow\quad
       \Lambda_q(g,a)\le 2^{(1+\epsilon)\log a/\log\log a}.       \tag{U3}
$$

**证明。** (C4)–(C5) 中把 $h(L)$ 换成 $W_q(L)\rho(L)$。左侧用 $K_q$ 原样成立。右侧用
$$
          \sum_{Lt=g}\frac{1}{W_q(L)\xi^{\omega(t)}}\le1 .       \tag{U4}
$$
逐素数幂 $\ell^j\Vert g$，取 $v_\ell(L)=0$ 的和因子项为 $1/\xi$，所有正指数合计至多 $b^{-1}\sum_{i\ge1}(i+1)^{-2}\le1/b$，两者正好够。于是 (C5) 右和至多 $(2/3)f\Lambda_q/I(g)$，用 $I(g)\le I(L)I(t)$ 即可。$\xi^{\omega(t)}\le\tau(t)$ 证明比较。这是对原价加权上界的论证，不对实际条件核假定独立性。

写 $N=\log a,\ D=\log N$。如 $q\le\sqrt N$，则每个 $t\mid g$ 有 $\omega(t)\le q$，故 $\log_2\Lambda_q\le2\sqrt N\le N/D$。否则 $b-1\ge D/2$（将 $q>\sqrt N$ 代入定义），$\log_2\xi\le 4/D\le\epsilon/4$。对 $R\ge N$，若 $t\le e^R$，则
$$
           \omega(t)\le (1+\epsilon/4)\, R/\log R .
$$
事实上 $t\ge\omega(t)!$。代入 $\log m!\ge m(\log m-1)$，因 $(\log\log R+1)/\log R\le\epsilon/8$，超过右端会迫使 $\log t>R$。该比较在 $D=10^4/\epsilon^2$ 用 $\log(1/\epsilon)\le1/\epsilon$ 即可，其后单调。$t\le a$ 时用 $R=N$，$t>a$ 时用 $R=\log t$ 且保留 $a/t$。函数 $(1+\epsilon)(\log 2)R/\log R-R$ 递减。由 $(1+\epsilon/4)^2\le1+\epsilon$ 得 (U3)。

**检验。** `python3 -I -B -S code/unmatched.py`。3432 个 $(b,j)$ 局部和，3268 个实际阶标签的对角以及 11188 个 $L$ 的上界均通过，89 个标签上有 $\Lambda_q<\Delta$。开方比较全用正数平方。非对角的 $a$ 计算另见下文构造。

## 2. 可接回原 T 的分裂范围（P-NTAIL-252 · CONDITIONAL）

本节假设 $\mathrm{GRH}_{9,25}$，即对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根，数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。把 [FACTOR_PRICE §2](FACTOR_PRICE.md) 的起点和 $k$ 改为
$$
 j\ge j_\sharp=2^{131072},\quad v_0=\lfloor\log_2 j\rfloor,\quad
 B_0=v_0+3,\quad R=2(12+\lceil\log_2 B_0\rceil),\quad
                   k=\lfloor v_0/(8R)\rfloor .                 \tag{U5}
$$
$X=2^j,\ V=\log X,\ P=1+V$，用这个 $k$ 计算该文原来的 $Y,L,S,T,F,J,R_m,W_*,G$。新范围记为 $U_j^\sharp(s)$，仍然取全部 $A^2 q^s\le G W_*$，$0\le s\le1/2$。则 (P10) 在新参数下仍包含于该范围，且
$$
 \mathcal E_s^\sharp(U_j^\sharp(s))\le e^{-T/2},\qquad
 \mathcal E_s^\sharp\left(\bigcup_{j\ge j_\sharp}U_j^\sharp(s)\right)
                                      \le j_\sharp^{-60}.       \tag{U6}
$$
$k$ 仍趋于无穷。因此 (C12) 第一行使用相应新余集，第二行改用 $\mathcal R_{-s}^\sharp$ 和 $j_\sharp^{40}$，两行与 GRH 一起仍推出原 T。新余集指全部 $p>4\cdot10^9,\ [h,g]>300001$ 的惰性素数中仅当 $j\ge j_\sharp$ 才删去 $U_j^\sharp(s)$，然后按 $D_p\le N$ 取真实重数。两行均须对每个正整数 $N$ 成立，**尚未证明**。这个版本的桥段和 $k$ 均有损失，不能同时使用 (C8) 的原入选范围和 (U3) 的新乘子。

**证明。** $b(q)\le B_0$。在 (C9) 对应的组内界中，$K_q$ 给出下面的总权
$$
        N_*(n)=\tau(n)^4\rho(n)^3(2B_0)^{\omega(n)} .
$$
即把原 $N(n)$ 再乘 $\tau(n)B_0^{\omega(n)}$。该函数次乘，$w=11/10$ 时 $N_*(n)^w\le\tau(n)^R$。但在每个素数幂上还用到
$$
   N_*(\ell^i)^w\le(16B_0)^2(i+1)^{7.7} \qquad (i\ge1).
$$
因此 (C10) 的指数 $2^{36}$ 可换成 $2^{48}B_0^2$。具体，上界所需的局部和除去 $(16B_0)^2$ 后至多
$$
       \sum_{i\ge1}\frac{(i+1)^{11}}{3^{i-1}}
           +2^{11}\sum_{i\ge1}i^{-1.3}<2^{40}.
$$
第一和从第 32 项起相邻比至多 $1/2$，第二和用 $1+10/3$。注意 (P3) 中应付的指数 12 与 $7.7+3$ 差为 1.3，若向上取整为 11 后再算差会丢掉收敛性。

在 $M/m$ 上按 (W8) 用原 $Y=X^{1/k}$，将 (C11) 中的 $b$ 改为 $b_*=(2k+1)R$。所得
$$
 \sum_p\sum_{m\mid[A,B]}R_m N_*(M)^w
 \le 2^{Rk}(e^4P)^{2^{48}B_0^2} X
       \left(8 P^{2^{b_*+1}}+\frac{2\cdot10^6 V^3}Y P^{2^{b_*}}\right)
 \le X e^{V^{0.41}} .
$$
确实 $v_0-1<\log_2 V$，且 $k\ge256,\ b_*+10\le(v_0-1)/3$。$2^{48}B_0^2<2^{b_*}$，因为 $b_*\ge v_0/4-R$。这些线性及对数比较在 $v_0=131072$ 即使把 $R$ 放宽为 $2(13+\log_2(v_0+3))$ 也成立，此后由导数比较成立。取对数后各项总计至多 $2^{b_*+10}\log P\le V^{0.41}$，用 $\log P\le V^{1/100}$。(P8) 保持原证明，因 $k$ 更小，$V^{1/16}\ge1000k$ 仍成立。于是 (C11) 后的 Hölder 和求和证明逐式适用，(P10) 选因子证明也只用到 $k\ge256$ 和 $S\le\sqrt Y$。这给出 (U6) 及所述对 T 的推论，后者使用 (U2) 和 $\Lambda_q\le\Delta\le a$。

**检验。** 同一脚本检查局部和及 $131072\le v_0<800000$ 的 668928 组取整。对 $v_0$ 更大者使用上文的不等式。

## 3. 首项常数不能在形式阶中下降（P-NTAIL-253 · NEGATIVE STRUCTURAL）

这里允许一端是一个原生素数 $p_0$，另一端是一组形式标签，每个给一对正奇阶。两端都使用**原**升序与 schedule C、(9) 的全部有序项与自项。§4 会在 GRH 下把形式端做成同一套真实素数的共同投影。两节都没有把这些阶认作原生阶。

给定有理 $0<\epsilon\le1$，置
$$
 \eta=\epsilon/100,\qquad
 B_\epsilon(a)=2^{(1-\epsilon)\log(a+e^e)/\log\log(a+e^e)}.
$$
对任意 $X=2^j,\ V=\log X,\ \log V\ge 10^8/\eta^2$，可取一颗 $X<p_0\le2X$ 的真实惰性素数作 $U$，以及同 top 的形式面板 $Z$，满足
$$
 \begin{split}
 \mathcal E_{1/2}^\sharp(U)&\le X^{-3/10},\\
      \sum_{x,y\in Z} B_\epsilon(a_{xy})Y_{xy}
                  &\le 2^{-80\eta k},\\
                  \mathcal Y(U,Z)&\ge2^{\eta k/2},
       \qquad k=\lceil(\log q)^4\rceil,\ q=\operatorname{top}(p_0).
 \end{split}                                                       \tag{U7}
$$
这里 $k$ 只在构造中使用，区别于 (U5)。因而即使在余集原价上加到 $B_\epsilon$ 倍，连同任一固定的 $q$ 幂次，也没有 (U2) 型的统一跨组上界。任意允许的 $0\le s\le1/2$ 都受此例限制。比较 (U3) 可见，**在这个明确定义的跨组问题中**，以 $\log 2$ 为自然对数首项常数是锐的。若有小 $a$ 例外，可取任意在紧区间有界的乘子，因右端构造中 $a_{xy}$ 一致趋于无穷。没有证明 T 为假。

### 3.1 选原生的一端

取 $Q_0=\lfloor V^{1/10}\rfloor$。由 [SMOOTH (P1)](SMOOTH.md) 的 $d=1$，窗内惰性素数超过 $X/(10V)$ 个，因 $Q_0\ge10^8,\ Q_0^8\le V\le Q_0^{12}$。去掉 $h_p\le X^{2/5}$ 者，个数至多 $4X^{4/5}$，按 $\prod_{n\le X^{2/5}}(9^n-1)$ 的二进长度即可。若余下 $q\le e^{\sqrt V}$，则 $M$ 有一个 $\ge X^{2/5}$ 的因子 $h_p$，其素因子均 $\le e^{\sqrt V}$。此类 $M$ 的数目至多
$$
 X e^{-2\sqrt V/5}\prod_{\ell\le e^{\sqrt V}}
                    (1-\ell^{-1+1/\sqrt V})^{-1}
 \le X e^{-2\sqrt V/5}(e^4(1+V))^9 <X/(100V).
$$
用 $\ell^{1/\sqrt V}\le e$、$-\log(1-t)\le3t$（$t\le2^{-3/4}$）及 [FIFTH §1](FIFTH.md)。故可取 $p_0$ 具有
$$
       H_0\ge X^{2/5},\qquad y=\log q>\sqrt V,\qquad y\le V .
$$
$M_0=(p_0-1)/2$。对 $n\le X$ 有 $\log\tau(n)\le3V/\log V$，分界 $\sqrt V$ 以下的贡献至多 $\sqrt V\log(3V)$，以上至多 $(2\log2)V/\log V$。又 $K_q(r_0)\le \tau(M_0)^{6+\log_2 b}(e^4(1+V))^2$。在给定起点，$b\le4+\log_2 V$，故
$$
 (7+\log_2 b)\,3V/\log V+8+2\log(1+V)\le V/10 .
$$
用 $\sqrt q\le L_{p_0}$、$\kappa_q=1$ 和 (C1) 的自项可得 (U7) 第一式。

### 3.2 一轴共用许多小素因子，另一轴分散

写 $l=\log k$。本节反复用到的宽松比较为
$$
 \begin{gathered}
 4\log y\le l\le4\log y+1,\qquad
 2\log l+4\le\eta l,\quad 1000 l^2\le\eta y,\qquad
                   10(y^2+1)\le \eta k .
 \end{gathered}                                                     \tag{U8}
$$
确有 $\log y\ge5\cdot10^7/\eta^2$，第一行后两处可分别比较 $\log l/l$ 与 $(4\log y+1)^2/y$ 的左端点（两者递减），取 $\log(1/\eta)\le1/\eta$、$e^t\ge t^{10}/10!$ 即足。最后用 $k\ge y^4$。

选 $k$ 个不整除 $M_0$ 的素数，全部在 $(kl^2,16kl^2]$ 内，令 $P$ 为它们的积。另取 $n=\lfloor q/(200y)\rfloor$ 个不整除 $M_0$ 的素数，都在 $(q/32,q/2]$，作池 $\mathcal L$。两段不交且均大于 31。可选性只需 $z\ge10^6$ 时 $(z,16z]$ 内至少 $4z/\log(16z)$ 颗素数。为证此事，写 $\theta(x)=\sum_{\ell\le x}\log\ell$。由 $\binom{2m}m\le4^m$ 得 $\theta(2m)-\theta(m)\le m\log4$，向上取 2 的幂逐段相加有 $\theta(x)\le4x$。又令 $m=\lfloor x/2\rfloor$，$\binom{2m}m\ge4^m/(2m+1)$，各 $\ell$ 的每个幂次在阶乘地板之差中贡献至多 1，故 $m\log4-\log(2m+1)\le\theta(x)+\sqrt x\log x$，给出 $\theta(x)\ge x/2$。相减即得。$M_0$ 最多有 $V\le y^2$ 个不同奇素因子，剔除后两段仍足够。

令
$$
 t=\lfloor\log P/y\rfloor,\quad
 b_1=\lfloor (1-4\eta)k\log2/y\rfloor,\quad
 Q=q^{b_1},\quad H=QP,\quad N=\lfloor P\,2^{-3\eta k}\rfloor .
$$
遍历池内 $t$ 元子集，记其素数积为 $R$。由 (U8) 有
$$
 \begin{gathered}
 kl\le\log P\le(1+\eta)kl,\qquad
 2^{(1-5\eta)k}\le Q\le2^{(1-4\eta)k},\\
 1\le t\le2kl/y\le\eta k,\qquad
                   P2^{-\eta k}\le R\le P .
 \end{gathered}                                                     \tag{U9}
$$
最后一式来自 $y+t\log32\le\eta k\log2$。所有 $R$ 互异，数量至少 $N$，因为
$$
 \log\binom nt\ge t\log(n/t)\ge\log P-y-t\log(400yt)
                                     \ge\log P-\eta k\log2 .
$$
用 $n\ge q/(400y)$ 和 $\log(401yt)\le2l$；第一步可逐项比较 $(n-i)/(t-i)\ge n/t$。

还可选 $N$ 个不同的 $R_i$ 使
$$
         \sum_{i\ne j}(R_i,R_j)\le N(N-1)2^{\eta k}.             \tag{U10}
$$
先固定一个 $R$，另一个独立均匀取。把 gcd 写成 $R$ 中每个素因子 $\ell$ 对应 $1+(\ell-1)\mathbf1_{\ell\mid R'}$ 的乘积。命中指定的 $d$ 个素因子的概率至多 $(t/n)^d$，故期望至多 $(1+qt/n)^t\le(401yt)^t\le2^{\eta k}$。去掉 $R'=R$ 这一最大值只会减小均值。无放回取 $N$ 个，再取期望即证。可用全枚举确定见证，不要求独立选择的所有 $R_i$ 同时两两满足该上界。

### 3.3 费用和全部自项

给 $Z$ 的第 $i$ 个标签取
$$
                      (h_i,g_i)=(QP, Q R_i).
$$
两轴含完整 $Q$，低位 lcm 为 $PR_i$。于是对所有 $i,j$，含 $i=j$，
$$
 \begin{split}
   g_{ij}^{\rm low}&=P(R_i,R_j),\qquad
   f_{ij}=P(R_i,R_j)/\max(R_i,R_j),\qquad a_{ij}=\max(R_i,R_j),\\
   Y_{ij}&=\frac{I(P[R_i,R_j]) (R_i,R_j)}
                   {Q^2 P\max(R_i,R_j)},\qquad
   Y_{ii}=\frac{2^{k+t}}{Q^2P} .
 \end{split}                                                       \tag{U11}
$$
这是用 $H_i/g_i=P/R_i$ 及 $H_i/h_i=1$ 直接算 (C1)。自项总和至多 $2^{(-1+8\eta)k}$，因 $N/P\le2^{-3\eta k}$，代入 (U9) 即得。异项也至多 $2^{(-1+8\eta)k}$，用 (U10) 得
$$
    \frac{2^{k+2t}\,2^{\eta k}\,2^{\eta k}N^2}{Q^2P^2}
       \le 2^{(1+2\eta+2\eta-6\eta-2(1-5\eta))k}.
$$
第一处 $2^{\eta k}$ 是分母 $\max(R_i,R_j)$ 的损失，第二处是平均 gcd 的损失。因此全组原价不超过 $2^{(-1+9\eta)k}$。函数 $\log x/\log\log x$ 在 $x\ge e^e$ 递增，$\log(P+e^e)\le(1+2\eta)kl,\ \log\log(P+e^e)\ge l$，得 (U7) 第二行。

两组之间，因 $(PR_i,M_0)=1$，有 $g=f=1$，$H_0\le X$，故一个方向的费用至少
$$
                \frac{2^k N}{X QP}\ge\frac{2^{\eta k}}{2X}
                               \ge2^{\eta k/2}.
$$
若只给一次 $q$，对纯 $(q,q)$ 的交叉会与自项相等；此处自项分母含 $Q^2$，交叉只含 $Q$，正是保证三条比较能同时成立之处。形式面板未指定任何一套变化的 targets，结论仅针对价格的蕴涵。

**检验。** `code/unmatched.py` 另用 92 个小面板检查独立与不放回 gcd 均值、$Q/q$ 比值和 (U11) 的 77556 个有序项。`python3 -I -B -S code/unmatched_test.py` 对 $\epsilon=1/n,\ 1\le n\le20000$ 核算主参数端点及自项、异项、交叉的幂次。上述巨大起点没有实际生成面板。

## 4. 两端都来自真实素数的共同截面（P-NTAIL-254 · CONDITIONAL）

假设 §2 逐字的 $\mathrm{GRH}_{9,25}$。仍取 §3 的参数和全部形式阶。第一颗 $p_0$ 可以选择在 (U6) 的 $U_j^\sharp(1/2)$ 内。其余 $N$ 对阶可以在 **$N$ 颗不同的真实惰性素数** $p_i$ 上，用两个正奇数 $J_9,J_{25}$ 一次实现，且
$$
 \begin{gathered}
 H^{32}<p_i\le4H^{64},\qquad
  \min(\operatorname{ord}_{p_i}9,\operatorname{ord}_{p_i}25)>H^{20},\\
 \operatorname{ord}_{p_i}(9^{J_9})=QP,\qquad
 \operatorname{ord}_{p_i}(25^{J_{25}})=Q R_i,\qquad
        J_9=J_{25}=1\bmod M_0 .                                \tag{U12}
 \end{gathered}
$$
两轴可用不同的幂，但**所有**标号上各自只取同一幂。不加投影时这 $N+1$ 颗真实素数在原 schedule C 下的原价 $\le X^{-3/10}+H^{-16}$。投影后的 $N$ 颗全部在 (U6) 的入选范围外，包括 $s=0$。若仅在整表中改这 $N$ 颗，仍满足全部 [SPLITTING (F6)](SPLITTING.md) 的上界，且小于等于 $k$ 的所有素数处的阶赋值未改。

这给出一个**信息限制**。即使保留素数本身、全部 (F6) 以及所有固定小素数处的两阶数据，并要求被代入的两阶来自共同幂，这些条件也不能单独把 (U2) 中的二进增长系数 1 改成 $1-\epsilon$。没有要求被改标签满足原来的逐素数 Euler 等式或原生整除。这两项会排除该构造。特别，不能将截面上的费用下界当作原问题的费用下界，亦未断言有实际覆盖。

### 4.1 载入惰性条件

以下给出用到的分裂下界，避免把 (F6) 的单侧误差直接反转。设 $Z=H^{64},\ V_1=\log Z$。对奇数 $3\le m\le H^5,\ u,v\mid m$，令
$$
 \Theta(m;u,v)=
 \sum_{\substack{p\le4Z,\ p\ \text{惰性}\\m\mid M_p,\ u\mid M_p/h_p,\ v\mid M_p/g_p}}
                 (\log p)(1-p/(4Z)).
$$
有
$$
 \left|\Theta(m;u,v)-\frac{Z}{uv\varphi(m)}\right|
                        \le10^7\sqrt Z V_1^3 .                  \tag{U13}
$$

**证明。** [SPLITTING §§1–2](SPLITTING.md) 中的 Mellin 和取 $X=Z$，在未去任何高次素数幂时，归一化的和为 $2Z/d$，绝对误差不超过 $5\cdot10^5\sqrt Z V_1^3$。在 $K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 上 $d=uv\varphi(m)$。还在 $K(i)$ 上使用一次，此时根式指数仍是奇数，cyclotomic 底域变成 $\mathbb Q(\zeta_{4m})$，由 [ZEROSETS (Z2)](ZEROSETS.md) 次数为 $2d$。核对延拓证明的参数，§1.1 中取 $\zeta_{4m}^i$ 的 $0\le i<\varphi(4m)$ 和同样 $3^{j/u},5^{k/v}$，整环的单项式基在所有嵌入下绝对值仍至多 15，有判别式上界 $(225\cdot2d)^{2d}$。无实嵌入。格与对偶、Gamma 因子和 (F2) 的边界证明只用次数和此上界，(F3) 也适用。$2d\le 2H^{15}\le Z^3$，故 (F7) 及积分常数保持不变。

对 $p\nmid30m$，(Z1) 给出归一化后的一次项为 $\log p$ 或 0。第二域相对第一域恰多要求 $4\mid p-1$。相减得到惰性的一次项，主项之差为 $Z/d$。由 (F3)，每域高次项总量至多 $2\sqrt Z\log(4Z)$，因为每个 $p\le2\sqrt Z$ 在所有可用幂上的总量至多 $\log(4Z)$。去掉 $30m$ 的素因子全部一次项，每域至多 $\log(30m)$。这不删 $\Theta$ 中的有效项，因 $m\mid M_p$ 已排除 $p\mid m$ 且惰性素数 $p>3$。合并误差给 (U13)。

### 4.2 取每颗素数的精确幂次

先选 $p_0$。在 §3.1 再用 [SPLITTING (F8)](SPLITTING.md) 的 $d_0=1$，去掉有一半指数大于 $e^{Q_0/25}$ 的标签，最多去掉 $15Q_0 X/V^2$ 个。仍有素数，且 $A_0\le e^{Q_0/25}$ 给出新 (P10)，因为 $4Q_0/25\le(1/2-2/k')V-2V^{7/16}$，其中 $k'$ 为 (U5) 中的整数。§3 的 $k$ 弃用 (U5) 的含义，仍为 $\lceil y^4\rceil$。

固定一个 $R_i$，写 $D=Q P R_i\le H^2$。令 $E$ 为所有 $\ell\le k$ 的奇素数和 $M_0$ 的所有奇素因子（去掉 $q$）去重之积。因此 $(E,D)=1$，$E$ 与池也互素，且
$$
            E\le k^k M_0\le H^2 .
$$
要求 $M_p=D w$，且
$$
          (w,E q P \prod_{\ell\in\mathcal L}\ell)=1 .          \tag{U14}
$$
先用 $\sum_{e\mid E}\mu(e)\Theta(De;1,1)$，其主项为
$$
          Z_0=\frac Z{\varphi(D)}
                    \prod_{\ell\mid E}\left(1-\frac1{\ell-1}\right)
                     \ge Z/(D E)\ge H^{60}.
$$
已有条件 $D\mid M_p$ 下，$e\mid w$ 等价于 $De\mid M_p$。然后在 $q,P$ 的素因子和池的全部素数 $\ell$ 上，分别去掉 $D\ell\mid M_p$ 者，仍对 $E$ 做同一包含排除。每次主项是 $Z_0/\ell$（$\ell\mid D$）或 $Z_0/(\ell-1)$（其余）。最后对每个 $\ell\mid D$ 的两个条件 $\ell\mid M_p/h_p,\ \ell\mid M_p/g_p$，分别以 $\Theta(De;\ell,1),\Theta(De;1,\ell)$ 去掉，每次主项是 $Z_0/\ell$。这里只用并集上界，不要求这些剔除条件独立。去掉的主项合计至多
$$
      3 Z_0\left(1/q+k/(kl^2)+64 n/q\right)< Z_0/4
$$
（$l=\log k$）。全部所用模数至多 $H^5$，总误差小于
$$
      10^7\sqrt Z V_1^3\,\tau(E)(1+3(1+k+n))
                 \le H^{36}.
$$
这里 $\tau(E)\le H^2,\ 1+3(1+k+n)\le H,\ 10^7 V_1^3\le H$。有效标签的 $w$ 满足 (U14)，且在每个 $\ell\mid D$ 处两轴都含 $M_p$ 的完整 $\ell$ 次幂。所以 $D\mid h_p,g_p$。

再去掉 $p\le H^{32}$ 和任一阶至多 $H^{20}$ 者。后者按 $\prod_{m\le H^{20}}(9^m-1)(25^m-1)$ 的二进长度至多 $10H^{40}$ 个；总权损失不超过 $H^{42}$。因每颗权重至多 $\log(4Z)$，尚有超过 $H^{56}$ 颗可选，故可逐个 $i$ 选择互异素数，$N\le H$。没有实际运行在这些起点的搜索。

### 4.3 两个共同的幂与原生数据

令 $w_i=M_{p_i}/(QP R_i),\ W=\operatorname{lcm}_i w_i,\ R_*=\prod_{\ell\in\mathcal L}\ell$。取正奇数
$$
 \begin{array}{lll}
      J_9=0\bmod WR_*, &\qquad& J_9=1\bmod M_0 QP,\\
      J_{25}=0\bmod WP, && J_{25}=1\bmod M_0 Q R_* .
 \end{array}
$$
每行两模数互素，由 (U14) 及池、$P$ 与 $M_0$ 互素得到，故可用 CRT。对 $p_i$，第一幂保留 $QP$，去尽 $R_iw_i$；第二幂保留 $QR_i$，去尽 $Pw_i$。这证明 (U12)。对任一固定 parity，中心化的两指数各乘对应奇数可写成原环面上的共同截面。它不包含所有状态。

原生面板中，$\tau(M_i)\le H^{1/10}$，对 $4H^{64}$ 用 §3.1 的约数对数上界即可。$M_0$ 也满足此界。含某一 $p_i$ 的每个有序项至多 $2H^{1/5}/H^{20}$，因 (C1) 的 $f$ 不超过两端中较小的 $H_p$。项数小于 $(H+1)^2$。原生 $p_0$ 的自项由 (U7) 上界，得到 §4 开头所称的小原价。在投影后对 $p_i$ 令 $X_i=2^{\lfloor\log_2p_i\rfloor}$。此时 $G\le M_i$，(P3) 中 $J(m)\le m$，故 $W_*\le FL\le\sqrt{X_i}$。但
$$
              (A_i')^2=(M_i/H)^2\ge X_i^2/(4H^2)>X_i^{3/2}.
$$
因而不满足入选条件。$M_i$ 无 $\le k$ 的素因子，故这些小素数处的阶赋值完全未动。所有新整除测试若无变化，仍用原表的 (F6)。若 $(Y,2Y]$ 命中任何改标，$Y>H^{32}/2$，则新增对数权至多 $N\log(4H^{64})\le H^2\le\sqrt Y$。用 [QUARTER §4](QUARTER.md) 检查过的 $22000$ 的余量即可保留全部 (F6) 测试。这里说的保留是上界，未宣称保留原域的函数方程或 (U13) 的等号。

### 4.4 小窗核验（P-NTAIL-255 · FINITE COMPUTATION）

`python3 -I -B -S code/unmatched_test.py` 在 $p\le200000$ 上对五组 $D,E$ 及三种分裂条件用了 14823 个包含排除比较，查出 376 个保留例、29 个主项比例测试。`python3 -I -B -S code/unmatched.py` 另取 $q=83,Q=83^2,P=7\cdot11\cdot13$，池为 $17,19,23,29,31,37,41,43,47$。每个 $R_i<P$ 的二元素积，逐奇数 $w<10^5$ 搜索，要求与 $3\cdot5\cdot qP R_*$ 互素。对 $p=1+2Dw,\ D=Q P R_i$ 直接查 $p<D^2$ 且对 $x=9,25$ 皆有
$$
 x^{Dw}=1\bmod p,\qquad
          (x^{Dw/\ell}-1,p)=1 \quad(\ell\mid D,\ \ell\text{ 素}).
$$
每个素因子上的阶含 $D$，故其大小超过 $\sqrt p$，证明 $p$ 为素。取第一颗成功者。21 组全部成功，最小和最大 $(p,R_i,w)$ 为 $(521177498843,713,53)$ 与 $(4882137702443,589,601)$。第一端 $p_0=167$，两轴原生阶为 83。按 §4.3 取两个 202 bits 的奇幂（使用 $a\cdot(a^{-1}\bmod b)$，偶数时加 $ab$），核对每颗真实阶、两个投影阶、首端保持、441 个有序价格、交叉与对角之比 83。共有 2167 个发生变化的联合半指数整除测试参数，均含大于 5 的素因子。脚本对每个成功素数再用 fibrekit 核阶。此测试只验证共同幂与价格恒等式，不是 (U7) 里巨大参数的实例。
