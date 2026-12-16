# 用同一个整数关系约束不同的共同阶

## 1. 多个幂点和同一轨道（P-NTAIL-412 · PROVED）

取正整数 $L$，$A=(a,b)=(9^L,25^L)$，$A^k=(a^k,b^k)$。在以下每个有限集上，$p>5$ 是互异惰性素数，
$$
 D_p=[h_p,g_p],\quad 1\le e_p\le\min(v_p(9^{D_p}-1),v_p(25^{D_p}-1)),
 \qquad r_p=D_p/(D_p,L).
$$
所以 $r_p$ 是 $A\bmod p$ 的准确共同阶，奇且整除 $p-1$。实际不同素数的计数只用 $e_p=1$。给非零 $F\in\mathbb Z[X,Y]$，总次 $d$，$h=\ln\|F\|_1$，设对一个有限正整数集 $\mathcal K$ 的每个 $k$，
$$
               F(A^k)\equiv0\bmod p^{e_p}\quad(\text{各 }p).
$$
允许精确为零。写 $c_p=\#\{k\bmod r_p:k\in\mathcal K,\ (k,r_p)=1\}$。$r_p=1$ 时非空集给 1。

在复数的 $r_p$ 次单位根里取一对 $\theta$，模 $p$ 对应 $A$，同时取互素次幂得到的轨道记为 $O_p$。其定义不依赖原生根选择。$m_O$ 是 $F$ 在该轨道任一点的重数，$P_O=\prod_{O_p=O}p^{e_p}$，$c_O=c_p$。给正整数 $j$，假设
$$
             (j,r_p)=1\quad(\text{各 }p),\qquad F(A^j)\ne0.
$$
则
$$
 \begin{aligned}
  c_O\ln P_O &\le |O|h &&(m_O=0),\\
  \sum_{O:m_O>0}m_O\ln P_O&\le\ln|F(A^j)|\le h+jdL\ln25 .
 \end{aligned}                                                     \tag{N30}
$$
也可在第二式改用任何 $F_*$，只要 $F_*(A)\ne0$ 且在每个相关轨道重数至少 $m_O$，上界变为 $\ln|F_*(A)|$。若 $d\ge1$ 且 $9^L>(18d^2e^{2h})^{6d}$，由 [RANK_LIFT (R4)](RANK_LIFT.md) 可直接取 $F_*$ 并付 $h+3d\ln2+2dL\ln25$，不用存在这样的 $j$。

设 $F(A)=0$，$F$ 有理不可约且 (I28) 中的 $d,h_0$ 两界和 (I27) 的大小条件成立，或者只要求
$$
                     3dh<L\ln9.                                  \tag{N31}
$$
则可用 $\mathcal K=\{1\},j=2$。写 $P_r=\prod_{r_p=r}p^{e_p}$，$J_2(r)=r^2\prod_{\ell\mid r}(1-\ell^{-2})$，对任意有限奇数集 $I$，
$$
         \boxed{\quad
      \sum_{r\in I}(\ln P_r-J_2(r)h)_+
                    \le h+2dL\ln25 .\quad}                        \tag{N32}
$$
这同时限制所有 $D$，一个 $r$ 中可以有任意多个不同的 $D$。特别地，$D=Lr/s,(s,r)=1,s\mid L$ 时，记 $Q_D$ 只计准确共同阶 $D$，则
$$
           \frac{\ln Q_D}{D}\le
       s\left(\frac{rh}{L}+\frac{2d\ln25+h/L}{r}\right).            \tag{N33}
$$
当 $L$ 的一个小分母邻域中出现低曲线时，$r$ 在 $d$ 和 $L/h$ 之间可获得节省。只读研究提出把真零轨道共用的值改为 $F(A^2)$，这里把所有相同角向的素数和所有互素幂一起汇总。

### 1.1 证明

写 $r=r_p$。取模 $p$ 一个原生 $r$ 次根 $w$，有 $A=(w^u,w^v)$ 模 $p$ 且 $(u,v,r)=1$。从 $r\mid p-1$ 和根个数得到这样的原生根，也可用 [COUPLED_COSETS §1.1](COUPLED_COSETS.md) 的群论证明。因 $p\nmid r$，$w$ 唯一逐位提升为模 $p^t$ 的 $r$ 次根，每步改一位时线性系数是单位。$A$ 的两个坐标本身模 $p^{e_p}$ 是 $r$ 次根，故用同一 $(u,v)$ 得到 $A$ 模此素数幂。置 $\zeta=\exp(2\pi i/r)$，则 $O_p$ 由 $(\zeta^u,\zeta^v)$ 的同时互素幂组成。另选 $w$ 或同一轨道的另一个代表只会重排。轨道大小 $\varphi(r)$，共轭性见 [SHIFT_SPACE §2.1](SHIFT_SPACE.md)。

若 $m_O=0$，则 $N_O=\prod_{\theta\in O}F(\theta)$ 为非零有理整数。固定任何 $p$ 在此轨道，将 $\zeta$ 代为提升后的 $w$ 模任意 $p^t$，这是环同态，因为其它 $r$ 的真约数对应的圆分因子模 $p$ 非零。对 $t=e_p c_p>0$，每个由 $\mathcal K$ 命中的不同共轭因子均被 $p^{e_p}$ 整除，故 $p^t\mid N_O$。各 $p$ 合并，$P_O^{c_O}\mid N_O$。每因子模至多 $e^h$，得第一式。$c_p=0$ 时该式平凡。

若 $m_O>0$，则 $A^j$ 模 $p^{e_p}$ 仍是该轨道的一个提升。提升 $w$ 至模 $p^{e_p m_O}$，在它给出的点处 $F$ 的总阶 $<m_O$ 的 Taylor 系数全为零，因它们是圆分整数环中的零。代入 $A^j$ 与该点之差得 $p^{e_p m_O}\mid F(A^j)$，故所有真零轨道只需一次整数求值。同理可直接用 $F_*(A)$。

最后验证 (N31)。若 $F(A)=0$ 且有理不可约，则不整除 $F(X^2,Y^2)$，否则反复平方后所有单项式的模互异，最大项终占优，见 [SQUARE §2](SQUARE.md)。若 $F(A^2)=0$，对 $Y$ 取 resultant，非零整数式有根 $a$，按各行一范数乘积，对数一范数至多 $3dh$，不可能。仅含 $X$ 的情形已由 $a$ 是根排除。(I27)–(I28) 是 (N31) 的充分条件，因为 $d\le16vm$，$h\le200v^2 H+2d$，$H\ge2m$，故 $3dh<2L$。共同阶准确为 $r$ 的扭点数 $J_2(r)$ 由素因子排除两指数同时为零得到。对固定 $r$，用第一式付所有非零轨道，余下用第二式且 $m_O\ge1$，即得 (N32) 和 (N33)。

## 2. 用圆平均和各个 r 的重合度（P-NTAIL-413 · PROVED）

仍取 $F(A)=0$，$F$ 有理不可约且满足 (N31)。$h_0$ 为 $F$ 的对数 Mahler 量。各 $r\in I$ 给任意实权 $w_r\ge0$ 和半径 $0<\rho_r\le1/2$，$z_r=w_r\ln(1/\rho_r)$。则
$$
 \begin{split}
 \sum_{r\in I}w_r\ln P_r
  &\le \max_r w_r\,(h+2dL\ln25)
   +\sum_{r\in I}w_r\Big(r^2(h_0+2d\ln(1+\rho_r))+2dr\ln2\Big)\\
  &\qquad+\sqrt2\,d\left(\sum_{r,s\in I}z_r z_s (r,s)^2\right)^{1/2}.
 \end{split}                                                       \tag{N34}
$$
空集给零。真零点的权直接用 (N30)。其余点的范数先扩到整个 $r$ 网格 $\mu_r^2$ 的非零点，乘积模不会下降，因为补入的是完整共轭轨道，每一非零轨道范数是非零整数。

令 $t_r=\sum_{\theta\in\mu_r^2}\operatorname{ord}_\theta F$。看整式
$$
         B(U,V)=\prod_{(\xi,\eta)\in\mu_r^2}
                      F((1+U)\xi,(1+V)\eta).
$$
它有整系数，因各系数是被共轭固定的代数整数。最低齐次部为 $t_r$ 次，由所有非零值的乘积与所有真零点处最低部的乘积相乘得到。后者自身是非零整数式。因此至少有一个 $t_r$ 次系数的模不小于要估的乘积模。

一元次数至多 $d$ 的多项式 $P$ 在所有 $r$ 次单位根处的绝对值之积至多 $2^d\exp(r h_0(P))$，根分解后用 $|1-\beta^r|\le2\max(1,|\beta|)^r$。一轴先对每条纤维用此式，然后在余轴用同一式并积分，得
$$
       \ln|B(U,V)|\le 2dr\ln2+r^2(h_0+2d\ln(1+\rho_r))
                    \qquad (|U|=|V|=\rho_r).
$$
这里每轴放缩因子 $1+U$ 或 $1+V$ 至多使平均加 $d\ln(1+\rho_r)$，在根分解中把每个 $\max(1,|\beta|)$ 换为 $\max(|1+U|,|\beta|)$ 即可。积分交换见 [FIXED_LOGS §5.1](FIXED_LOGS.md)，若有整条代入为零则左端为 $-\infty$。对双圆 Fourier 系数取绝对值，上界再加 $t_r\ln(1/\rho_r)$ 就控制所需非零部分。

因 $F$ 和平方代入互素，每个奇阶扭点也是其平方的共轭原像，两个重数相同。故按 [TORSION_RANK §1.1](TORSION_RANK.md) 的相交计数，所有相关点的重数平方和至多 $2d^2$。由 Cauchy，
$$
   \sum_r z_r t_r\le \sqrt2\,d
   \left(\sum_\theta\left(\sum_{r:\theta\in\mu_r^2} z_r\right)^2\right)^{1/2}.
$$
两网格恰有 $(r,s)^2$ 个公共点。展开得 (N34)。

### 2.1 数值及实际限制

`python3 -I -B -S code/neighbour_mass.py`。用 $p\le200000$、$r_p\le25$，$L=1,3,5,9,15,21,35,45,63,105,315$。取 $\mathcal K=\{1\},\{1,2\},\{1,2,4\}$，$F=(Y-1)^t\prod_{k\in\mathcal K}(X-a^k)$，$t=1,2$，$j=2\max\mathcal K$。1308 个非零轨道测试含 872 个不同互素幂数大于 1 的测试，174 次零轨道，合计 180 次同一轨道有多颗素数，66 次联合整除。另以 $(b-1)X-(a-1)Y+a-b$ 的 42 个网格、522 次轨道及 762 套权验证 §2 的中间估计，其 Mahler 量为 $\ln(b-1)$，由固定 $Y$ 时对 $X$ 积分即得。制造例只要求相应的非零求值，未用 (N31) 判非零。所有角向用真实两底计算，未放松目标的一致性，也没有舍去零线或假定高位 lift 服从底层的上限。

**缺口。** (N32) 有用时必须同一锚点上 $dh/L$ 小。例如 $r\sim R$ 共有 $M$ 项时，统一界的主量为 $2dL\ln25+4hMR^2$，若只取一般抽屉所得 $h$ 在 $L/d$ 的尺度，优化仍是 $LR\sqrt M$ 的尺度。以更多 $\mathcal K$ 同时消失时，(N30) 的乘数须与付出的实际高度比较，不能只反复计同一共轭。这些界均没有单独给出 (9) 费用。
