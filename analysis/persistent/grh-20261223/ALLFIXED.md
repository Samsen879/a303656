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
