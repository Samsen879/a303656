# 只给例外标签付一次 inflation

## 1. 为什么换到 (12)

沿用 [GRH §2](GRH.md) 的 $M,A,B,H,D,q,L_p,r_p,I,\kappa$ 和原 schedule C。另写
$$
 C=(A,B)=M/D,\quad f=\min(h,g),\quad \tau(n)=\#\{d:d\mid n\},\quad
 \omega(n)=\#\{\ell:\ell\mid n,\ \ell\text{ 素}\}.
$$
令 $X=2^j,\ V=\log X,\ P=1+V$。本篇只在 $X<p\le2X$、$p>3$ 惰性素数中计数。以下附加假设记为 $\mathrm{GRH}_{9,25}$。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在 [D-CRIT §§2–5、10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 给定的任意**同一个全体历史**上，记
$$
 {\cal N}(U)^2=\sum_q\kappa_q\mathbb E_{P_{q^-}}\alpha_{U,q}^2 .
$$
$U$ 只是待估子面板，$\alpha_{U,q}$ 是真实坏并集的条件比例，$P_{q^-}$ 仍由此前全部 targets 和原事件决定。按 (12) 的 Cauchy 论证，有限个子面板并的 $\mathcal N$ 不超过各自之和。可在任意历史下用
$$
 {\cal N}(U)^2\le Y(U)\le\mathcal E(U),\qquad
 {\cal N}(U)^2\le\sum_{p\in U}\kappa_{q_p}I(r_p)\mu(F_p(z_p))
         \le\frac{8}{3X}\sum_{p\in U}A_p I(M_p).                  \tag{8a}
$$
第一条是 D-CRIT (5)、(9) 和 P209，第二条逐点用 $\alpha_{U,q}^2\le\alpha_{U,q}\le\sum\tau_p$，对每颗标签各用一次 D-CRIT (4)，再用 $\mu(F_p)\le1/H,\ M\ge X/2$。不在 $P_{q^-}$ 下主张独立性。即使 $z_p=0$ 给出整线，也照用 (8a)。下文的目标是**实际二阶矩的 (12) 接口**。第二条不用于给 T 的原价 $Y$ 定上界。

## 2. 低模数的权与两个例外界（P-GRH-05 · CONDITIONAL）

设 $0<\eta\le1/4,\ b\ge2,\ \beta\ge1$，
$$
 \begin{split}
  \rho&=\eta\beta-(1-\eta)\log b>0,\quad
  V\ge\max(100,16e^\beta/(5\eta)),\qquad
  Z=X^{1/4-\eta/2}/P,\\
  E(t)&=\sum_{k\ge1}\frac{t^k}{k\cdot k!},\qquad
  D_0=e^{9b}\left(b^{\lceil2/\eta\rceil}
       +\frac{b^2}{1-e^{-\rho}}\exp\!\left[\beta+\frac{8b}{5}(1+E(\beta))\right]\right),\\
  s&=\log_2 b-1,\qquad \Xi=2D_0 P^{2b}/V,\qquad
  F_p^*=2^{\omega(A_p)+\omega(M_p/A_p)} .
 \end{split}                                                     \tag{9}
$$
$F_p^*$ 是数，与坏事件 $F_p(z_p)$ 无关。假设 §1 的 $\mathrm{GRH}_{9,25}$。则
$$
 \boxed{\qquad
  X^{-1}\sum_{A\le Z} A(F_p^*)^{1+s}\le\Xi .
 \qquad}                                                        \tag{10}
$$
给任意 $w\ge1,\ 1\le y\le X^{\eta/4}$，令 $K=16\cdot 2^{4/\eta}w y^{1/4}$。有
$$
 \boxed{\quad
 X^{-1}\!\!\sum_{\substack{A\le Z\\ F_p^*>w\ \mathrm{or}\ \tau(M)>K}}
                       A I(M)\le \Xi w^{-s}+54 w P^2/y .
 \quad}                                                         \tag{11}
$$
这类项直接用 (8a) 第二条。剩下的标签可同时用 $I(M)\le w,\tau(M)\le K$。这里的 $b$ 是实数，不要求是 $2$ 的整数次幂。

### 2.1 固定模数的计数

若 $a,d$ 是正奇数且 $a^2d\le\sqrt X/P^2$，则
$$
 \#\{A=a,\ d\mid M/a\}\le \frac{2X}{V a\varphi(a)\varphi(d)} .    \tag{12a}
$$
确实，用 [P-GRH-03 (3)](SPLIT.md)，此处和 §2.3 只要求 $(m,u,v)=(ad,a,1),(ad,1,a)$ 两组在 §1 列出的两域 Dedekind zeta 的 GRH。两种轴序分别计，次数 $a\varphi(ad)\le a^2d$，对数因子 $\le\log(60a^2d)\le V/2$。除以 $V$ 前，单一轴序相对于 $X/(a\varphi(ad))$ 的系数至多
$$
              29/40+1/(2X)+9 V/(4P^2)<1 .
$$
用 $\varphi(ad)\ge\varphi(a)\varphi(d)$ 即得。后面取 $a=A\le Z$，$d\le X^\eta$；分裂模数里保留的是 $ad$，包括公共因子的全部重数。

### 2.2 小素因子前缀

目标是构造支撑在 $d\le X^\eta$ 的非负权 $c(d)$，使
$$
 b^{\omega(n)}\le\sum_{d\mid n} c(d)\quad(n\le X),\qquad
 \sum_d\frac{c(d)}{\varphi(d)}\le e^{-5b}D_0 P^b .              \tag{12b}
$$
相较 [P228 (D1)](../n-tail-20261213/FIFTH.md)，这里用**整个**前缀作为一个带权约数，保留余下部分的长度。另按 $\theta(t)$ 积分以控制常数。

把 $n$ 的不同素因子递增排列，仅取乘积不超过 $X^\eta$ 的最长前缀，记乘积为 $d$。$m_0=\lceil2/\eta\rceil$。若取完，或第一颗未取素数 $\ell$ 满足 $V/\log\ell<m_0$，则 $b^{\omega(n)}\le b^{m_0} b^{\omega(d)}$。其余情形设 $m=\lfloor V/\log\ell\rfloor\ge m_0$，$z=X^{1/m}$。则
$$
       d>X^\eta/\ell\ge X^{\eta-1/m},\quad P^+(d)\le z,\quad
       \omega(n)-\omega(d)\le (1-\eta)(m+1)+1.
$$
最后一式因未取素数都至少为 $\ell$，其积小于 $X^{1-\eta}\ell$。于是可选
$$
 c(d)=b^{\omega(d)}\left(b^{m_0}+
 \sum_{\substack{m\ge m_0,\ d>X^{\eta-1/m}\\P^+(d)\le X^{1/m}}}
                    b^{(1-\eta)(m+1)+1}\right)
$$
仅在 $d\le X^\eta$ 平方自由时使用，其他处为零，$P^+(1)=1$。$m$ 和实为有限，因非空时 $\eta V/2<\log d\le\theta(z)\le8z/5$，故 $z>5\eta V/16\ge e^\beta$。此处用 [EXCESS §3](../n-tail-20261213/EXCESS.md) 对所有实 $z\ge1$ 的初等界 $\theta(z)=\sum_{\ell\le z}\log\ell\le8z/5$，这里及以下的 Euler 乘积只取素数。

基项的 Euler 乘积 $\prod_{\ell\le X}(1+b/(\ell-1))$ 由 $(1+1/(\ell-1))^b\ge 1+b/(\ell-1)$ 和 P228 §1 中 $X\ge2$ 的 $\prod_{\ell\le X}(1-1/\ell)^{-1}\le e^4 P$ 控制为 $(e^4P)^b$。对固定 $m$ 在 $d>X^{\eta-1/m}$ 处付 $d^\gamma e^{\beta-\beta\eta m}$，其中 $\gamma=\beta/\log z\le1$。Euler 乘积对基项增加的对数至多
$$
 \sum_{\ell\le z}\frac{b(\ell^\gamma-1)}{\ell-1+b}
 \le b\sum_{\ell\le z}\frac{\ell^\gamma-1}{\ell}
 \le\frac{8b}{5}(1+E(\beta)).
$$
事实上 $f(t)=(t^\gamma-1)/(t\log t)=\int_0^\gamma t^{u-1}du$ 在 $[1,z]$ 递减，$f(1)=\gamma$。对 $\theta$ 分部求和给 $(8/5)(f(1)+\int_1^z f)$，换元后积分是 $E(\beta)$。按 $m$ 的几何比 $e^{-\rho}$ 求和即得 (12b)。

由 (12a) 对 $d\mid M/a$ 求和及 $2^{1+s}=b$，只需再估
$$
 \sum_{a\le Z}\frac{b^{\omega(a)}}{\varphi(a)}
 \le\prod_{\ell\le X}\left(1+\frac{b\ell}{(\ell-1)^2}\right)
 \le e^{5b}P^b .
$$
除前面的基项外，局部比值至多 $\exp(b/(\ell(\ell-1)))$，因为 $\ell-1+b\ge\ell$，且 $\sum_{n\ge2}1/(n(n-1))=1$。合并得 (10)。

### 2.3 重复幂不必按所有约数计数

置 $J(n)=\prod_{\ell}\ell^{\lfloor v_\ell(n)/2\rfloor}$。对奇 $n$，
$$
                       \tau(n)\le4\cdot2^{\omega(n)}J(n)^{1/4}.     \tag{12c}
$$
对 $\ell^e\Vert n$，$k=\lfloor e/2\rfloor$，$(e+1)/2\le k+1$。$\ell\ge17$ 时用 $k+1\le2^k$。其余 $\ell=3,5,7,11,13$ 上 $(k+1)\ell^{-k/4}$ 在 $k=3,2,1,1,1$ 分别取到最大，逐项比 $(k+2)/((k+1)\ell^{1/4})$ 即知。五个最大值乘积的四次方为 $96^4/(3^3 5^2\cdot7\cdot11\cdot13)<4^4$。

在 (11) 先用 $I(M)\le F_p^*$ 和 (10) 处理 $F_p^*>w$。其余令 $a=A,\ N=M/a$，$N_0$ 为 $N$ 中素数 $\le X^{\eta/4}$ 的全部幂次部分。$N/N_0$ 带重至多有 $4/\eta$ 个素因子。由 (12c) 及次乘性，
$$
 \tau(M)\le16\cdot2^{4/\eta} F_p^*
                          (J(a)J(N_0))^{1/4}.
$$
若 $\tau(M)>K$，取 $u=J(a)$。若 $u\ge y$，取 $v=1$；否则从 1 起逐次乘入 $J(N_0)$ 的素因子，直到 $uv\ge y$。得到 $u^2\mid a,\ v^2\mid M/a,\ v\le yX^{\eta/4}\le X^{\eta/2}$。应用 (12a) 时的 $d$ 为 $v^2$。

用 $\sum_{t\le X}1/\varphi(t)\le eP$，由 $t/\varphi(t)=\sum_{l\mid t}\mu^2(l)/\varphi(l)$ 逐素数幂展开，因 $\prod_\ell(1+1/(\ell(\ell-1)))\le e$。再用 $\varphi(v^2)=v\varphi(v)$，这一部分的归一化和至多
$$
 \frac{2w}V \sum_{\substack{u,v\le X\\uv\ge y}}
       \frac1{\varphi(v^2)}\sum_{a\le Z,\ u^2\mid a}\frac1{\varphi(a)}
 \le\frac{2w(eP)^3}{V y}\le 54 w P^2/y .
$$
不要求 $u,v$ 互素，两个集合的和已覆盖全部例外。这就证明 (11)。

### 2.4 可直接代入的参数和重放

以下每行均满足 (9) 条件且 $\Xi\le e^c P^{2b-1}$。$s$ 一列只是下界，故 (11) 的第一项可以换用该列。

|$\eta$|$b$|$\beta$|$s\ge$|$V\ge$|$c$|
|---:|---:|---:|---:|---:|---:|
|1/4|3|17/5|1/2|512|100|
|1/5|5/2|15/4|3/10|1024|100|
|3/20|5/2|53/10|3/10|5000|250|
|1/10|9/4|37/5|1/6|55000|1000|
|1/20|17/8|29/2|1/12|200000000|550000|

在本目录运行 python3 -I -B -S code/moments.py。表格全用有理比较，$1/(1-e^{-\rho})\le1+1/\rho$。对数先提取 2 的幂，在 $[1,2]$ 用 $t=(x-1)/(x+1)$ 的奇次级数前 32 项，余下不超过 $2t^{65}/(65(1-t^2))$。$e^\beta$ 和 $E(\beta)$ 取到 100 次，首遗漏项以后用公比 $\beta/101$ 的几何上界。代码对 30000 个奇数检查 (12c)，前缀覆盖三个分支分别核 32、119968、346 次。对 11526 个实际惰性素数核 86886 个分裂约束和 2069 个平方因子选择。小窗只检验代数步骤。

## 3. 对 (12) 有效的长轴起点（P-GRH-06 · CONDITIONAL）

设 $J=524288=2^{19}$，$X=2^j,\ V=\log X,\ P=1+V$，令
$$
 R=\sqrt V,\quad u=39R/25,\qquad
 \mathcal L_j=\{p:A\le X^{1/8}\exp(-u/4)\}\quad (j\ge J).
$$
在 §1 的 $\mathrm{GRH}_{9,25}$ 下，对每个有限面板、parity、整套固定 targets 和**同一**先前历史，
$$
 \boxed{\qquad
          {\cal N}\left(\bigcup_{j\ge J}\mathcal L_j\right)
                 \le 2\cdot10^{-6}.
 \qquad}                                                        \tag{13}
$$
同上，集合均与该面板取交。这个起点是窗号。$\mathcal L_j$ 包含 P212 的 $k=100$ 时 $A\le X^{0.115}$ 的整个范围，因为 $0.39/R<0.01$。与 (W6) 的差别是使用 (8a) 的真实并集二阶矩，只有 §3.2 的子集直接在原价上获得上界。没有使用修改事件或改变轮序的构造。

### 3.1 保留共享的 inflation

对同窗任意子集，用 P209 (W1)–(W2) 的 $\mathcal E$ 和 $j(d)$（本小节的函数 $j(d)$ 与窗号无关）有
$$
 \mathcal E(U)\le \frac{16P}{3X}
      \sum_{p\in U}\frac{A_p^2}{q_p}\, I(r_p)\tau(r_p).          \tag{14}
$$
先以 $1/H\le2A/X,\ \kappa_q\le4/3$ 及 $AA'\le(A^2+(A')^2)/2$ 对称化。对固定一行用
$$
 \sum_{p':q_{p'}=q} I(r')\frac{(r,r')}{I((r,r'))}
       \le\sum_{d\mid r} j(d) I(d)
                           \sum_{n\le X/(qd)} I(n)
       \le (X/q)P\tau(r).
$$
因 $d\mid r'$ 时 $M'=qdn$，每个 $n$ 至多对应一颗，$I(r')\le I(d)I(n)$，$I(n)$ 在偶数上按奇部定义，$\sum_{n\le t}I(n)\le\sum_{n\le t}\tau(n)\le t(1+\log t)$ 对 $t\ge1$ 成立。P209 给 $0\le j(d)\le d/I(d)$。再乘另一端 $I(r)$，即得 (14)。它也保留了大 $q$ 时的实际因子数，下面仅在已先限制 $I,\tau$ 的部分使用。

### 3.2 大 top

取
$$
 Y=e^u,\qquad w=e^{200}P^{12},\quad y=e^{28}wP^4,\quad
 K=2^{20}w y^{1/4}.
$$
$V\ge360000,\ R\ge600$，有 $y\le X^{1/16},\ e^{u/4}\ge P$，所以 (9) 表第一行可用。以下将 $F_p^*>w$ 或 $\tau(M)>K$ 称为例外。非例外中 $q\ge Y$ 的记作 $\mathcal G_j$。

本小节对每对 $(a,b)$ 使用 [P-GRH-03 (3)](SPLIT.md)，也在后文复用：$a,b$ 为奇正整数，$m=[a,b]\le X$。调用 $(m,a,b),(m,b,a)$ 的两族 Dedekind zeta 的 GRH。$\log(4dc)\le\log(60 X^3)$，因此
$$
 \#\{a\mid A,\ b\mid B\}\le
      \frac{2X}{Vab\varphi(m)}+30\sqrt X.                       \tag{15}
$$
同式允许再要求奇数 $m$ 为 $[a,b]$ 的倍数、$m\le X$ 且 $m\mid M$，此时取该 $m$ 的两组数域。由 P209 (W4)，每颗取 $a=A$ 及一因子 $b\mid B,\ a\le b\le aq$。于是
$$
       A^2/q\le\min(a^2/Y,a^3/b).
$$
对 (15) 主项用第一端，因 $a/b\le1$，按 $m$ 合并的剩余和至多
$$
 \sum_{m\le X}\frac{\tau(m)^2}{\varphi(m)}\le(eP)^4 .
$$
这是 $\tau(m)^2$ 不超过四因子有序分解数（P212 (W7)），再用 $\varphi$ 的超乘性和 §2.3。对误差用另一端，$\sum_{a\le X^{1/8}e^{-u/4}}a^3\le\sqrt X/Y,\ \sum_{b\le X}1/b\le P$。故 (14) 给出
$$
 \mathcal E(\mathcal G_j)
 \le\frac{16P w K}{3Y}\left(\frac{2(eP)^4}{V}+30P\right)
 \le800\,wK P^4 e^{-u}
 \le\exp\{-48-1.4(R-600)\}.                                      \tag{16}
$$
末式取对数，至多 $478+32\log P-1.56 R$，在 $R=600$ 小于 $-48$，导数至多 $64/R-1.56<-1.4$。

### 3.3 小 top 的光滑因子

对全部 $p\in\mathcal L_j,\ q<Y$，$D/(D,A)\mid M/A$，其素因子皆小于 $Y$，而
$$
     D/(D,A)\ge X/(2 A^2)>X^{1/4}.
$$
按任意顺序乘入其带重素因子，到下一项将超过 $X^{1/4}$ 时停，得
$d\mid M/A,\ X^{1/4}/Y<d\le X^{1/4}$。由 (12a)，本小节只调用 $(Ad,A,1),(Ad,1,A)$ 的两族 Dedekind zeta 的 GRH。设 $\gamma=11/(2u)<1/4$。忽略非例外以外的标签后，
$$
 \begin{split}
 X^{-1}\!\sum_{p\in\mathcal L_j,\ q<Y,\ {\rm 非例外}} A I(M)
 &\le \frac{2w eP}{V}
       \exp\{11/2-11V/(8u)\}
        \prod_{3\le\ell\le Y}
         \frac{1+\ell^{\gamma-1}/(\ell-1)}{1-\ell^{\gamma-1}}\\
 &\le \exp\{-56-0.8(R-600)\}.                                 \tag{17}
 \end{split}
$$
乘积来自 $d^\gamma/\varphi(d)$，只取奇素数。基分母的乘积上界为 $e^4(1+u)$。分母对数的一次增量 $\sum(\ell^\gamma-1)/\ell$ 由 §2.2 估为 $(8/5)(1+E(11/2))< (8/5)\cdot58$。二次以上的总对数至多 $\sum_{\ell\ge3}\ell^{-3/2}<2$，因为 $x=\ell^{\gamma-1}<1/2$ 时 $\sum_{i\ge2}x^i/i\le x^2$。分子总对数至多 $(3/2)\sum_{n\ge3}n^{-7/4}<2$。于是整式对数至多
$$
     \log 6+200+12\log P+\log(1+u)+11/2+8+(8/5)\cdot58
                  -11 R/(8\cdot1.56).
$$
在 $R=600$ 小于 $-56$，以后导数至多 $25/R-11/(8\cdot1.56)<-0.8$。

### 3.4 合并跨窗项

剩余例外由 (11) 表第一行，$s\ge7/12$ 因 $3^{12}>2^{19}$，得到
$$
 X^{-1}\sum_{\mathcal L_j\ {\rm 例外}}A I(M)
 \le(e^{100-200\cdot7/12}+54e^{-28})P^{-2}<10^{-7}P^{-2}.          \tag{18}
$$
对 (16) 用 $\mathcal N$ 三角不等式，贡献至多 $2600 e^{-24}$。对 (17) 与 (18) 的合并集合用一次 (8a) 第二条，全部窗只开一次平方根。具体对 $c\ge0.7$，用单调积分和变量 $R=\sqrt{j\log2}$，
$$
 \sum_{j\ge J} e^{-c(R-600)}
 \le1+\frac2{\log2}(600/c+1/c^2)<2600,\qquad
 \sum_{j\ge J}P^{-2}\le\frac1{(J-1)(\log 2)^2}<5\cdot10^{-6}.
$$
故总范数至多
$$
 2600e^{-24}+\left(\frac83
                (2600 e^{-56}+5\cdot10^{-13})\right)^{1/2}
       <2\cdot10^{-6}.
$$
这一步包含任意不同窗、不同组的交叉项，且没有对 $Y$ 使用 Cauchy。

**自检。** 在本目录运行 `python3 -I -B -S code/long.py`。端点验证采用 §2.4 的有理级数，指数函数取至 200 次。对 $6\le j\le17$ 的 11518 颗惰性素数，核了 (14) 的 83530 个有序项及每一行。以 $Y=5,17,37,101$ 做小窗代数测试，抽取 2484 个合格光滑因子，逐个验证 $Ad\mid M$。未把 (13) 的最终界应用到这些小窗。
