# 从较小素数的局部数据夹住真轨道人数

## 1. 整数上下界（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取奇数 $3\le n\mid m$。只用其中第二族的一个域
$$
                 K=\mathbb Q(i,\zeta_m,9^{1/n},25^{1/n})            \tag{3439}
$$
的 Dedekind zeta 的 GRH，包括 §2 主角色所需的子域结论也由这个域传下。$d=\varphi(n)$。取整数 $W\ge4096$，实数 $\lambda>0$，满足
$$
 \begin{gathered}
  U=d(12+2\ln(30mn)+\ln(3+8W)),\quad
  \lambda\ge8192U,\quad X=e^\lambda,\quad V=W\lambda,\\
  L=\lfloor W/4\rfloor,\quad \Delta=16\lambda/L,\qquad
                  2\Delta\le H\le\lambda/8 .                         \tag{3440}
 \end{gathered}
$$
取 $\mathcal B\subset(\mathbb Z/4m)^\times$，对取逆封闭，各成员均 $\equiv3\bmod4$ 且 $\equiv1\bmod n$。取 $\mathcal O\subset(\mathbb Z/n)^2$，在同时乘任一单位下不变。两集合**不要求**单点或单轨道。在 $p\bmod4m\in\mathcal B$ 的素数处，按任一生成元取 3、5 的指数对 $\mathbf x_p\bmod n$。只读 $\mathbf x_p\in\mathcal O$，与生成元无关。定义
$$
     N(u,v)=\#\{p\ {\rm prime}:\ Xe^u\le p\le Xe^v,\
              p\bmod4m\in\mathcal B,\ \mathbf x_p\in\mathcal O\}.
$$
下文给出的**一个整数** $J$ 满足
$$
                 \boxed{\quad N(\Delta,H-\Delta)
                        \ \le J\le N(-\Delta,H+\Delta).\quad}         \tag{3441}
$$
它只用以下输入，直接作用在真素数上，不用改值假设。

1. [RAYGAUSS §§2–3](RAYGAUSS.md) 中 $t=n$ 的有限角色、导子与判别式数据，包括 §2 说明的零向量。这些是非算术项及用以读局部因子的代数数据。
2. $p\le X^{1/4}$ 上的局部因子，含计算高次项的幂。由此可读全部 $j\le X^{1/4}$ 的 Dirichlet 系数。
3. 至多另用 $X^{1/4}<p\le X^{5/12}$ 上的三次项。下面任一种条件使第 3 项**完全不需要**。
   * $\mathcal B$ 中没有任何模 $4m$ 的立方。
   * $3\mid n,\ 3\nmid\varphi(n)$，且 $\mathcal O$ 不含模 3 两分量全零的向量。特别包括 $n=3$ 时任意非零方向，而 $m/3$ 任意奇数。

(3441) 夹住的可以是 $n\mid C_p$，取 $\mathcal O=\{0\}$ 即可。还可在 $3\mid M_p$ 时取 $n=3$，仅检验 $3\nmid C_p$，此时取全部非零方向，属于无三次项的情形。质数集合在两侧只差对数端点各 $\Delta$ 的平移，$\Delta\le 65\lambda/W$。不取平滑主项近似代替实际的 $J$。这是一个有限预测式，不表示目前能把 (3440) 开始的输入全部算完。单凭 (3441) 还不足以确定 $J$ 的量级。

## 2. 把常数轨道也写进角色平均

### 2.1 所有 $w$ 使用同一分母

取 $F=\mathbb Q(\zeta_n)$。对 $w\in(\mathbb Z/n)^2$ 和模 $4m$ 的每个 Dirichlet 角色 $\chi$，按 RAYGAUSS §2.1 的有限射线角色取本原 $L$ 函数，将其负对数导数系数的实部写为 $c_{\chi,w}(j)$。取值和谱满足 [WIDEMOMENT §1](WIDEMOMENT.md) 的估计，统一用 (3440) 的 $d,U$。这里要说明非本原向量和零向量。

* RAYGAUSS §2.2 在证明 (3126) 和传递零点时用的是**全部**相对角色。$w$ 不本原时其平移角色阶仍整除 $n$，§2.1 的导子上界和好素理想的核对照用。非平凡相对角色都给非主本原射线角色，因为该文 §2.2 由一阶极点排除了额外主角色。故用 (3124)–(3125)，$B=2\ln(30mn)$。
* 相对角色平凡时所用本原函数就是 $\zeta_F$，须保留 (3075) 的极点项。其 GRH 由 (3126) 后全部射线角色的乘积在 $\Re s>1/3$ 的分解和关于临界线的反射得到。用 [NEARSPLIT §2.1](NEARSPLIT.md)，$\ln(15d)\le 2\ln(30mn)$。这里始终只对 (3439) 假设零点位置。

有 $|c_{\chi,w}(p^a)|\le d\ln p$。对 $p\nmid30m$，记
$$
       R_n(z)=\frac1d\sum_{u\in(\mathbb Z/n)^\times} e_n(uz),
                 \qquad e_n(z)=e^{2\pi i z/n}.
$$
由 RAYGAUSS §2.3 的同一 Frobenius 作用，
$$
 \begin{split}
   c_{\chi,w}(p^a)&=\Re\big(\chi(p^a)b_w(p^a)\big),\\
   b_w(p^a)&= d(\ln p)R_n(a w\cdot\mathbf x_p)
                                      \qquad(p\equiv1\bmod n).
 \end{split}                                                         \tag{3442}
$$
第一式中 $b_w$ 与 $\chi$ 无关，因为在所有好素理想处 $\chi$ 只读范数。第二式仅在剩余次数 1 处使用，取 $a$ 次幂就是平移指数乘 $a$，平方底数带来的 2 在单位平均中消掉。**没有**在绝对剩余次数 3 处使用未核实的互反公式。

### 2.2 一次项和需修正的幂

置
$$
   C_\chi=\sum_{b\in\mathcal B}\overline{\chi(b)},\qquad
   E_w=\sum_{v\in\mathcal O}e_n(-w\cdot v),\qquad
   c_*(j)=\sum_{\chi,w}\frac{C_\chi E_w}{d\,\varphi(4m)n^2}
                                 c_{\chi,w}(j) .                    \tag{3443}
$$
两个常数都为实数。权的绝对值和至多 $|\mathcal B||\mathcal O|/d$，$|\mathcal B||\mathcal O|\le 4mn^2\le e^{\lambda/8192}$。用有限角色正交性和 (3442)，对 $p\nmid30m$ 有
$$
 \begin{split}
   p^a\bmod4m\notin\mathcal B &\ \Longrightarrow\ c_*(p^a)=0,\\
   p^a\bmod4m\in\mathcal B,\quad p\equiv1\bmod n
       &\ \Longrightarrow\
   c_*(p^a)=(\ln p)\mathbf1_{\{a\mathbf x_p\in\mathcal O\}} .
 \end{split}                                                         \tag{3444}
$$
确实先对 $\chi$ 求和，取逆封闭使实部也能恢复该同余类集合。再对 $w$ 求和得到 $a\mathbf x_p$ 的单位轨道在 $\mathcal O$ 内的比例，只有 0 或 1。特别在全部出现的一次素数上恰好取出所需的指标。

只用 $X^{7/8}\le p^a\le X^{5/4}$ 的项，其中一次素数必好。$a\ge5$ 或 $p\mid30m$ 均有 $p\le X^{1/4}$。好素数偶次项全消。因此只剩 §1 第 3 项。若 $\mathcal B$ 避开立方，第一式即可。另一情形，$p^3\bmod4m\in\mathcal B$ 给出 $p^3\equiv1\bmod n$，因 $3\nmid\varphi(n)$ 有 $p\equiv1\bmod n$。此时第二式右侧为零。坏素数的高次项仍在 §1 第 2 项中读取。

## 3. 用低段系数预测真素数的局部权

### 3.1 核和覆盖范围

$k,S,h,f$ 如 [WIDEMOMENT (3421)](WIDEMOMENT.md)。此处 $b=\lceil4\lambda\rceil$，置
$$
 G(x)=\left|\frac1L\sum_{v=0}^{L-1}e^{ivx/\lambda}\right|^{2b},
 \qquad Z=\int_{\mathbb R}f(x)G(x)\,dx,\qquad
 A(\alpha)=\sum_{\substack{p\bmod 4m\in\mathcal B\\\mathbf x_p\in\mathcal O}}
                     (fG)(\ln p-\alpha) .                             \tag{3445}
$$
$G$ 的 Fourier 展开系数非负，和为 1，频率绝对值至多 $b(L-1)/\lambda< 3W/2$。对 $\Delta\le |x|\le S$，几何和与 $\sin u\ge 2u/\pi$（$0\le u\le\pi/2$）给
$$
       G(x)\le(\pi/16)^{2b}\le e^{-12\lambda},
                     \qquad 1\ge Z\ge 1/(32 S W).                    \tag{3446}
$$
下界用 $|x|\le1/(8W)$，此时 $G(x)\ge1-2W|x|\ge3/4$，且 (3431) 前的截面论证给 $f(x)\ge e^{-W|x|/2}/(2S)\ge1/(4S)$。

### 3.2 每次平移的预测

对所有 $\lambda\le\alpha\le\lambda+H$，由 §1 输入构造实数 $P(\alpha)$ 满足
$$
                     |P(\alpha)-A(\alpha)|\le e^{-V/128}.            \tag{3447}
$$
按以下次序计算。

* 对每一 $(\chi,w)$ 使用 [WIDEMOMENT (3424)–(3426)](WIDEMOMENT.md)，只将该处的 $M=8N$ 换成 $12N$，$N=\lfloor8WU\rfloor$。由 $a=\alpha/M$ 得 $Na+S\le 7\lambda/32$。带负幂的余项仍只用 $[-N,N]$ 的矩。商的系数一范数至多 $\binom{13N}{2N}\le (13e/2)^{2N}\le2^{9N}$，故同一误差 $e^{-V/32}$ 有效，频率可取至 $2W$。这一步只用 (3439) 如 §2 所传的零点假设。必须按角色分别求预测再作线性组合，不能假设组合后的谱非负。
* 先以 $c_*(j)/\ln j$ 取代 (3445) 中的一次素数指标，求和遍及全部 $j\ge2$。对 $x=\ln j-\alpha$，用
$$
    b_\alpha(z)=
       \frac{\exp((\alpha-i\lambda\log(1+z))/2)}
                       {\alpha-i\lambda\log(1+z)},\qquad z=e^{ix/\lambda}-1 .
$$
   在 $|x|\le S$，这给 $\sqrt j/\ln j$。取在 0 的 Taylor 多项式至 $l=\lfloor V/128\rfloor$ 项次，代入 $z$ 后记为 $B_l(x)$。在 $|z|\le1/2$，有 $|b_\alpha|\le4e^\lambda/\lambda$，因为 $\alpha\le9\lambda/8$ 且 $|\log(1+z)|\le\ln2$。如 (3429) 所证，$B_l$ 的误差至多 $8e^\lambda4^{-l}/\lambda$，系数绝对和至多 $8e^\lambda 4^l/\lambda$。将 $B_lG$ 作有限 Fourier 展开，频率至多 $2W$。对每个频率使用第一步的预测再按 (3443) 合并，取实部。
* 最后从预测中原额减去 $a\ge2$ 时
$$
          \sum_{p^a}\frac{c_*(p^a)}{a\ln p}(fG)(a\ln p-\alpha).
$$
   支撑全在 §2.2 的范围内，所需输入已经逐一列出。这里除以 $a$。

证明误差时，单列的多项式截断用 $\ln j\le5\lambda/4$、$f\le W/8$ 和 $\sum_{j\le X^{5/4}}1/\sqrt j\le 2e^{5\lambda/8}$。再计入预测误差，两者合计在按角色组合后至多
$$
  \frac{e^{\lambda/8192}}d
    \left(3dW e^{13\lambda/8}4^{-l}
           +\frac{8e^\lambda}{\lambda}4^l e^{-V/32}\right)
                      \le e^{-V/128}.                               \tag{3448}
$$
例如用 $\ln W\le\lambda/8192,\ V\ge4096\lambda,\ 1.38<\ln4<1.4$，两项各小于一半。

## 4. 有限个平移就足够

### 4.1 不需要预测值的导数

把 $[\lambda,\lambda+H]$ 等分成 $\lceil32WH/\lambda\rceil$ 份。每份取 $b$ 个等距点，含两个端点。给实函数 $T$，记 $Q(T)$ 为逐份作次数小于 $b$ 的插值再精确积分之和。只需至多 $b(4W+1)$ 个值。定义
$$
                   J=\left\lfloor Q(P)/Z+1/2\right\rfloor.          \tag{3449}
$$
$Z$ 可由 (3445) 的有限指数展开逐项代入 $h$ 得出，故此处没有尚须求解的积分方程。

先在真正的 $A$ 上作误差估计，不对 $P$ 求导。写 $\delta$ 表示一份长度。逐次用均匀密度卷积的滑动差分，$0\le r\le b$ 有
$$
       \|f^{(r)}\|_\infty\le (W/8)(W/4)^r .
$$
确实每次求导用去一个因子，乘至多 $2/(8/W)$，最后尚有至少两个连续卷积的均匀因子，因为 $b\le2k-2$。由 $G$ 的系数和及频率，
$$
       \|A^{(b)}\|_\infty\le e^{5\lambda/4}W(3W)^b .
$$
在插值多项式上加一个节点乘积的倍数，使之在所求点取真值，对差用 $b$ 次 Rolle 定理，给出最大误差至多 $\delta^b\|A^{(b)}\|_\infty/b!$（节点处误差为零）。$b!\ge(b/e)^b$ 来自 $\ln x$ 的积分下和比较。因此
$$
 \left|Q(A)-\int_\lambda^{\lambda+H} A(\alpha)\,d\alpha\right|
 \le H e^{5\lambda/4}W(3e/128)^b.                                    \tag{3450}
$$
一份中第 $j$ 个 Lagrange 基函数的模至多 $(b-1)^{b-1}/(j!(b-1-j)!)$，$0\le j<b$。加总得 $(2e)^{b-1}$ 上界，从而
$$
             |Q(P)-Q(A)|\le H(2e)^{b-1}e^{-V/128}.
$$
两项之和除以 $Z$ 小于 $e^{-6\lambda}$。例如 $32SWH\le e^{\lambda/8}$，$\ln W\le\lambda/8192$，$\ln(128/(3e))>2.7$，$\ln(2e)<1.7$，$b-1<4\lambda$。

### 4.2 上下夹逼

一个合条件的 $p$ 对 $\int A/Z$ 的贡献介于 0 与 1。在 $[\Delta,H-\Delta]$ 中的对数位置至少贡献 $1-e^{-12\lambda}/Z$，在 $[-\Delta,H+\Delta]$ 外至多贡献 $e^{-12\lambda}/Z$，由 (3446) 和 $\int f=1$。全部支撑内至多 $X^{5/4}$ 项。因此
$$
     N(\Delta,H-\Delta)-1/8 \le Q(P)/Z\le N(-\Delta,H+\Delta)+1/8 ,
$$
由 (3449) 即得 (3441)。若对 $Q(P)/Z$ 再作绝对误差不超过 $1/8$ 的有理近似，以近似值取整也有 (3441)。这不需要判断精确的半整数等号。$P$ 的定义允许精确实数运算，不主张实际算法多项式时间。为避免在近似正规方程中判断奇异性，也可按下一段取有容差的预测。

### 4.3 有理系数的替代选择

(3425) 用于 $M=12N$ 时，依次枚举实虚部有理的首一 $N$ 次多项式，按分母、分子高度之和递增。只检验
$$
   \int |q(z)|^2d\mu < 4W^2U\,4^N16^{-k},\qquad
   \|H_q\|_1<2^{9N},
    \qquad z^{13N}=q(z)^2H_q(z)+R_q(z),\quad\deg R_q<2N .
$$
一边增加候选，一边加细已知矩的区间，取任一个两项均严格通过的。存在性由 (3424) 和 $\binom{13N}{2N}<2^{9N}$ 及系数连续性。仍只需同样的矩。将 (3426) 中的 32 改为 64 仍有该式末界，所以 (3447) 保持原精度。这里采用有理多项式作为 (3449) 的可选定义，不需要两种预测在舍入前严格相等。判别式、角色和极点数据均作为 §1 所列输入。常数复核不借用外部的数值求积或逼近定理。查过仓库 FEJER_TRIANGLE、SPECTRUM、POSITIVE_KERNEL 所涉材料，§§3–4 的核、插值与系数界均在此直接证明。

## 5. 直接给 (2873) 的多处真重数作上界

### 5.1 同时固定多个指数

$\mathcal L$ 为任一有限奇素数集。指定非负整数 $v_\ell\le u_\ell$，取
$$
 \begin{split}
    m&=\prod_{\ell\in\mathcal L}\ell^{u_\ell+1},\qquad
    n=\prod_{\ell\in\mathcal L}\ell^{u_\ell-v_\ell+\mathbf1_{v_\ell>0}},
                 \qquad n>1 .
 \end{split}                                                        \tag{3451}
$$
取 $\mathcal B$ 要求 $p\equiv3\bmod4$，各处 $v_\ell(M)=u_\ell$。这是对取逆封闭的单位集，且 $p\equiv1\bmod n$。在 $\mathcal O$ 要求两分量同时被 $\ell^{u_\ell-v_\ell}$ 整除，若 $v_\ell>0$ 还要求不同时被高一次的幂整除。则所计对象**恰好**是
$$
              v_\ell(M)=u_\ell,\qquad v_\ell(D_p)=v_\ell
                                      \qquad(\ell\in\mathcal L).      \tag{3452}
$$
因为 $M=(p-1)/2$，在平方子群内 $9,25$ 的指数正是原来 $3,5$ 的指数，$C_p$ 是这两个指数与 $M$ 的 gcd，且 $D_p=M/C_p$。$u_\ell=v_\ell=0$ 时 $\mathcal O$ 在此无需任何限制。若 $v_\ell>0$ 还可指定两指数同除 $\ell^{u_\ell-v_\ell}$ 后在模 $\ell$ 上的方向，仍是单位轨道的并。

例如 $u_3=v_3=a\ge1$，取 $n=3,\ m=3^{a+1}$，$\mathcal B$ 在模 $3^{a+1}$ 上有两个类 $1+3^a,1+2\cdot3^a$，按 CRT 各取惰性的一半。取非零的 8 个向量，或任一条线上的两个非零向量。这样 (3441) 同时限制了**所有**这些 $D=3^a r$ 的真素数人数，所用域为第二族 $(3^{a+1},3,3)$，没有三次项。这个例子要求 $\ln p$ 足够大以满足 (3440)，不能在 (3065) 的 $a\asymp\ln X$ 上直接使用。与只计 $3^{a}\mid M$ 也有区别，这里还取到了真阶的完整指数。

### 5.2 同一平移下的有符号比较

给定共同的 $X,H,W$，可以在一次不等式内使用多份 §1 的输入，分别用各自第二族 $(m,n,n)$ 的 GRH，要求对每份满足 (3440)。取第 $i$ 份的未取整预测 $J_i^*=Q(P_i)/Z$。对所有惰性素数取相同的权
$$
        w(p)=\frac1Z\int_{\lambda}^{\lambda+H}
                                   (fG)(\ln p-\alpha)\,d\alpha.
$$
若第 $i$ 份的集合指标是 $b_i(p)$，由 §4.1 直接有
$$
               \left|J_i^*-\sum_p b_i(p)w(p)\right|< e^{-6\lambda}.
$$
这里 $b_i$ 与 (2533) 的类型价格无关。取任意非负标签价 $t(p)$，只在 $Xe^\Delta\le p\le Xe^{H-\Delta}$ 非零。允许 $\gamma_i$ 为正或负，只要
$$
               \sum_i\gamma_i b_i(p)\ \ge t(p)
                   \quad(X^{7/8}\le p\le X^{5/4})
$$
对全部惰性素数成立，就有
$$
       \boxed{\qquad
         \sum_p t(p)\le
        \frac{\sum_i\gamma_i J_i^*+e^{-6\lambda}\sum_i|\gamma_i|}
                    {1-e^{-12\lambda}/Z}.
        \qquad}                                                      \tag{3453}
$$
因为组合后再乘 $w(p)$，内段的 $w(p)$ 至少是分母，其它位置合计的系数非负。这一步须在同一窗口用同一权，不能反向减掉单独取整的上界。若每个预测含有另行认证的绝对误差 $\epsilon_i$，在分子另加 $\sum_i|\gamma_i|\epsilon_i$ 即可。

例如固定 [POWERDUAL §4 (2873)](POWERDUAL.md) 的 $q,r$，取任意一段 $a$ 和
$$
    t(p)=\sum_a \mathbf1_{\{D_p=q^a r\}}q^{1-a}g_p^*
          \mathbf1_{\{Xe^\Delta\le p\le Xe^{H-\Delta}\}} .
$$
这时 (3453) 界的是扣 $H_{qr}$ 以前的加权重数，可以一次计多颗、多个 $a$。用若干 (3452) 和单位轨道指示组成的质量上界必须对所有候选真阶成立，包括窗口外沿未收费者。一个直接但可能很宽的用法是只取 (3452) 内的部分，整类收其可能出现的 $q^{1-a}g_p^*$ 最大值（空集取 0）。$g_p^*\le\Gamma_p\le 3D^{1/3}$ 也给出只用所列 $D$ 的上界，因为 $k\le D$。可先由 $D\mid M,\ h,g\mid D,\ [h,g]=D$ 放宽候选，利用 (3452) 各幂次的相斥性。**没有把 (3453) 右边的真预测数换成分裂密度**；尚缺能完成 (2873) 的统一上界，尤其是 $\ln D$ 与 $\ln p$ 可比时不能任意将 $m$ 取到 $D$。

## 6. 数值和重放

~~~bash
python3 -I -B -S code/orbitcount.py | cmp - code/receipts/orbitcount.txt
~~~

八个 $(m,n)$ 的同余类测试共 1468 项，其中 956 项在互逆双元素集，计到 55 个立方原像和 13 个无立方类集。对 $n=3,5,7,9,15,21,25$ 直接遍历 $n^2$ 个 $w$ 并用整数 Ramanujan 和计算 20252 个 Fourier 投影，含 2824 个应为零的三次项。对 $p\le130000$ 的 7159 个素数与模数组合，零向量 411 项。另按 $7<p\le130000$ 的 6101 颗惰性素数，以 fibrekit 的两阶核对 (3452) 在 $3,5,7$ 的 25979 项逐级比较，128 种三处联合取值，2708 颗有 $v_3(M)=v_3(D)>0$。等距插值用有理数核 189 个单项式矩，另核 (3448)、(3450) 的指数余量。

此处是可算范围内对各代数式、常数和小样本的检查。$X$ 达 (3440) 的完整 (3449) 没有在机器上求值，不把辅助检验当作大区间的真计数收据。
