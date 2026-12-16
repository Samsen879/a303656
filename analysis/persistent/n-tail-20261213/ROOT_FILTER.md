# 分圆标签上反复开根和筛除

这里完成 [HEAVY_POINTS](HEAVY_POINTS.md) 末段留下的秩三和秩四。还给出对任意稀疏扭点表的显式估计。只读研究提出先投影到小商阶、数秩一矩阵，再用筛除和三秩本原关系。关键在每次降次后**重选**允许的标签。

## 1. 所有小点的接触质量

用 P784 的 $\mathcal P,D,K,A,\theta_p,d_p,e_p,E_p,\Gamma_p$ 和 $M(Z)$。为 §1 的估计可去掉关系格下界。即 $K=\ln D\ge10^8$，有限惰性素数 $p>5$ 满足
$$
 d_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]=3^a5^b\in(D/2,D],
 \quad 1\le E_p\le e_p=v_p\gcd(9^{d_p}-1,25^{d_p}-1) .
$$
每个 $p$，$\theta_p\in\mu_{d_p}^2$ 为匹配 $A=(9,25)$ 的唯一扭点对，精度至少 $E_p$。记
$$
 M(Z)=\sum_p\ln p\ \operatorname{avg}_{\sigma}
 \max_{j\bmod d_p}\ \max(0,\min(E_p,v_p(\sigma Z_1-\theta_{p,1}^j),
                                      v_p(\sigma Z_2-\theta_{p,2}^j))).
$$
$\sigma$ 取 $\mathbb Q(Z)$ 到 $\overline{\mathbb Q}_p$ 的全部嵌入，$v_p(p)=1$。置 $R_*=2^{198}K^{126}<D^{.000025}$。特殊指 $Z=A^a\epsilon$，$a$ 有理、$\epsilon$ 扭点。

**P-NTAIL-792 · PROVED。** 对每一个非特殊代数环面点 $Z$ 满足 $[\mathbb Q(Z):\mathbb Q],h(Z)\le R_*$，有
$$
                              M(Z)\le D^{.924}.                  \tag{KF1}
$$
射影高度取 $[1:Z_1:Z_2]$。此式证明在 §5。

**P-NTAIL-793 · PROVED。** 在 P784 的全部条件下，P780 证明所给的例外方案完全约化，只含特殊点。事实上只要是所取最大极小者给的点，按 (HP1) 均有 $M(Z)\ge t-R_*^3>D^{.924}$。边界点 $M=0$，其余用 (KF1)，最后用 P785 去掉所有厚度。特别地，(FV2) 每处的价格只可能为零或整个 $E_p$。

## 2. 选一个对所有降次均可用的素数（P-NTAIL-789 · PROVED）

设 $F$ 是次数 $\le R_*$ 的数域，$z_1,\ldots,z_r\in F^\times$ 乘法独立，$1\le r\le4$，每个标量的高度 $\le R_*$。给定 $1\le T\le2R_*^2$ 整数。存在
$$
 \lfloor K\rfloor/20<k\le\lfloor K\rfloor\quad\text{素数},\quad k\nmid 15T
$$
使对每个 $u=3^i5^j$（$i,j\ge0$）有
$$
 \operatorname{Gal}(F(\mu_k,(z^{Tu})^{1/k})/F(\mu_k))=\mu_k^r .     \tag{KF2}
$$
群用逐个根的乘子辨认。

先对任何有限批坏素数 $l$，即存在 $a_l\in\mathbb Z^r\setminus l\mathbb Z^r$ 使 $z^{a_l}$ 在 $F$ 内为 $l$ 次幂者，令 $P$ 是这些不同素数的积。此处向量指数代表一个字符值，单个整数指数逐轴施行。$a_l/l$ 生成的模一群有 $P$ 个元素，因为各项阶两两互素。非平凡时，以每边 $\lfloor(P-1)^{1/r}\rfloor$ 等分单位立方体，两点之差给非零向量 $b/P$，每坐标绝对值 $\le2P^{-1/r}$。取 $a_l$ 的相应 $l$ 次根（即 $z^{a_l}$ 的根），按差系数和为归入盒而减去的整数幂作积，有 $\alpha\in F^\times$，$\alpha^P=z^b$。因独立，$\alpha$ 非扭。故 P788 (HP6) 给
$$
 10^{-8}R_*^{-3}\le h(\alpha)\le 2r R_*P^{-1/r},
 \qquad P\le(8\cdot10^8 R_*^4)^4 .
$$
这里 $\lfloor(P-1)^{1/r}\rfloor\ge P^{1/r}/2$，可由 $P\le(\lfloor(P-1)^{1/r}\rfloor+1)^r$ 看出。由 P659 [FAN_LINES](FAN_LINES.md) §1.1 的二项式计数，所给区间内的素数对数和至少 $\lfloor K\rfloor/10$，大于 $\ln(15T)+4\ln(8\cdot10^8 R_*^4)$。选到一个好的 $k$。

若在 $F(\mu_k)$ 内出现关系，取相对范数，因 $[F(\mu_k):F]\mid k-1$，可消去这个因子，$Tu$ 也与 $k$ 互素。故 $z_i^{Tu}$ 在此域模 $k$ 次幂仍独立。开根扩张为分裂域，群为 $\mu_k^r$ 的子群。任何真子群都被一个非平凡模 $k$ 字符消去，会给出一个落在底域内的根的单项式，违背独立性。这证明 (KF2)。

## 3. 一次开根与反复降次（P-NTAIL-790 · PROVED）

下面给出可独用的形式。$w\in(F^\times)^r$，素数 $k$ 满足 (KF2) 中换成 $w$ 后的满群条件。$f$ 为与 $k$ 互素的正整数，$\Theta\subset\mu_f^r$ 是对有理共轭封闭的 $N$ 点表。取有限多个 $p\nmid k f$。对每个 $p$ 及 $F$ 的每个当地嵌入 $\sigma$，可指定一份非负深度 $\lambda_{p,\sigma}$。若为正，要求 $\sigma w$ 的每个坐标和表中某个 $\eta$ 的对应坐标之差的赋值至少是该深度。表经任一嵌入到当地，所得集合相同。

若非零整式 $P$ 次数至多 $L\ge1$，$\ln\|P\|_1\le H$，在表上消失，则
$$
 \boxed{\quad
   \sum_p\ln p\,\operatorname{avg}_\sigma\lambda_{p,\sigma}
    \le (1+\lfloor\log_k L\rfloor)NH+
             k^r H+k^{r-1}L\sum_i h(w_i).\quad}                  \tag{KF3}
$$

### 3.1 真实值非零

取 $y^k=w$。若 $P(y)\ne0$，则每种开根都有非零值。对任一正深度，令 $k k'\equiv1\bmod f$，对应 $\eta^{k'}$ 在表内。$\sigma w$ 的 $k$ 次根中有一支以同样深度靠近该点。逐轴把 $X^k-\sigma w_i$ 在 $\eta_i^{k'}$ 处的值分解，各根为单位且模极大理想相异，所以全部正深度集中在唯一一根。由满群作用，每个 $\sigma$ 上方至少 $1/k^r$ 的扩张域嵌入同时给出这支。于是 $P(y)$ 的乘积公式给
$$
 k^{-r}\sum_p\ln p\,\operatorname{avg}_\sigma\lambda_{p,\sigma}
       \le h(P(y))\le H+(L/k)\sum_i h(w_i).
$$
$\lambda$ 可为分数。即使不同素数选了不同分支，此处用的仍是同一个非零代数数。

### 3.2 真实值为零

按指数模 $k$ 写 $P(X)=\sum_a X^a P_a(X^k)$，$a\in\{0,\ldots,k-1\}^r$。所有扭转 $P(\epsilon y)$（$\epsilon\in\mu_k^r$）皆为零，离散 Fourier 反演给每个 $P_a(w)=0$。选一件非零 $Q=P_a$。总次 $\le\lfloor L/k\rfloor$，对数范数仍 $\le H$。

**不能假设 $Q$ 在表上消失。** 若有轨道 $\mathcal O$ 满足 $Q(\eta)\ne0$，则
$$
                    B_{\mathcal O}=\prod_{\eta\in\mathcal O}Q(\eta)
                        \in\mathbb Z\setminus\{0\},\qquad
                    \ln|B_{\mathcal O}|\le|\mathcal O|H .
$$
对于匹配该轨道的每一正深度，有 $v_p(B_{\mathcal O})\ge\lambda_{p,\sigma}$，因为 $Q(\sigma w)=0$ 且其余因子整。对固定 $p$，各嵌入落到该轨道的深度平均（其余置零）至多为最大值。故一次删完不消失的轨道，连同其正深度，至多花 $NH$。剩余表仍对共轭封闭，$Q$ 在上面消失，换 $Q$ 为新式，保留 $w,k$ 不变，**重新**开根。

降到非零常数时表必空。发生真零的次数不超过 $1+\lfloor\log_k L\rfloor$，且非零分支的费用至多算一次，故有 (KF3)。费用中的 $N$ 已计入轨道数和轨道长度，不再乘 $f$ 或 $[F:\mathbb Q]$。

## 4. 选表与整式（P-NTAIL-791 · PROVED）

### 4.1 任意共轭稳定表

对 (KF3) 的任意 $N\ge1$，$1\le r\le4$，可取
$$
 L=\lceil(2 r!N)^{1/r}\rceil\le 4N^{1/r},\quad
 m=\binom{L+r}r,\quad H=\ln(4f m^2).                              \tag{KF4}
$$
确有 $m\ge2N$。若 $\eta$ 的阶为 $g\mid f$，坐标生成 $\mathbb Q(\mu_g)$。每轨只取一代表，以 $1,\zeta_g,\ldots,\zeta_g^{\varphi(g)-1}$ 分别乘上多项式的读数再取迹。每行是绝对值 $\le f$ 的整数项，用迹配对非退化（或共轭 Vandermonde）知消这些行即消全轨。共有 $N$ 行。用系数 $\{0,\ldots,B\}$，$B=2fm+1$，每行输出数至多 $2fmB+1<(B+1)^2$。故有两输入输出相同，取差即得。

### 4.2 秩一表的两种投影

取 $f=\ell^s$，$\ell=3$ 或 $5$，指数表为
$$
      (x,y,jx,jy)\pmod f,\qquad x,y,j\in\mathbb Z/f.                \tag{KF5}
$$
四坐标至多 $f^3$ 个点。若指标受一条本原整数关系 $v=(a,b,c,d')$ 控制，即与 $v$ 点积模 $f$ 为零，则保留其中任意三坐标的表至多 $(s+1)f^2$ 个点。确实每个 $j$ 给 $f\gcd(f,a+cj,b+d'j)$ 个解。对 $1\le i\le s$，使后两数都为 $\ell^i$ 倍数的 $j$ 至多 $f/\ell^i$ 个。因为若 $c,d'$ 中有单位则 $j$ 被模 $\ell^i$ 确定，否则必有 $a,b$ 中的单位而无解。按 $\gcd(n,m,f)=\sum_{q\mid(n,m,f)}\varphi(q)$ 即得界。两表换成以 $\zeta_f$ 为底的扭点均对共轭封闭。

## 5. 证明 (KF1)

按 $9,25,Z_1,Z_2$ 模扭元的乘法秩分支。若秩二，P786 §3 的两种判别式估计逐字适用。那里在排除前得到 $M(Z)\le10^4 K^2 R_*^4\sqrt D$，只用点的次数及高度界，无需 $Z$ 在方案上。其余记秩为 $r$。

* $r=4$，令 $z=(9,25,Z_1,Z_2)$，$T=1$。
* $r=3$，取模扭元的本原整数关系 $v$。其值的阶 $T\le2R_*^2$，因为在 $F=\mathbb Q(Z)$ 中。删掉 $v$ 某个非零系数的坐标，余下三元组 $z$ 独立。并不要求关系系数小。

每个出现的 $d=d_p$，选它的较大素数幂因子 $\ell^a\ge\sqrt{D/2}$，取最小 $f=\ell^s\ge D^{.3075}$，于是 $f\mid d$ 且 $f\le5D^{.3075}$。设 $u=d/f$，$w=z^{Tu}$。各 $p,\sigma$ 处，若 $Z$ 的接触深度正，标签为 $j$，则
$$
        (9,25,\sigma Z_1,\sigma Z_2)^{Tu}
                   \ \text{以该深度接触}\quad
                  (\theta_p,\theta_p^j)^{Tu}.
$$
这里幂不降低单位差的赋值。右侧有 (KF5) 的形式。若 $r=3$，左侧的 $v$ 字符恒等于 1，右侧的相应字符为素于 $p$ 阶的根，与 1 有正接触即等于 1。故经相同删除后，(KF3) 的输入成立。用 §2 选的 $k$，因 $p\ge d+1$ 当然有 $p\nmid kf$。

核对指数。表长 $N$ 在 $r=3,4$ 时分别至多 $2K f^2,f^3$，所以
$$
 N<D^{.923},\qquad L\le4N^{1/r}<D^{.231},\quad
 m\le(8N^{1/r})^r,\quad H<20K.
$$
由 (KF3)，每个 $d$ 的费用至多
$$
 2K\cdot D^{.923}\cdot20K+20K^5+
         8 K^3 R_*^3 D^{1-.3075+.231}
  \le 40K^2D^{.923}+20K^5+8K^3D^{.923575}.
$$
其中用 $\sum h(w_i)\le4R_*Tu$。出现的 $d$ 至多 $4K^2$ 个，合计 $<D^{.924}$，因为 $\ln K/K\le\ln(10^8)/10^8$。这完成证明。

## 6. 数值和边界

在本目录运行 `python3 -I -B -S code/root_filter.py`。560 次线性截取计数，21 次表的稳定性，20774 个迹大小，328 组真实幂点的模开根和秩一检查，另有 45 次到三位深度的开根与范数检查。37 组降次样例取 $X=9^u$，从 $(Y^{kf}-1)(Y^{k^2}-X)(Y^{k^2}-X^k)$ 取余类，首降仍消全表，次降所得 $(Y-X)(Y-X^k)$ 可差一个符号。在 $X$ 消失，模 $p$ 在原标签消失，却在 26 例中不再消逆幂标签。特意检验丢失时的范数界。8 组指数余量检验。样例只检查恒等和界，未用小样本推测大参数处的非零性。

结论对全部给定 targets 和历史统一，不论 $Z$ 从何选取。使用真实阶和实际幂点，没有作 P-z0 或 P-proj 的目标、投影简化。特殊点的例外必要，$Z=A$ 就有 $M(A)=\sum E_p\ln p$。对 $A$ 单独使用 (KF3)，小商上可能有整个 $f^2$ 点表，$L$ 与 $f$ 同阶。改在整阶上用实际轨道的稀疏性，筛除项 $NH$ 又太大。这些式子未给 T。
