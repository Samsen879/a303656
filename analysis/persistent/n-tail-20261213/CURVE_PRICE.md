# 多分母、同一批扭点的总精度

[GAUSSIAN_CHORDS](GAUSSIAN_CHORDS.md) 的单条方向、单层读数有调和增长。本篇检验把这种增长叠加到全部读数、再和普通重数插值比较的策略。允许使用**实际需要的共轭点全集**，不用要求所有开根都为零。只读研究提出全层 Hölder 估计。以下改为先将中心逐轴取 $g$ 次幂，解决轨道会变窄的问题。

## 1. 计价规则

$B=(3,5),\ A=B^2$。给有限个惰性素数 $p>5$，要求
$$
 d_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]\mid L,
 \qquad L=3^i5^j,\quad i,j\ge0,\qquad k=2L .
$$
令 $e_p=\min(v_p(9^{d_p}-1),v_p(25^{d_p}-1))$。故 $e_p$ 等于两个 $B^k-1$ 分量的最低赋值。$g$ 是正整数且各 $p\nmid g$。

取有限多个本原非奇异整数二阶矩阵 $M$，本原指四项 gcd 为 1，令第一非零项为正。$M$ 对环面点的作用指两行的幂单项式，记作 $M[\,\cdot\,]$。令 $T=\max_{i,j}|M_{ij}|,\ N=|\det M|$，依赖 $M$。这包括所有本原高斯方向，不要求 $M$ 在模 $p$ 可逆。对每个 $p,M$ 有一表不同的非零既约分数 $a/b$，$b>0,\ p\nmid b$，以及重数 $m=m_{p,M,a/b}\ge1$。取当地约化为 1 的唯一幂根
$$
              Z_{p,M,a/b}=M[(B^k)^{a/b}].
$$
对 $Z$ 取全部有理共轭和 $\mu_g^2$ 平移，记所得轨道为 $O$。同轨重数取最大值 $m_O$。若 $F$ 有理且在当地各锚点平移上至少达给定重数，其所有共轭处也如此。不同 $(M,a/b)$ 的轨道不交。确实在任一复嵌入逐轴取绝对值的对数得到 $(ka/b)M(\ln3,\ln5)^{\rm tr}$，由独立性和本原有向规范可恢复 $(M,a/b)$。

定义
$$
      q_O=|O|/g^2,\quad c_O=T |a|\, |O|/(gb),\qquad
      U=\sum_O q_O m_O^2,\quad V=\sum_O c_O m_O^2 .
                                                               \tag{CP1}
$$
普通重数线性条件条数（按点列出，不求秩）在 $[g^2U/2,g^2 U]$。中心的两坐标中较大的对数高度在 $[kT|a|/b,3kT|a|/b]$，可清 $b$ 次幂后直接比较每行正、负指数乘积的大小。故将条件条数按各中心高度加权所得数在 $[LgV,6LgV]$。这两项为指定的比较标准，无独立性假设。

## 2. 压缩的真轨道（P-NTAIL-806 · PROVED）

令 $\theta_p$ 为 $\mathbb Q_p$ 中与 $B$ 同约化的 $k$ 次单位根对，$D=k/\operatorname{ord}(M[\theta_p])$，阶为两坐标阶的 lcm。$D$ 随 $p,M$ 变化。写
$$
  t=b/(b,g),\quad l=g/(b,g),\quad r=(t,k),\quad v=t/r,\quad
       \delta=(t,D),\quad P=v/(v,N).
$$
每个轨道决定 $\delta$，且
$$
         q_O\ \ge\ \frac{v^2}{4(v,N)}\varphi(r/\delta)
                 \ \ge\ \frac{tP}{15\delta},\qquad
         c_O\ \ge\ \frac{T|a|lP}{15\delta}.                       \tag{CP2}
$$

**证明。** $q_O$ 正好是 $Z^g$ 的共轭数，每纤维恰有 $g^2$ 个平移。由于 $p\nmid r$，主单位 $r$ 次根唯一，故
$$
          (Z^g)^v=M[B^{(k/r)al}]\,M[\theta_p]^{-(k/r)al}.
$$
其中扭点阶恰为 $r/\delta$，因为 $(al,r)=1$。因此 $\delta$ 由轨道确定，且至少有 $\varphi(r/\delta)$ 种共轭的 $v$ 次幂。单位根的共轭可用初等证明。若一个本原 $n$ 次根的有理首一最小式 $f$ 不含其素数 $q\nmid n$ 次幂，该幂有另一个整首一最小式 $h$。于是 $f\mid h(X^q)$，模 $q$ 时 $f,h$ 共有因子，违反 $X^n-1$ 无重根。对单位指数的素因子逐次使用即可。

固定这些幂中的任一个。对应的一根可写作 $M[B^{(k/r)al/v}]$ 乘 $t$ 次单位根对，先取正实根。令 $K=\mathbb Q(\mu_t)$。在 $K$ 上同时开 $3,5$ 的 $v$ 次根会产生 $\mu_v^2$ 的一个作用子群，指数至多 4。事实上，若字符 $(u,w)$ 灭该子群，则实数 $3^{u/v}5^{w/v}$ 在 $K$ 内。$K$ 的自同构交换，故该实数的共轭都为实数，至多相差符号，其平方有理。于是 $v\mid2u,2w$，这样的字符最多四个。灭子数等于指数可将所有字符在子群上求和再交换求和次序得到。这里使用的域事实是可分多项式分裂域内轨道大小等于最小式次数，因任一根像可逐个延拓到分裂域的自同构。$K$ 已含 $\mu_v$，所取根生成的扩域就是分裂域。

$(k/r)al$ 与 $v$ 互素，施以 $M$ 后仍至少得到完整像的四分之一。用整数行列初等变换化本原矩阵为 $\operatorname{diag}(1,N)$（辗转相除把最小非零元移至左上，若不整除其余元则加行列后继续减小），得像大小 $v^2/(v,N)$。从而第一界成立。$r/\delta$ 仅含 2、3、5，故 $\varphi(r/\delta)\ge(4/15)r/\delta$。代入得其余两界。

例如 $M=I,\ b=d_p=L,\ g=1,\ a=1$ 时，$Z=B^2/\theta_p^2$，$q_O=\varphi(d_p)$。此时不能把整个 $b^2$ 当作实际所需的共轭数。

## 3. 每个压缩因子的总重量（P-NTAIL-807 · PROVED）

记 $N=N_0R$，$N_0$ 只含 2、3、5，$(R,30)=1$。对固定 $M,D$，有
$$
 W_D=\sum_{p:\,k/\operatorname{ord}(M[\theta_p])=D} e_p\ln p
              \le 6L\sqrt{(N,D)}/D\le6L\sqrt{N_0}/D.              \tag{CP3}
$$
$\theta_p^{k/D}$ 落在 $M$ 作用于 $\mu_D^2$ 的核中。由 §2 的对角形式，此核是 $(N,D)$ 阶循环群，关系格对所有 $p$ 相同。取非零整数向量 $(i,j)$ 灭整个核，$\max(|i|,|j|)\le\sqrt{(N,D)}$。只须在 $0,\ldots,\lfloor\sqrt{(N,D)}\rfloor$ 两个区间的乘积里找两个在核上相同的字符。因 $B\equiv\theta_p\bmod p^{e_p}$，所有这些 $p^{e_p}$ 同时整除清分母的
$$
                   3^{ik/D}5^{jk/D}-1 .
$$
此数非零，分子取对数绝对值至多 $2L\ln15\sqrt{(N,D)}/D$，即得 (CP3)。上述同余由逐轴取 $k$ 次幂，导数为单位，逐位唯一提升得到。换单位根生成元不改变核的字符关系。

## 4. 不重复计入同一轨道（P-NTAIL-808 · PROVED）

固定 $p,M$，每项表令 $\gamma_a=1+\ln|a|/\ln7$，定义
$$
      \lambda_{p,O}=\frac{\delta}{\sqrt{N_0}}\left(\frac D\delta\right)^{1/4}.
$$
则
$$
 \sum_{(a/b)\text{ 在表中}}\frac{\gamma_a^4}{\lambda_{p,O}^2 c_O^2 q_O}
                 \le2^{32},\qquad
 \sum_{p:\,O\text{ 被使用}}\lambda_{p,O}\, e_p\ln p\le96L.          \tag{CP4}
$$
另有 $\gamma_a\le 15\sqrt2\,\lambda_{p,O}c_O$。

**证明。** $N\le2T^2$，(CP2) 配合 $\gamma_a\le|a|$ 给最后一式。写 $t=t_0 w$，$t_0$ 仅含 2、3、5，$(w,30)=1$。因 $w\mid v$，有 $P\ge w/(w,R)$，而 $\delta\mid t_0$。第一式每一项由 (CP2) 至多为
$$
  15^3\frac{2}{R}
        \frac{\gamma_a^4}{a^2l^2}\sqrt{\delta/D}
        \frac{\delta}{t_0}\frac{(w,R)^3}{w^4}.
$$
固定 $g$ 后 $l,t_0,w$ 确定 $b$。允许各变量独立求和。对正负 $a$ 的总和至多
$2\sum_{i\ge0}(i+2)^4/2^i=1196<2048$，按绝对值在 $[2^i,2^{i+1})$ 分段，等式由对几何级数反复用 $x\,d/dx$ 得。对 $l$ 的和 $\le2$，对 $\delta\mid D$ 的 $\sqrt{\delta/D}$ 总和小于 16，固定 $\delta$ 后对 $t_0$ 是
$$
           \sum_{\substack{\delta\mid t_0\\t_0\ \text{仅含 }2,3,5}}
                \frac{\delta}{t_0}=\frac{15}4<4.
$$
对 $w$ 的和至多 $2\sum_{j\mid R}1/j\le2R$，按 $j=(w,R)$ 分组即可。相乘为 $3538944000<2^{32}$。第二式按 (CP3) 及同轨 $\delta$ 固定求和，$D/\delta$ 只含 2、3、5，
$$
     \sum_{\delta\mid D\mid k}\lambda_{p,O}W_D
         \le 6L\prod_{r=2,3,5}(1-r^{-3/4})^{-1}
         < 96L.
$$
这里 $\lambda$ 取其对应 $D$ 的公式值，未要求该轨用于整层所有 $p$。

## 5. 全部读数（P-NTAIL-809 · PROVED，方法限制）

给任何锚点起始重数 $n\ge0$。在给定的 $p,M$ 上，按每个 $a/b$ 重复 $(m-h)_+$ 次列出 $e_p+v_p(a)$，降序排列。对 $j\ge n,\ 0\le h\le j$ 删除前 $j-\max(n,h)$ 项（超长则删完），余下之和为 $C_{p,M,j}(h)$。这是 [P801 (GC10)](GAUSSIAN_CHORDS.md) 的全部下界读数，对本原高斯矩阵逐字相同。另记 $C_{p,M}(h)$ 为没有删除前的和。则
$$
\begin{aligned}
 \sum_p\ln p \sum_M\sum_{h\ge0} C_{p,M}(h)
                 &\le 2^{12} L V,\\
 \sum_p\ln p \sum_M\sum_{j\ge n}\sum_{0\le h\le j} C_{p,M,j}(h)
                 &\le 2^{23} L V\sqrt U .                         \tag{CP5}
\end{aligned}
$$
这两式是对**规定公式给出的数**的上界。不是实际系数赋值的上界。

**证明。** 有 $e_p+v_p(a)\le e_p\gamma_a$。第一式对每个 $(p,M,a/b)$ 至多用 $e_p\gamma_a m^2$，由 (CP4) 及同轨最大重数即得，因 $15\sqrt2\cdot96<2^{12}$。第二式对固定 $h$ 的删除数恰从 0 开始逐次递增，故对给定 $p,M$ 至多使用
$$
  e_p\sum_h\left(\sum_{a/b}(m-h)_+\right)
             \left(\sum_{a/b}\gamma_a(m-h)_+\right)
          \le e_p\left(\sum_{a/b}\gamma_a m^{3/2}\right)^2 .
$$
这里 $\sum_h(m-h)_+(m'-h)_+\le mm'\min(m,m')\le(mm')^{3/2}$。按 $2,4,4$ 用 Hölder 不等式，平方和的因子满足
$$
 \left(\sum_{a/b}\gamma_a m^{3/2}\right)^2
    \le \left(\sum_{a/b} \lambda_{p,O} c_O m^2\right)
         \left(\sum_{a/b} q_O m^2\right)^{1/2}
         \left(\sum_{a/b}\frac{\gamma_a^4}{\lambda_{p,O}^2 c_O^2 q_O}\right)^{1/2}.
$$
第二因子 $\le\sqrt U$，第三因子 $\le2^{16}$。第一因子逐项用 (CP4) 第二式，所有 $p,M$ 总计至多 $96LV$（带 $e_p\ln p$）。得证。

## 6. 这条路线的适用边界

按 P799 在每个 $p$ 用第 $n+1$ 大的数 $b_p$ 来读某个起始齐次式内容时，$(n+1)b_p\le\sum_{M,h} C_{p,M}(h)$，所以 $\sum b_p\ln p\le 2^{12}LV/(n+1)$。把横向和纵向全部放入也仍有 (CP5) 第二式。因而在普通条件数按 $g^2 U$、高度合计按 $LgV$ 计价且锚点只取同一 $\mu_g^2$ 的情形，两个无量纲比值分别除以 $LV$ 和 $LV\sqrt U$ 后都一致有界。单方向的一阶调和增长没有在这两个总量中保留。

这不排除条件之间的线性相关、取很低的首阶、联合不同的锚点集、利用高精度单项或 [P804](GAUSSIAN_DET.md) 的根级计费。对任意 $L'$ 的 [P798](GAUSSIAN_CHORDS.md) 表，若周期只含 3、5，可在 $L=[d_p]$ 处把参数 $a/b$ 改写为 $L'a/(Lb)$ 并约分，因 $p\nmid L$，当地中心和相应精度都不变。比较高度与条件数时仍按改写后的实际轨道计价。全文无 target 和历史选择，未使用 P-z0 或 P-proj，未得到 T。

本目录运行 `python3 -I -B -S code/curve_price.py`。128 条素数记录来自 fibrekit 周期，126 组 (CP3) 整除，23520 个投影阶，5 例在单位阵上不能按全网格计费。320 个矩阵像，144480 组因子不等式，80 张多重表、46380 个正层读数通过。仅对公式和群像作数值检验，未以数值代替域论证明。
