# 有理幂乘单位根所能命中的标签

取 [TRIPLE_HITS](TRIPLE_HITS.md) §§2–3 的记号。即 $D$ 为整数，$K=\ln D\ge10^8$，$A=(9,25)$，$\mathcal P$ 是有限惰性素数集，$p>5$，
$$
 D/2<d_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]=3^{a_p}5^{b_p}\le D,\quad
 e_p=v_p\gcd(9^{d_p}-1,25^{d_p}-1),\qquad W=\sum_p e_p\ln p.
$$
$\theta_p$ 是匹配 $A$ 到 $e_p$ 位的 $d_p$ 次单位根对。对 Galois 稳定的有限环面点集 $\mathcal Z$，$n=|\mathcal Z|,\ H=\sum_Z h(Z)$，用 $[Z_1:Z_2:1]$ 的绝对对数高度。$s_p$ 为不同 $j\bmod d_p$ 的个数，使某点 $Z\in\mathcal Z$ 满足
$$
             \min_{i=1,2} v_p(Z_i-\theta_{p,i}^j)>0 .
$$
即便只命中分数位也计入。此篇设每个点都形如 $A^{a/b}\epsilon$，$a\in\mathbb Z,\ b\ge1,\ (a,b)=1$，实数根取正，$\epsilon$ 为任意扭点。包括纯扭点，此时 $(a,b)=(0,1)$。

## 1. 每个轨道的代价（P-NTAIL-752 · PROVED）

给定一个有理共轭轨道 $O$。$a/b$ 由点唯一确定，因为 $A$ 没有正次幂为扭点，且这个比值沿共轭轨道不变。置
$$
                     \xi=Z^b A^{-a},\qquad f=\operatorname{ord}\xi .
$$
若轨道在 $p$ 处命中，记 $f_0=f/p^{v_p(f)}$，则 $f_0\mid d_p$，且 $f_0$ 对该轨道的所有命中素数相同。轨道至少有如下大小与高度，命中数记为 $s_{p,O}$，
$$
 \begin{split}
      |O|&\ge b^2\varphi(f)/16\ge b^2 f_0/32,\qquad
                                  h(Z)\ge (\ln25)|a|/b ,\\
      s_{p,O}&\le f_0,\qquad
         \sum_{p\in\mathcal P}e_p\ln p\,s_{p,O}
                                   \le 6KD\sqrt{f_0}.             \tag{RH1}
 \end{split}
$$
没有命中时无需定义 $f_0$。以下使用只读研究给出的分组办法，保留分母含偶数的损失。

**共轭。** 取包含 $\epsilon,\mu_b$ 的分圆域 $F$。扩张 $F(A^{a/b})/F$ 是 Galois，群为 $U\subset\mu_b^2$。若一个模 $b$ 角色 $(u,v)$ 消去 $U$，则正实数 $(9^{au}25^{av})^{1/b}$ 属 $F$，它的全部共轭仍实，因为分圆自同构与复共轭交换。其 $b$ 次方有理，所以共轭最多相差符号，平方有理。由 3、5 赋值，$b\mid4u,4v$。这样的角色至多 16 个。全部角色和在单位元为 $b^2$，其它处为零，在 $U$ 上交换求和得到 $|U|\ge b^2/16$。$\xi$ 在有理数上有 $\varphi(f)$ 个共轭，每个提升的纤维大小相同，且至少有这些固定 $F$ 的共轭，得第一界。这里约定 $b=1$ 时群平凡。高度下界只看第二轴，乘单位根不改高度。

**约化。** 命中时 $Z$ 的两坐标均为单位。$\xi$ 的去 $p$ 部 $\xi_0$ 约化后等于 $\theta_p^{bj-a}$，两边均为素于 $p$ 阶的单位根对，故在特征零的当地域中就相等，参见 [TORUS_INTERPOLANT](TORUS_INTERPOLANT.md) §1.2。于是
$$
                      (d_p,bj-a)=d_p/f_0 .
$$
$f_0$ 必为 $f$ 的 $3,5$ 部分，因为 $p>5$，故与命中处无关。$\varphi(f)\ge\varphi(f_0)\ge f_0/2$。同余 $bj\equiv a\bmod d_p/f_0$ 若有解，由 $(a,b)=1$ 知 $(b,d_p/f_0)=1$，在模 $d_p$ 上至多 $f_0$ 解。沿整个轨道使用同一个同余即可。

**逐方向整除。** 对 $\xi$ 的 $3,5$ 部分 $\xi_0$，取非零 $w\in\mathbb Z^2,\ \|w\|_\infty\le\sqrt{f_0}$ 使 $\chi_w(\xi_0)=1$。边长 $\lfloor\sqrt{f_0}\rfloor+1$ 的格点方阵按字符值抽屉即可。它也消去所有该点的共轭。$\theta_p^{bj-a}$ 生成 $\langle\theta_p^{d_p/f_0}\rangle$，故
$p^{e_p}$ 整除非零的 $\chi_w(A)^{d_p/f_0}-1$ 的分子。对每个准确阶所有这样的素数幂积同时整除，故对数合计至多 $6D/\sqrt{f_0}$。至多 $K$ 个准确阶，乘标签数上限 $f_0$ 即得 (RH1)。这里虽只要求在 $Z$ 处命中正精度，真正的整除来自 $A$ 而达完整 $e_p$。

## 2. 在小参数处只数不同标签（P-NTAIL-753 · PROVED）

对每个实数 $L\ge1$，
$$
  \boxed{\quad
      \sum_{p\in\mathcal P}e_p\ln p\,s_p
              \le 8K^2 L^2 W +192 KD(n+H)/L .
       \quad}                                                     \tag{RH2}
$$
因此当 $n+H\le D$ 时，取 $L=D^{1/3}$。用 $W\le3KD$，即得
$$
       \sum_p (e_p\ln p/d_p)s_p\le (48K^3+384K)D^{2/3}.
$$
小参数是指 $(b+|a|)\sqrt{f_0}\le L$。固定 $p$，$f_0$ 取遍 $d_p$ 的正约数，至多 $4K^2$ 种。每一种令 $m=\lfloor L/\sqrt{f_0}\rfloor$，$b\ge1,\ b+|a|\le m$ 的整数对仅 $m^2$ 个。每对在**所有**此类轨道上合计命中仍至多 $f_0$ 个标签，因为 §1 的同余与轨道无关。所以贡献至多 $4K^2 L^2 W$，(RH2) 留一倍余量。余下每轨
$$
 |O|(1+h(Z))\ge b(b+|a|) f_0/32 > L\sqrt{f_0}/32 .
$$
用 (RH1) 后按轨道相加得证。

**检验。** 本目录 `python3 -I -B -S code/rational_hits.py`，按 fibrekit 的真实周期选到 12 个小素数，65 组方向核全部命中的完整共轭、固定方向分子和含 $p$ 部的阶。7597 个有解和 1698 个无解同余，60 组标签并集含 29 组有重合，另核 160 种分母的可消角色计数。本结论不选择任何 parity、当前或先前 targets，不使用 P-z0、P-proj 所禁止的推断。一般代数点需要另算；仅有少数真幂的下界不足以排除大 $W$。
