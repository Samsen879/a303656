# 分开原生轨道时，哪些邻近周期的费用逃不掉

[HIGH_JET_LIFT](HIGH_JET_LIFT.md) 的统一收敛有很大的起点。这里讨论其和真实素数统计的等价程度。先给出一个必须支付的素数和，再用两个只读推导共同指向的逐频率估计，证明只需同类的素数和就足以分离。费用按素数倍周期之间的关系计算。参数里 $H$ 是精度倒数，与 $H_p$ 不同。

## 1. 相邻轨道给出的必要条件（P-NTAIL-598 · PROVED）

按 P594 取 $A,I,O,d,g_O,q_O$。若 $p$ 为奇素数且 $p\nmid d$，记 $O'\to_p O$ 表示由某个 $\theta\in O$ 乘上 $\mu_p^2$ 中任一非单位元所得点的轨道，即去 $p$ 部后是 $O$ 且阶为 $dp$。置
$$
      \Gamma_\gamma(O)=
          \sum_{p>2,\ p\nmid d}\ln p\
                 \max_{O'\to_p O}(g_{O'}-\gamma)_+ .              \tag{JP1}
$$
只计素数，$\gamma>0$ 时是可有效截断的有限和，见 §2。若 $\gamma=0$ 按非负和的上确界。若有 $k\ge1,n\ge2$ 为整数、
$$
        F\in I^k,\quad \deg_i F<n,\quad
        \ln\|F\|_1\le k\gamma,\qquad F(\theta)\ne0 ,
$$
则
$$
   \boxed{\quad (\gamma-g_O)(\ln(2n)+\ln10)
                   \ \ge\ \tfrac12\Gamma_\gamma(O).\quad}         \tag{JP2}
$$
不限定 $n$ 比 $k$ 大多少。此式只检测已选的 $O$。向下投影与取某个昂贵子轨道是两个不同操作。

设 $O'\to_p O$，把子轨道上一点写成 $(\theta_1\xi_p^u,\theta_2\xi_p^v)$，$\xi_p$ 为本原 $p$ 次根，$u,v$ 可取非负。其余 $\theta$ 的选择可由共轭调整。令
$$
             t=\left\lceil\frac{k(g_{O'}-\gamma)_+}
                                      {\ln(2n)+\ln10}\right\rceil .
$$
由 $g_{O'}\le\ln10$ 有 $t\le k$。$F$ 在 $O'$ 至少 $t$ 重消失。确实若总阶 $j<t$ 的 Hasse 导数在那里非零，导数在 $I^{k-j}$，其对数一范数至多 $k\gamma+j\ln(2n)<(k-j)g_{O'}$，与 (HL2) 矛盾。在一元式
$$
                      F(\theta_1 Z^u,\theta_2 Z^v)
$$
中全部本原 $p$ 次根都是至少 $t$ 重的根，因 CRT 给保持 $\theta$ 的每个 $p$ 部共轭，且局部代入只增加消失阶。故可在 $R[Z]$ 里除以 $\Phi_p^t$，由首一性。取 $Z=1$ 得 $F(\theta)\in p^t R$。对每个 $p$ 取最大的 $t_p$，只须取有限子和。

$F(\theta)$ 还在 $\mathfrak a^k$ 中。若 $p\mid q_O$ 且 $p\nmid d$，则 $R/\mathfrak a^k$ 的 $p$ 部是循环的。按 P594 §1.1，在唯一支撑的极大理想处，$\mathfrak a=(p^e)$，$e=v_p(q_O)$，故整数 1 的像有加法阶 $p^{ke}$（整环中 $p$ 非单位），该部大小也是 $p^{ke}$。这里可先将有限环按有理素数作 CRT，每个极大理想含 $\mathfrak a$，故 $p$ 部只有上述一个极大理想，局部化不再改变这个有限局部环。因此 $[R:\mathfrak a^k+p^{t_p}R]$ 至多为 $p^{t_p}$，$p\nmid q_O$ 时为 1。用两个整格的交与和的指数乘积公式，有
$$
   \varphi(d)\,k\gamma\ge\ln|N F(\theta)|
      \ge k\ln q_O+\sum_p\big(\varphi(d)-\mathbf1_{p\mid q_O}\big)t_p\ln p.
$$
$d>1$ 时 $\varphi(d)\ge2$，$d=1$ 时 $q_O=8$ 而 $p$ 奇。即得 (JP2)。

## 2. 局部费用（P-NTAIL-599 · PROVED）

本节允许偶数阶扭点，因为整数递推中的附加根可以有偶数阶。以 $d_\theta$ 表示共同阶。$q_\theta,g_\theta$ 由 (HL1) 定义。对于各有限处 $v\mid p$ 定 $v(p)=1$，用 [ADELIC_PROFILE §1.1](ADELIC_PROFILE.md) 同时对所有嵌入平均。有
$$
 \begin{split}
 g_\theta&=\sum_p\ln p\,\underset{\sigma}{\operatorname{avg}}\,
          \min\{v(\sigma\theta_1-9),v(\sigma\theta_2-25)\},\\
 0\le g_\theta&\le \min\big(\ln10,\,
                    16(2+\ln d_\theta)/\sqrt{d_\theta}\big).       \tag{JP3}
 \end{split}
$$
把 $d=d_\theta=p^j f,\ (p,f)=1$。模极大理想后只有 $f$ 部，正贡献须与 $A$ 匹配。当 $j=0$，有贡献时只有一对共轭点匹配，因不同 $d$ 次根间差为单位。两坐标相差的赋值即各自 $d$ 次幂减 1 的赋值，由根分解。$j>0$ 匹配时，恰有 $\varphi(p^j)$ 对共轭点匹配，因各有且仅有一个 $f$ 部，$p$ 部共轭全可取。最高 $p$ 部的坐标同对应 $f$ 部之差赋值为 $1/\varphi(p^j)$，见 [P525 §1.2](TORUS_INTERPOLANT.md)。$f$ 部与整数之差赋值至少 1，由同一根分解并用匹配。故较小的坐标赋值恰为 $1/\varphi(p^j)$，只须补 $p=2,j=1$ 的等值情形。此时匹配必有 $f=1$（模 2 两个底数均为 1），$9,25\equiv1\bmod8$，至少一轴的符号为负，较小赋值就是 1。

这与 (HL1) 对应。P594 对奇素数的证明未用 $d$ 奇。$2\mid d$ 时，2 的匹配仅在 $d=2^j$，这时 $c_0\equiv1\bmod8$，$\Phi_{2^j}(c_0)=c_0^{2^{j-1}}+1$ 恰含一次 2。由此得等式。用第一坐标差的范数得 $g_\theta\le\ln10$。再令 $l=\lfloor\sqrt d\rfloor$，网格 $0\le i,j\le l$ 中有两对不同下标给出同一 $\theta_1^i\theta_2^j$，因 $(l+1)^2>d$。由 $R/\mathfrak a=\mathbb Z/q_\theta$ 得 $q_\theta$ 整除同一对下标的 $9^i25^j$ 差。该差非零，模至多 $225^l$。用 $d/\varphi(d)\le\omega(d)+1\le1+\ln d/\ln2$，第一个界把第 $i$ 个不同素数下界为 $i+1$ 再连乘，即证 (JP3)。此上界随 $d$ 递减，因而给出 (JP1) 的截断。

### 2.1 消去其它频率的成本

给有限阶数界 $J\ge2$，令 $L=2+\ln J$。在共同阶 $\le J$ 的全部扭点上给任意非负数组 $t$，记
$$
       T_e=\max_{d_\eta=e} t_\eta,\qquad
                       \|t\|_*=\max_e eT_e .
$$
未出现的阶及点取 0。对 $\theta$ 的阶 $d$，用 $\eta\sim_p\theta$ 表示两点的逐坐标去 $p$ 部相同。定义保序、正齐次、次可加的算子
$$
 (Kt)_\theta=
  2T_d\ln d+
  \sum_{p^a\mid d,\ a\ge1}\frac{\ln p}{\varphi(p^a)} T_{d/p^a}
    +2\sum_{a\ge1,\ dp^a\le J}
        \ln p\ \max_{\substack{\eta\sim_p\theta\\ d_\eta=dp^a}}t_\eta.       \tag{JP4}
$$
两和中 $p$ 遍历素数，含 2。则
$$
                          \|Kt\|_*\le12 L\|t\|_* .                \tag{JP5}
$$
第二项乘 $d$ 后的损失至多 $2\sum_{p^a\mid d}\ln p=2\ln d$。第三项用
$\sum_{p^a\le J}\ln p/p^a\le2\ln(J!)/J\le2\ln J$（$J$ 为整数时，$\lfloor J/p^a\rfloor\ge J/(2p^a)$，一般可在该和中向下取整）。三项合并足够。

给出 (JP4) 的局部解释。设 $t_\eta$ 为整数，并且 $t_\theta>0$。在每个 $p$ 处可用系数为当地整数的多项式 $C_p$ 消掉所有 $\eta\ne\theta$ 到至少 $t_\eta$ 阶，且 $C_p(\theta)\ne0$。其在 $\theta$ 的总费用 $\sum_p v(C_p(\theta))\ln p$ 至多 $(Kt)_\theta$。

- 对去 $p$ 部不同的 $\eta$，选一轴 $i$ 差为单位，用 $(X_i-\eta_i)^{t_\eta}$，费用为零。
- 对去 $p$ 部相同但同阶的不同点，记 $p^b\Vert d$。两轴分别用 $\prod_{j=1}^b\Phi_{p^j}(X_i/\theta_i)^{T_d}$，某轴的比值是一个本原 $p^j$ 次根。费用至多 $2bT_d\ln p$。
- 对阶 $dp^a$ 的同去 $p$ 部点，两轴各用 $\Phi_{p^{b+a}}(X_i/\theta_i)$ 的所需最大次幂，因至少一轴达到此比值阶。费用为第三项。
- 对阶 $d/p^a$ 的同去 $p$ 部点，在 $\theta$ 中选 $p$ 部最高的一轴 $i$，其去 $p$ 部记为 $\omega_i$。使用 $((X_i/\omega_i)^{p^{b-a}}-1)^{T_{d/p^a}}$，在 $\theta$ 的费用恰为第二项该份。

只需对有点的层使用这些因子。在点数 $\le B^2$，各坐标阶 $\le2B^2$，$J=4B^4$，$\max t_\eta\le2Bk$ 的情形，总分轴次数 $\le100B^8 k$。具体地每个更高或更低的非空层可归给一个实际点，单层每轴次数至多 $J\max t_\eta$。同阶整组每轴次数至多 $J\max t_\eta$，异去 $p$ 部的每点次数至多 $\max t_\eta$。这使费用估计可用于有限盒。

### 2.2 对应的复数滤子

同一批点在复处亦可用一范数 1 的滤子 $C_\infty$，在 $\theta$ 取值 1。对每个其它点选一个不同坐标，取比值阶 $e>1$，用
$$
             \left(\frac1e\sum_{j=0}^{e-1}(X_i/\theta_i)^j\right)^{t_\eta}.
$$
在 $\eta$ 至少 $t_\eta$ 重，乘积一范数至多 1，由 $\theta$ 的值即为 1。上述有界次数情形比值阶至多 $4B^4$，故同样符合所列次数预算。

## 3. 频率重数的不等式（P-NTAIL-600 · PROVED）

取整数 $H\ge10^6,\ m=H^{500},\ B=H^{3010},\ J=4B^4,\ L=2+\ln J$。令整数 $k,n$ 满足
$$
     k\ge m,\quad n\ge B^{24} k^4,\quad
                   48 L\le l=\ln n\le k/(1000H).                  \tag{JP6}
$$
给定 $\beta\ge0$，用 [P595](HIGH_JET_LIFT.md) 的 $c=k(\beta+4/H)$、$E,V$，这里不假设 (HL3)。若 $y_\theta\in V_{\mathbb C}$ 且 $\theta$ 是扭点，则存在一个共轭稳定的非负整数表 $t$，只以共同阶 $\le J$ 的扭点为下标，$t_\theta>0$。每个 $t_\eta>0$ 的下标都满足
$$
     k(\beta+3/H)+\tfrac12\,t_\eta l\ \le\
                         k g_\eta+(Kt)_\eta .                      \tag{JP7}
$$
表内非零项至多 $B^2$，各坐标阶至多 $2B^2$，$t_\eta\le2Bk$。

### 3.1 在内窗读出频率

P595 §3.1 在上述条件下逐字适用。$k\ge m$ 已够 $t_0=\lceil k/m\rceil\le2k/m$，这里用 $t_0$ 区别于待求的表。$U_X,U_Y$ 次数至多 $B$。两轴递推各为 $U_i^{2t_0-1}$，次数至多 $Bk$，其中根来自固定的 $U_i$。对每个 P595 §3.1 的短向量 $w\in M^*$，$\|w\|\le16n^2 e^{-c}$，令
$$
              z_u=D_u(S)w,\qquad D_u=(X-9)^u(Y-25)^{k-u}
                 \qquad(0\le u\le k).
$$
均为模至多 $26^k$ 的整数表。沿用 P595 §3.2 到排除非扭根为止。在当前条件下 $\ln(2Bk)\le k$、$45Bk^2/n<B^{-6}$，其余截断余量也满足，故在 $[\lceil n/8\rceil,\lfloor7n/8\rfloor)^2$ 每行及每列都只需 $U_i^{2t_0-1}$ 中单位根对应的因子。这里没有取全部周期的最小公倍数。

于是每个 $z_u$ 唯一写成
$$
          z_u(i,j)=\sum_\eta \eta_1^i\eta_2^j P_{u,\eta}(i,j),
                      \qquad\deg_i P_{u,\eta},\deg_j P_{u,\eta}<Bk .
                                                                    \tag{JP8}
$$
频率取自两轴有限根集的笛卡尔积。可直接对一个轴上次数为 $s$ 的非零首尾递推验证。每根 $\xi$ 及其重数 $e$ 给 $\xi^i\binom ih,\ h<e$，前 $s$ 项的独立性由一元 Hasse 插值成立（次数 $<s$ 且有全部这些重零的式子只能为零，起点平移只多可逆三角变换）。这些序列也满足递推。先对各行展开，再对所得系数列用第二个递推，即得 (JP8)。在删去两边各 $2k$ 项后仍唯一。所用 $w$ 有理，因为所处子空间与格 $M$ 都有理，格基对偶用 Gram 逆阵给出。因此系数在圆分域中且随频率共轭。

各个 $z_u$ 满足 $D_u(S)z_k=D_k(S)z_u$。在单一 $\eta$ 分量上 $D_k(S)$ 可逆，因常数 $D_k(\eta)\ne0$，其余项降低总次数。不同 $u$ 的非零频率遂相同。令 $t_\eta$ 为非零分量的多项式总次加一，未出现的取零。选一个最高总次的双二项式下标 $(a,b)$，$a+b=t_\eta-1$。$P_{u,\eta}$ 中相应系数对所有 $u$ 都可写成
$$
                C_\eta(\eta_1-9)^u(\eta_2-25)^{k-u},\qquad
                      C_\eta\ne0 .                                \tag{JP9}
$$
因为平移只在总次更低处改变多项式。$y_\theta\in V_{\mathbb C}$ 时，$U_i(\theta_i)=0$。由于 $V$ 由 $E$ 和这些 $w$ 张成，对 $y_\theta$ 作用 $D_k(S)$ 后 $E$ 消失，左端为非零倍的原频率。由唯一性，至少一个 $w$ 所给的表中有 $t_\theta>0$。以下固定该 $w$。

### 3.2 读最高系数

对 $t_\eta>0$，在任一有限处 $p$，用 §2.1 的 $C_p$ 把其它频率消去。若滤子在某点有 $t$ 重零，平移作用在相应指数多项式上是至少 $t$ 次差分的组合，由在该点作 Taylor 展开即可，故总次 $<t$ 的项全消失。对保留分量再用
$$
                (S_X/\eta_1-1)^a (S_Y/\eta_2-1)^b .
$$
它只留下 (JP9) 的该项乘频率和 $C_p(\eta)$。从内窗中点附近起算，全部移位仍在内窗；次数预算见 §2.1 和 (JP6)。取 $u=k$ 或 $0$ 使乘子赋值较小，$z_u$ 为整数且滤子在该处整，故
$$
      -v(C_\eta)\ln p
        \le k\min\{v(\eta_1-9),v(\eta_2-25)\}\ln p
                                      +v(C_p(\eta))\ln p .         \tag{JP10}
$$

在复处直接作用于小向量 $w$。先用
$$
             (S_X^H-9^H)^k=
             \big((S_X^H-9^H)/(S_X-9)\big)^k D_k(S).
$$
右式说明仍是 (JP8) 中同一批频率，所考察的最高系数变为 $C_\eta(\eta_1^H-9^H)^k$。再用 §2.2 的 $C_\infty$。最后在两轴按步长 $h=\lfloor n/(100Bk)\rfloor$，将上面两个差分中的 $S_i/\eta_i$ 换成其 $h$ 次幂。所取最高系数乘 $h^{a+b}$，由二项式最高项即得。所需步长之和至多 $2Bkh$，另加 $100B^8k+Hk<n/16$，故可在盒中心读值。用算子一范数有
$$
 |C_\eta|\le16n^2 e^{-c}
                \left(\frac{9^H+1}{9^H-1}\right)^k
                (2/h)^{t_\eta-1}
       \le 16 n^2\exp\big(-c+k/(10H)-(t_\eta-1)l/2\big).         \tag{JP11}
$$
末步用 $h/2\ge\sqrt n$。在全部共轭形式中 $w$ 不变，可分别选不同滤子。故对非零 $C_\eta$ 使用积公式，将 (JP10)–(JP11) 按嵌入平均，利用 (JP3)–(JP4)，得
$$
           c+(t_\eta-1)l/2
             \le k g_\eta+(Kt)_\eta+\ln16+2l+k/(10H).
$$
$l\le k/(1000H)$ 即得 (JP7)。这里用长差分的下界，未将不同素数处所选的 $C_p$ 拼成一条有理整数式。

## 4. 与素数和匹配的充分条件（P-NTAIL-601 · PROVED）

用 (JP6)，给任意奇阶轨道族 $\mathcal S$，仅要求每个 $O\in\mathcal S$ 满足 $g_O\le\beta$。对各个 $d\le J$ 的 $O\in\mathcal S$，要求下列两个条件中有一个成立（可随 $O$ 不同），
$$
 \boxed{\qquad
       l\ge 10^4 H^2 L^3/d
    \quad\text{或}\quad
       l\ge10^6 H\big(L^2+\Gamma_{\beta+3/H}(O)\big).
       \qquad}                                                     \tag{JP12}
$$
则存在同一个非零 $F\in I^k$，分轴次数 $<n$，$\ln\|F\|_1\le k(\beta+5/H)$，在 $\mathcal S$ 上处处非零。全取 $g_O\le\beta$ 的奇阶轨道，第一条只需 $l\ge10^4H^2L^3$。只对 $d\ge H$ 的轨道则 $l\ge10^4H L^3$ 即够。结合 (JP2)，在分离误差 $5/H$ 下，$d>1$ 且 $g_O=\beta$ 时必有
$$
                  \ln(20n)\ge (H/10)\Gamma_{\beta+5/H}(O).
$$
必要与充分之间保留阈值差和 $L^2$ 项，未作无误差等价。

### 4.1 一步与两步

若某个所需的 $y_\theta\in V_\mathbb C$，则 $d\le J$，取 (JP7) 的表。令
$$
        x_\eta=t_\eta l/k,\qquad
        b_\eta=(g_\eta-\beta-3/H)_+ .
$$
由 (JP3) 得 $\|b\|_*\le\max_{z\ge0}(16L\sqrt z-3z/H)\le22H L^2$。在全部下标上 $x\le2b+2Kx/l$，包括 $x_\eta=0$ 的下标。因此由 (JP5)、$l\ge48 L$，
$$
             \|x\|_*\le88 H L^2,\qquad
   \frac{(Kt)_\theta}{k}=\frac{(Kx)_\theta}l
                              \le\frac{1056 H L^3}{d l}.         \tag{JP13}
$$
若 (JP12) 第一条成立则小于 $1/H$，与 (JP7) 冲突。

第二条用次可加性多走一步，
$$
 \frac{(Kx)_\theta}l
          \le\frac{2(Kb)_\theta}l
                  +\frac{25344 H L^4}{d l^2}.
$$
在 (JP4) 中，向上一次素数 $p>2,\ p\nmid d$ 给至多 $2\Gamma_{\beta+3/H}(O)$。其余合计至多 $1000L^2$，可逐项检查。等阶和低阶分别至多 $2\ln10\ln d$ 与 $\ln10\ln d$。向上 $p=2$ 或 $p\mid d$ 时，每个 $p$ 的幂次层数至多 $L/\ln p$，$p$ 个数至多 $1+\ln d/\ln2$，用 $b_\eta\le\ln10$。余下 $a\ge2$ 用 (JP3) 及
$$
 \sum_{p\le J}\sum_{a\ge2}(\ln p)p^{-a/2}
           \le 4\sum_{p\le J}\frac{\ln p}p\le8\ln J
$$
给至多 $256L^2$。因此 (JP12) 的第二条同样给 $(Kt)_\theta/k<1/H$，矛盾。此处只有最初的 $\theta$ 被要求为奇阶，其余频率即使是偶数阶也计入了两步上界。

### 4.2 选择一条式子

按 [P597 §5.2](HIGH_JET_LIFT.md) 在短基上同时避开全部奇阶非公共点。只用 $n^2>2B^2$、$c=k(\beta+4/H)$ 及 $\ln(16n^{45})\le k/H$，现均成立。因此得到所述 $F$。在 (JP12) 中 (JP1) 实际只需计算 $dp\le J$ 的项，因 (JP3) 在 $J$ 已小于 $3/H$。

## 5. 自检

本目录 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/jet_propagation.py`，SymPy 1.14.0。用 $6,9,10,12,15,18,20$ 次网格逐点比较，636708 个单位分离、49750 个同层、各 6415 个高层和低层。282 个单轴满阶方向核对 (JP3) 中的阶、周期因子和短关系界（含偶数阶）。42 个子轨道实例直接在父轨道的幂基约化 $\Phi_{dp}^t$ 后检查内容恰为 $p^t$。306 个滤子和长差分、7132 个权重行以及 2420 个重叠计费样例。带对数的权重行使用浮点诊断，证明为上文解析不等式。

(JP2) 与 (JP12) 中花费的是相关素数的最大子轨道而非平均。父阶 1 处只可能与 $q=8$ 重叠的素数 2 已排除。关于实际尾部仍须控制同一 $p$ 处**很多**方向的总量。特别是只知道某一个方向能被低次式分离，没有给出全部方向的共同非零真值。只做真实幂点算术，没有用任何先前 targets，未裁剪零目标的线，也没有从投影推出完整余类的解数。
