# 从三分之一次到接近平方根的方向精度

本篇只估 [BOX §2](BOX.md) 的算术输入。沿用 [ORBIT_POOL §1](ORBIT_POOL.md) 在 $s=0$ 时的轨道与模数。这里把先前的逐门槛弱估计改为一段很宽的权重上的平方和。代入后可把 BOX 的 $d\le D^{(1-1/m)/3}$ 放宽到 $d\le D^{(1-1/m)/2}$。$D$ 指两个阶的 lcm，与 TARGET 中 (9) 低位交集的记号无关。

## 1. 同时处理不同轨道的重数（P-NTAIL-455 · PROVED）

取正整数 $L$，$A=(9^L,25^L)$，$H=L\ln25$。取非空有限组互异的奇阶扭点共轭轨道
$$
    O=\{(\xi^a,\xi^b): \xi\text{ 的阶恰为 }f\},\qquad
          (a,b,f)=1,\qquad e_O=|O|=\varphi(f).
$$
不同轨道的 $a,b,f$ 可不同。给两两互素的正整数 $q_O$，每个 $p^v\Vert q_O$ 满足存在单位 $z\bmod p^v$，
$$
          z^f=1,\qquad \operatorname{ord}_p(z)=f,\qquad
                    A\equiv(z^a,z^b)\pmod {p^v}.                 \tag{U1}
$$
这蕴涵 $(q_O,15)=1$。对每个轨道给任意正整数 $m_O$。置
$$
 Z^2=\sum_O e_O m_O^2,\qquad
 B=4\lceil\sqrt2 Z\rceil,\qquad
 T=\sum_O e_O m_O^3.
$$
则
$$
 \boxed{\displaystyle
     \sum_O m_O\ln q_O\le B H+(1+3T)\ln(B+2),\qquad B\le10Z.}    \tag{U2}
$$
幂次只付给作求值用的一行。其余行不含 $9^L,25^L$。这里没有规定全部轨道要求在给定次数独立。

### 1.1 在真点多出一个秩

先把 [TORSION_RANK §1](TORSION_RANK.md) 对奇阶点的常数写小。在有理不可约曲线 $C$ 上，若 $C(A)=0$，则 $C$ 与 $C(X^2,Y^2)$ 互素。否则有整除，由迭代得到全部 $A^{2^j}$ 都在曲线上。这因 $9^i25^k$ 互异而不可能，最高底数的项最终压过其余项。只用这个极限排除代数恒等式。由同时平方保持每条奇阶轨道，且在非零坐标处局部可逆，平面相交估计（同文 §1.1）给
$$
              \sum_{P\in\cup O}(\operatorname{ord}_P C)^2
                         \le 2(\deg C)^2 .                       \tag{U3}
$$
$\operatorname{ord}$ 是最低非零 Taylor 总次数。

总次 $\le\lceil\sqrt2 Z\rceil$ 的空间维数超过 $Z^2$，而在每个 $P\in O$ 要求阶 $\ge m_O$ 共至多 $Z^2$ 条标量条件。它们在有理数上可写，见下一小节。取一非零有理解 $G$，逐次替换其在 $A$ 消失的有理不可约因子 $C$。写 $d=\deg C$。要求在每个 $P$ 有至少 $C$ 的重数，由 (U3) 给出至多 $2d^2$ 条条件，有
$$
       \binom{3d+2}2-\binom{2d+2}2>2d^2 .
$$
故可取总次 $\le3d$ 的合格有理式 $J$ 不被 $C$ 整除。若 $J(A)\ne0$ 直接以它替换。否则取全部 $f$ 的公倍数 $n$，将 $(X^n-1)^d$ 模 $(C,J)$ 换成总次 $\le d+\deg J-2$ 的有理代表元。这里用 [JET_INDEX §2.1](JET_INDEX.md) 的两互素多项式代表元证明，有限交点允许非单根。两生成元在 $A$ 为零且在各 $P$ 至少有要求的阶，故代表元可用。乘回后总次至多 $B$，在 $A$ 非零。因此在所有原来重数条件之下，加上 $A$ 的求值便一定增秩。$B\le4(\sqrt2+1) Z\le10Z$。

### 1.2 整数子式

取总次 $\le B$ 的列 $X^iY^j$。对每个 $O$ 和 $u,v\ge0,\ k=u+v<m_O$，用 $t=0,\ldots,e_O-1$ 的整数行
$$
       \binom iu\binom jv c_f(ai+bj+t),\qquad
              c_f(w)=\sum_{\operatorname{ord}\xi=f}\xi^w .
$$
用全体 $f$ 次根的和减去真约数的和可知 $c_f(w)$ 整数，模至多 $e_O$。这些行等价于各点乘回坐标幂的 Hasse 行，因为以 $t$ 为行号、以 $\xi$ 为列号的 Vandermonde 可逆。这里 $f=1$ 也成立。

取上述整数行的任一最大独立组，添入 $A$ 的求值，从中选非零方子式。把末行换成变量 $(X,Y)$ 的求值，所得行列式 $F$ 系数为整数，满足所有重数条件，且 $F(A)\ne0$。对每个阶 $<m_O$ 的 Hasse 导数，在 $(Z_0^a,Z_0^b)$ 代入后被首一的 $\Phi_f(Z_0)$ 整除，$a,b$ 取非负代表即可。在 (U1) 的 $z$ 处所有真约数对应圆分式为单位，故 $\Phi_f(z)=0\bmod p^v$。为保住整整 $vm_O$ 位，先把 $z$ 提升到模 $p^{vm_O}$ 的 $f$ 次根。因 $f\mid p-1$，每次多一位的线性方程有唯一解。此时导数在提升点均为零模 $p^{vm_O}$，该点与 $A$ 模 $p^v$ 相等。整数 Taylor 公式遂给 $p^{vm_O}\mid F(A)$。按互素性乘起来。

每行列数小于 $(B+2)^2$，故末行 Euclidean 长度至多 $(B+2)e^{BH}$。阶 $k$ 的一行长度至多 $(B+2)^{k+3}$，因为 $e_O\le Z^2<B^2$。Gram–Schmidt 给行长度乘积上界，舍掉的行可照付，且
$\sum_{k=0}^{m-1}(k+1)(k+3)\le 3m^3$。取对数得到 (U2)。

## 2. 宽权重区间的平方和（P-NTAIL-456 · PROVED）

记
$$
   \lambda_O=\frac{\ln q_O}{e_O H},\qquad H\ge10^6,\qquad
   \tau=\frac{64\ln(2H)}{H}.
$$
有 $0\le\lambda_O\le1$。事实上 $q_O$ 整除 $\Phi_{f/(a,f)}(9^L)$，由 (U1) 及真约数检验可知，其绝对值至多 $(9^L+1)^{\varphi(f/(a,f))}\le25^{L e_O}$。对任意整数 $J\ge1$ 有
$$
   \boxed{\displaystyle
       \sum_{\lambda_O\ge\tau^{1-2^{-J}}} e_O\lambda_O^2
                              \le 676 J .}                       \tag{U4}
$$
对比 [ORBIT_POOL (R2)](ORBIT_POOL.md)，$J$ 固定时直接按旧上界对门槛积分会带 $\ln H$。

取 $t=\tau^{1-2^{-j}}$，其中 $1\le j\le J$。只算 $t\le\lambda_O\le t^2/\tau$ 的轨道，空时跳过。用 $m_O=\lfloor\lambda_O/t\rfloor$ 得
$$
  t Z^2 \le \sum m_O\ln q_O/H,\qquad
  \sum e_O\lambda_O^2\le4t^2 Z^2,\quad
  1+3T\le 4(t/\tau)Z^2.
$$
为防止先验轨道数太大，用 (R2) 的 $s=0$ 情形，因 $t\ge\tau$，$\sum e_O\le360/t^2$。故 $Z\le19/t^2\le19H^2$，$\ln(B+2)\le3\ln(2H)$。按 (U2) 有
$$
       t Z^2\le10 Z+\frac{12}{64}t Z^2,\qquad t Z<13 .
$$
各段的上端恰等于前一段的下端，首段上端为 1，合计即得。重叠的端点可重复付费。另对任何总轨道大小 $\le R^2$ 的面板有
$$
                \sum e_O\lambda_O^2
                      \le676J+R^2\tau^{2-2^{1-J}} .                \tag{U5}
$$
这里不把轨道数换成素数个数。

### 2.1 自检

`python3 -I -B -S code/angular_rank.py`。实素数以 fibrekit 给阶，$5<p\le30000$ 惰性，脚本中 15 个 $L$ 与 $(D_p/(D_p,L))\le21$ 的单轨、双轨样本。在一系列递增次数上做整数消元，保留原行作子式。1755 个非零行列式均通过整除及高度检查，其中 1275 组混合轨道，979 组含 $m_O>1$，36 组把 $L$ 乘 $p$ 以人工提升到 $p^2$。总计舍去 3156 条相关行。小例额外核了次数差及立方和。不是对所有 $p$ 的枚举证明。

## 3. 更深的投影同时成立（P-NTAIL-457 · PROVED）

沿用 [BOX (B2)](BOX.md)，$S$ 是任意 $s\ge1$ 个奇素数组成的集合，$D$ 仅含这些素因子。每个 $D$ 的素数 $p$ 可任意筛掉，但同一个 $p$ 只计在其准确 $D_p=[h_p,g_p]$。写 $P(D,d,\theta)$ 为所计 $p$ 中方向 $\theta_p(d)=\theta$ 的素数乘积，$M$ 为个数。方向是方程 $(9^{D/d})^A=(25^{D/d})^B\bmod p$ 在模 $d$ 上的核。对整数 $m\ge2$ 令
$$
  W_m^+(D)=\max_{d\mid D,\ d\le D^{(1-1/m)/2}}
              d\sum_\theta \left(\frac{\log_3 P(D,d,\theta)}{D}\right)^2 .
$$
以 $M(D,d,\theta)$ 替换 $\log_3 P(D,d,\theta)$ 得 $V_m^+(D)$。最大值分别取。设 $J$ 是满足 $2^J\ge4m$ 的最小整数，
$$
                 C^+(m,s)=9(676J+1)\binom{(32m+1)s}s.
$$
对一切整数 $K\ge(64ms)^2$，
$$
 \boxed{\displaystyle
    \sum_{3^K\le D<3^{2K}} W_m^+(D)\le C^+(m,s),\qquad
    \sum_{D\ge3^K} V_m^+(D)\le\frac{4C^+(m,s)}{3K^2}.}          \tag{U6}
$$
第一式还可以把每个 $p$ 换成 $p^{v_p(G(D))}$，$G(D)=\gcd(9^D-1,25^D-1)$。这种计重只增大上界所针对的左边。

### 3.1 在相同的幂点处比较各原生轨道

每个 $D$ 选一允许的 $d$。对每个 $\ell\in S$ 取标签
$$
        \left\lfloor (16ms/K)\log_3(\ell^{v_\ell(D/d)})\right\rfloor .
$$
坐标之和至多 $32ms$，故非空标签组数不超过上式中的二项式系数。每组令 $L$ 为 $D/d$ 的 gcd，$D=Ldr$，$f=dr$。坐标同箱给 $r\le3^{K/(16m)}$。于是
$$
    L\ge D^{1/2+7/(16m)},\qquad f\le L^{1-1/m} .
$$
后式因 $14m\ge8m+7$。每个不同的 $D$ 对应不同的 $f$。

对每个 $p$，模 $p$ 的 $Q^L=(9^L,25^L)$ 联合阶恰为 $f$。选一生成元写两分量为其 $a,b$ 次幂。若计 $p^v$，两分量仍为 $f$ 次根，用 (U1) 的唯一提升即得同一表示。按轨道收集模数 $q_O$，不同 $p$ 可用不同生成元。对 $d$ 处的投影，两个指数同时约到模 $d$，核为 $aA-bB=0\bmod d$。原始对的核相同当且仅当相差单位数乘，因为两个向模 $d$ 的满同态有相同的核时在商上诱导一个自同构。故同一方向至多 $\varphi(d)r^2$ 个细点，先取一个模 $d$ 的原始对再分别提升两分量即可。无需 $(r,d)=1$。

用 $\lambda_O$ 如 §2。Cauchy 在每个方向中计权 $e_O$，得
$$
  d\sum_\theta\left(\frac{\log_3 P(D,d,\theta)}D\right)^2
     \le(\log_3 25)^2\frac{d\varphi(d)r^2}{f^2}
           \sum_{O:\ {\rm ord}\ O=f}e_O\lambda_O^2
     \le 9\sum_{O:\ {\rm ord}\ O=f}e_O\lambda_O^2 .              \tag{U7}
$$
$P$ 可按前述加上重数。

### 3.2 截断和所有有效起点

有 $3^{K/2}\le L<3^{2K}$，$H\ge10^6$，$\tau\le512K/L\le L^{-1+1/(4m)}$。为核最后一步，$K\ge(64ms)^2$ 时 $\log_3(512K)\le\sqrt K$，由起点 $K=16384$ 和导数得出，且 $4m\sqrt K\le K/2$。故
$$
       \tau^{1-2^{-J}}\le L^{-1+1/(2m)} .
$$
小于此线的轨道，在每个 $f$ 有 $\sum e_O\le f^2$，所以对本组的 $\sum e_O\lambda_O^2$ 贡献至多
$$
       (2K+1)^s L^{-1/m}
                  \le 3^{s\sqrt K-K/(2m)}\le1 .
$$
每个幂指数至多 $2K$，已包括指数零。其余轨道在全部这些 $f$ 上共同用一次 (U4)，代回 (U7) 得第一式。第二式用 $p>D$ 及对数尺度 $2^j K$ 的几何级数。

### 3.3 自检与界线

`code/angular_rank.py` 枚举奇 $f<100$ 的全部 $d\mid f$，155 个投影，按重计 10919 个方向。核原始对、纤维大小以及非均匀权版 (U7)。另核 912 对 $m,s$ 的起点。$d=1$ 时也只计一个方向。

这给 [BOX (B6)](BOX.md) 同样分布下更深的低位二阶矩。四个 parity 均可用，零目标用整条核线。未将低位 Haar 换成任意实际历史，未承诺其它 targets 的相同低位公式。即使 $m$ 很大，(U6) 也不覆盖要求 $d=D$ 的方向。对于 $s=2$，直接 Cauchy 仍只有每个 $\log D$ 倍增段的一阶和有界，尚不能在 T 中合计。
