# 在循环子群的固定域上消去所有好素数的高次幂

## 1. 一个不读好素数的有限高度公式（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

[POWERCORR (1937)](POWERCORR.md) 说明在该文 (1931) 中不能把素数幂修正 $H$ 直接删掉，连只漏未分歧的立方都不行。这里增加参与的**子域**，在高度 $16384j(j+1)$ 以下把好素数的高次幂全部消去。用于某一行时，开头的零点假设只取这一行 $([u,v],u,v)$ 的两个域。所需的子域 GRH 在 §2 推出。

固定整数 $j\ge256,\ X=2^j,\ V=\log X$，有序正奇数 $u,v$，$P=uv,\ 1<m=[u,v]<X$，$b=P\varphi(m)$。令
$$
 K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v}),\qquad L=K(i),\qquad
 G=\operatorname{Gal}(K/\mathbb Q),\quad S=\{l:l\text{ 为素数且 }l\mid30m\}.
$$
取整数 $1\le s\le j+1$，只取奇数。取 $B\le G$ 为循环群且 $|B|\mid s$，$H\le B$，记
$$
 F_H=K^H,\qquad F'_H=F_H(i),\qquad d_H=b/|H| .
$$
$H$ 在 $L$ 上按固定 $i$ 提升。$s=1$ 时 $B=H=1$。对只依赖 $s,H$ 的一列 $a_{s,H}$，定义有限和
$$
 \mathcal A(a)=\sum_{\substack{1\le s\le j+1\\s\text{ 奇}}}\mu(s)
    \sum_{\substack{B\le G\ \text{循环}\\|B|\mid s}}
        \sum_{H\le B}\mu(|B|/|H|)\,a_{s,H}.                         \tag{2889}
$$
不按共轭类取代表，每个子群都取。选 [POWERCORR (1929)](POWERCORR.md) 的 $w,W$，即取 $\delta=1/40,\ a=4j$，将区间 $[-\delta/2,\log 2+\delta/2]$ 的指示函数在对数坐标卷 $a$ 次均匀分布于 $[-\delta/(2a),\delta/(2a)]$ 的概率，得到 $w(e^x)$。取
$$
 W(z)=\int_{\mathbb R}w(e^x)e^{zx}dx
 =\frac{e^{(\log2+\delta/2)z}-e^{-\delta z/2}}z
       \left(\frac{\sinh(\delta z/(2a))}{\delta z/(2a)}\right)^a .
$$
在 0 处取极限。记 $\rho=1/2+i\gamma$，各域的非平凡零点按重数取，$c_E(n)$ 为 $-\zeta'_E/\zeta_E$ 的 Dirichlet 系数。定义
$$
\begin{split}
 T_s&=16384j s,\qquad
 U_s(E)=\frac{1}{s[E:\mathbb Q]\sqrt X}
              \sum_{\rho\ {\rm of}\ E,\ |\gamma|\le T_s}
                    X^{\rho/s}W(\rho/s),\\
 B_H(n)&=c_{F_H}(n)/d_H-c_{F'_H}(n)/(2d_H),\\
 A_{s,H}&=U_s(F'_H)-U_s(F_H)
         +\frac{X^{1/s}W(1/s)+W(0)}{2s d_H\sqrt X}
         -\frac1{\sqrt X}\sum_{l\in S}\sum_{k\ge1}w(l^{ks}/X)B_H(l^k),\\
 \alpha&=\frac{XW(1)+W(0)}{2b\sqrt X},\qquad
 Z^{\rm prim}_{uv}=\mathcal A(A)-\alpha .
\end{split}                                                          \tag{2890}
$$
所有局部项只取 $l\mid30m$，包括 2。各 $ks\le j+1$，只须知道 $l$ 在两个子域中各素理想的剩余次数，$c_E(l^k)/\log l$ 是整除 $k$ 的那些次数之和。这些子域的次数分别是 $d_H,2d_H$。未用其它素数处的局部资料。

**定理。** 记
$$
 \Theta_{uv}^*=\sum_{\substack{p\notin S,\ p\equiv3\bmod4\\
             m\mid M,\ u\mid M/h_p,\ v\mid M/g_p}}
            w(p/X)\log p,\qquad M=(p-1)/2 ,
$$
求和只取素数。则
$$
 \boxed{\qquad \left|
    \frac{\Theta_{uv}^*}{\sqrt X}-\alpha-Z^{\rm prim}_{uv}
                 \right|<X^{-16} .\qquad}                           \tag{2891}
$$
特别地，$V N_{uv}\le \Theta_{uv}^*$，此处 $N_{uv}$ 可取 [SPLITVARIANCE (1911)](SPLITVARIANCE.md) 的人数，或再去掉 $p<2P^3$ 的限制。因为 $w=1$ 于 $[1,2]$，$S$ 与该开闭窗不交。

## 2. 为什么允许这些子域

由 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md) 及 [SPLIT §2](SPLIT.md)，$K,L$ 为 Galois 域，次数 $b,2b$，$L$ 的群为 $G\times\{\pm1\}$。$F_H,F'_H$ 都全虚。实嵌入若存在，延伸它并共轭复共轭，得到阶 2 的元素落在奇数阶的 $H$ 内。两域的 Dedekind zeta 有 [SPLIT §3.1](SPLIT.md) 的全虚域函数方程。这里用 [RAYTRACE §2.1](RAYTRACE.md) 对任意全虚域的格论证和 [P205 §§1.2–1.4](../n-tail-20261213/SPLITTING.md) 的对偶格积分；只需有限判别式和基本域，不代入该文限定的根判别式常数。全纯完成函数的增长与零点展开同 SPLIT §3.1，后面需要的所有定量零点界都只在 $L$ 用。

对 $J=K$ 或 $L$ 取相应 $F=J^H$。扩张 $J/F$ 循环奇数次。删去有限多个包含全部坏点的有理素数后，$\zeta_J/\zeta_F$ 的 Euler 项为 $H$ 全部非平凡角色的相对乘积。这由对 $H$ 中每个阶 $f$ 的元素将角色值按 $f$ 次单位根分组即得。缺少的有限 Euler 项在 $\Re z>0$ 全纯且不为零。所需的角色延拓如下。

* 把每个角色按素数幂阶分解，各非平凡分量在其核的固定域上满足 [RAYTRACE (2824)](RAYTRACE.md)。该式只需绝对剩余次数 1、2 的素理想。扩充坏点集、取各模数的公倍数后相乘，得到同一个射线类角色。这不要求 $F/\mathbb Q$ 正规。
* 其与原相对 Euler 乘积的比值在 $\sigma=\Re z>1/3$ 有绝对收敛的对数，界为 $2[F:\mathbb Q]\sum_{a\ge2}a^{-3\sigma}/(1-2^{-3\sigma})$，同 RAYTRACE §4。射线类 $L$ 函数在 $1/3<\Re z<1$ 全纯，见该文 §2.1。因而 $\zeta_F$ 的每个该带内零点都以不小于原来的重数出现在 $\zeta_J$。

现在只对 $K,L$ 的 Dedekind zeta 使用开头 GRH，得两个子域在 $1/2<\Re z<1$ 无零点。由函数方程得两个子域的 GRH。其临界线重数又均被 $L$ 的重数逐点控制，$K$ 到 $L$ 的一步用 SPLIT §2.3。子域零点只须在母域的零点中另记其重数；并未从母域的无标签多重集算出这些重数。

## 3. 好素数的消去

对 $g\in G$ 写
$$
 J_H(g)=\frac{\#\{x\in G:x^{-1}gx\in H\}}b .
$$
这是 $g$ 在 $G/H$ 上固定点的比例。对任意 $s\ge1$ 有
$$
 \sum_{\substack{B\le G\ \text{循环}\\|B|\mid s}}
     \sum_{H\le B}\mu(|B|/|H|)J_H(g)=\mathbf1_{g^s=1}.              \tag{2892}
$$
固定 $x$，对含 $x^{-1}gx$ 的 $B$，内和仅在 $B=\langle x^{-1}gx\rangle$ 时为 1，来自循环群子群链的 Möbius 反演。最后对 $x$ 平均。这一步不需要 $G$ 交换。

给 $p\notin S$，记 $g$ 为 $K$ 的一个 Frobenius。$F_H$ 的剩余次数多重集就是 $g$ 在 $G/H$ 上的圈长。确实，模 $p$ 在代数闭包中的嵌入与特征 0 嵌入一一对应。取定 $K$ 中上方一处约化，$b$ 个映射彼此不同（积幂基的判别式在 $p$ 为单位），限制到子域的像涵盖全部剩余域嵌入，因为素理想可向上延伸且有限域嵌入可延伸。大小为 $|H|$ 的各陪集给相同限制，且没有更大的纤维，可由 $\mathcal O_K$ 在 $\mathcal O_{F_H}$ 的每个素理想处为无挠自由秩 $|H|$ 得到（局部为离散赋值环，取最小赋值逐列消去）。在代数闭包中 $p$ 次幂的圈长就是相应的度数。$F'_H$ 上再添独立的两种 $i$ 的像。于是
$$
 B_H(p^k)=\log p\cdot\mathbf1_{p^k\equiv3\bmod4}\,J_H(g^k).
$$
令 $n=p^r$，在 $\mathcal A$ 中把 $r=ks$ 的诸项合并，用 (2892)。若 $r$ 偶，则 $s$ 奇且 $k$ 偶，贡献为 0。若 $r$ 奇，则除去 $w(n/X)\log p$ 的权，系数为
$$
          \mathbf1_{p\equiv3\bmod4}\,\mathbf1_{g^r=1}
                          \sum_{s\mid r}\mu(s).                     \tag{2893}
$$
只有 $r=1$ 留下，用 [POWERCORR (1933)](POWERCORR.md) 的一次项即得所需两轴条件。对 $l\in S$ 已在 (2890) 逐项删去，不在分歧处套用 (2892)。

## 4. 全部项一起截断

按 [SPLIT (7)](SPLIT.md) 的两域显式公式，改用 $w(n^s/X)$，其 Mellin 变换为 $X^{z/s}W(z/s)/s$，故除去 $S$ 后对每个 $s,H$ 有
$$
 \frac1{\sqrt X}\sum_{\substack{n\ge2\\(n,30m)=1}} w(n^s/X)B_H(n)
             = A_{s,H}+\epsilon_{s,H}.
$$
这里只在素数幂项用到 $B_H$。$F_H,F'_H$ 的归一化 Gamma 项抵消，支撑离 1 有正距离，判别式项为零。换序如 POWERCORR §3 的线性肩平均，把变换中虚部也除以 $s$，每个固定 $s$ 仍有二次衰减。所用 GRH 正是 §2 从该行 $K,L$ 推出的两子域结论。

截断误差用 [POWERCORR §3](POWERCORR.md) 在 $L$ 上的
$\sum_{\rho}(1+\gamma^2)^{-1}\le 4 b V$。当 $|\gamma|\ge T_s$，
$$
 |W(\rho/s)|\le 2\left(\frac{3as}{\delta|\gamma|}\right)^a
          \le 2 X^{-20}\frac{T_s^2}{\gamma^2}.
$$
第一个指示函数变换的模至多 $(\log 2+\delta)e^{(\log2+\delta/2)/2}<2$，均匀因子按指数分子估计，$480/16384<1/32$。用两子域的重数上界和 $X^{1/(2s)}\le\sqrt X$，得
$$
 |\epsilon_{s,H}|
 \le \frac{3}{2s d_H}\,4X^{-20}T_s^2\cdot4bV
 \le 24 V T_s^2 X^{-20}.
$$
循环子群不多于 $b$ 个，因为每个至少有一个生成元，$H$ 的选法至多 $|B|\le s$ 种。所有误差绝对值和小于
$$
      24 V(16384j(j+1))^2(j+1)^2 X^{-17}<X^{-16} .                \tag{2894}
$$
用 $V<j$，$j=256$ 代入，之后相邻比由 $(257/256)^7<2$ 控制。合并 (2893) 得 (2891)。

## 5. 用在当前条件中的位置

在 [REPORT §3](REPORT.md) 原 (12) 的同一份历史、schedule C、parity 和目标下，额外假设
$$
 \sqrt{\mathfrak G_{\rm ax}}\le .0981,\qquad
 \sum_{\substack{u,v\text{ 正奇数},\ m=[u,v]<X\\2(uv)^3>X}}
    uv\,[Z^{\rm prim}_{uv}]_+^2\le .99 V^2 X^{1/4}
               \quad(j\ge256) .                                    \tag{2895}
$$
则原 (12) 成立，进而 (N)、LP，另加 A2、V 得密度结论。这里的 GRH 还继承 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 的域，以及 [SPLITVARIANCE §1](SPLITVARIANCE.md) 的各笔调用。对 (2895) 的第二条只用本节 §1 的每行两个母域。

事实上 [POWERCORR (1935)](POWERCORR.md) 仅用 $\alpha\sqrt X<V B_{uv}$ 与 (1934)，此处用 (2891) 替换，得 $V(N_{uv}-B_{uv})_+/\sqrt X\le[Z^{\rm prim}_{uv}]_++X^{-16}$。有 $\sum uv<X^4$，用平方和开根的三角不等式即得 (1914) 行 i 所需的 $\mathcal E_j\le X^{5/4}$。由 (1925) 有 $\mathfrak R<.00316$。而 [REPORT (2664)](REPORT.md) 中两类保留条件都推出 $P^3>M$，所以 $\mathfrak R_{\rm cut}\le\mathfrak R$，$.0981+.00316<.101267939787$。

**仍未证 (2895)。** 这里用子域的临界线重数和 $S$ 的局部因子替代 $H$ 的整段好素数资料。未用母域零点的未标记集合断定子域重数，也没有解决跨行均方估计。朴素地在 (2889) 取绝对值会丢掉高次幂的消去。

## 6. 文献位置与检验

在库内核过 RAYTRACE §§2–4、PARITYEDGE §2、SUBFIELD §2、POWERCORR §§2–4 及循环子群与 Artin 归纳的相关条目。此处只需 (2892) 的有限群计数，不把外部 Artin 或 Dedekind 商定理当作依据。一般版本仍为 **UNVERIFIED**。

~~~sh
python3 -I -B -S code/cyclicprimes.py | cmp - code/receipts/cyclicprimes.txt
~~~

在 $1\le u,v\le15$ 为奇数、$1<[u,v]\le21,\ b\le300$ 的 23 个仿射群上，实际列左陪集，用直接置换的固定点比例计算 $J_H$。共 2496 个群元素，280 个奇阶循环子群（阶至多 45），57408 次 (2892)、224640 次含两个符号的 (2893) 检查。另在 $5<p\le2000$ 的好素数上，在两个商代数上直接算幂，对照 fibrekit 真阶。57528 行中 2854 个非零高次项被消去。$j=256$ 的 (2894) 比 $X^{-16}$ 小至少 $2^{167}$ 倍。没有数值定位任何子域的零点，不据此断定 (2895)。
