# 在多张移动网格上重复取得同一个素数

## 1. 原点的准确赋值（P-NTAIL-531 · PROVED）

取正整数 $L,D$，$A=(9^L,25^L)$，一组互异正整数 $r_i$，
$c_i=Lr_i-D$，网格
$$
     \Theta_i:\quad X^{r_i}=9^{c_i},\qquad Y^{r_i}=25^{c_i}.
$$
每网格选正整数 $s_i$，并可选一非零本原齐次整式 $P_i(U,V)$，次数 $1\le m_i<s_i$，未选时 $m_i=s_i$。要求整式 $F=\sum f_{uv} X^uY^v$ 在每个网格点 $(X,Y)$ 满足
$$
 \sum f_{uv} X^uY^v (uU+vV)^k\in(P_i)\quad (0\le k<s_i).             \tag{MR1}
$$
未选时右侧为零理想。各网格都可对同一个素数使用。

取任意 $p>5$，$e=v_p G(D)>0$，
$G(D)=\gcd(9^D-1,25^D-1)$，$p\nmid\prod_i r_i$。取 $c$ 为 $9^D,25^D$ 中与 1 之差赋值较小者（平手取前者），写 $9^D=c^\alpha,25^D=c^\beta$，$\alpha,\beta\in\mathbb Z_p$。由二项式展开
$v_p(c^u-1)=e+v_p(u)$ 对非零整数成立，故逐位提升给出唯一指数，且该式由连续性对非零 $p$ 进整数仍成立。记
$$
 \begin{aligned}
 z_i&=c^{-1/r_i}-1,&d_{ij}&=e+v_p(r_i-r_j)\quad(i\ne j),\\
 \tau_i&=v_p P_i(\alpha,\beta),&
 h_{ik}&=\begin{cases}\infty&k<m_i,\\
   \max(0,\tau_i-v_p(k!))& m_i\le k<s_i,\end{cases}\\
 S&=\sum_i s_i,\quad B=eS,& W&=B+\sum_{i<j}s_i s_j d_{ij}.
 \end{aligned}
$$
未选时无需 $\tau_i$，允许 $v_p(0)=\infty$。$v_p z_i=e,\ v_p(z_i-z_j)=d_{ij}$。以下 $\rho$ 是矩阵在 $\mathbb Z/p^W$ 上像的基 $p$ 对数大小，可反复用最小赋值 $a<W$ 的枢轴消行列，各加 $W-a$，直到零矩阵。定义
$$
 M_{ik,l}=p^{W-\min(h_{ik},W)}\binom lk z_i^{l-k}\quad
 (0\le k<s_i,\ 0\le l<S),
$$
$l<k$ 时取零。则
$$
 \boxed{ v_p F(A)\ \ge\ w_p=
 \min\{B,\ W-\rho([M;e_0])+\rho(M)\} }                              \tag{MR2}
$$
其中 $e_0=(1,0,\ldots,0)$ 为增添的行。$w_p$ 正好是所有整数系数（在 $\mathbb Z_p$ 上）单变量幂级数 $H$ 满足
$v_p H^{[k]}(z_i)\ge h_{ik}$ 时的 $v_p H(0)$ 最小值，$[k]$ 表示 Hasse 导数。对原来的 $F$ 只主张下界。

### 1.1 共同的参数

取
$$
 H(T)=F\big(A_1(1+T)^\alpha,A_2(1+T)^\beta\big)
       \in\mathbb Z_p[[T]] .
$$
用非负整数趋近指数给出系数整性。每个 $T=z_i$ 对应的点确在网格上。为把 (MR1) 精确保留到这里，把每轴指数按模 $r_i$ 余数分块，每个块去掉公共单项式，把剩下的幂替换为
$9^{c_i\lfloor u/r_i\rfloor}25^{c_i\lfloor v/r_i\rfloor}$。两轴独立乘单位根给可逆 Fourier 矩阵，故每个有理系数块都满足该倍式条件。清分母只涉及 3、5，由本原性，商的分母也只涉及 3、5。乘回单位后在 $p$ 进点成立。

在 $T=z_i+(1+z_i)t$ 展开。第 $k$ 个系数乘 $k!$ 后对应 $(u\alpha+v\beta)$ 的下降阶乘，是 $0$ 至 $k$ 次幂的整数线性组合。由 (MR1) 得所列 $h_{ik}$，因 $1+z_i$ 为单位，换回 $H^{[k]}(z_i)$ 无损失。这里 $|z_i|_p<1$，截断多项式的每个固定阶局部系数均收敛，代换和二项式恒等式有效。

### 1.2 为什么要多算精度并给结果封顶

对首一式 $E=\prod_i(T-z_i)^{s_i}$ 取余。在 $\mathbb Z_p[T]/E$ 中有 $T^S\in p\,(\mathbb Z_p[T]/E)$，因此余式对任意整幂级数存在，保留所有指定 jet。常数的变化在 $p^B\mathbb Z_p$ 内，取 $E$ 本身可达 $B$。所以只需求次数 $<S$ 的余式可给的赋值，且答案要封顶于 $B$。

只验各 jet 模 $p^W$ 的下界时，零空间投到常数项的像有大小 $p^{\rho([M;e_0])-\rho(M)}$，即该环的一个理想。这给 (MR2) 的矩阵项。若有 $h_{ik}>W$，提升余式后把这些 jet 改成精确零，其余不变。未加权 jet 矩阵的行列式赋值是 $W-B$，因为按中心依次排列、每处依次列 $0,\ldots,s_i-1$，将单项式基换成 $\prod_{j<i}(T-z_j)^{s_j}(T-z_i)^k$，得到三角矩阵。故改动可由系数全在 $p^B\mathbb Z_p$ 的多项式完成。这证明封顶后的精确性。

### 1.3 闭式与少一阶时的快捷算法

写 $t_{ij}=d_{ij}-e$，$b_i=\max_{j\ne i}t_{ij}$，空最大值取 0。则
$$
 w_p\ \ge\ \max\left\{e\sum_i m_i,
 \min\left(B,\min_{i,m_i\le k<s_i}
 \left[h_{ik}+ek-\sum_{j\ne i}s_j t_{ij}-(s_i-1-k)b_i\right]\right)\right\}.       \tag{MR3}
$$
空最小值为无穷。第一项来自精确零的首一因式。第二项用 Hermite 插值。记 $E_i=E/(T-z_i)^{s_i}$，第 $(i,k)$ 个基多项式为
$E_i(T)(T-z_i)^k$ 乘 $1/E_i(T)$ 在 $z_i$ 处截到 $s_i-1-k$ 的展开。代零时 $E_i(0)$ 赚 $e(S-s_i)$，常数逆元花 $\sum_{j\ne i}s_j d_{ij}$，其后每阶至多多花 $b_i$，得式。保留 $k$ 上的最小值避免把 $ek-v_p(k!)$ 错当成单调。

若全部 $s_i-m_i\le1$，先取出 $\prod (T-z_i)^{m_i}$。只对 $s_i=m_i+1$ 的中心留下值约束，初始门槛 $a_i=h_{i,m_i}-\sum_{j\ne i}m_j d_{ij}$。按下法取这些中心共 $l$ 个。在第 $n=0,\ldots,l-1$ 步，选当前 $a_i$ 最大的中心 $i_n$，置 $u_n=\max(0,a_{i_n})$，删它，其余 $a_j$ 各减 $d_{ji_n}$。置 $u_l=0$。则
$$
           w_p=e\sum m_i+\min_{0\le n\le l}(en+u_n).                    \tag{MR4}
$$
事实上，Newton 基 $B_n(T)=\prod_{h<n}(T-z_{i_h})$ 乘 $p^{u_n}$ 后满足全部留下的值约束，无穷门槛处约定乘成零。依次在 $z_{i_n}$ 处读数，已处理的项都可单独减去，第 $n$ 项系数必须被 $p^{u_n}$ 整除，末项允许乘任意整多项式。对取余后的多项式这就是除尽，代入 0 逐项取最小即可，且每项单独可取。

### 1.4 代入高度不等式

若 $r_i$ 均为奇数且 $(r_i,D)=1$，用 [P440](LOG_DILATION.md) 的 (D13)，取 $b=r_i,a=c_i,j=1$，$z_\Omega=c_i/r_i$，$D_\Omega=m_i$，$n_i=s_i m_i-m_i(m_i-1)/2$，$n=\sum r_i^2 n_i$，$J=60002(1+\ln(2n))$。各轨道由模长互异，均避开 $A$ 的幂指数，且 $(c_i,r_i)=1$。则该式左侧可改为
$$
     \sum_{\substack{p\mid G(D)\\p>5,\ p\nmid\prod r_i}} w_p\ln p .  \tag{MR5}
$$
这是因为 §4.1 的有理行空间及饱和体积与选取素数无关，§4.2 的整除直接换成 (MR2)，所有不同素数再相乘。也可以对各 $p$ 自行丢弃任意网格再用余下的计算 $w_p$，只须保留的分母是单位。直接核验附加求值升秩时，只需 §4.1 的体积计算，可取实际的最大总次数。

特别地，未选形状时得 $e\sum s_i$，精确到任意接近的不同分母。与一次只用一网格相比有真增加。但大网格使 (D13) 的高度项大，这一步单独没有给出所需的 gcd 节省。

### 1.5 核验

`python3 -I -B -S code/moving_roots.py`。真底数，$(p,D)=(7,3),(11,5),(19,9),(7,21)$。494 组矩阵检验 (MR3)，其中 398 组还独立核 (MR4)，32 组小例穷举模环，36 个有理条件矩阵的 324 个整数核向量直接在 $A$ 求值，30 个矩阵有测试向量达界。参数含 $p\mid k!$、$e>1$ 和 $p^2\mid r_i-r_j$。例如 $p=7,D=3,s_i=2,m_i=1,\tau_i=3$，分母 $(1,2)$ 得 4，$(1,8)$ 得 3，后者粗式只给 2。没有向真实固定 targets 施加任何限制，这里纯计共同周期。
