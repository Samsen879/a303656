# 预置单位点初项时，分母和实数解的代价

考虑过真幂点的短曲线，也过 $(1,1)$。欲使在曲线上高重通过 $(1,1)$ 的整式在真点非零，可以多预置一段 Taylor 系数，例如各层只有 $x^k$ 这一项，$x=X-1$。这样能用整除反查非零性。下文把这一段的分母和实数解分别压到可用范围，给出剩下的**同一整数解**需要满足的精确条件。只读研究提出了预置主部和对偶行的方案。与 [P525](TORUS_INTERPOLANT.md) 不同，商中元素幂零，且保留有限处可能的扭子。

## 1. 商中的低次代表元（P-NTAIL-881 · PROVED）

取整式 $C(x,y)$，总次 $d\ge1$，原点阶 $1\le r\le d$，整数 $s>r$。用
$$
    \mathfrak m=(x,y),\quad n_j=j(j+1)/2,\quad
    R_s=\mathbb Z[x,y]/\mathfrak m^s,\quad
    I_\ell=C R_s+\mathbb Z[x,y]_{\le\ell}\ \subset R_s .
$$
$I_\ell$ 看作加法子群。$B_\ell$ 是按次数 $<s$ 单项式坐标写下的整数矩阵，列为 $C$ 乘次数 $<s-r$ 的单项式后截断，以及次数 $\le\ell$ 的单项式。只取 $0\le\ell\le s-1$。没有把 $C R_s$ 在整数上饱和。

若 $C$ 在有理数上不可约，则
$$
  \boxed{\quad B_m\ \text{满行秩}\quad
       \left(m\ge 2d-2+\lfloor sr/d\rfloor\right).\quad}          \tag{JL1}
$$
无论右端多大，$m=s-1$ 自动满秩。

**证明。** 乘法在首部非零，故 $R_s/C R_s$ 的有理维数为 $n_s-n_{s-r}\le sr$。取 $b=d+\lfloor sr/d\rfloor$。次数 $\le b$ 的多项式模去 $C$ 倍式，维数
$$
              db+(3d-d^2)/2 > sr .
$$
因此有次数 $b'\le b$ 的 $P$ 在有理商里为零，却不是 $C$ 的倍式，$b'\ge1$。把两式齐次化为 $\widehat C,\widehat P$，它们无共同因子，因为各自不含齐次变量的因子，去齐次后也没有公因子。有理数上的互素在代数闭包上仍成立，取共同因子的全部相异共轭相乘即知。

列出所需的次数论证。两齐次式在平面交点有限，可在各仿射图上沿两轴消元，恒非零的 resultant 限制各坐标只取有限多值，二式均只含同一变量的情形直接判空。三元齐次环模此二式，第 $i$ 次的维数在 $i\ge d+b'-2$ 时恰为 $db'$。这是从全部单项式数减去两种倍式数再加回二式乘积的倍式数，负次数计 0。取一条有理直线 $H=0$ 不过任一交点，且 $H(0,0,1)\ne0$。限制到该线上得到两个互素二元齐次式，用相同计数见其商在 $i\ge d+b'-1$ 为零。所以从 $i$ 到 $i+1$ 乘 $H$ 在 $i\ge d+b'-2$ 时为同构。

将各次去齐次后映到 $(R_s/C R_s)\otimes\mathbb Q$，高次的像是全体，$H$ 在该商中是单位。由同构逐级退回 $d+b'-2$ 仍满射，证毕。

## 2. 同一子式摊到多个平移（P-NTAIL-882 · PROVED）

这里不要求不可约。取任何使 $B_m$ 满秩的 $m$，$0\le m\le\ell\le s-1$，置
$$
    t=\ell-m,\quad k_*=t+1,\quad N=n_s,\quad
    E=\exp_{\rm grp}(R_s/I_\ell),\quad
    D_0=|R_s/I_m|,\qquad
    \Gamma=12s+n_{s-r}\ln\|C\|_1/k_* .
$$
$E$ 是有限群的指数，即使 $E R_s\subset I_\ell$ 的最小正整数。令 $\sigma$ 为 $B_\ell$ 最小的行奇异值，则
$$
 \boxed{\quad E^{k_*}\mid D_0,\qquad
             \ln E\le\Gamma-12s,\qquad E/\sigma\le e^\Gamma.\quad}
                                                                    \tag{JL2}
$$
因此对每个单项式 $T\in R_s$，方程 $B_\ell z=ET$ 有整数解，也有 Euclidean 长度至多 $e^\Gamma$ 的实数解。最后一句对整数解的长度没有作保证。

### 2.1 全部素数处

对 $p^e\Vert E$，由有限群的 Smith 形取线性读数 $\lambda:R_s\to\mathbb Z/p^e$，在 $I_\ell$ 上为零且某单项式值为单位。取这样的单项式 $U$ 次数最小，于是 $\deg U>\ell$。对 $0\le j\le t$ 任取 $U$ 的 $j$ 次单项式因子 $U_j$，读数
$$
                  \lambda_j(F)=\lambda(U_jF)
$$
都在 $I_m$ 上为零。在 $U/U_i$ 上做测试，$j<i$ 时取值被 $p$ 整除，因为次数变小；$j=i$ 时为单位。三角形给出 $R_s/I_m$ 到 $(\mathbb Z/p^e)^{k_*}$ 的满射。故 $E^{k_*}\mid D_0$。$D_0$ 整除 $B_m$ 的每个满阶子式（相应列生成的子格包含关系）。任选非零的 $\Delta$，按列长
$$
                E^{k_*}\le |\Delta|\le\|C\|_1^{n_{s-r}} .         \tag{JL3}
$$

### 2.2 复数处

归一化任意复读数 $\lambda$ 在单项式上的最大模为 1。记 $\gamma=\|\lambda B_\ell\|_\infty$。证明
$$
                   E\le e^\Gamma\gamma .                          \tag{JL4}
$$
若 $\gamma\ge2^{-6s}$，由 (JL3) 即得。否则选达到 1 的单项式，记其总次为 $j$。有某个复数 $w,\ |w|=1$，使 $U=x+w y$ 满足 $|\lambda(U^j)|\ge1$，因为关于 $w$ 的某一系数模至少 1。记 $a_i=\lambda(U^i)$，$i<0$ 或 $i\ge s$ 取零。对 $0\le i\le\ell$ 有 $|a_i|\le 2^i\gamma$。

任选复数 $c_0,\ldots,c_t$，最大模 1。记 $\mu(F)=\sum_{i=0}^t c_i\lambda(U^i F)$。多项式
$$
             \left(\sum_{j=0}^{s-1} a_j Z^j\right)
                      \left(\sum_{i=0}^t c_i Z^{t-i}\right)
$$
有一项系数模至少 $2^{-2s}/(2s)\ge2^{-3s}$。事实上两因子的 Mahler 量分别至少是最大系数模乘 $2^{-\deg}$，乘积的 Mahler 量至多一范数，见 [P402](FIXED_LOGS.md) §5.1。次数低于 $t$ 的系数模至多 $(t+1)2^t\gamma<2^{-3s}$。余下系数为 $\mu(U^j)$，因此
$$
  \|\mu\|_2\ge\|\mu\|_\infty\ge2^{-4s},\qquad
              \|\mu B_m\|_\infty\le(t+1)2^t\gamma .
$$
后一式直接展开 $U^i$，乘 $C$ 的移位超过截断范围时作零。这给出一个 $k_*$ 维的子空间，其每个单位向量在 $B_m$ 上的最大模不超过 $2^{6s}\gamma$。

取 (JL3) 同一子式，左乘酉矩阵，首 $k_*$ 行取该空间的正交归一基。沿这些行展开，其子式模至多 $(\sqrt{k_*}\,2^{6s}\gamma)^{k_*}$，余下子式按每列原长控制。由 $N\le s^2$，
$$
   E^{k_*}\le|\Delta|\le
      \binom N{k_*}(\sqrt{k_*}\,2^{6s}\gamma)^{k_*}
                            \|C\|_1^{n_{s-r}} .
$$
$N\sqrt{k_*}\,2^{6s}\le e^{12s}$ 即得 (JL4)。对 $\|\lambda\|_2=1$，上述归一化可能还需乘 $\sqrt N$。为保留 (JL2) 的常数，直接在最后一步用
$N^{3/2}\sqrt{k_*}\,2^{6s}\le e^{12s}$，易分支也有 $\sqrt N\,2^{6s}\le e^{12s}$。用正交分解得到实数提升。

## 3. 在同一整数陪集里发生的损失（P-NTAIL-883 · PROVED）

仍用 §2，设 $C(u,v)=0$，其中 $u=9^L-1,\ v=25^L-1,\ L\ge1$ 为整数。记 $q=(u,v),\ H=\ln v$。将 $q$ 中 $v_p(u)=v_p(q)$ 的完整素数幂分给 $x$，余下的给 $y$。选择所得乘积较大的一轴 $Z$，对应真值 $z$，其乘积记 $q_Z\ge\sqrt q$。任取 $0\le k<s$ 使
$$
                 (s-k)\ln q_Z>\ln E .
$$
记 $\mathcal L$ 为 $B_\ell$ 的整数核投影到低次单项式那一组列，即所有次数 $\le\ell$ 且位于 $C R_s$ 的整数式。令 $\mathcal C$ 是 $B_\ell w=E Z^k$ 的所有整数解作同样投影得到的陪集。则
$$
 \boxed{\quad
  F\in\mathcal C\quad\Longrightarrow\quad
     F(u,v)\ne0,\qquad \ln\|F\|_1\ge k\ln q-\ell H .\quad}        \tag{JL5}
$$
而 $\mathcal C$ 非空，在它的实仿射包中有一范数至多 $s\,e^\Gamma$ 的点。特别若 $\mathcal L$ 的实张成可由一范数 $\le R$ 的 $\mathcal L$ 元生成，则
$$
                    q^k e^{-\ell H}\le s\,e^\Gamma+n_{\ell+1} R/2 .
                                                                    \tag{JL6}
$$
此式给出所需改善的准确方向。例如只要 $s\,e^\Gamma+n_{\ell+1}R/2<q^k e^{-\ell H}$，则不能同时有以上的曲线、真值和指数不等式。没有宣称这时的 $R$ 总能取得。

**证明。** 对 $\mathfrak m^s$ 的项在真点上取值总被 $q^s$ 整除。故
$$
                   F(u,v)\equiv E z^k\bmod q^s .
$$
若为零，则 $q_Z^{s-k}\mid E$，矛盾。另一方面 $q^k\mid F(u,v)$，绝对值上界为 $\|F\|_1 v^\ell$，得 (JL5)。整数矩阵的实核由其整数核张成，故 (JL2) 的实数提升投影在所说实仿射包内。由 Euclidean 范数转一范数付 $\sqrt{n_{\ell+1}}\le s$。选至多 $n_{\ell+1}$ 个给定短向量作实基，将实点相对陪集内任意整点的展开系数逐个就近取整，得 (JL6)。

为什么实数结论难直接改成整的？读数
$$
        x^i y^j\longmapsto u^i v^j/q^s \pmod{\mathbb Z}
                   \qquad (i+j<s)
$$
恰在 $C R_s$ 上为零，在低次列距整数至多 $v^\ell/q^s$。它的两个平移分别就是原读数的 $u,v$ 整数倍，次数达到 $s$ 时也成立。这在模 1 上允许全部平移只生成循环群。§2.1 的「低次精确为零」或 §2.2 的「实数域上很小」均不能直接应用于该读数。这也是为何预置连续的若干自由系数时，不能从整除推出首个系数也被整个余下幂次整除。

## 4. 反查

在本目录执行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/jet_lifting.py
```

以截去全部低次行后的等价矩阵核有限群。先选非零子式作为已知倍数，再取列 Hermite 形，从逆矩阵的分母读出指数。32 组曲线中 13 组 (JL1) 的起点低于完全截断。69 次增宽中 66 次 $E>1$，32 次增宽至少两层，全部有 $E^{k_*}\mid D_0$。直接核逆 Gram 矩阵迹给出的实数上界，在其中 39 张小表精确解出一份实数提升。同时核回代后的低次系数，15 张又验整张表的逆 Gram 迹。另用 54 组真值和 204 个整除检查 (JL5) 的分轴判别。55 个真值例子直接指定 $C=v_0 y-u_0x^2$，$u_0/v_0=v/u^2$，用 $v_0^h y^h$ 提升 $u_0^h x^{2h}$，核同样的判非零步骤。该组的指定乘数可不等于群指数。

本篇只用整数整除，不改变 parity、targets、先前历史或投影，未使用任何可疑的高位概率替换。没有取得足以推出 T 的整数陪集半径上界。
