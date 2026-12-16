# 共同移位关系的逐层消失

仍针对 [INDEX_FLOW §2](INDEX_FLOW.md) 的非零目标。把 [ORBIT_HEIGHT §7](ORBIT_HEIGHT.md) 的一次根计数改成重根计数，需要在特征零和有限特征两处都留下重数。下面给出独立的两个步骤。特别是不能把原来对不同本原因子的价直接乘上它们在某个式子中的重数。

## 1. 一个同时强制的空间（P-NTAIL-470 · PROVED）

整数 $m\ge2,\ k\ge2$。取两两相异的非零整数 $s_1,\ldots,s_k$，设 $\Gamma\subset[0,m)^k\cap\mathbb Z^k$ 非空，向量总重均为 $d$，列数 $N=|\Gamma|$。置
$$
 g_\alpha(T)=\prod_i(1-s_iT)^{-\alpha_i/m},\qquad
 \Omega(T)=\prod_i(1-s_iT).
$$
仅使用其局部比值，分数幂常项取 1。对整数 $r\ge1$ 定义整数行空间（秩在有理数域计算）
$$
 \mathscr R_r=\left\langle
 [T^b]\left((m^2\Omega(T))^\ell [v^\ell]
       \frac{g_\alpha(T)}{g_\alpha(T+v)}\right)_{\alpha\in\Gamma}
       :0\le\ell<r,\ b\ge0\right\rangle,\qquad l_r=\operatorname{rk}\mathscr R_r .
$$
整性由 [ORBIT_HEIGHT §2.1](ORBIT_HEIGHT.md) 的等差数列分母证明，$\ell$ 阶的 $T$ 次数至多 $(k-1)\ell$。有
$$
 \boxed{\displaystyle l_r\le \min\{N,\ r+(k-2)\tbinom r2\}.}             \tag{R1}
$$
若去末坐标的 $\Gamma$ 包含非负总次 $\le r-1$ 的整个整数单纯形的一个平移，第二个上限取等。这里的秩指对所有移位同时使用的系数行，不是 $\ell$ 的个数。

**证明。** 在 $\mathbb Q(T)$ 上对 $\ell$ 行作可逆三角替换，不改变它们各系数行合在 $\mathbb Q$ 上的消空间。具体地，右核向量限为常数向量，乘非零有理函数、加上前行的有理函数倍都不改变共同右核。把比值先除以 $(1-s_kv/(1-s_kT))^{d/m}$，再用 $w=v/(1-s_kv/(1-s_kT))$ 作新变量，并对每阶清公共因子。所得是下式第 $\ell$ 阶系数的行（另一次公共的 $w$ 缩放已消掉 $1-s_kT$）
$$
        \prod_{i<k}\big(1-(s_i-s_k)w/(1-s_iT)\big)^{\alpha_i/m}.
$$
乘 $\prod_{i<k}(1-s_iT)^\ell$，次数至多 $(k-2)\ell$。合计得 (R1)。

其关于 $\alpha_1,\ldots,\alpha_{k-1}$ 的最高次齐次部分是
$$
  \frac{(-1)^\ell}{m^\ell\ell!}
 \left(\sum_{i<k}\alpha_i(s_i-s_k)\prod_{j<k,j\ne i}(1-s_jT)\right)^\ell .
$$
括号中的 $k-1$ 个一元系数在 $T=1/s_i$ 逐个分离，故构成次数至多 $k-2$ 的一组基。它们的 $\ell$ 重乘积张满次数至多 $(k-2)\ell$ 的空间（每个单项式可以拆幂）。因此按 $T$ 取系数后，这 $(k-2)\ell+1$ 个齐次式线性无关。再按 $\ell$ 递降取最高次即得全体独立。平移单纯形对总次 $\le r-1$ 的式子给单射，因平移后用各变量的二项式之积为基，按总次排列得到单位三角方阵。故原来的评价行也全独立。

### 1.1 从同余到重数

对一批不同素数 $p=mH_p+1$，这里 $H_p$ 为正整数，设 $r<p$。给每一列一个整数多项式 $c_\alpha(S)$，要求
$$
 P_{\alpha,p}(S)=\prod_i(1-s_iS)^{H_p\alpha_i},\qquad
       \sum_\alpha c_\alpha(S)P_{\alpha,p}(S)u_\alpha=0
       \quad\bmod p\quad(u\in\mathscr R_r)                         \tag{R2}
$$
为多项式恒等式。$u$ 取原来的整数生成行即可。令
$$
 Q_j(T)=(m^2\Omega(T))^j[v^j]
       \sum_\alpha c_\alpha(T+v)g_\alpha(T+v)/g_\alpha(T).
$$
任一 $t\in\mathbb F_p$ 使 $(1-s_i t)^{H_p}$ 对所有 $i$ 相等且非零，称为成功根。则
$$
           (T-t)^r\mid Q_j(T)\pmod p\qquad(0\le j\le p-r).         \tag{R3}
$$

事实上记 $h_\alpha(v)=g_\alpha(t+v)/g_\alpha(t)$，在 $\mathbb F_p$ 中取截断到次数 $p-1$ 的比值。由 $H_p\equiv-1/m\bmod p$，它等于 $P_{\alpha,p}(t+v)/P_{\alpha,p}(t)$ 的同阶截断。所有列的分母都等于相同非零值，因为总重相等。以 $S=t+z$ 代入 (R2)，用 $\Omega(t)\ne0$，即得
$$
 \sum_\alpha c_\alpha(t+z) h_\alpha(z)/h_\alpha(u)=0
       \pmod {z^p,u^r}.
$$
代 $z=v+u$ 后 $z^p=v^p+u^p$ 在 $(v^p,u^r)$ 内，故可取 $v^j$ 系数。特征零先取分数幂局部比再降模，和该替换一致，所用系数总阶至多 $j+r-1<p$。乘回单位得到 (R3)。若只加 $\sum c_\alpha(S)P_{\alpha,p}(T)\equiv0\bmod (T-S)^r$，固定 $T=t$ 则可知 $Q_0$ 有重数，但 $Q_0$ 本身可能恒零。这里使每个可用的 $Q_j$ 都保留重数。

### 1.2 保证有一串非零列

设 $X\ge2,\ X\le H_p\le 2X,\ r\le N\le X,\ N\ge4$，$U=\sum_p\ln p$。把前两坐标以外的投影大小记作 $B_0$，当 $k=2$ 取 1。若
$$
        N>2(r-1)B_0,\qquad
        (2Xd+N+1)U l_r< N^2(N+1)(\ln2)/4,                        \tag{R4}
$$
则有一组满足 (R2) 的 $c_\alpha$，各次数 $\le N$、各整数系数绝对值 $\le2^N$，而且存在固定后 $k-2$ 坐标下的至少 $r$ 列有 $c_\alpha\ne0$。

各输入系数取 $0,\ldots,2^N$。(R2) 的像按原始整数生成行计算，模 $p$ 的秩至多 $l_r$（用整数子式），无须除以可能是 $p$ 倍数的行变换分母。像数的对数至多 (R4) 第二个左端。故某一纤维的大小大于 $(2^N+1)^{3N(N+1)/4}$。固定其中一个表，与它相差至多一半列的表至多 $2^N(2^N+1)^{N(N+1)/2}$，严格较小。取差有超过一半列非零。再用 (R4) 第一个不等式即得结论。

### 1.3 检查

`python3 -I -B -S code/shifted_jets.py`。选 $2\le k\le5,\ 2\le r\le5,\ d=r-1,\ m=r,r+3$ 的 32 个完整单纯形，按原始有理函数在足够多整数点求值，模 $1000000007$ 消元达到 (R1) 的上界。另以 $s_i=Y^{i-1},Y=9,25$ 做六套 CRT 多项式，按实际素数模重建，21 个成功根、273 组 $Q_j$ 检验含 299 个高次项。另算分开变量的整个截断矩形。CRT 系数只核代数，未用作 (R4) 的小解。

## 2. 重根逐层收费（P-NTAIL-471 · PROVED）

保留 §1.2 对 $X,N,r$ 的设定，允许不用 (R2)、(R4)，只要求有该大小的 $c_\alpha$，含固定后 $k-2$ 坐标的 $r$ 个非零列，且 (R3) 对选定的根集 $E_p\subset\mathbb F_p$ 和所有 $0\le j<X$ 成立，每个根都满足 $\Omega(t)\ne0$。取 $|s_i|\le25^M,\ M\ge1$，写
$$
      a=k+1,\quad C=20a(M+\ln(mN+1)),\quad F=\max_p |E_p|.
$$
非空批次有
$$
 \boxed{\displaystyle
       \sum_p |E_p|\ln p\le FCN+
           64a(C+\ln(3mX))N^2/r .}                               \tag{R5}
$$
配 (R2) 时 $j+r-1<p$ 由 $j<X,\ r\le X,\ p\ge2X+1$ 保证。有限域中并不要求各列非零，非零列条件仅用于特征零。$E_p$ 不需要是同一个整数根集的像，也不必在子群或陪集中。

### 2.1 各重数层之和

以 $A_{j\alpha}$ 为 $Q_j$ 的列项，$n$ 为 $c_\alpha\ne0$ 的列数。由 [ORBIT_HEIGHT §7.1](ORBIT_HEIGHT.md)，有
$$
 \deg Q_j\le a(N+j),\quad\ln\|Q_j\|_1\le C(N+j),\quad
 W=\det (A_{j\alpha})_{0\le j<n,\ c_\alpha\ne0}\ne0,\quad
 \deg W\le2aN^2,\quad\ln\|W\|_1\le3CN^2.
$$
且存在 $j_*<N$ 的非零 $Q_*=Q_{j_*}$，其次及对数一范数分别至多 $aN,CN$。该处指数上限 $b$ 取 $m$，仅需分歧点 $1/s_i$ 互异且 $\ln(1+|s_i|)\le4M$。分数幂的分歧域证明和 $T\mapsto S-v$ 的 Wronskian 证明均不要求 $s_i$ 为正。零多项式的对数界按 $-\infty$ 计。

对 $Q_*$ 的每个非常数本原不可约因子 $P\nmid\Omega$，写
$$
 e_P=\min\{r,\nu_P Q_*\},\quad j_{P,i}=\min\{j\ge0:P^i\nmid Q_j\}
                    \qquad(1\le i\le e_P).
$$
则所有这些数有限，且有同时的整除
$$
       \boxed{\qquad
           \prod_P P^{\sum_{i=1}^{e_P}(j_{P,i}-i-n+2)_+}\mid W .\qquad}      \tag{R6}
$$
为证此式，取 $P$ 的一个复根 $\xi$。记
$$
   h_\alpha(z)=g_\alpha(\xi+z)/g_\alpha(\xi),\quad
   F_\alpha(z)=c_\alpha(\xi+z)h_\alpha(z),\quad
   K(z,u)=\sum_\alpha F_\alpha(z)/h_\alpha(u).
$$
按 $z-u$ 展开有
$$
      K(z,u)=\sum_{j\ge0}Q_j(\xi+u)
          \left(\frac{z-u}{m^2\Omega(\xi+u)}\right)^j .             \tag{R7}
$$
$W(\xi+z)$ 与 $F_\alpha(z)$ 的 Hasse Wronskian 只差单位。若全体 $Q_j(\xi)=0$，则 $K(z,0)=0$，这与 Wronskian 非零矛盾，故所有 $j_{P,i}$ 有限。(R7) 还给 $[u^{i-1}]K$ 在 $z=0$ 的阶至少 $j_{P,i}-i+1$。

这 $e_P$ 个列组合线性无关。事实上限制到题设的 $r$ 列，$1/h_\alpha(u)$ 除去一个公共单位后为 $L(u)^{\alpha_1}$，其中
$$
     L(u)=\left(\frac{1-s_1u/(1-s_1\xi)}
                      {1-s_2u/(1-s_2\xi)}\right)^{1/m}.
$$
$L(0)=1,\ L'(0)\ne0$，各 $\alpha_1$ 互异。换元 $L(u)-1$ 后，前 $e_P$ 行是二项式 Vandermonde。把这些列组合补成可逆常数变换，每列在 Hasse 导数中最多损失 $n-1$ 阶。因此任一根处 Wronskian 的阶至少为 (R6) 中的指数。特征零各共轭根不同，再按本原性得到整数整除。

记 $d_P=\deg P,\ h_P=\ln\|P\|_1$。由 $\prod P^{e_P}\mid Q_*$、(R6) 和 [SQUARE §2](SQUARE.md) 的因子一范数乘积界，得到
$$
 \sum_{P,i}d_P(N+j_{P,i})\le5aN^2,\qquad
 \sum_{P,i}h_P(N+j_{P,i})\le12CN^2 .                              \tag{R8}
$$
这里 $N+j_{P,i}\le3N+(j_{P,i}-i-n+2)_+$。基线的高度项至多 $3N(CN+aN\ln2)$，其余至多 $3CN^2+2aN^2\ln2$，用 $a\le C$ 即可。

### 2.2 把模 $p$ 的重数分派给不同层

若 $p$ 整除 $Q_*$ 的内容，其全部根照旧合付至多 $FCN$。余下的 $p$ 固定一个 $t\in E_p$。对各 $P$ 记 $w=\nu_{T-t}(P\bmod p)$，本原性保证有限。给其第 $i$ 层分配
$$
             b_i=\min\{w,\ (r-(i-1)w)_+\}.
$$
按单个因子合计是 $\min(e_P w,r)$。由 (R3)，所有因子和层的合计至少为 $r$，因为已排除了 $\Omega$ 的根。该分配允许不同的 $P$ 在相同的 $t$ 命中。

若 $j=j_{P,i}<X$，令 $b=\nu_P Q_j<i$，$V=Q_j/P^b$。$P,V$ 在特征零互素，而在模 $p$ 至少都有 $(T-t)^{b_i}$ 作因子。这是因为 (R3) 对 $Q_j$ 有效，除去 $P^b$ 最多损失 $(i-1)w$。按 [ORBIT_HEIGHT §1.2](ORBIT_HEIGHT.md) 的 Sylvester 秩亏论证，整层 $\sum_{p,t} b_i\ln p$ 至多
$$
 \ln|\operatorname{Res}(P,V)|\le
           (2d_P C+h_P a)(N+j).
$$
此处 $\ln\|V\|_1\le(C+a\ln2)(N+j)$；若 $V$ 在模 $p$ 全零，所需秩亏仍至多 $\deg P$。所有这些层共计至多 $22aCN^2$。若 $j\ge X$，每颗每层甚至对所有 $t$ 也只付 $d_P$，由 (R8) 求和是每颗至多 $5aN^2/X$，再用 $U\le2X\ln(3mX)$。除以 $r$ 得 (R5)，常数已放宽。

### 2.3 反查和限制

`python3 -I -B code/repeated_cost.py`（SymPy）。用 6 张 $k=2,\ m=3,5$ 的 CRT 表，固定总重 $d=2,3$，取 $r=d$。另在 $-1$ 强加特征零的前 9 项相消。计算 6 个非零 Wronskian，14 个强制层的首次失去整除，超过 $2n$ 的超额共 22。以实际整式因式分解核各个 resultant，46 个根、53 次非零分派合计 114 个重数单位。同一个 resultant 每付一次便整除掉已收的素数幂。这里同样不测试小解的存在门槛。

**对目标的局限。** 对完整单纯形、$k\ge3$，(R1) 为二次，(R4) 右端为三次。在保持其余参数不变的比较中，由 (R4) 用 $N$ 的三次方覆盖 $l_r$，再按 (R5) 用 $N^2/r$，其中 $l_r^{2/3}/r\ge (r(r-1)/2)^{2/3}/r$，随 $r$ 无界。这里没有排除其它列集合、利用素数间额外同余，或在 $p$ 进意义下提升 (R3)。未将新的上界替换进 (I5)。两节只处理非零目标的算术，未对零线或任意偏置投影作推论。
