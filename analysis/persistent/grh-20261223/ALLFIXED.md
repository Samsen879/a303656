# 同一素数处的所有固定域与混合方向

## 1. 子域逐层分解（P-GRH-103 续，PROVED）

在 [CYCLICGAP (2907)](CYCLICGAP.md) 中只需乘数上的奇阶循环群。这里去掉循环、阶数及核的限制。以下 $\ell$ 是任一奇素数，取
$$
 C=\mathbb Q(\zeta_\ell),\quad C'=C(i),\quad
 K=C(9^{1/\ell},25^{1/\ell}),\quad L=K(i).
$$
令 $P=\mathbb P^1(\mathbb F_\ell)$。对 $w=[a:b]\in P$ 令 $E_w=C((9^a25^b)^{1/\ell})$，$E'_w=E_w(i)$，正实根。每个量 $f$ 的两种差写作
$$
      f_w^+=f_{E_w}-f_C,\qquad
      f_w^-=f_{E'_w}-f_{C'}-f_{E_w}+f_C .
$$
用 [RAYTRACE (2826)](RAYTRACE.md) 写
$\mathcal G=\operatorname{Gal}(L/\mathbb Q)=V\rtimes T$，
$V=\mathbb F_\ell^2$，
$T=\mathbb F_\ell^\times\times\{1,-1\}$，前分量标量乘，后分量为 $i$ 的符号。任取 $H\le\mathcal G$，取
$$
 W=H\cap V,\quad J=\operatorname{im}(H\to T),\quad
 d=|\operatorname{im}(J\to\mathbb F_\ell^\times)|,\quad
 \delta=\mathbf1_{(1,-1)\notin J},\quad
 C_J=(C')^J,\qquad F_H=L^H.
$$
用 $w\perp W$ 表示 $ax+by=0$ 对每个 $(x,y)\in W$ 成立。

**分解。** 对次数、极点重数、实嵌入数、判别式绝对值的对数、每个 $-\zeta'/\zeta$ 系数和每个 $0<\Re\rho<1$ 的真零点重数，有
$$
 \boxed{\quad
 f_{F_H}=f_{C_J}+\frac1d\sum_{w\perp W}(f_w^++\delta f_w^-).
 \quad}                                                            \tag{2912}
$$
对 $\Re\rho>1/3$ 的重数，
$$
 \boxed{\quad f_w^\pm\in(\ell-1)\mathbb Z_{\ge0}.\quad}              \tag{2913}
$$
给定 $p\nmid30\ell$ 时，各域同用一对局部底数决定 $\mathcal G$ 中的类，未分歧系数的 (2912) 仍成立。允许按素数改，幂次必须同源。坏素数处仍取真系数。$H$ 取遍全部子群，包括 $J$ 是非平凡符号映射的图的情形。以上无 GRH 假设。

### 1.1 置换计算

在 $V/W$ 上，$H/W$ 的仿射作用固定一点，取零点的各个像之和除以 $|J|$ 即可，因 $\ell\nmid |J|$。平移这个原点后 $H=W\rtimes J$。每个 $g=(x,r,e)$ 在 $\mathcal G/H$ 的不动点数记为 $D_H(g)$。若 $(r,e)\notin J$，不动点数和圆分项都为 0。若在 $J$，逐个 $T/J$ 陪集求解 $(1-r)y=x\bmod W$。$r\ne1$ 时唯一解，$r=1$ 时解数为 $|V/W|\mathbf1_{x\in W}$。故
$$
 D_H(g)-[T:J]\mathbf1_{(r,e)\in J}
   =\frac{\ell-1}{d}\mathbf1_{r=1}(1+\delta e)
                   \sum_{w\perp W}(\ell\mathbf1_{w(x)=0}-1).
                                                                    \tag{2914}
$$
这里 $w(x)$ 用任一代表取值。行和恰为 $|V/W|\mathbf1_{x\in W}-1$，将商空间的非零加性角色按直线求和即得。$r=1$ 且 $(1,e)\notin J$ 时右边因 $1+\delta e$ 为零。只取 $E_w$ 和 $C$ 的差得到 $(\ell-1)\mathbf1_{r=1}(\ell\mathbf1_{w(x)=0}-1)$，再取上述第二差即多乘 $e$，故 (2914) 给出 (2912) 的置换版本。代入单位元和复共轭得次数和实嵌入数，常数 1 自动相符。

### 1.2 解析部分与坏素数

先按 [MULTIPLICITY §3.2](MULTIPLICITY.md) 在除有限多个素数以外代入 Frobenius 的每个正整数幂。取 $d$ 倍的 (2912) 左减右作为 zeta 函数乘积的整数指数，得一个有限 Euler 商。按该文 §3.1（其整生成元和理想格只用该处给出的有限 Galois 群与真子域），这给全部开带内重数的 (2912)。对 $p\nmid30\ell$ 的任意指定类，(2914) 直接给系数版。真实 Frobenius 在这些素数上有效，见 [CYCLICPRIMES §3](CYCLICPRIMES.md) 的未分歧陪集证明，或在 [SUBFIELD §1.2](SUBFIELD.md) 的判别式为单位的格上同时约化。

为核对坏素数、混合实复签名和判别式，补足所用的函数方程。取该文 MULTIPLICITY §3.1 的坐标和基本域，$n=[F:\mathbb Q]$，$r_1$ 个实嵌入、$r_2$ 对复嵌入，$D=|\Delta_F|$。在 $\Theta_{\mathfrak c}$ 中给每个坐标平方另乘 $d_i$，再将所有长度除以 $(\sqrt D N\mathfrak c)^{1/n}$。格的协体积成为 1。按迹配对，对偶恰为 $\mathfrak c^\vee$ 同样归一后的格在复坐标取共轭，因为复坐标内积为 $2\Re(z\bar z')$，且 $\sqrt D N\mathfrak c^\vee=1/(\sqrt D N\mathfrak c)$。将归一的 theta 减 1，在基本域积分，按各理想类求和，除以该处常数 $w d_r/(2^{r-1}n)$，记为 $Q(t)$。换代表只平移 $y$，单位的转角不入平方模，故无影响。基本域的总体积除同一常数后（含类数）记作 $b$。对偶置换理想类，$y\mapsto-y$ 仍可积分，于是
$$
 Q(t)+b=t^{-n/2}(Q(1/t)+b),\qquad
 \gamma_F(s)=(\pi^{-s/2}\Gamma(s/2))^{r_1}
               ((2\pi)^{-s}\Gamma(s))^{r_2}.
$$
由该处 Mellin 积分，新增 $d_i$ 使每个复处多出 $2^{-s}$，长度因子给 $(\sqrt D N\mathfrak c)^s$。断开于 1 得
$$
 D^{s/2}\gamma_F(s)\zeta_F(s)=
 \frac{2b}n\left(\frac1{s-1}-\frac1s\right)
 +\int_1^\infty Q(t)(t^{ns/2}+t^{n(1-s)/2})\,\frac{dt}t .          \tag{2915}
$$
各个无穷端按同处的收敛论证，或直接对任意实 $a>1$ 用 $Q\ge0$ 和 $s=a$ 的收敛压住含 $1-a\le\Re s\le a$ 的整条带。故有精确反射。上面的有限商中次数、实嵌入数同时消去，所以两个 Gamma 因子分别消去。按 [LAYERS §1.1](LAYERS.md) 的最大指数检验，商恒为 1，判别式对数的有符号和为 0，包含全部坏素数的系数版也成立。

### 1.3 真重数的逐线非负性

在 $C$ 上的群 $V\times\{\pm1\}$ 用 RAYTRACE §4 同一个有限删点集和 $Z_\lambda$。按非平凡平移角色所在的直线 $w$ 而非两个投影的阶分组。$E_w$ 只保留 $w$ 中角色、符号平凡；$E'_w$ 另保留符号非平凡者。减去圆分项正好各去掉平移角色为零的一项。于是两差分别是沿该线非零点、固定符号的 $\operatorname{ord}_\rho Z_\lambda$ 之和。该文 (2827) 证明的全纯性在 $1/3<\Re\rho<1$ 适用，每项非负。标量群在每条线非零点上传递，值相同，因此得到 (2913)。任意 $J'\le J$ 时 $C_{J'}$ 重数逐点包含 $C_J$ 的重数，由模 $4\ell$ 的普通 Dirichlet 角色在 $\Re s>0$ 的同一分解。这与 (2912) 一起也给各层在母域中的重数包含。

### 1.4 有限复核

[allfixed.py](code/allfixed.py) 对 $\ell=3,5,7,11$ 逐个生成 $T$ 的子群，与 $V$ 的各子空间组合，取一次非零平移的共轭。在陪集代表上直接求不动点数，逐元素核 (2914)；另将每个子群的全部不动点数相加，须得 $|\mathcal G|$。共检查 334 种组合（含 70 种 $J$ 为非平凡符号图），411480 次逐元素比较。在奇素数 $\ell\le47$ 的 10462 个向量上另核两轴以外行和的直积式及两种符号。这不把数值检验当作对真重数的判定。

~~~sh
python3 -I -B -S code/allfixed.py | cmp - code/receipts/allfixed.txt
~~~

## 2. 同时读取每条直线和所有固定域（P-GRH-142 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

对 [JOINTBAND (2828)](JOINTBAND.md) 的两个窗、$\Delta_i$ 和同一面板 $E$，可以保留 (2783)–(2785)、(2828)–(2829) 以及 [CYCLICGAP (2906)](CYCLICGAP.md)，并在**每个** $\ell\in\Delta_i$ 对 (2912) 的**所有子群同时**要求以下条件。

1. 给出 $(\ell-1)$ 倍数重数的两组非负对称点列 $\sigma_w^\pm$，每组在 $P$ 上逐线标记。$C_J$ 取真实零点的计数测度 $\mu_{C_J}$。记 $X=X_i,\ V_i=\log X,\ B=\log(4X)$。用
$$
    \mathcal Z_{F_H}=\mu_{C_J}
        +\frac1d\sum_{w\perp W}(\sigma_w^+ +\delta\sigma_w^-)          \tag{2916}
$$
   取整数重数，点列随域包含而逐点包含。与 (2828) 重叠的点列完全相同。各域保持实际次数、判别式、签名与极点数。局部系数用 (2914) 的同一张局部表。
2. 在 $[-B,B]$ 的所有 (2785) 测试上取完整的显式公式。对有实嵌入的域仅将 (2785) 的 $dP(y)$ 换成
$$
 r_1(\Re\Psi(1/4+iy/2)-\log\pi)+2r_2 P(y).
$$
   $C_J$ 的测试不限紧支撑。
3. 在 (2782) 内，至少一轴阶改变的位置数保持原界 $<X^{.559}$。若把**两轴阶都不变、比值改变**的位置也计入，本文只保证 $<X^{.614}$，放宽原来的总人数。其它位置一概用真值。(2231) 仍对整个 (2782) 成立。

这仍是对**形式**点列的陈述。只把所有子域的要求加在各 $\ell$ 的 $L$ 内，未同时加到任意合数模数的子域及各 $L$ 的合成域。没有要求修改后的局部值来自一对有理整数。

**用域。** 保留 JOINTBAND §1 全清单，包括所引的真位置、(2780) 和 $(n,u,v)$ 奇分母各层。以下新增检验只用开头两族 $(\ell,1,1),(\ell,\ell,\ell)$。$C_J$ 的 GRH 由 $C'$ 的 Dirichlet 分解逐点包含；各 $E_w,E'_w$ 由 [SUBFIELD (253)](SUBFIELD.md) 得 GRH。由 (2912) 得 $F_H$ 的 GRH。没有对这些子域另加假设。

### 2.1 真实显式公式的归一化

在 (2915) 右边取 $s=2$，每项非负。故 $1/2\le\Re s\le2$ 时积分项绝对值至多 $2D\gamma_F(2)\zeta_F(2)$，$b/n\le D\gamma_F(2)\zeta_F(2)$。乘 $s(s-1)$ 后据 (2915) 及反射，完成整函数在 $|s-1/2|\le R,\ R\ge4$ 的对数模上界可用 [SPLIT §3.1](SPLIT.md) 的 $M(R)$ 加 $(R+5)\log D$。确实在 $\Re s\ge2$，取 $\zeta_F(2)\le2^n$，Gamma 积分同处各因子不超过 $4+\lceil R+1\rceil!$；在中间条带两极点项相减后乘 $s(s-1)$ 为 $2b/n$。$s=2$ 的下界仍为 $-3n$。该文的边界排零、成对求和证明逐项适用，所加项除以 $R^2$ 趋于零。求对数导数、按 [TRACEFIT §1.1](TRACEFIT.md) 积分，实处的 $\Psi(s/2)$ 用同一收敛级数，前段分母实部至少 $1/4$，相应的 $3/(j+1)$ 改成 $5/(j+1)$ 即可。故真公式的 Gamma 项确为上列形式。

### 2.2 一次取样

沿 [THINBAND §§2–3](THINBAND.md) 先选 $E_i$ 和 $\Delta_i$，(2786) 已执行。下文 $v=\log X,\ \eta=X^{-.388},\ r_*=X^{-.389}$。对本窗 (2782) 中 $p\notin E_i$，记
$$
        D_p'=\{\ell\in\Delta_i:\ell\Vert p-1\}.
$$
在 $D_p'$ 非空处各自独立取一次均值 $\eta$ 的 Bernoulli 变量 $Y_p$。另对每个 $(p,\ell)$ 独立地均匀取 $t_{p\ell}\in\mathbb F_\ell^\times$。$Y_p=1$ 时将 $3,5$ 的两个真指数在每个 $\ell\in D_p'$ 分量改成 $(1,t_{p\ell})$，其它分量保持，以 CRT 合并。两轴的阶变化与 (2787) **完全相同**，用同一个 $Y_p$ 限制在原 $J_p\ne\varnothing$ 的位置即可。因此矩形域所有幂次都用 JOINTBAND 的原系数；这里只是把其中的随机选择再加若干成功条件。

固定 $\ell$ 和一线 $w$，$A_p$ 表示真 $E_w$ 或真 $E'_w$ 完全分裂的指示，以下两者均取。由 (253)，$[E_w:\mathbb Q]=\ell(\ell-1)$，根判别式至多 $15\ell(\ell-1)$。[BANDMASS (2779)](BANDMASS.md) 的全虚 Galois 域证明和该文 (2780) 的 $H=7v/4$ 给
$\sum_{p\le4X,\ p\nmid30\ell} A_p\log p/\sqrt p\le1.1v$；带撇时为子集。写 $a_p=\log p/\sqrt p$。可同时满足原 (2789) 及
$$
 \begin{split}
 \sum_{p:\ell\in D_p'}Y_p&<X^{.168},\\
 \left|\sum_{p:\ell\in D_p'} A_p(Y_p-\eta)a_p\cos(s\log p)\right|
                 &\le r_*(1+\log(2+|s|))\qquad(s\in\mathbb R),\\
 \sum_{p:\ell\in D_p'}Y_p\mathbf1_{a+b t_{p\ell}=0}a_p&<r_* .
 \end{split}                                                        \tag{2917}
$$
最后一行的 $a,b$ 取 $w$ 的坐标。第一行各处的期望 $\le4\eta X/\ell\le4X^{.167}$，用指数一次矩得失败概率 $<\exp(-X^{.168}/2)$。第二行逐项以 $b_0=2vX^{-.43}$ 控制，方差和至多 $3v b_0\eta$。用 (2789) 证明的同一格点、导数和格外界，每个格点失败概率至多 $2\exp(-X^{.039})$。格外仍在 0 处用非负权，上式中的 $A_p$ 先固定。

第三行期望不超过
$$
 \frac{\eta}{\ell-1}\sum_{1\le n\le4X/\ell}\frac{2v}{\sqrt{\ell n}}
       \le 10\eta v\sqrt X/\ell^2<r_*/10 .
$$
因固定线至多有一个允许的 $t$，且 $p$ 间独立。对每项除以 $b_0$，由 $e^z\le1+2z$（$0\le z\le1$）得失败概率 $\le\exp(-.8 r_*/b_0)<\exp(-X^{.04})$。每窗新增的索引数在格点外小于 $100X$，格点数 $<5X\exp(X^{.01})$，连原 (2789) 的失败事件用其逐项估计相加，仍小于 $1/2$；比较用 (2788)。两窗可独立选。总新增位置数至多 $2X^{.445+.168}$。原阶变化数用 (2789) 和面板人数。对 (2231) 在 THINBAND §3.2 的同一平移块上把 $6X^{.113}$ 改成 $6X^{.168}$，仍有原结论，因每个改动仍满足 $\ell\Vert p-1$。

### 2.3 逐线留出连续质量

记 $l=\log\ell,\ Z(s)=\log(2+|s|)$。各量取 §1 的两种差，包括 $\widetilde c$ 和真零点计数测度 $\mu$。$D=(\ell-1)^2$，即次数的两个差各为 $D$。按 (2830) 定义
$$
 \begin{split}
 R_w^\pm(s)&=-2\sum_{2\le k\le4X}
     ((\widetilde c)_w^\pm(k)-(1-\eta)c_w^\pm(k))
                                       \cos(s\log k)/\sqrt k,\\
 \lambda_w^\pm&=(1-\eta)\mu_w^\pm+
        \frac{\eta(A_w^\pm+D P(s))+R_w^\pm(s)}{2\pi}\,ds,\qquad
        A_F=\log|\Delta_F| .
 \end{split}                                                        \tag{2918}
$$
$\mu_w^\pm$ 是非负测度，由 (2913)。两种差的极点恰好消去，所以在 $[-B,B]$ 上 (2918) 已给相应差的显式公式，真式只用 §2 所列的 $(\ell,1,1),(\ell,\ell,\ell)$ 两族。现证
$$
 |R_w^\pm(s)|\le .001\eta D(l+Z(s)),\qquad
 \lambda_w^\pm\ge(1-\eta)\mu_w^\pm+\eta D l\,ds/40 .                \tag{2919}
$$

先将 $E_w,E'_w$ 逐域的和除各自次数，暂时不乘 $-2$，看好素数的一次项。

* $\ell\in D_p'$ 时分裂条件从 $A_p$ 变为 $(1-Y_p)A_p+Y_p\mathbf1_{a+b t_{p\ell}=0}$，对 $E'_w$ 第二项还乘 $p\equiv1\bmod4$ 的指标。故 (2917) 给 $r_*(2+Z(s))$。
* 面板里 $\ell\mid p-1$ 的位置至多 $X^{.1101}$。由 THINBAND §2，此处 $M$ 的其余素因子均小于 $\ell$。总贡献至多 $2v X^{-.3899}$。
* 余下一次项只需付真值乘 $\eta$。在早窗改过且本窗为后窗时用 (2786)；晚窗超过早窗支撑。没有 $\ell\mid p-1$ 就没有系数。对 $p\le X^{.86}$ 及 $\ell^2\mid p-1$ 两组分别按等差数列求和，得 $4\eta vX^{.43}/\ell+8\eta v\sqrt X/\ell^2$。额外减去的圆分项始终为真值，取次数比 $1/\ell$ 后一次项贡献 $\le8\eta v\sqrt X/\ell^2$。

二次及以上均未变动，因本窗改的 $p$ 满足 $p^2>4X$，早窗用 (2786)，$k\le4X$ 的指数 $\le10v$。已除各域次数时，任意真 $p^a$ 系数至多 $\log p$。好素数二次项需 $p\equiv\pm1\bmod\ell$，$p\le2\sqrt X$，所需代价至多
$$
       \eta(4\sqrt X/\ell+2)\,2v/(\ell-1).
$$
至少三次的项代价 $\le20\eta$，由 $\sum_{n\ge2}(\log n)n^{-3/2}\le5$（从 2 起递减并积分）。$p\mid30\ell$ 全部幂次合计至多 $\eta\sum_{p\mid30\ell}\log p/(\sqrt p-1)<20\eta$，这里 $\ell$ 满足 (2788) 的下界。两项也适用于圆分域。

合在一起，每个域与圆分之差按前者次数归一的代价 $\le r_*(4+Z(s))+100\eta$，用 (2788)。两线差除 $D$，含最外的 2，放大至多 $6\ell/(\ell-1)<7$。由 (2788) 得 (2919) 第一式。对 $M=\ell$ 的循环子群分别取该直线的奇部以及再加 $i$，其 (349) 的两种 $\widetilde A$ 正是 $A_w^+,A_w^-$。故 [LAYERS (351)](LAYERS.md) 给 $A_w^\pm/D\ge l/4-2$。再用 THINBAND §5.4 的 $P(s)\ge Z(s)/2-6$，有 $l/4-8-.001l>2\pi l/40$，证完 (2919)。

### 2.4 共同取整与所有包含

对 $n=\ell,4\ell$ 有 $n^2(\log n)^2/(\log\log n)^{12}<4X$，故这些受影响层共用 $B$。将 (2918) 各除以 $\ell-1$，因 $\eta(\ell-1)l/40>10B$ 可按 [ATOMROUND (2774)–(2775)](ATOMROUND.md) 逐线取整，乘回 $\ell-1$ 得 $\sigma_w^\pm$。四次倒权可积来自真域 (2781)、有限三角和及对数增长的 Gamma 项。区间误差各至多 $3(\ell-1)$。每个 $F_H$ 按 (2916) 取值。$d\mid\ell-1$，故均为非负整数重数。$H$ 缩小时 $W,J$ 缩小，$\delta$ 只增不减，$d$ 不增，圆分包含由 §1.3。所以点列逐点包含。由 (2912) 与 (2914)，各差的 Gamma、坏素数和极点项都准确，因此显式公式全部成立。两个不同素数 $\ell,\ell'$ 的母域若有共同子域，其正规闭包是两个 Galois 域的共同商所对应的域，交换子群的阶同时整除 $\ell^2,\ell'^2$，故为阿贝尔域。交换子群正好是整个平移群（取乘数 $-1$ 和每个平移交换即可），故共同部分只用真圆分数据。

还须把这些选择合入 (2828)，不能在交叠域再独立取整。对 $n=\ell$ 用正号，对 $4\ell$ 用负号。在 $(n,\ell,1)$ 与 $(n,1,\ell)$ 两层分别使用 $[1:0],[0:1]$ 的点列，在 $(n,\ell,\ell)$ 层用其余 $\ell-1$ 线的和。由 (2912) 或 (350)，这些层各自取整前的和正是 JOINTBAND (2834) 的 $\Lambda_y^*$，因使用同一支撑、同一 $\eta$ 且 (2831) 为零。两轴的区间误差 $\le3(\ell-1)$，双根层 $\le3(\ell-1)^2$。它们的所有更小层或为真，或在同一支撑上已有零误差。因此这里直接令 (2835) 的 $T_y=0$ 即可，无须卷积，包含这些层的每个相应下集也已在该支撑上配平。

其余受影响层照 (2835) 取整。在该文估计 $\|(\mathscr M\bar T)_y\|_\infty$ 时，每个早层 $z=(m,a',b')\le y=(n,a,b)$ 的区间误差只用到 $3ab$，仍然成立，连 $(a',b')=(\ell,\ell)$ 也有 $3(\ell-1)^2\le3a'b'\le3ab$。未受影响层不变。故原后续反演、支撑、(2781) 以及 (2829) 全部保留。面板未动，余下的计数与 (2906) 沿用 CYCLICGAP §§3–4。对角行 (2889) 所需的那些奇阶循环子群恰好给出 (2909)。

**检验边界。** 对固定素数的有限点列测试，这里不再缺任何混合行或子域符号。由于改动有限，改后 Euler 乘积的开带零点会保持原值，故构造的点列不能当作那一乘积的真实零点，见 THINBAND §7。没有从这里推出真 GRH 不能给 (2898)。

### 2.5 比值替换的检验

在 $7\le p<10000$ 的惰性素数中取 $p-1$ 恰含一次的 $3\le\ell\le23$，共 410 个位置，其中 164 个位置有多个这样的素因子。用 fibrekit 复核真阶，逐行用真实的混合乘方与指数比较，核 5640 个方向、62248 个非零斜率。另同时替换全部所取分量后核两轴阶的乘子。检验包括 (2917)–(2919) 的指数余量，不把 (2788) 的巨大参数改小。

~~~sh
python3 -I -B -S code/fixedrows.py | cmp - code/receipts/fixedrows.txt
~~~
