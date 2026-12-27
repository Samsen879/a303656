# 从任意给定的低位避点出发

## 1. 不重置先前投影的赋值分布（P-NTAIL-74 · PROVED）

任取同一 parity class $c$、有限互不相交的两面板 $O,W$ 和全部固定 targets。$O$ 不必是原文旧集，$W$ 非空，素数均惰性且大于 3。令
$$
  A=2x+c_1,\quad B=2y+c_2,\qquad
  N_1=\operatorname{lcm}_{p\in O}h_p,\quad N_2=\operatorname{lcm}_{p\in O}g_p ,
$$
空 lcm 为 1。已经给定模 $N_1,N_2$ 的一点 $(A_0,B_0)$，该点避开 $O$ 的全部目标。对 $W$ 记
$$
 R=\operatorname{lcm}_{p\in W}D_p,\quad S=\{q:q\mid R,\ q\text{ prime}\},\quad s=|S|,
 \qquad L_i=(N_i,R),\quad L=[L_1,L_2].
$$
这里 $D_p=[h_p,g_p]>1$，因为 $p>3$ 不能整除 8。取整数 $a\ge1,b\ge0$ 和模 $L$ 的单位 $u_0$（模 1 时无条件）满足
$$
 a u_0\equiv A_0\bmod L_1,\qquad b u_0\equiv B_0\bmod L_2 .        \tag{J1}
$$
总可取 $u_0=1$ 并用最小正代表。记 $C=\max(a,b)$。低位点即使来自任意扭曲历史，也只用它的实际值。无须知道找到该点的概率。

对每个 $q\in S$ 任选正整数 $M_q$。取 $U$ 为模 $R$ 的均匀单位，条件为 $U\equiv u_0\bmod L$。独立地在各 $q$ 处从 $0,\ldots,M_q-1$ 均匀选 $j_q$，再均匀选满足
$$
 v_q(T')=v_q(L_2)+j_q
$$
的局部余数。先补到至少 $v_q(L_2)+M_q$ 位再投回即可。最后在模 $R$ 的两轴上取
$$
       A=a U,\qquad B=b U+T'.                                  \tag{J2}
$$
此分布记 $\nu$，全环面 Haar 记 $\mu$。有
$$
 \boxed{\displaystyle
 \nu\le (a,R)\varphi(L)L_2
             \prod_{q\in S}\frac{q^{M_q+1}}{M_q(q-1)^2}\ \mu .}  \tag{J3}
$$
每个样点的两轴分别与给定低位模 $L_1,L_2$ 一致。因而两次 CRT 给出模 $[N_1,R]$、$[N_2,R]$ 的 lift，全部原 $O$ 余数原样保留。两轴不等长时只需投回实际用到的模数。因所有模数奇，从 $(A,B)$ 解回 $(x,y)$ 不丢点。

**证明密度。** 单位从模 $R$ 到模 $L$ 的投影满且等纤维，在各个素数幂上直接成立。条件化付 $\varphi(L)$。未条件化的单位密度为 $\prod q/(q-1)$。每个 $T'$ 分量的密度至多 $q^{v_q(L_2)+M_q}/(M_q(q-1))$，各赋值集不交，投影是密度的平均。映射 $(U,T')\mapsto(A,B)$ 的每个值最多有 $(a,R)$ 个原像，先求 $aU=A$，再唯一解 $T'$。合并得 (J3)。特别没有要求 $a$ 是单位。

### 1.1 即使条件于 U，零目标仍有准确公式

固定 $p\in W$。置 $g=g_p,\ r=\operatorname{ord}_p(9^a/25^b)$，$r\mid D_p$。记 $e_q=v_q(g), t_q=v_q(r), l_q=v_q(L_2)$。按 [PROJECTIVE.md §1](PROJECTIVE.md) 原 $z_p=0$ 事件先要求 $(3^{h_p})^{c_1}(5^{g_p})^{c_2}=-1\bmod p$。不合符号者概率为零；合格者为整个方程
$$
             (9^a/25^b)^U=25^{T'}\pmod p .
$$
**对每一个固定的允许 $U$**，若 $r\nmid g$ 则概率为零，若 $r\mid g$ 则准确概率为
$$
 \frac{1}{\varphi(r)}
   \prod_{q:t_q>0}\frac{\mathbf1_{l_q\le e_q-t_q< l_q+M_q}}{M_q}
   \prod_{q:t_q=0}\frac{(M_q-(e_q-l_q)_+)_+}{M_q}.              \tag{J4}
$$
式中 $q$ 均在 $S$。这是 [SHIFTS.md (V4)](SHIFTS.md) 在非平凡旧投影下的变化，证明不能在条件化后再把 $U\bmod r$ 当成均匀单位。

左侧的阶恒为 $r$。右侧的阶为 $g/(g,T')$，故每个 $t_q>0$ 锁定一项 $j_q=e_q-t_q-l_q$。$t_q=0$ 要求 $l_q+j_q\ge e_q$。当这些条件成立，各个 $t_q>0$ 上的 $T'$ 除以所需的 $q$ 幂后仍是模 $q^{t_q}$ 的均匀单位，故 $25^{T'}$ 均匀于恰为 $r$ 阶的元素。确实，写 $T'\equiv(g/r)v\bmod g$，所得 $v\bmod r$ 各局部分量只再乘一个单位。由 CRT 和循环群中 $r$ 次根的唯一性得到准确的 $\varphi(r)$ 分母。也适用于 $r=1$，此时第一乘积为空，第二乘积可能等于 1。这一推导不扣除整条线中的任何点。

## 2. 一个统一的充分间隔（P-NTAIL-75 · PROVED）

设实数 $1\le X\le Y$ 满足 $3^X\le D_p\le3^Y$ 对每个 $p\in W$ 成立。沿用 (J1)。下面两个条件足以使 (J2) 的某个取法在 $W$ 上幸存概率大于 $3/4$，于是给定的 $O$ 避点有共同避开 $O\cup W$ 的 lift：
$$
 \begin{split}
 X&\ge24(4+3s+\log_3((a,R)\varphi(L)L_2)),\\
 \text{若 }s=1,\qquad X&\ge512 C(1+\log(Y/X)),\\
 \text{若 }s\ge2,\qquad X^s&\ge512^s C Y^{s-1}.                 \tag{J5}
 \end{split}
$$
未标底的 $\log$ 为自然对数。$X,Y$ 是**阶**的对数范围。$p$ 本身没有上限。$W$ 中的素数无需具有相同的支撑集，也无需满足 $h_p=g_p$。

**不依赖避点的版本。** 记 $H_*=\max(L_1,L_2)$。将上式的 $C$ 换成 $H_*$，只须按 $s$ 取后两行中适用的一行，第一行自动成立。确实最小正代表使 $C\le H_*$ 且 $(a,R)\varphi(L)L_2\le H_*^4$。$Y\ge X$ 保证 $X\ge512^s H_*$。用 $\log_3 H_*\le H_*$ 和 $512^s\ge24(8+3s)$（从 $s=1$ 归纳）即可。此版本允许任意低位点，不要求一个边际上有正比例的好点。

### 2.1 零目标的代价

令 $z_q=\log_3 q$，选 $M_q=\lceil X/(24s z_q)\rceil$。整数 $X$ 时可用 $q^{24sM_q}\ge3^X$ 找最小正解。由 (J5) 有 $X\ge512 C$。因 $p\ge2D_p+1>3^X$ 及
$$
 0<|9^a-25^b|\le9^a+25^b\le34^C
$$
可排除 (J4) 的 $r=1$ 例外。非零性用 $a\ge1$ 和 3、5 不同。固定 $r>1$，所有这些不同素数都整除非零整数
$$ \prod_{\operatorname{ord}\zeta=r}(9^a-25^b\zeta)
     =25^{b\varphi(r)}\Phi_r(9^a/25^b) . $$
证明是 $p\nmid25r$ 时的准确阶分解。其绝对值至多 $34^{C\varphi(r)}$。将 $p\ge\max(3^X,r)$ 代入、用 $34^4<3^{13}$，再用 (J4)，得零目标并集上界
$$
 \frac{13 C}{4}
 \sum_{\substack{1<r\le 3^Y\\\operatorname{supp}r\subseteq S}}
 \frac{1}{\max(X,\log_3 r)\prod_{q\mid r}M_q}.                  \tag{J6}
$$
此处没有先对 $U$ 取平均；下界约束 $U\equiv u_0$ 不增加 (J6)。同一个 $r$ 的所有 $D_p,g_p$ 只合计一次。

对任意恰含 $j$ 个素数的支撑，$1/\prod M_q\le(24s/X)^j\prod z_q$，这里乘积只取支撑。对应的指数向量 $n_q\ge1$ 有 $\sum n_q z_q\le Y$。将每个向量配给盒子 $\prod[(n_q-1)z_q,n_q z_q]$，内部不交，函数 $1/\max(X,\sum t_q)$ 在盒子的右上角最小。因此该支撑对和式的贡献至多 $(24s/X)^j F_j$，其中
$$
 F_j=\int_{\substack{t_i\ge0\\\sum_i t_i\le Y}}
       \frac{\prod dt_i}{\max(X,\sum_i t_i)}
 =\begin{cases}
 1+\log(Y/X),&j=1,\\
 (Y^{j-1}-X^{j-1}/j)/((j-1)!(j-1)),&j\ge2 .
 \end{cases}
$$
等式用 $\sum t_i\le v$ 在正象限内的体积 $v^j/j!$（逐次积分归纳），故被积权的单变量形式为 $v^{j-1}/((j-1)!\max(X,v))$。特别长的单个 $q$ 不会使此界失真到需要另加端点项。

若 $s=1$，(J6) 至多 $78 C(1+\log(Y/X))/X\le78/512$。若 $s\ge2$，置 $u=Y/X\ge1$。由 $1+\log u\le u$ 和 $j/(j-1)\le2$（$j\ge2$），统一有 $F_j\le 2X^{j-1}u^{s-1}/j!$。用 $s^j/j!\le\exp(s)<3^s$，(J6) 至多
$$
 \frac{13 C Y^{s-1}}{2X^s}
       \sum_{j=1}^s\binom sj \frac{(24s)^j}{j!}
 \le\frac{13 C Y^{s-1}}{2X^s}75^s
 \le \frac{13}2 (75/512)^s < 0.14.
$$

### 2.2 非零目标和总量

从 $q^{M_q-1}\le3^{X/(24s)}$ 可得 (J3) 的密度比至多
$(a,R)\varphi(L)L_2(9/4)^s3^{X/24}$。在 **Haar** 上，$h_pg_p\ge D_p\ge3^X>300^3$，故 [SHIFTS.md (V8)](SHIFTS.md) 的证明用阈值 $3^X$ 给全部非零目标的质量和 $\le10\cdot6^s3^{-X/12}$。这里只用了 $h_p g_p$ 的下限及固定支撑 $S$。乘密度比一次得
$$
     10 (a,R)\varphi(L)L_2 (27/2)^s3^{-X/24}
     \le \frac{10}{81\cdot 2^s}.
$$
故合计至多 $78/512+10/162<1/4$。对每种 parity class 和任意给定的所有 targets，先用同一份分布取得幸存点，再由 §1 的 CRT 完成延拓。不要求新目标的条件分布独立，也未在一个 lift 上直接调用全环面界。

### 2.3 可迭代性和覆盖的必要条件

给定有限个互不相交的层 $W_1,\ldots,W_n$，每层的 $R,S$ 可以不同。若依次以 $O\cup W_1\cup\cdots\cup W_{j-1}$ 为旧面板，$W_j$ 满足 (J5) 的 $H_*$ 版本，则从原 $O$ 的每一个避点都能逐层得到共同避点。归纳时只保留实际所需的 $N_1,N_2$ 模数，新层与旧层共享任意多的素因子均可。没有将不同 $W_j$ 上的 $\nu$ 认作彼此的投影。

反过来，固定一类和一组 targets，若真有覆盖，取按包含关系极小的有限覆盖 $\mathcal P$。任取非空 $W\subseteq\mathcal P$，$O=\mathcal P\setminus W$ 已有避点。取 $X=\min_{p\in W}\log_3 D_p,\ Y=\max_{p\in W}\log_3D_p$。必须满足
$$
 \begin{cases}
 X<512 H_*(1+\log(Y/X)) & (s=1),\\
 X^s<512^s H_*Y^{s-1} & (s\ge2).
 \end{cases}                                                    \tag{J7}
$$
否则从任一避点延拓即矛盾。更细地，任一 $O$ 避点的所有 (J1) 代表中，没有一组能通过 (J5)。这是对**任意切分**的必要条件，未证明 (J7) 不可能在某个面板上处处成立。

例如 $R$ 只含 3、5 两种素因子，$H_*\le15$，$X=2^{42},Y=2^{60}$。因 $2^{84}>512^2\cdot15\cdot2^{60}$，这一区间内不论选取多少高阶素数，都无法在该旧面板任一避点之上补齐覆盖。此例只是可检查的范围，不断言区间中有指定数量的素数。一般 $H_*$ 可能已是前一层深度的指数函数，即使 $s=2$，(J5) 也不能无间隔地拼起所有尺度。

## 3. 程序检查和局限

从本目录运行 `python3 -I -B code/extension.py`。在 $p\le3000,D_p\le95$ 的真实惰性素数上用 650 组不同的共享模数和中心，枚举 $T'$ 的全部余数，逐一固定全部允许的 $U\equiv1\bmod L$（共 2110 次），核对 (J4)、低位兼容和 (J3)。其中 267 组命中概率为正、12 组 $r=1$。另以有理步长对 108 个网格和单纯形积分作下界比较，$s=1$ 时用 $\log u=2\sum_{j\ge0}((u-1)/(u+1))^{2j+1}/(2j+1)$ 的正项前缀（积分几何级数），对 $2\le s\le60$ 核常数。真实测试和此例的数值判别分开，不会把小模数满足 (J4) 当成已满足大间隔。

此法允许在旧层取避点，因而不假定 [TRACES.md](TRACES.md) 所排除的几个固定深赋值柱上总有避点。小目标等高位干扰仅以真实阶和靶值计入。它未证明 T、(N) 或某个连续无空档的全局尾条件。
