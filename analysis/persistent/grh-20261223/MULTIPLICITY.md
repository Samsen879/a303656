# 分裂检验中实际零点重数的整除

## 1. 要检验的额外条件（P-GRH-103 续 · PROVED）

本节及 §§2–3 不需要 GRH。用 [LAYERS §1 (349)–(350)](LAYERS.md) 的 $M,W,H$，$M$ 为正奇数，$H$ 循环，$t$ 为 $|H|$ 的奇部，$t\mid M$。对任一 $\rho$ 满足 $0<\Re\rho<1$，记
$$
 g_\rho(M,W)=\operatorname{ord}_{s=\rho}\zeta_{E(M,W)}(s),
 \quad g^\circ_\rho(M,H)=\sum_{J\le H}\mu(|H|/|J|)\,g_\rho(M,J),
 \quad \widetilde g_\rho(M,H)=
          \sum_{t\mid m\mid M}\mu(M/m)g^\circ_\rho(m,H).
$$
则
$$
 \boxed{\qquad\varphi(t)\mid g^\circ_\rho(M,H),\qquad
                  \varphi(t)\mid\widetilde g_\rho(M,H).\qquad}      \tag{869}
$$
是**重数本身的有符号反演量**被整除。没有假定反演后无极点。第一项蕴含第二项。$t=1$ 显然。证明将第一重反演写成一批子域 Dedekind zeta 的比值再取 $\varphi(t)$ 次幂，只差有限处的 Euler 因子。这里不用未核实的 Artin 商全纯性，也不对新子域作 GRH 假设。

## 2. 整系数的置换分解

取 $F=E(M,H)$，写 $U_m=(\mathbb Z/m)^\times$。由基线 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md) 和 [SUBFIELD §1.2](SUBFIELD.md)，
$$
          G=\operatorname{Gal}(F/\mathbb Q)
           =(\mathbb Z/t\rtimes U_M)\times C_\epsilon,\qquad
               \epsilon=|H|/t\in\{1,2\}.                         \tag{870}
$$
确实，奇部选生成元的正实根 $\alpha=(9^x25^y)^{1/t}$，$(x,y,t)=1$。作用为 $\alpha\mapsto\zeta_t^z\alpha$，$\zeta_M\mapsto\zeta_M^v$，另对 $i$ 有独立选择；全部像在 $F$ 内，次数等于选择数，合成律 $(z,v)(u,w)=(z+vu,vw)$。用 CRT 分成各 $\ell^b\Vert M$ 因子和末尾的 $C_\epsilon$。

对 $K\le G$ 令 $[G/K](g)$ 为 $g$ 左乘时在右写子群的陪集 $xK$ 上的固定点数。虚置换指这些函数的整系数线性组合。两组的虚置换作外积仍是直积上的虚置换（对子群取直积，分配律展开）。令
$$
         R_H=\sum_{J\le H}\mu(|H|/|J|)
                      [G/\operatorname{Gal}(F/E(M,J))].
$$
这些 $E(M,J)$ 都是 Galois 域。按质数分配 $\mu$ 因子，局部是保留完整平移坐标的正则作用，减去将平移阶降一幂的正则作用。对 $\ell\nmid t$ 没有减数；$\epsilon=2$ 时最后再外乘 $C_2$ 的正则作用减平凡作用。只须证明如下局部结论。

### 2.1 一个素数幂上的补偿

在本节写 $p=\ell$（与素数窗的 $p$ 无关），$p$ 奇，$a=v_p(t)$，$1\le a\le b$。写 $G_p=A\rtimes U,\ A=\mathbb Z/p^a,\ U=U_{p^b}$，$B=p^{a-1}A$ 是阶 $p$ 的正规子群。记
$$
 r_a(x)=p^a\mathbf1_{p^a\mid x}-p^{a-1}\mathbf1_{p^{a-1}\mid x}.
$$
取 $K_0=0\rtimes U$，以及 $1\le j\le b-a$ 时
$$
 u_j=(1+p)^{p^{j-1}},\qquad K_j=\langle (1,u_j)\rangle .
$$
则作为群元素上的函数，
$$
 \boxed{\quad [G_p/1]-[G_p/B]
       =\varphi(p^a)\sum_{j=0}^{b-a}([G_p/K_j]-[G_p/BK_j]).\quad} \tag{871}
$$
尤其当 $a\ge2,\ b>a$ 时，不用假设模 $p^b$ 的单位群中有一个映到 $U_{p^a}$ 的同构补群。

**验证。** 对奇 $p$，$v_p((1+p)^h-1)=1+v_p(h)$ 对每个正整数 $h$ 成立：对正赋值的 $w$，$(1+w)^p-1$ 首项 $pw$ 的赋值唯一最小，互素次幂不改赋值。故 $V_j=\langle u_j\rangle$ 是 $U$ 中 $1\bmod p^j$ 的全部单位，阶 $p^{b-j}$。$K_j$ 同阶，因为 $1+u_j+\cdots+u_j^{h-1}$ 的赋值为 $v_p(h)$，在 $h=p^{b-j}$ 时至少 $a$。因此 $K_j$ 是 $V_j$ 上的图 $(s_v,v)$。对 $j=0$ 取 $V_0=U,\ s_v=0$。对 $j\ge1,\ 1\ne v\in V_j$，写 $k=v_p(v-1)<b$，则
$$
                \min(a,v_p(s_v))=\min(a,k-j).
$$

取 $w$ 遍历 $U/V_j$ 的代表。$G_p/K_j$ 的陪集代表是 $(u,w)$，$u\bmod p^a$，$G_p/BK_j$ 只改成 $u\bmod p^{a-1}$。若 $v\notin V_j$，元素 $(x,v)$ 在两边均无固定点；否则固定点条件分别为
$$
                 (1-v)u=x-ws_v\pmod{p^a}\quad\text{或}\pmod{p^{a-1}} .
$$
若 $v\not\equiv1\bmod p^a$，两个解数相同，包括 $a=1$ 时模 1 的唯一点。否则差为 $r_a(x-ws_v)$。$v=1$ 时各 $s_v=0$，右边括号之和等于
$(1+\sum_{j=1}^{b-a}\varphi(p^j))r_a(x)=p^{b-a}r_a(x)$。

余下 $a\le k<b$。用等比和
$r_a(y)=\sum_{\chi}\chi(y)$，$\chi$ 为 $A$ 上全部准确阶 $p^a$ 的加性角色。对各个 $\chi$，$j=0$ 给因子 1；$1\le j\le b-a$ 的因子为
$$
 \sum_{w\in U/V_j}\chi(-ws_v)=
 \begin{cases}
     \varphi(p^j),&j\le k-a,\\
     -p^{j-1},&j=k-a+1,\\
     0,&j>k-a+1 .
 \end{cases}                                                       \tag{872}
$$
在 $j>k$ 时左边按无固定点取 0。其余时 $w$ 遍历模 $p^j$ 的单位，角色因子关于 $w$ 的阶为 $p^{\max(0,a-k+j)}$，指数不超过 $j$。在该模数的全剩余类减去 $p$ 的倍数即得三行。故总和为 $1+\sum_{j=1}^{k-a}\varphi(p^j)-p^{k-a}=0$。综上，(871) 右端恰为 $\mathbf1_{v=1}\varphi(p^b)r_a(x)$，等于左端。外乘得
$$
                  R_H=\varphi(t)\sum_K n_K[G/K],\qquad n_K\in\mathbb Z,
                                                                    \tag{873}
$$
其中取值及符号均按 (871) 和 §2 前述有限展开指定。

## 3. 从置换到真正的重数

### 3.1 只需要半平面内的亚纯性

(873) 右侧允许非 Galois 子域，故补足 [P205 §§1.1–1.3](../n-tail-20261213/SPLITTING.md) 的任意 signature 版本。这里只求亚纯延拓，完全不估计辅助域的零点数目。对 $F^K$ 可取一个代数整数 $\theta$，其在 $G$ 的稳定子恰为 $K$。例如先取 $F$ 中有 $|G|$ 个不同像的整元素 $\beta$（在一个整的有理基上避开有限个不同像相等的超平面，用权 $1,n,\ldots,n^{|G|-1}$、正整数 $n$ 试取）。多项式 $\prod_{u\in K}(X-u\beta)$ 的系数同时的稳定子即 $K$，再作这样的整线性组合。$G$ 的全不变域为 $\mathbb Q$：在 (870) 的单项式基中先取全部平移不变和独立符号不变，只剩圆分域，再取全部单位不变即为有理数（每个幂的共轭和是整数）。故 $\theta$ 最小多项式的根正好按 $G/K$ 编号。任何 $y\in F^K$ 在这些根上取值 $xy$（根为 $x\theta$），插值多项式的系数为 $G$ 所固定，故 $y\in\mathbb Q(\theta)$。

置 $E=\mathbb Q(\theta)$，$d=[E:\mathbb Q]$，实嵌入与每对复嵌入选一个，依次标重 $d_i=1,2$，总坐标数 $r$，$\sum d_i=d$，令 $\sigma$ 为所得嵌入。幂基嵌入矩阵是可逆 Vandermonde，故 P205 §1.1 自整格及迹对偶以后直到 (F3) 的格、理想及 Euler 分解证明逐项适用。下面给出改用实坐标时的归一化。

1. 分式理想 $\mathfrak c$ 的协体积 $V_\mathfrak c=2^{-\#\{i:d_i=2\}}\sqrt{|\Delta_E|}N\mathfrak c$，逐对取实虚部即得。任一此格有非零点，各坐标绝对值至多 $3 V_\mathfrak c^{1/d}$，按 P205 §1.2 的立方体平移论证。于是每个逆类有整理想范数至多 $3^d V_{\mathcal O}$，故只有有限多类。
2. 在 $\sum d_i y_i=0$ 上先作 $e^{-y_i}$ 伸缩。同上得到 $0\ne x\in\mathcal O$，令 $C=1+\max(0,\log(3V_{\mathcal O}^{1/d}))$，有 $-dC\le\log|\sigma_i x|-y_i\le C$，下界由 $|Nx|\ge1$。主理想的范数至多 $e^{dC}$，其可能个数用 $D_0=\sum_{n\le e^{dC}}2^{n^d}$ 上界（指数 $n$ 的子格含 $n\mathcal O$）。对每个 $j<r$ 在 $y=10d^2 C h(e_j-(d_j/d_r)e_r)$，$h=0,\ldots,D_0$，取同一主理想的两生成元比，得单位。其前 $r-1$ 个坐标的对数矩阵严格对角占优，故给出一个满秩平行体 $\mathcal F$；$r=1$ 取点。移入平行体后所有嵌入有界，对应格点有限，所得单位子群指数 $w$ 有限。
3. 对上述加权超平面的前 $r-1$ 坐标取体积，令
$$
 \Theta_\mathfrak c(t,y)=
 \sum_{x\in\mathfrak c}\exp\left(-\pi t\sum_i e^{2y_i}|\sigma_i x|^2\right),
 \quad J_\mathfrak c(s)=\int_{\mathcal F}\int_0^\infty
             t^{ds/2}(\Theta_\mathfrak c(t,y)-1)\frac{dt}{t}\,dy .
$$
   每类取一 $\mathfrak c$，$\Re s>1$ 时按单位平铺，换 $t_i=t e^{2y_i}|\sigma_i x|^2$。对数 Jacobian 为 $2^{r-1}d/d_r$，因为第一列全为 1，余列是 $2(e_j-(d_j/d_r)e_r)$。$\prod_i t_i^{d_i/2}=t^{d/2}|Nx|$。由 (F3) 的绝对收敛和 $(x)\mathfrak c^{-1}$ 的理想对应，
$$
 \sum_{\mathfrak c}(N\mathfrak c)^s J_\mathfrak c(s)
  =\frac{w\,d_r}{2^{r-1}d}\pi^{-ds/2}
                      \prod_i\Gamma(d_i s/2)\,\zeta_E(s).
$$
   在 $t\ge1$ 时去零项后一致指数下降；在 $0<t<1$ 时用 [KUMMER §1.3 (Z9)](../n-tail-20261213/KUMMER.md) 的格上 Gaussian 等式，得到 $t^{-d/2}/V_\mathfrak c$ 乘对偶格的和，伸缩改为 $e^{-y_i}$。平行体有界，所以去零项后仍在 $1/t$ 一致指数下降（两端均可用 P205 §1.3 的小球计数）。余下两个初等积分给 $|\mathcal F|\{2/(d V_\mathfrak c(s-1))-2/(ds)\}$。这就延拓至 $\Re s>0$，Gamma 在这里无零点见 P205 §1.3。无需取子域的 GRH。

### 3.2 逐个未分歧系数

对 (873) 涉及的有限多个子域取 §3.1 的整生成元。略去 $F$ 的整生成元和各子域整生成元幂基判别式的素因子，以及把涉及的有限个共轭元素写成 $F$ 幂基时的分母素因子；这里给的是有限集的精确定义，不用其大小。对其余素数 $p$，将 $F$ 的生成元约到 $\overline{\mathbb F}_p$ 的任一根。全部共轭仍互异。取 $p$ 次方把选定的根送到某个 $g\in G$ 对应的根，故在任何共轭元上其作用均对应 $g$ 左乘（有理多项式求值）。对 $F^K$ 的模 $p$ 整数环，幂基在这里给出全部环，因为指数的平方整除幂基判别式。按无重根多项式的不可约因子分解即得剩余域，各次数是取 $p$ 次方的循环长度。故 (F3) 的第 $p^a$ 项系数为 $[G/K](g^a)\log p$。

由 (873)，在 $\Re s>1$ 有
$$
 \prod_{J\le H}\zeta_{E(M,J)}(s)^{\mu(|H|/|J|)}
   =R(s)\left(\prod_K\zeta_{F^K}(s)^{n_K}\right)^{\varphi(t)},     \tag{874}
$$
其中 $R$ 仅含上述有限个素数上的 Euler 因子之比，在 $\Re s>0$ 无零无极。常数为 1 由实部趋于无穷。两边亚纯延拓后仍相同，取 $\rho$ 处的阶数即为 (869)。

### 3.3 数值自检

[zeromult.py](code/zeromult.py) 对 $p=3,5,7,11,13$，$1\le b\le6,4,3,2,2$（各自上限），$1\le a\le b$，直接枚举 (871) 的陪集、全部固定点及两边的整数值。另在九颗素数、$b\le18$ 逐个 $a,k$ 以几何级数重验 (872)。最后核 §4 的常数。

~~~sh
python3 -I -B -S code/zeromult.py | cmp - code/receipts/zeromult.txt
~~~

## 4. 把 (869) 加进去能否排除原来的模型（P-GRH-128 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

**结论。** [LONGTRACE §1、§7](LONGTRACE.md) 的全部结论同时成立，(551) 的支撑常数和 (356) 的高度界原样不动，且 (350) 中每一个 $(M,H)$ 层的点列是某一非负整数点列的 $\varphi(t)$ 倍。于是所有 $\rho$ 都通过 (869)。如 LONGTRACE §1，仅在真实圆分点列和分裂基准用两族 $(M,1,1)$、在选位置时用两族 $(1,1,1)$ 与 $(Dd,u,u)$、$u\mid D$，$d$ 是 [DIRECTIONS §2](DIRECTIONS.md) 的筛积。这里仍指**形式**点列，在指定带内检验所有的 (552)。并不要求有真正的解析函数给出改动底数的所有系数和这些点列。结论只说明所检验的整除条件不能补足缺口。

### 4.1 在单个 $H$ 内先除再放点

$t=1$ 仍沿用真实圆分点列。其余固定 $H$，把 LONGTRACE §§5.2–5.5 中的连续密度 $\lambda_M$、$D_M$、$d^\circ$ 和 $A^\circ$ 同时除以 $\varphi(t)$。下文加撇表示已除。$\mathscr M$ 是按 $t\mid m\mid M$ 的第二次反演，由于 $H$ 固定，它和除法可交换。(560) 与 (561) 的归一化常数不变。为免误读，**不是**先对原点列除以一个整数，而是对密度除后从头放置单位质量点。完成后再把每个点按 $\varphi(t)$ 重复。

写 $L=\log M,\ R=M/t,\ Z=L+\log(2+|s|)$，先看 $L\ge L_0=2^{1024}$。令 $B=B(M,t)$ 为 (551)，则
$$
 D'_M\ge M L^{-1/4},\qquad
 B\le 2^{-48} M \sqrt{L/R},\qquad
                \tau(R)^2\le 64\sqrt R.                           \tag{875}
$$
前两式为 (352) 和 (551)。末式用 $p\ge17$ 时 $(a+1)^2\le4^a\le p^{a/2}$。在 $p=3,5,7,11,13$ 上以 $4,2,2,2,2$ 控制 $(a+1)^2/p^{a/2}$，前四项直接核，其后相邻比至多 $25/(16\sqrt3)<1$。

小模数仍用 §5.3 的办法，以 $10D'_M\mathbf1_{L<100}$ 加到密度，再取半整数点。对大模数按反演次序递推，以已取得点列的有界区间差至多 3 为归纳假设。现在 (562) 中两次计数都至多 $\tau(R)$，因为 $H$ 固定，索引只跑 $m=t r,\ r\mid R$ 及其内部同形的因子。$B(m,t)\le3B$ 同前。记修正量为 $U'_M$（由这次的单位点列重新定义），对 $i=0,1$ 有
$$
 \begin{split}
 \|(\mathscr M U')_M^{(i)}\|_\infty
 &\le384\,\tau(R)^2(3B)^{i+1}+e^{305}\tau(R)\\
 &< D'_M L B^i/1000.                                              \tag{876}
 \end{split}
$$
首项除以 $D'_M L B^i$ 后至多 $384\cdot9\cdot64\cdot2^{-48} L^{-1/4}<2^{-30}$。末项用 $B\ge1$，比值至多 $8 e^{305} M^{-3/4}L^{-3/4}<2^{-30}$。这一步要保留密度中的 $L$，仅比较 $D'_M$ 不够。

于是 (561) 给 $n'_M\ge D'_M Z/40,\ |(n'_M)'|\le2D'_M B Z$。§5.4 两个压缩参数均至多
$$
           7500 B/(D'_M L)\le 7500\cdot 2^{-48}L^{-1/4}<2^{-30}. \tag{877}
$$
该节的压缩映射在同一闭球中给出简单点列，在有界区间的误差至多 3，抵消本层全部支撑在 $[-B,B]$ 的测试误差。对固定 $H$ 逐模数完成后乘回 $\varphi(t)$，(362) 中整个右端的目标积分也乘回原值，较小模数误差仍由 $K_B*h=h$ 精确抵消。于是 (552) 成立。

### 4.2 高度尾及结果的边界

对 $1\le T\le\sqrt M$，用 §5.5 的 $w_T$ 积分。在乘回 $\varphi(t)$ **之前**，密度主项外的误差至多
$$
   2\pi(384\tau(R)B+2e^{305})+12\tau(R)/T
        \le d^{\circ\prime} L/1000 .
$$
这是 (875) 和 $d^{\circ\prime}\ge D'_M$，三项分别除以 $D'_M L$ 后均小于 $2^{-30}$。所以乘回后可在 §5.5 的高度估计方括号中另加 $.001L$。由 $A/d\le3L+\log30$ 及 $\log(2+T)\le L/2+\log3$，总和除以次数仍小于 $5L$。点列的可加性和局部有限性由每个固定域只求有限项得到。

LONGTRACE 的原局部选择一次也不改变，故分裂检验、混合高度以及 (12) 的实际超支仍在同一张表上。这项检验的出发点是小域的真实重数不能自由放置。即使对反演后各层强制 (869) 并要求非负，(551) 支撑以内的已有检验仍不能推出 (336)。本路线止于此；尤其不把任何关于无限支撑、全局函数方程或原固定整数的结论加在这个模型上。
