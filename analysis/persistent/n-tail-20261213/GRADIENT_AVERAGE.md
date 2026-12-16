# 真匹配轨道上所有幂的局部梯度损失

设 $A=(9,25)$，沿用 [TRIPLE_HITS](TRIPLE_HITS.md) §2 的 $D,K=\ln D,\mathcal P,d_p,e_p,\theta_p,W$，即取非空有限组惰性素数 $p>5$，
$$
 D/2<d_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]=3^{a_p}5^{b_p}\le D,\quad
     e_p=v_p\gcd(9^{d_p}-1,25^{d_p}-1),\qquad W=\sum_p e_p\ln p.
$$
$\theta_p$ 为与 $A$ 模 $p^{e_p}$ 一致的 $d_p$ 次单位根对。令 $\Theta$ 为这些点的完整有理共轭轨道并集，含 $R$ 个互异轨道，$N$ 个互异点。选共同分裂域至当地的嵌入，$\Theta$ 与嵌入选择无关。以下要求
$$
 K\ge10^{60},\quad R\le D/K,\quad
 T=\lceil D/K^{1/3}\rceil,\quad c=D^{.999},\quad i=128T,\quad j=100T. \tag{GA0}
$$
这些参数仅为有效的起点。每个阶的所有 $p^{e_p}$ 之积整除 $9^{d_p}-1$，每个 $b_p$ 至多一种 $a_p$，故 $W\le3KD$。若原集已有 $W\ge D/K^{1/20}$，总可抽取满足 (GA0) 的一组仍达此门槛。确实第一个使和达标的前缀素数数目至多 $1+D/(K^{1/20}\ln(D/2))\le D/K$。

令 $\mathcal S$ 是全部在 $\Theta$ 上消失、总次 $\le i$、系数一范数 $\le\exp(c+10K)$ 的整数二元多项式，含零。对 $D_h=X_h\partial_{X_h}$，对每个当地的素于 $p$ 阶的扭点 $\psi$，设
$$
\begin{split}
 \iota_p(\psi)&=\min\big(e_p,\min_{F\in\mathcal S}v_p F(\psi)\big)
                                                      &&(\psi\notin\Theta),\\
 \iota_p(\psi)&=\sup_{\delta}\min\big(e_p,\min_{F\in\mathcal S}
          v_p(\delta_1D_1F(\psi)+\delta_2D_2F(\psi))\big)
                                                      &&(\psi\in\Theta).
\end{split}
$$
方向在 $\overline{\mathbb Q}_p^2$ 中取遍 $\min_h v_p(\delta_h)=0$，$v_p(p)=1$。即使在表上，也要求面对**任意**单位方向有一件短式能给出好的读数。取
$$
 \mathcal U=\bigcup_{1\le t\le D^{.003}}\mu_t^2,\qquad
 \tau_{p,n}=\max_{\epsilon\in\mathcal U}\iota_p(\epsilon\theta_p^n).
$$
各阶之间或与 $d_p$ 之间无互素要求，均小于 $p$。下文证
$$
 \boxed{\quad \sum_p\frac{\ln p}{d_p}\sum_{n\bmod d_p}\tau_{p,n}
                           \le 2D^{.99999} .\quad}                   \tag{GA1}
$$
在 $W\ge D/K^{1/20}$ 时，另一方面 $\tau_{p,1}=e_p$ 在**每个**素数上成立。由此要排除这样的 $W$，一个充分的步骤是把 $n=1$ 的现象外推到足够多不同的幂。

## 1. 控制附加分量，并从当地整式返回短式（P-NTAIL-745 · PROVED）

存在有理有限射影方案 $\mathcal Z$，几何点长度记为 $l_Z$，允许无穷远点，满足
$$
 \sum l_Z\le 2D^{1.001},\qquad \sum l_Z h(Z)\le D K^{1/3}.        \tag{GA2}
$$
这里 $h$ 为绝对对数射影高度。对于**任意**素数和有限扩张的当地整数环，每件当地整系数的 $j$ 次齐次式，若在 $\Theta$ 和 $\mathcal Z$ 的特征零商中皆为零，则去齐次后是 $\mathcal S$ 的当地整线性组合。

**证明。** 置 $H=D^{1/100000}$。$N\le RD\le D^2/K,\ i+1\le D$。由 $K\ge10^{60}$ 得 $T\ge100\sqrt N$ 且 $T\ge6000D/\ln(D/2)$。故 [MIXED_PLACES](MIXED_PLACES.md) §1 的 (MP0) 由 (MP1) 和该处满秩论证成立，(MP2) 用 $3,5$ 两素数的情形。用 [PUNCTUAL](PUNCTUAL.md) §2，取其中高度参数为 $c/4\ge D^{3/4}$，得有限方案 $\mathcal W$，由 $9T$ 次、对数一范数 $\le c/2$ 的齐次整式生成。在 $d_0=27T$ 次及以上已取到全商，生成元的单项式倍张满各次核。

在 $\mathcal W$ 内取 [STABLE_FILTER](STABLE_FILTER.md) §1 的子模极小者 $V=V(j,c)$，对应特征零方案 $\mathcal V$，另取所有有理行空间中的极小者 $G=G(i,c)$。由上述方程和该文 §1.2，(SF5) 成立。$j\ge d_0,\ i-j\ge d_0$，故 (SF4) 第二行对所有单项式都成立。于是凡消 $\mathcal V$ 的 $j$ 次式乘 $X_3^{i-j}$，在次数 $i$ 必属于 $G^\perp$，扩到当地也成立。

由 (SF2) 有 $\dim V=N+r,\ r\le N\ln(j+1)/c\le D^{1.001},\ h(V_j)\le D^2$（行空间高度）。[PROJECTIVE_PRESSURE](PROJECTIVE_PRESSURE.md) (PP1) 给
$$
          \sum_P\ell_P(V)h(P)
       \le \frac{D^2+(N+r)\ln3}{73T}\le DK^{1/3}.
$$
在 $\mathcal V$ 中删掉全部只长 1 的 $\Theta$ 点。余下的 $\mathcal Z$ 为有理方案，每个表外点付全长，表内长度 $\ge2$ 的点也付全长，后者至多为额外长度的两倍。故满足 (GA2)。在 $\Theta$ 和 $\mathcal Z$ 均为零，等价于在 $\mathcal V$ 中为零。

最后须得到整线性组合。由 (SF5) 后的短生成结论可在 $G^\perp$ 中取一组有理基，其元素为一范数至多 $16(i+1)^3e^c$ 的整向量。把任何整向量在这组基的系数减去整数部分，余下的整向量一范数至多 $\binom{i+2}2\cdot16(i+1)^3e^c\le e^{c+10K}$，仍在 $G^\perp$ 中。因此 $\mathcal S$ 包含 $G^\perp$ 的整个饱和格的一组整生成系。饱和整基可延到全格整基，扩大到当地整环后任意属于扩域空间的整向量仍为它们的整线性组合。去齐次给出结论。这里只需要 $\mathcal S$ 包含这组生成系。

## 2. 两个当地探针（P-NTAIL-746 · PROVED）

取 [TORUS_INTERPOLANT](TORUS_INTERPOLANT.md) §1.2 的整数像指数 $a=a_{5T}$（轨道取 $\Theta$），置 $\mu_p=v_p(a)$。由 (MP3)
$$
             \sum_{p\in\mathcal P}\mu_p\ln p\le\ln a\le T/H
                                                    \le D^{.99999}. \tag{GA3}
$$
$p\nmid Q=\operatorname{lcm}_p d_p$ 对每个 $p\in\mathcal P$ 均成立，因为此处 $Q$ 只含 3 和 5。在包含所有这些根的当地整数环中，$R_*$ 标量扩张后为 $\Theta$ 上全体函数。确实每个根的不同共轭之差均为单位，可用一元 Vandermonde 逆。因此 $5T$ 次的整系数求值像包含 $p^{\mu_p}$ 乘任意整数据。

固定 $p$，用 [LOCAL_BEZOUT](LOCAL_BEZOUT.md) §2 对 $\mathcal Z$ 取 $M=T$，$\binom{T+2}2>\sum l_Z$。所得公共曲线 $C$ 次数
$$
     b\le4D^{1.001}/(T+1)\le D^{.002}.
$$
取如开头所述的 $\psi$，其约化不落在 $C$ 上，且 $m_\psi=\sum_{Z\to\psi}l_Z\le D^{.018}$，箭头表示约化到同一点。则
$$
 \iota_p(\psi)\le \mu_p+\sum_{Z\to\psi}l_Z\min(e_p,\lambda(Z,\psi)),
       \qquad\lambda(Z,\psi)=\min_{h=1,2}v_p(Z_h-\psi_h).        \tag{GA4}
$$
$Z$ 在该处用第三坐标为 1 的表示。若有 $\lambda\ge e_p$，结论立即成立，含 $\psi$ 即为 $\mathcal Z$ 的点的情形。否则用 (LB2) 得到当地整式 $H_0$ 消去 $\mathcal Z$，总次至多 $2T+m_\psi$，其在 $\psi$ 的赋值就是 (GA4) 右边的和项。

* $\psi\in\Theta$ 时，对给定 $\delta$ 取 $\delta_h$ 为单位的一轴。用上述插值取 $P$，在 $\psi$ 取值 $p^{\mu_p}$、其余表点取零。则 $(X_h-\psi_h)P$ 在全表为零，方向读数是 $\delta_h\psi_h p^{\mu_p}$。
* $\psi\notin\Theta$ 时，对每个 $\theta\in\Theta$ 选整值 $u_h(\theta)$ 使 $\sum_h(\theta_h-\psi_h)u_h(\theta)=1$。可行，因为两对素于 $p$ 阶的根至少在一轴相差单位。插值得 $P_h(\theta)=p^{\mu_p}u_h(\theta)$，用 $p^{\mu_p}-\sum_h(X_h-\psi_h)P_h$，在全表为零，在 $\psi$ 取值 $p^{\mu_p}$。

各自再乘 $H_0$，次数至多 $7T+1+m_\psi\le j$。补次后用 §1，两种读数都可由 $\mathcal S$ 的整线性组合达到。因此各有一件短式的读数赋值不大于组合的赋值。表内用乘法法则时探针本身取零，故不用控制 $H_0$ 的导数。这给 (GA4)，且上界与所取单位方向无关。

## 3. 幂平均和已知的下界（P-NTAIL-747 · PROVED）

先把 [TRIPLE_HITS](TRIPLE_HITS.md) §2 的例外集 $\mathcal E$ 用 (TH4) 全额付掉，至多 $216K^2D^{.85}$。对其它 $p$，按 (LB3) 取 $f=D^{2/5}$，因为 $b\le D^{.002}\le D^{3/20}$。对固定 $\epsilon$，$\epsilon\theta_p^n$ 随 $n\bmod d_p$ 约化后仍互异，所以因 $C$ 最多丢掉
$$
                  2b^2+2b\sqrt D+bD^{3/5}\le2D^{.602}
$$
个标签，因 $m_\psi$ 太大至多丢掉 $2D^{.983}$ 个。$|\mathcal U|\le D^{.009}$，按并集只丢掉至多 $3D^{.992}$ 个标签，所付比例至多 $6D^{-.008}$，合计至多 $18K D^{.992}$。

对余下的 $n$，把 $\mathcal Z$ 的所有环面点按 $\epsilon^{-1}$ 扭转后取并集 $\mathcal Z'$，不含重数。这是同一张 Galois 稳定的表，大小 $n'$ 和高度和 $H'$ 各至多 $D^{1.011}$，因为乘单位根不改变高度。置
$$
  \lambda^*_{p,n}=\max_{Z'\in\mathcal Z'}\min(e_p,\lambda(Z',\theta_p^n))
$$
并截负为零，空集也取零。$Z\to\psi$ 的点必有三坐标非零。由 (GA4) 得
$$
                \tau_{p,n}\le\mu_p+D^{.018}\lambda^*_{p,n}.
$$
此处每个扭转的聚集长度均另有上界，故不再求和。对 $0<t\le e_p$，$\lambda^*_{p,n}\ge t$ 的标签数正是 (TH5) 中的 $s_p(t)$。当 $s_p(t)<D^{.98}$ 时用比例 $2D^{-.02}$，否则用 1 并套用 (TH6)。即
$$
 \begin{split}
 D^{.018}\sum_{p\notin\mathcal E}\frac{\ln p}{d_p}
           \sum_n\lambda^*_{p,n}
 &\le D^{.018}\big(2D^{-.02}W+2^{19}D^{.93}\big)\\
 &\le 6K D^{.998}+2^{19}D^{.948}.
 \end{split}
$$
合并 (GA3) 和两类遗漏量即证 (GA1)。例如四个非 (GA3) 的项分别小于 $D^{.99999}/4$，直接取对数用 $.00001K>20\ln K+100$ 即可。

**已知多少标签。** 若 $W\ge D/K^{1/20}$，则每件 $F\in\mathcal S$ 满足 $F(A)=0$，因为 $\prod_p p^{e_p}$ 整除此值，而对数模至多 $c+10K+i\ln25<W$（模为零允许取 $-\infty$）。于是用
$\delta_h=(A_h-\theta_{p,h})/(p^{e_p}\theta_{p,h})$ 得 $\tau_{p,1}=e_p$，方向有单位坐标由 $e_p$ 的精确定义保证。具体见 [CARTIER](CARTIER.md) (CT3) 取 $n=1$。同理对所有 $1\le n\le K^{1/5},\ (n,15)=1$，有 $c+10K+ni\ln25<W$，所以 $F(A^n)=0$。此时 $\theta_p^n\in\Theta$，Taylor 线性项的方向只多一个单位 $n$，同样 $\tau_{p,n}=e_p$。

例如若能在每个 $p$ 上对至少 $D^{.999995}$ 个不同标签达到 $e_p$，则 (GA1) 强制 $W\le2D^{.999995}<D/K^{1/20}$。上述已知的幂远少于此数。允许扭转可以在局部方向改变时使用，但不能用同一个标签的很多扭转虚增标签数。

## 4. 数值和适用边界

本目录 `python3 -I -B -S code/gradient_average.py`。8 个真实小素数的阶由 fibrekit 给出。模 $p^{16}$ 作逐点插值、局部一阶乘法和同点分量损失，核了 356 次梯度、3676 次取值，287 次非平凡扭转后仍在表上。枚举到 6 阶的分裂扭转，有 5366 个位置从多个标签到达。另核 32 次真值和模拟提高精度的 Taylor 方向，及起点处的实数指数余量。样本检验的是当地构造和参数，未构造达到大 $K$ 起点的整数。推导不按 parity、固定 targets 或历史抽样，不用 P-z0、P-proj 以外的覆盖假设。尚未控制幂的外推，也未得到 $W$ 或 T 的无条件改进。
