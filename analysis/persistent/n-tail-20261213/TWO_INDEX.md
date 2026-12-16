# 同时固定两个 index 的整数关系

本篇针对 [INDEX_FLOW §5](INDEX_FLOW.md) 中的非零目标。短移位法要付同时命中的 $(E/f)^k$。这里改用两个轴的关系，固定两个 index 后每个命中都产生一个共同根。只读研究中给出了这个构造，以下重选常数并去掉 $f^2$ 与 $Hm^3$ 的先验大小限制。

## 1. 一个固定比值组的素数个数（P-NTAIL-340 · PROVED）

取 $X\ge2,\ F\ge1$，整数 $2\le m\le r$，一批相异素数满足
$$
    p=mH+1=rf+1,\quad X\le H<2X,\quad F\le f<2F
$$
其中 $H,f$ 为整数。$A,B$ 分别为 $\mathbb F_p^\times$ 中阶 $H,f$ 的子群。各颗独立任选 $s_p,t_p\ne0$，记
$$
    E_p=|\{w\in B:t_p-w\in s_p A\}|,\qquad L=\ln(3mX).
$$
若有 $10^8/m\le \rho\le1$ 且每颗 $\rho\le E_p/f\le 2\rho$，则
$$
       \boxed{\qquad \#\{p\}<10^{30}X^2/(F^3\rho^5).\qquad}         \tag{B1}
$$
长短轴真实事件除以短轴系数后即为此计数。假设只限制两个 index 和命中率，特别地允许 $H,f$ 随 $p$ 改变。没有选择某个对每个素数都合适的公共目标。

### 1.1 尺度的选择

设有至少一颗。由 [COSETS (C1)](COSETS.md) 单对估计，
$$
  \rho\le 1/f+4(H/f^2)^{1/3}+4/m\le 10(X/F^2)^{1/3},
$$
最后的上界由将 $4/m\le 4\cdot10^{-8}\rho$ 移到左边解出，$1/f\le (H/f^2)^{1/3}$。取
$$
   b=\lceil10^6/\rho\rceil,\quad v=\lceil2Xb/F\rceil,\quad n=bv,\qquad
   U_0=L X^2 b^5/(32 F^3).
$$
有 $F\le2X$，$Xb^3/F^2\ge10^{15}$，$v\le3 X b/F$，$b<m$，$v<r$，用 $r\ge mX/(2F)$ 及 $6b/m<1$ 即可。且 $U_0>L$。

反设这批 $\ln p$ 之和至少 $U_0$。因每颗 $\ln p\le L$，取一个子批，其 $U=\sum\ln p$ 在 $[U_0,2U_0]$。以下仅计子批。固定 $r$ 后 $f$ 决定 $p$，故 $U\le 3F L$。这给出
$$
      n/F\le3X b^2/F^2\le3\sqrt{96/b}<0.03,\qquad n<X .
$$

### 1.2 归一化目标后共用整数系数

取 $n$ 列，以 $l=(\alpha,\beta),\ 0\le\alpha<b,\ 0\le\beta<v$ 为下标。对每个 $p$ 取
$$
      P_{l,p}(S)=(t_p S)^{f\beta}[(t_p/s_p)(1-S)]^{H\alpha}.
$$
任一命中给互异的指标点 $S=w/t_p\ne0,1$，在该点上**所有** $P_{l,p}=1$。存在不全为零的整数多项式 $c_l(S)$，次数至多 $n$，各系数绝对值至多 $\exp(nL)$，使
$$
              \sum_l c_l(S)P_{l,p}(S)=0\quad\bmod p
                         \quad\text{对每个子批素数}.               \tag{B2}
$$
证明只用像数。每个模 $p$ 的输出长度至多
$n+1+2X b+2Fv\le9Xb$。输出总数的对数至多 $9X b U\le(18/32)L X^3 b^6/F^3$。输入系数取从 0 到 $\lfloor\exp(nL)\rfloor$，总数对数至少 $n^3L\ge8 L X^3 b^6/F^3$。同像取差。各颗的 $s_p,t_p$ 可以不同，不会留在以下整数多项式中。

### 1.3 两个分歧点的导数

记
$$
      g_l(S)=S^{-\beta/r}(1-S)^{-\alpha/m},\qquad
      \Omega(S)=(mr)^2 S(1-S),\\
      Q_j(S)=\Omega(S)^j [u^j]\sum_l c_l(S+u)g_l(S+u)/g_l(S).
                                                                    \tag{B3}
$$
比值按 $(1+u/S)^{-\beta/r}(1-u/(1-S))^{-\alpha/m}$ 展开。由 [ORBIT_HEIGHT §2.1](ORBIT_HEIGHT.md) 的等差项分母论证，两部分各 $i$ 次系数的数值分母分别整除 $r^{2i},m^{2i}$。所以 $Q_j$ 及各个列项都是整数多项式，次数至多 $n+j$。确实取 $c_l$ 的 $a$ 阶和两部分的 $i,k$ 阶，次数至多 $n-a+2j-i-k=n+j$。二项式系数绝对值不超过 1，所以
$$
 \ln\|Q_j\|_1\le
    \ln(n(n+1)(j+1)^2)+nL+n\ln2+2j\ln(mr)+j\ln2
       \le 10L(n+j) .
$$
单列同界，因 $\max(m,r)<3mX$，$L>\ln 12$。对 $j<p$，
$f\equiv-1/r,\ H\equiv-1/m\bmod p$，故该比值的截断等于 $P_{l,p}(S+u)/P_{l,p}(S)$ 的截断。在每个命中点各分母 $P_{l,p}(S)=1$，所以 (B2) 给全部 $Q_j(S)=0\bmod p$。

$g_l$ 及其倒数两族各自在 $\mathbb C(S)$ 上线性无关。先加入 $S^{1/r}$，在 0 展开，不同小数阶分离。再加入 $(1-S)^{1/m}$，在 1 处先前所有根均能用普通 Taylor 幂级数展开，再用最低阶的小数部分分离。由于 $b<m,v<r$，每列指数的配对互异。故有 $j_*<n$ 使 $Q_*=Q_{j_*}\ne0$。这是 [ORBIT_HEIGHT §2.2](ORBIT_HEIGHT.md) 的 Wronskian 论证，展开中心取 $1/2$。具体地，若前 $n$ 行皆恒零，代 $S\mapsto S-u$ 则 $c_l(S)g_l(S)$ 为倒数导数矩阵的右核。常数线性独立的解析幂级数可选一组基使最低次互异，降阶乘 Vandermonde 给该矩阵非奇异，矛盾。

### 1.4 根的总价

沿用 [ORBIT_HEIGHT (O16)–(O17)](ORBIT_HEIGHT.md) 的次数、高度、首次失去整除的导数计数，代入列数 $n$、次数系数 $a_0=2$、高度系数 $C=10L$。以下列出使用该估计所需的全部改动。

* $W$ 为非零列的前若干阶行列式。其非零性使用 $g_l$ 的上述独立性，除去行因子和列因子后为 $c_lg_l$ 的 Hasse Wronskian。对 $Q_*$ 的本原不可约因子 $P$，略去 $S,1-S$，令 $j_P$ 为首个 $P\nmid Q_{j_P}$ 的阶。每个根 $\xi$ 周围 $g_l(\xi+u)/g_l(\xi)$ 常项 1，因而将一列换成和的论证完全相同。故 $\prod_P P^{(j_P-n)_+}\mid W$，且 $\deg W\le2a_0 n^2,\ \ln\|W\|_1\le3C n^2$，亦可用行列式展开直接核验。
* 对 $j<n$，$\deg Q_j\le a_0 n,\ \ln\|Q_j\|_1\le20Ln=2Cn$。对 $j\ge n$ 则用 $a_0(n+j),C(n+j)$。为避免把 $2Cn$ 当作 $Cn$，直接在 (O17) 的证明中用 $C'=20L$ 取代 $C$。于是
$$
 \sum_P\deg P\,(n+j_P)\le6a_0 n^2,\qquad
 \sum_P\ln\|P\|_1\,(n+j_P)\le14C'n^2 .
$$
* $p$ 整除 $Q_*$ 全部系数者，$\ln p$ 之和至多 $20Ln$，其命中每颗至多 $4\rho F$。对其余素数，$j_P<X$ 时用 $P,Q_{j_P}$ 的 resultant，按模 $p$ 的共同根数付 $\ln p$。该支总和至多 $(6+14)a_0 C'n^2$。$j_P\ge X$ 时每颗素数至多 $6a_0n^2/X$ 个这样的根，所付总和至多 $12 a_0 L n^2$，因 $H$ 唯一确定 $p$，$U\le 2X L$。这两处按次数计根只用本原因子，不假设所有 $Q_j$ 均在每个特征中非零。

于是得
$$
         \rho F U\le \sum_p E_p\ln p
            \le 4\rho F\cdot20 L n+1056 L n^2 .                   \tag{B4}
$$
这里 $20a_0 C'+12a_0L=824L<1056L$。除以 $\rho F U_0$，右边至多
$$
      \frac{80\cdot3\cdot32 F^2}{Xb^3}
                   +\frac{1056\cdot9\cdot32}{b\rho}
                       <0.0001+0.31<1,
$$
矛盾。因此原批 $U<U_0$。每颗 $\ln p>L/2$，且 $(10^6+1)^5/16<10^{30}$，得到 (B1)。

### 1.5 反查

`python3 -I -B code/two_index.py`（SymPy）。$5<p\le151$ 真实惰性素数、四个 parity、目标 1、2 和过原点的非零者，216 例中 2648 个实际点的双归一化与 fibrekit 一致。另取 $(m,r)=(2,2),(2,6),(3,5),(6,10)$，每颗单选一对系数，按 CRT 构造 $Q_0=0$ 的四列恒等式。12 个 Wronskian 非零，30 个同余及 74 个根的前四阶消失通过，74 个均由首次失去整除处的 resultant 核价。只测试局部代数，CRT 系数不用于 (B1) 的高度推论。

## 2. 直接对全部 index 求和（P-NTAIL-341 · PROVED）

### 2.1 单颗的条件

给定任一 parity 和各颗独立固定的非零 targets，沿用 [INDEX_FLOW §1](INDEX_FLOW.md) 的参数
$$
   M=(p-1)/2,\quad b=\sqrt{\lfloor(\ln\ln M)^2\rfloor}\ge10^8-4,
   \quad n=e^b,\quad V=\sqrt{nb},\quad
   \omega(a)=\sum_{\ell^i\Vert a} i\min(\tfrac12\ln\ell,b/2-2\ln b).
$$
为避免和此权混淆，以下 $u=(H,f)$。写
$$
   K=Hf,\quad D=[H,f],\quad m=(p-1)/H,\quad r=(p-1)/f,\qquad
   Q=(m,r)=(p-1)/D,\quad J=[m,r]/2=M/u,
$$
$$
   E=|F_p|,\quad W=M E/K,\qquad
   \Lambda=\frac{Q E^4}{(p-1)^2}=\frac{E^4}{2J K}
             =16 Q W^4\frac{K^4}{(p-1)^6}.                       \tag{B5}
$$
$I(a)$ 是 schedule C 在 $a$ 的各个素因子上的膨胀乘积。只考虑
$$
 W\ge10^8,\qquad
 \boxed{\quad
     \ln\Lambda+\omega(J)\ge 0.0001 V+
                \min\{\ln(I(M)/I(J)),\,4(\ln W)/b\}.
                \quad}                                            \tag{B6}
$$
则所有这些标签在**任一**整块条件密度不超过 $I(\ell)$ 的增序过程中的最终并费小于 $2^{-300}$。不需要对 $p/K^{2/3}$ 作假设。全程是对给定的有限面板统一估计。

### 2.2 由一个 J 决定的 index 可能数

固定 $b$，把 $H,f,m,E/f$ 分别放进下端为 $X,F,L_0,\rho$ 的二进区间，左闭右开。$E\ge1$，全部合计至多 $(10 e^b)^4$ 格，因为 $\ln M\le(1+1/b)n$，$p=2M+1$。$m\rho\ge W$，$H\ge2$，故 (B1) 可用。在每格
$$
     \mu(F_p)\le 2\rho/X,\qquad
     2J\Lambda=E^4/K\le 256 F^3\rho^4/X.                           \tag{B7}
$$
一个 $J$ 的有序指数对 $(m,r)$ 个数不超过 $\tau_3(J)$（有序三因子分解数），因为
$(Q/2,m/Q,r/Q)$ 的乘积为 $J$ 且可反解。令 $u_b=b/2-2\ln b$。有
$$
 \begin{split}
  \ln\sum_J\frac{\tau_3(J)I(J)e^{\omega(J)}}J
    &\le \sum_\ell\ln\left(1+2\left[(1-t_\ell)^{-3}-1\right]\right)
             \le15 e^{u_b}(b+13)\le 16 V/b^{3/2},\\
    &\hspace{32mm} t_\ell=e^{\omega(\ell)}/\ell .
 \end{split}                                                       \tag{B8}
$$
这里 $\ell$ 遍历 $\exp((1+1/b)n)$ 以内的奇素数，$J$ 可放开到全部使用这些素因子的正整数。用了 $t_\ell\le1/\sqrt3$、$1+2(x-1)\le x^2$、$-\ln(1-t)\le t/(1-t)$ 和 [FLOW (J8)](FLOW.md) 前的素数和。这里对 $I(J)$ 只付一次。

### 2.3 实际边际及第二个阈值

若 (B6) 按第一项通过，则按真实支撑回退到 Haar，每颗至多付
$$
        I(M)\mu(F_p)\le e^{-0.0001 V}
                I(J)e^{\omega(J)}\Lambda\, 2\rho/X .
$$
在格内对每对 $m,r$ 用 (B1)，再用 (B7)、(B8)。$X,F,\rho$ 的幂恰好抵消，单格费用上限为
$$
            256\cdot10^{30}\,\exp(16 V/b^{3/2}-0.0001 V).
$$
仅在最后一步用到实际核对任意前史的逐轮密度上限，不把第一矩估计用作某个截面的上界。

若 (B6) 按第二项通过，每格取这些标签中最小的 $W_0$（空格跳过）。同样计算，先对**无膨胀**的 Haar 质量求和得
$$
            \sum_p\mu(F_p)\le e^{-0.00009 V-4(\ln W_0)/b}.
$$
令 $k=\lfloor b/2\rfloor$。因 $L_0\rho/2\le W<2L_0\rho$，
$$
  \sum_p I(M)^k\mu(F_p)
       \le4 W_0 \sum_M I(M)^k/M
       \le4 W_0\exp(2^{k+1}(b+13)).
$$
末式来自互异 $M$ 和因子 $1+I(\ell)^k/(\ell-1)$。把两式按 Hölder 指数权 $1-1/k,1/k$ 合并。因 $1/k\le3/b,\ 1-1/k\ge0.99$，$\ln W_0$ 项可略，且 $\ln4+2^{k+1}(b+13)<V/b$，得单格实际费用小于 $e^{-0.00008V}$。对两种通过方式、全体格和所有 $j=b^2$ 求和显然小于 $2^{-300}$，例如每个 $j$ 费用小于 $2^{-j}$，用 $V>j^3$。这不是无条件在两种目标符号之间相加；对 $z_p=0$ 没有 (B1)。

**核验。** `python3 -I -B -S code/both_cost.py`。$5<p\le250$ 真实惰性素数与四类上，遍历 12246 个实际出现的非零目标，核 (B5)、(B7) 和二进分组，含 5182 个 $u,J$ 均大于 1 的实例。对 $1\le J\le2047$ 全部 1024 个奇数核三因子注入。

## 3. 按低位格的真实集中程度切点（P-NTAIL-342 · PROVED）

仍按 §2，$p>5$ 为惰性素数。记
$$
    G=0.777,\qquad 0<\ln(p/K^{2/3})\le G V,\qquad W\ge10^8 .
                                                                    \tag{B9}
$$
只对非零目标。对每个 $j=b^2$，先按 (B6) 去掉通过的整事件。再用 $\omega(M)\ge0.78V$ 直接付，因由 [COSETS (C1)](COSETS.md)，
$$
                      W\le 5 e^{GV}.
$$
后一批按 [INDEX_FLOW §1.1](INDEX_FLOW.md) 每 $j$ 至多 $5\exp(-0.003V+6V/b^{3/2})$。其余每个 $M$ 的约数总数至多 $e^{0.000001V}$。事实上 $\ln\ell<b/3$ 的素因子对 $\ln\tau(M)$ 的贡献至多 $e^{b/3}(b+2)$，因 $\ln M\le(1+1/b)n$；其余每次出现至少收 $b/6$ 的 $\omega$，故贡献至多 $6(\ln2)V/b$。

### 3.1 只在格里确有许多解时用集中估计

任取 $s\mid M$，$r_s=(s,D),\ v_s=(s,u)$。该标签按两轴模 $s$ 给余数后，实际对应 $r_s v_s$ 个子陪集对，记每对内点数 $N_i$。每个对子群阶之积 $K'=K/(r_s v_s)$，格上 $\eta_s=N_i/K'$。记 $P=1+4K'/p$。对于原事件中一个点 $x$，令
$$
    R_+(x)=\max_{\substack{s\mid M\\N_i>2P}}\frac{M\eta_s(x)}s ,
$$
其中 $i$ 取点所在的格，空最大值为 0。对于任意 $T>0$，有
$$
     M\mu(\{x\in F_p:R_+(x)>T\})\le
        \frac{512\,\tau(M)\,M^3}{T^2 K^2}.                        \tag{B10}
$$

**证明。** 固定 $s$，只看 $N_i>2P$ 且 $N_i>T s K'/M=:L_0$ 的那些格。若有 $k$ 个，按 (C1)，其均值 $\bar N$ 至多 $P+4(K'/k)^{1/3}$，又 $\bar N>2P$，故 $\bar N\le8(K'/k)^{1/3}$，$k\le512 K'/L_0^3$。于是这一批总点数至多 $512 K'/L_0^2$。乘 $M/K$ 得 $512 M^3 r_s v_s/(T^2s^2 K^2)$，用 $r_s v_s\le s^2$ 后对所有 $s$ 求并。这里用的是固定目标上的多对陪集，单点格并未这样收费。

### 3.2 每层两种投影上界

置 $\epsilon=10^{-4}$，$a_i=G+i\epsilon$，$0\le i\le3890$，$a_{3890}=1.166$。每个 $p$ 的第 0 层为 $R_+\le e^{a_0V}$ 的点，第 $i\ge1$ 层为
$e^{a_{i-1}V}<R_+\le e^{a_i V}$ 的点，均只在原事件内取。未纳入这些层的由 (B10) 直接估。利用 $M^3/K^2\le e^{3GV}$、$3G-2a_{3890}=-0.001$，乘实际 $I(M)$，再用 $\sum 1/M\le 1+(1+1/b)n$，每 $j$ 的费用小于 $\exp(-0.0009 V)$。

对每个非空层 $E_i$，取
$$
     \gamma=\max\{0,\epsilon\lceil\ln(M\mu(E_i))/(\epsilon V)\rceil\}
                            \in\{0,\epsilon,\ldots,0.7771\}.
$$
固定 $(j,i,\gamma)$，仍只有每个 $M$ 至多一项。$\omega(M)\ge(\gamma+\epsilon)V$ 的部分按 [INDEX_FLOW §1.1](INDEX_FLOW.md) 直接估。令 $N=\omega(J)/V$，剩余者满足 $N<\gamma+\epsilon$。断言对于 $s\mid M$ 的每个余数对，
$$
 \frac Ms\mu(E_i\mid\text{两轴模 }s)
   \le
 \begin{cases}
       e^{aV},& \ln s\le0.4999 n,\\
       e^{A V},&\text{总是},
 \end{cases}\qquad
 \begin{aligned}
    a&=1.5G-0.5\gamma+0.0006,\\
    A&=6G-4\gamma-N+0.002 .
 \end{aligned}                                                       \tag{B11}
$$
这里 $A$ 可以随标签不同。$A\ge a$，因 $N\le\gamma+0.0001,\ \gamma\le G+0.0001$。

对原格 $N_i>2P$，只要层中该格非空，则由定义对应的左端至多 $e^{a_i V}$（此处格的下标与层的下标分别理解）。若层号为 0 或 $\gamma=0$，$a_i\le a$ 直接由范围可验。否则由 (B10)
$$
       e^{(\gamma-\epsilon)V}< M\mu(E_i)
          \le 512\exp((3G-2a_{i-1}+0.000001)V),
$$
故 $a_i\le a$。这些估计对所有 $s$ 一致。

若原格 $N_i\le2P$，直接由定义上界为
$$
     \frac{2M v_s}K+\frac{8M}{ps}
             \le Q+4
$$
（$K=Du,\ 2M=QD$）。$\ln s\le0.4999n$ 时，$v_s\le s$，而 $K\ge p^{3/2} e^{-1.5G V}$，故上式第一项小于 1。一般时，由 (B5)、未通过 (B6)、$I(M)\le e^{0.000001 V}$、$\ln W\ge(\gamma-\epsilon)V$，
$$
   \ln Q+\omega(J)\le(6G-4\gamma+0.000501)V .
$$
因此 $Q+4\le e^{AV}$。最后的 $\ln W$ 下界在 $\gamma=0$ 时用的是整事件的 $W\ge10^8$，不要求一个很薄的层本身有同样下界。至此得 (B11)。本节直接费连同 (B6) 小于 $2^{-299}$，用每个 $j$ 上至多 $3891\cdot7772$ 组和 $V>j^3$ 即知。

### 3.3 反查

`python3 -I -B -S code/occupancy_levels.py`。$5<p\le250$ 的真实惰性素数、四类和三个非零目标候选（去零），1176 个投影，13733 个非空格全在 $N_i\le2P$ 一侧。因此另在 65537 和 786433 两个素域用 2 幂阶子群专测另一侧。先按完整群和的次数计数，将非零和归一化到 1，再按两个陪集的幂值识别相同对子。608 个和超过门槛，四个截点有非空的重格前缀，其中三个有多格。逐个核对 $k$ 和总点数两个上限。这批另外生成的子群仅测试 (C1) 的使用。

## 4. 两个秩的下界给出截点（P-NTAIL-343 · PROVED）

凡 (B9) 皆可在 [INDEX_FLOW](INDEX_FLOW.md) 使用的共同过程下处理。每个 $q>Q_*=\exp(e^{128})$ 预留额外强制比例至多 $10^{-8}/\beta_q^2$，其它轮无新增强制。最终新增并概率小于 $2^{-298}$。使用 (J4) 的删除，实际历史的边际逐块密度仍要求 $\le I(\ell)$。下述证明不依赖 (I15)。

### 4.1 两个可能的上限

对每个 (B11) 的标签，按 $i=1,\ldots,5B$ 寻找 $y=iV/B$，$B=\lceil b\rceil$。将 $M=dL$ 按 $\ln\ell< y$ 的整幂归 $d$，其余归 $L$。要求 $L>1$，并且
$$
               y+\omega(L)\ge(\alpha+0.0001)V,\qquad
   \alpha=\begin{cases}
       a,&\ln d\le0.4999n,\\
       A,&\text{否则}.
   \end{cases}                                                     \tag{B12}
$$
下文 $i$ 为格点号，与 §3 的层号独立。置
$$
      a_0=1.5 G-0.5\gamma+0.0008,\qquad
      B_0=6G-4\gamma+0.0022 .
$$
有 $B_0-N\ge a_0>\gamma+\epsilon$，其中 $N=\omega(J)/V$。

假设失败。从 $M$ 的因子中暂时略去 $\ln\ell<2u_b$ 的部分，其对数和至多 $2\omega(M)<2V$。其余按素因子**带重降序**排，每一个画成宽度 $u_b/V$、高度 $x=\ln\ell/V$ 的柱子，从横坐标 0 起连续排。横坐标记为 $h_0$，总宽度小于 $\gamma+\epsilon$。一段柱子的面积等于其对数和乘 $u_b/V^2=(1-4\ln b/b)/(2n)$。

在每个柱子上的任一点，均有
$$
           x+h_0\le B_0-N .                                       \tag{B13}
$$
当此点左侧部分的累计对数已达 $0.5003n$ 时，还必有
$$
           x+h_0\le a_0 .                                         \tag{B14}
$$
确实，$x\ge5$ 则末格成功。对 $1/B\le x<5$，把 $xB$ 向下取整选格。$L$ 包含此柱全部因子和左侧的全部，含所有与之相等的因子，故 $\omega(L)/V\ge h_0$。若高部已有 $0.5003n$，则 $\ln d\le(1+1/b)n-0.5003n<0.4999n$。用 (B12) 失败，$0.0001+1/B\le0.0002$，即得两式。若 $x<1/B$，由 $h_0\le\gamma+\epsilon$ 已有两式。论证允许对**面积**分割一根柱子，实际读取仍只有完整素数幂。

### 4.2 对 J 和 M 各用一次大因子长度

由 (B11) 证明中对 $Q$ 的上界，$Q\le e^{4.664 V}$，且 (B9) 有 $K\le p^{3/2}$。因此
$$
     u=KQ/(p-1)\le 2 p^{1/2} e^{4.664 V},
      \qquad \ln J=\ln(M/u)\ge 0.4999n .
$$
单取 $J\mid M$ 的柱子，仍略去 $\ln\ell<2u_b$，其余按原序向左拼。由于横坐标只减小，(B13) 仍成立，总宽至多 $N$，面积超过 $0.2499$。所以
$$
                   B_0 N-1.5N^2>0.2499.                           \tag{B15}
$$
这里用 $B_0-N\ge N$。令 $h_*=0.19\gamma+0.00374$，$0<h_*<B_0/3$。因为
$$
       B_0h_*-1.5h_*^2
       =-0.81415\gamma^2+0.8691062\gamma+0.0174231266
            \le\frac{203021435241}{814150000000}<0.2499
$$
（配方），故 (B15) 给 $N\ge h_*$。

回到全 $M$，从左取恰对应 $0.5003n$ 的对数长度，横宽记为 $h_1$。这一部分面积也超过 $0.2499$。若 $h_1<h_*$，由 (B13) 及 $N\ge h_*$，面积至多 $(B_0-h_*)h_*-h_*^2/2<0.2499$，矛盾。因此 $h_1\ge h_*$。余下对数长度至少 $0.4997n-2V$，面积超过 $0.2498$。而在这部分可以用 (B14)。置 $v=(\gamma+\epsilon-h_*)_+$，得到
$$
   0.2498 < (a_0-h_*)v-v^2/2
              \le \frac{24500701729}{98550000000}<0.24862 .             \tag{B16}
$$

末式在 $v=0$ 时立得，否则中间式展开为
$-0.88695\gamma^2+0.9471336\gamma-0.0042383432$，同样配方。两次比较都用有理数。

**另一套数值反查。** 将上述仿射 $h_*$ 独立换为 $[0,B_0/3]$ 中满足 $B_0 h-1.5 h^2<0.2499$ 的最大 $10^{-4}$ 整数倍。用整数 $D_0=10000,\ i=\gamma D_0,\ g=7770$，依次取
$$
   A_0=3g-i+16,\quad C_0=6g-4i+22 .
$$
在 $0\le t\le\lfloor C_0/3\rfloor$ 二分，取 $(2C_0-3t)t<4998D_0$ 的最后一个整数。则 $h_*=t/D_0$。取 $z=(i+1-t)_+$，右侧待估量乘 $2D_0^2$ 是 $(A_0-2t)z-z^2$。`python3 -I -B -S code/occupancy_levels.py` 的 `exact()` 遍历 $i=0,\ldots,7771$，每次核二分两侧整数，这一版中间式上界 $993993/4000000$，最大值出现在 $i=5343,\ t=1054$。这也核对了 (B13) 的两个上限之间的顺序。故必有 (B12) 截点。

### 4.3 共同历史上的结算

每个 $(j,\text{层号},\gamma)$ 内选首个通过的格点。取 [INDEX_FLOW §1.2](INDEX_FLOW.md) 的 $m_0,C,\eta,K$（这里的 $K$ 为该文权重），$R=\lfloor0.78 V/u_b\rfloor\le3V/b$。每组的 (I3) 在这里仍适用，说明如下。对固定 $d$、高素数 $q$，按每项实际采用的 $\alpha$ 分别计，
$$
       \sum_{\mathrm{low}(M)=d,\ q\mid L}
                   K^k e^{\alpha V}/L
                 \le q^{-1}\exp(y-0.00007V).
$$
每项的 $e^{\alpha V}$ 都由 (B12) 上界为 $\exp(y+\omega(L)-0.0001V)$。在此之后才对不同的高部求和，且本组固定 $M$ 后至多一项，故不需要按 $N$ 的值另分组。$\ln d\le0.4999 n$ 时共低位 $s\mid d$ 也满足该上界，因此 (B11) 的使用覆盖了 (J11) 的每个逆序积分步骤。由 $y\le5V$ 和 $m_0\ge b/5$，初始势的对数仍至多
$\ln2+5V-0.00007m_0 V+V/b<-V$。故可用 (J3)。

每个 $j$ 有至多 $3891\cdot7772\cdot5 B$ 组，小于 [INDEX_FLOW §1.2](INDEX_FLOW.md) 所用的 $3\cdot10^{12}B$，无须增加那里的强制比例上界。即使同一素数有多个点集，此处按层逐项给强制删除容量，在真实过程上取并。加 §3 的直接费得所述结论。

## 5. 只用两个真实阶的新增测试（P-NTAIL-344 · CONDITIONAL）

在 [INDEX_FLOW §5](INDEX_FLOW.md) 的三项之后，对 $\ln\ln p\ge10^8$ 且 $z_p\ne0$ 增加一项。满足以下三者中任意一条也算通过：
$$
     \boxed{\quad W<10^8,\qquad
          p\le (hg)^{2/3}\exp(0.776\sqrt{\ln p\ln\ln p}),\qquad
          \text{(B6) 成立}.\quad}                                  \tag{B17}
$$
中间一条对所有非零 targets 一致，单独使用时不必算 $W$。$h,g$ 仍分别为 9、25 的阶。

**假设 $S_{\rm both}$。** 对每个 $c_{\rm par}\in\{0,1\}^2$ 和每个整数 $N\ge1$，取 $p>4\cdot10^9,\ p\equiv3\bmod4,\ 300001<D_p\le N$，在该类有至少一个 $z_p\in\mathbb F_p$ 不通过 [INDEX_FLOW §5](INDEX_FLOW.md) 三项中任何一项且不通过新增 (B17) 的全部素数的真实阶对重数 $v_{c_{\rm par},N}$，要求
$$
     \mathcal Y(v_{c_{\rm par},N})+
       2\sum_x L_{A_{4,*}}(x)v_{c_{\rm par},N}(x)
                       \le0.038818519988250877 .                   \tag{B18}
$$
核及一端和仍为 [SHAPES (Y3)](SHAPES.md)、[WEIGHTED (W5)](WEIGHTED.md) 的原价，含全部有序交叉。假设至此结束。**结论为 $S_{\rm both}\Rightarrow(\mathrm N)$。(B18) 未证。**

**证明。** 按 (I15) 的同一顺序，先取该类该面板全部普通项和原三种测试。对新增者，$W<10^8$ 则 $E/K=W/M<3\cdot10^8/p$，直接并入 [DENSE_PATH §4](DENSE_PATH.md) 的 (D8) 整批。该处证明容许固定事件自己的质量满足条件，因为 $\ln p/(\lfloor\ln\ln p\rfloor)^{34}>3\cdot10^8$，也仍然每个 $M$ 至多一颗。若 $p\le K^{2/3}$ 已在 (R6) 内。其余满足中间一条者，因 $0.776 V_p<0.777 V$，适用 (B9) 和 §4。最后余下的 (B6) 者用 §2。未用一个目标的分支去估另一目标的点。

新增强制比例连原两批 (J4) 至多 $3\cdot10^{-8}/\beta_q^2$，仍有 $1/25000000+2^{-22}+5\cdot10^{-8}<10^{-6}$，其余容量和核沿用 (I15)。允许所有先前目标，停后保留强制删除。新直接和最终并费合计小于 $2^{-297}$，总计以 $2^{-88}$ 替换 (I15) 证明的 $2^{-89}$，仍小于 $0.99961$。旧集及 $A_{4,*}$ 不改变阈值、轮序和数值，用 [RESERVE §2](RESERVE.md) 和 [SMOOTH §5.4](SMOOTH.md) 的重放命令即可。
