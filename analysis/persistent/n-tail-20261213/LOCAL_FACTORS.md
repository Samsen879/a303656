# 将整关系写成短位移的乘积之和

目标是同时消去大批准确方向，避免 [COMMUTING](COMMUTING.md) 中整条支撑的平移代价。本篇给整环中的分解。各步位移短，乘积在周期环上相加后支撑可指定为原来的支撑。未把整张周期表换成小窗口内的一系列等式。只读研究给出逐频选择、换一支的关系及取整思路。以下用二项式的准确阶去掉指数分母，并用可调的移位上限及至多 $(m+1)d^2$ 条路径结点控制实处成本。

## 1. 结论和单步因子

取 $d=3^a5^b>1$，$a,b\ge0$，$n=d^2$。记
$$
 R=\mathbb Z[(\mathbb Z/d)^2]=\mathbb Z[X,Y]/(X^d-1,Y^d-1),
 \quad T^v=X^{v_1}Y^{v_2},\qquad \zeta=e^{2\pi\mathrm i/d}.
$$
$\widehat H(\xi)=H(\zeta^{\xi_1},\zeta^{\xi_2})$。$H$ 的无穷范数取 $n$ 个整数系数的最大绝对值。点和指数都可取整数代表元。向量 $s$ 称为原始若 $(s_1,s_2,d)=1$，其本原点集 $\Gamma_s=\{u s:u\in(\mathbb Z/d)^\times\}$。给 $m\ge1$ 个原始向量组成的集合 $S$，不同向量不差一个单位倍数。各 $\Gamma_s$ 不交，置 $\Theta=\bigcup_s\Gamma_s$。
$$
 \Lambda_s=\{v\in\mathbb Z^2:v\cdot s\equiv0\bmod d\},
 \qquad \lambda_s=\min_{0\ne v\in\Lambda_s}|v|_2,\qquad
 L\ \ge\ \max_s 32d/\lambda_s .                                  \tag{LF1}
$$
以下可取 $L$ 为实数。不要求 $L<d$，当短方向已筛去时才有较好的位移上限。

两种模式任选。

* 一般模式取 $\Omega$ 为全部原始向量，$c=\mathrm{rad}(d)$。对每个 $\ell\mid d$ 素数使用一个额外因子
$$
 J_\ell=\Phi_\ell(X^{d/\ell})\Phi_\ell(Y^{d/\ell}),\qquad h_\ell=\ell^2 .
$$
* 若各 $s$ 两坐标均为单位，可取 $\Omega$ 为两坐标均为单位的向量，$c=1$。每个 $\ell$ 用两个额外因子
$$
 J_{\ell,X}=\Phi_\ell(X^{d/\ell}),\qquad J_{\ell,Y}=\Phi_\ell(Y^{d/\ell}),
 \qquad h_{\ell,X}=h_{\ell,Y}=\ell .
$$
统一记额外因子为 $J_i$，个数至多 4，不要求它们位移 $\le L$。

每条方向 $s$ 分别容许以下单步因子，均在 $\Gamma_s$ 消失。
$$
 \begin{array}{ll}
 1-T^v,& v\in\Lambda_s,\quad0<|v|_2\le L,\\
 \Phi_\ell(T^u),& \ell\in\{3,5\},\quad\ell\mid d,\quad
          u\cdot s\equiv d/\ell\bmod d,\quad(\ell-1)|u|_2\le L.
 \end{array}                                                       \tag{LF2}
$$
取每个 $s$ 正好一个，卷积成积 $P_j$。在 $R$ 中全部乘积按周期折回，允许不同的选择给同一个元素。

**P-NTAIL-819 · PROVED。** 有只依赖 $S,d,L$ 的至多 $(m+1)n$ 个这样的积组成的表，满足对任意 $H\in R$，
$$
 \begin{split}
 \widehat H|_\Theta=0\quad\Longleftrightarrow\quad
       ncH&=\sum_j P_j B_j+\sum_i J_i C_i,\qquad B_j,C_i\in R,\\
 \max(\|B_j\|_\infty,\|C_i\|_\infty)
   &\le n c\exp\!\big(18(d/L)^2\big)\|H\|_\infty
                        +3(m+1)n^2 .                              \tag{LF3}
 \end{split}
$$
右侧要求存在满足第二行的整系数解。若 $\widehat H$ 在 $\Omega$ 外为零可取所有 $C_i=0$。若 $\Omega=\Theta$ 不用任何 $P_j$。例如 $\lambda_s\ge32d^{1/4}$ 时可以取 $L=d^{3/4}$，除去输入大小和多项式因子后实提升只需 $e^{18\sqrt d}$。若 $L=d/(\ln d)^\epsilon$，$0<\epsilon\le1/2$，且 (LF1) 满足，则总成本仅为 $d$ 的显式次幂。

## 2. 在一条剩余频率上取整数逆（P-NTAIL-816 · PROVED）

核 $\Lambda_s$ 指数为 $d$。它有整基 $v_1,v_2$ 满足
$$
 |v_1|_2=\lambda_s,\qquad |v_1|_2|v_2|_2\le2d,\qquad
                 \max|v_i|_2\le2d/\lambda_s .
$$
确实取最短向量，它在格的任一基中两坐标互素，故可续为基。基的存在和行列式为指数可由先取横轴最短正步长，再取纵坐标最小正的格向量逐项相减得到。第二个基向量沿第一个调整投影至多半长，则垂直分量为 $d/\lambda_s$，本身长至少 $\lambda_s$，给 $\lambda_s^2\le2d/\sqrt 3$，得上界。

固定 $\xi\in\Omega\setminus\Theta$。置 $q_s=d/(d,\det(s,\xi))$。$\Lambda_s$ 在字符 $\xi$ 上的像的阶正好是 $q_s$。因 $s$ 原始，模 $d$ 可续成行列式 1 的基，核逐项是 $(-s_2,s_1)$ 的标量倍数。$q_s>1$，否则原始的 $\xi$ 是 $s$ 的单位倍数。对每个 $s$ 取
$$
 v=v_1+jv_2,\qquad j\in\{0,1,2\}
$$
使 $\zeta^{v\cdot\xi}$ 阶为 $q_s$。每个 $\ell\mid q_s$ 上把两相位用一个 $q_s$ 次本原根表示，至少一个指数是模 $\ell$ 单位，故至多排除一个 $j$。两素数共至多排除两个，且所取位移 $\le6d/\lambda_s$。用这些二项式得到 $P^{(0)}$。同一乘积在 $\xi$ 的整个本原轨道上可用。

关键的迹整除为
$$
   \boxed{\quad
   \sum_{u\in(\mathbb Z/d)^\times}
       \frac{c\,A(\zeta^u)}{\widehat {P^{(0)}}(u\xi)}\in\mathbb Z
                      \qquad(A\in\mathbb Z[Z]).\quad}               \tag{LF4}
$$

### 2.1 按准确阶计数

令 $\ell^\alpha\Vert d$。当 $q_s=\ell^k$，所有其它素数幂上的方向须与 $\xi$ 一致。在模 $\ell^\alpha$ 上换基使 $\xi=(1,0)$，若 $k<\alpha$，方向唯一写成 $(1,r)$，$r$ 赋值为 $\alpha-k$，至多 $\varphi(\ell^k)$ 个。若 $k=\alpha$，可唯一写成 $(r,1)$，一般有至多 $\ell^\alpha$ 个，不能擅换成 $\varphi(\ell^\alpha)$。单位模式在原坐标中把两个方向第一项都归一，第二项要为单位且与 $\xi$ 对应的第二项模 $\ell$ 不同，故至多 $(\ell-2)\ell^{\alpha-1}$ 个。不同方向逐个素数幂确定后由 CRT 确定。因而
$$
 \sum_{s:q_s=\ell^k,\ k\ge1}\frac1{\varphi(q_s)}
    \le\begin{cases}
      \alpha+1/(\ell-1)&\text{一般模式},\\
      \alpha-1/(\ell-1)&\text{单位模式}.
    \end{cases}                                                    \tag{LF5}
$$

### 2.2 清分母时带上一份导数

以下的整除只在 $\mathbb Z[\zeta]$ 中用单位相伴，不需要唯一分解。阶 $q$ 有两个素因子时 $1-\omega$ 为单位（$\omega$ 阶 $q$）。用 $1-\omega$ 整除 $1-\omega^{q/\ell}$，而后者整除 $\ell$，两种不同 $\ell$ 同用即可。阶 $\ell^k$ 时，固定 $\pi=1-\zeta^{d/\ell^\alpha}$。此 $1-\omega$ 与 $\pi^{\ell^{\alpha-k}}$ 相伴。因为同阶根的差 $1-\omega$ 互相整除；把 $1-Z^{\ell^{\alpha-k}}$ 按各单位根分解后代入 $\zeta^{d/\ell^\alpha}$，所得各因子差一个单位都是最高阶相伴元。再由 $\Phi_{\ell^\alpha}(1)=\ell$ 知 $\ell$ 与 $\pi^{\varphi(\ell^\alpha)}$ 相伴。

由 $Z^d-1$ 按根的阶分解并反演，
$$
 \Phi'_d(\zeta)=d\zeta^{-1}
     \prod_{e\mid\mathrm{rad}(d),\ e>1}
                   (\zeta^{d/e}-1)^{(-1)^{\#\{\ell:\ell\mid e\}}}.
$$
将 $\pi$ 指数除以 $\varphi(\ell^\alpha)$ 后，导数给 $\alpha-1/(\ell-1)$。由 (LF5) 及 $2/(\ell-1)\le1$，
$$
                    c\Phi'_d(\zeta)/\widehat{P^{(0)}}(\xi)
                             \ \in\ \mathbb Z[\zeta].
$$
乘 $A(\zeta)$ 并取整式代表元，模首一 $\Phi_d$ 化到次数 $<\varphi(d)$，记结果为 $B$。各本原根是共轭（[SHIFT_SPACE §2.1](SHIFT_SPACE.md) 中的不可约性证明），故 (LF4) 就是 $\sum_{u} B(\zeta^u)/\Phi'_d(\zeta^u)$。按 Lagrange 插值这正是 $B$ 的 $\varphi(d)-1$ 次系数。一般模式少付 $c$ 对这一算法确会出错，例如 $d=3,\xi=(0,1),S=\{(1,0),(1,1),(1,2)\}$。若三次相位都取 $\zeta$，$A=Z$ 时和为 $-1/3$，直接由 $\zeta^2+\zeta+1=0$ 得出。

## 3. 同一位置的实控制（P-NTAIL-817 · PROVED）

对 $\xi\in\Omega\setminus\Theta$，令 $\Delta_s$ 为 $\xi$ 到 $\Gamma_s$ 在边长 $d$ 的平坦环面上的 Euclidean 距离。每条方向可选 (LF2) 的一因子 $F$ 满足
$$
               |\widehat F(\xi)|\ge\min(1,L\Delta_s/(2d)).        \tag{LF6}
$$
用 §2 的基，$k_i=\lfloor L/|v_i|_2\rfloor\ge16$。记 $\epsilon_i$ 为 $v_i\cdot\xi/d$ 到最近整数的距离。用 $v=j v_i,\ 1\le j\le k_i$，二项式最大模至少 $\min(1,4k_i\epsilon_i)$。若 $k_i\epsilon_i<1/6$，用 $j=k_i$ 和正弦的弦下界，否则选最小使 $j\epsilon_i\ge1/6$ 的 $j$，这时 $j\epsilon_i\le2/3$。

若已有模至少 1 的因子即结束。否则 $\epsilon_i<1/(4 k_i)\le1/64$。将两个相位同时替换为最近整数，解回 $\xi'$，因基矩阵的行列式绝对值为 $d$，得整点。两基相位均为整数等于说 $\xi'$ 是 $s$ 的标量倍数，且
$$
         |\xi-\xi'|_2\le |v_2|_2\epsilon_1+|v_1|_2\epsilon_2
                          \le (8d/L)\max_i k_i\epsilon_i .
$$
$\xi'$ 原始时这就给出 (LF6)。若不原始，取 $\ell\mid d$ 同时整除其两坐标。解 $u\cdot s\equiv d/\ell$，并模格改取两基系数都在 $[-1/2,1/2]$ 的代表。此时 $(\ell-1)|u|_2\le8d/\lambda_s$，$u\cdot\xi'/d$ 为整数（$\xi'$ 对应的标量被 $\ell$ 整除），$|u\cdot(\xi-\xi')/d|\le1/64$。因此 $\Phi_\ell$ 五项以内各项的实部至少 $1/2$，模大于 1。这里需要真本原点的距离，直接把所有线上的零点都算入会丢掉下一步的计数。

每个 $\Gamma_s$ 贡献不同的最近点，故 $\Delta_s\le R,\ R\ge1$ 的个数至多 $(2R+1)^2\le9R^2$。从小到大第 $j$ 项至少 $\sqrt j/3$。将各因子乘起来得到一个 $P^{(*)}$，使
$$
             |\widehat {P^{(*)}}(\xi)|\ge\exp(-18(d/L)^2).         \tag{LF7}
$$
事实上取 $Y=(6d/L)^2$，损失至多 $\tfrac12\sum_{j\le Y}\ln(Y/j)\le Y/2$，由在 $(0,Y]$ 上积分。对 $-\xi$ 可用同一选择。

## 4. 用少量路径取整（P-NTAIL-818 · PROVED）

下面用一个一般的整数卷积事实。有限群仍取 $(\mathbb Z/d)^2$。设每个结点 $j$ 标记为 $m$ 元组 $F_{j,1},\dots,F_{j,m}\in R$，单因子一范数至多 $b$。许用结点数为 $N$，每个 $P_j$ 为对应乘积。设 $B^{(0)}$ 为 $N$ 个整数卷积元，$B^{(*)}$ 为实系数，满足
$$
                \sum P_j B_j^{(0)}=\sum P_j B_j^{(*)}.
$$
在每个频率上两解的 Fourier 数据要么相同，要么分别只在一个结点上有值，且能以逐次只换一个因子的路径连接两结点，路径上积在该频率处都非零。则有同一方程的整数解 $B$ 满足
$$
               \max_j\|B_j-B^{(*)}_j\|_\infty\le b nN/2 .          \tag{LF8}
$$

对相邻两结点 $j,k$，若只在位置 $r$ 改换，取向量
$F_{k,r}e_j-F_{j,r}e_k$ 及其全部平移。这些实整向量都在方程核内。其复张成在 Fourier 表示下允许逐频单独取值。事实上以 $1/n$ 乘各字符的共轭相位加权平移即投影到单频，由两个有限几何和直接验得。在路径的一个频率处，若两端乘积非零，此向量乘适当标量就是
$e_j/\widehat P_j-e_k/\widehat P_k$。逐边相加得两解之差在这些向量的复张成内。取实部，亦在实张成内。选出至多 $nN$ 条原向量的基，将 $B^{(*)}-B^{(0)}$ 在此基上的系数就近取整，加回 $B^{(0)}$。每个原向量的每一系数模至多 $b$，故得 (LF8)。不要求这些向量生成全部整数核。

## 5. 合并及算术解释（P-NTAIL-819 续）

在 Fourier 侧 $J_i/h_i$ 是相应坏频率集的指示函数，全部坏集的并为 $\Omega^c$。任意固定这些因子的次序，置
$$
            C_i=(nc/h_i) H\prod_{l<i}(1-J_l/h_l).
$$
它们全是整的，因 $\prod h_i=\mathrm{rad}(d)^2\mid n$。每个频率只取第一个适用的 $i$。直接用一范数，$\|1-J_l/h_l\|_1=2-2/h_l$。一般模式至多一个先行因子，故乘积不超过 $h_i$。单位模式按 $3,3,5,5$ 的顺序（缺者略过），最后一个之前至多 $(4/3)^2(8/5)<5$，对其它三个位置亦有 $\prod_{l<i}(2-2/h_l)\le h_i$。于是 $\|C_i\|_\infty\le nc\|H\|_\infty$。后面若用到 (LF3)，单位模式取此顺序。

剩下的目标在 $\Omega\setminus\Theta$ 是 $nc\widehat H$，在其它频率为 0。给每个本原轨道选 §2 的一个共同结点，令 $B^{(0)}$ 在频率 $\xi$ 处只在此结点有 Fourier 值 $nc\widehat H(\xi)/\widehat {P^{(0)}}(\xi)$。其它频率全置零。逆 Fourier 在坐标 $v$ 的公式为
$$
             B_v=\frac1n\sum_\xi\widehat B(\xi)\zeta^{-v\cdot\xi}.
$$
逐轨道用 (LF4)，取 $A(Z)=\sum_w H_w Z^{(w-v)\cdot\xi\bmod d}$，得整数解。

同样按 §3 的选择改为实解 $B^{(*)}$。对每对 $\pm\xi$ 给两份专用的相同实结点，两处频率都将解平分在这两个结点，各为 $nc\widehat H/(2\widehat {P^{(*)}})$，其它结点置零。这样逆变换确为实数。由 $|\widehat H|\le n\|H\|_\infty$ 及 (LF7)，每份逆变换的系数模至多 $nc\exp(18(d/L)^2)\|H\|_\infty$。

在每个轨道取一个整数结点，每对 $\pm\xi$ 从此结点到两份实结点分别逐因子改换，路径上所有积在当前频率都非零。允许一步换成相同因子，因此即使有重复的元组，包括中间结点在内共需至多 $(m+1)n$ 个结点。对每对频率，从同一起点到两个末端各取半份 §4 的差向量，在原证明的实张成内相加，最后仍只需一次取基。因 $b\le5$，加上舍入即证 (LF3)。反向由 (LF2) 及 $J_i$ 都消去 $\Theta$ 立即得到。

若 $\Omega^c$ 上输入为零，选取的全部 $C_i$ 已为零。对任一 (LF2) 积以及 $J_i$，若真惰性素数 $p$ 有 $D_p=[h_p,g_p]=d$ 且方向在 $S$ 中，则代入 $(9,25)$ 得 0 模 $p$。事实上按 P561 选生成元，两个指数是某个 $s$ 的单位倍数。周期折回在模 $p$ 的求值不变。即使 $c=1$、$L\ll d$，(LF3) 的 $B_j$ 仍可占满整个周期。不能将每个未折回的乘积直接在整数 $(9,25)$ 上求值后合并，也没有证明存在短支撑且 $H(9,25)\ne0$ 的输入。所有等式不随四个 parity、当前或此前全部固定 targets 变化。没有用投影条件代替完整阶，未限制零目标的整线。

## 6. 有限核验

本目录运行 `python3 -I -B -S code/local_factors.py`。用 $d=3,5,9,15,25,27,45,75,81,125$，两种模式逐本原轨道留出一条线，$S$ 取其余合格线的全表和隔一取一表。在 $1-\omega$ 处用 $(\sum_{j=0}^{q-2}(q-1-j)\omega^j)/q$ 逐项求逆，以 Ramanujan 和计算每个迹。1676 组、128220 个迹全部过 (LF4)，不乘 $c$ 时有 37221 个非整数，最高层超过 $\varphi$ 的计数有 784 处。至 $d=45$ 另核 7438 个额外因子投影、530 个轨道逆卷积。至 $d=15$ 做 592 次换因子的整环零式检验。未用浮点求大维实基。

对 $d=3^{10},5^8,3^6 5^4,3^7 5^4$ 取固定种子斜率，并在一个本原点或一小素数倍点旁作整数微扰。按 (LF1) 向上选 $L$，用平方比较和整数相位核实 (LF6) 的充分不等式。541 次由二项式直接足够，1419 次由最近本原距离，2223 次须按非原始的最近格点另换因子，其中三类合计有 4166 次 $L<d$。实数常数由 §3 的弦和积分证明，未按这些实验外推。
