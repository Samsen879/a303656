# 小 top 前缀的矩形二阶矩与同一次类型选择

## 1. 两个任意宽度的矩形（P-GRH-93 续，PROVED）

沿用 [SELECTOR §§1–2](SELECTOR.md) 和 [TOPPAIR §§3–4](TOPPAIR.md) 中原 schedule C 的同一历史、固定 parity 与预选目标。给定一批份额为 1 的标签，只看本批被分到的实际并集。在 [TOPPAIR (779)](TOPPAIR.md) 取空森林。下面估计整批的范数，不把 (780) 当作个别指定见证的乘积上界。没有 GRH 调用。

在 $p\equiv3\bmod4,\ p>5$ 为素数时，$h,g$ 分别为 9、25 的阶，$D=[h,g], n=(h,g), k=D/n$，方括号记 lcm。$q=P^+(D),\ Q=q^{v_q(D)},\ r=D/Q$。在同一 $q$ 的两个位置 $p,t$ 上分别去掉 $h,g$ 的全部 $q$ 因子，再对应取 gcd 得 $u,v$。允许 $p=t$。对 $p$ 令
$$
 H=h/u,\qquad G=g/v,\qquad
 \rho_{p,t}=\begin{cases}1/4&p=t,\ h=g,\\1/2&\text{其余}.\end{cases}
$$
当 $p=t,\ h=g$ 时 $u=v$ 且 $H=G$。即使一端满足 $h=g$，异对也可能有 $u\ne v$。在 (312) 中取
$$
 \boxed{\quad
   B_{p,t}^{\rm rect}=\rho_{p,t}\frac{D}{n}+\frac{uvE_p^+}{n^2},
   \qquad
   m_p^*=\min(E_p^+/n,\gamma_p),
   \quad
   \gamma_p=\begin{cases}
       \Gamma_p & D>300001,\\
       D/\max(h,g)&D\le300001 .
    \end{cases}
 \quad}                                                            \tag{5400}
$$
$E_p^+$ 同 (312)，$\Gamma_p$ 用 [UNIFORM (173)](UNIFORM.md)。用 $B_{p,t}^{\rm rect},B_{t,p}^{\rm rect}$ 代 (312) 的 $B_p,B_t$。只在常频率项取 $m_p^*,m_t^*$，Jacobi 系数中的减项不变。

确实，按 $u,v$ 在 $h\times g$ 周期内分格，对固定非零目标记命中数为 $E$、各格命中数为 $N_i$。在同一格的有序异点给出 $X'/X,Y'/Y$，两比值各在大小 $H,G$ 的两个平方子群中，且与 1 两两不同。[SIGNENERGY (792)](SIGNENERGY.md) 的计数只使用这两个子群、交群、固定的二次特征与一次方程组，不用 $u,v$ 来自同一模数的条件。因此
$$
       \sum_i N_i^2\le E+\rho_{p,t}HG,\qquad
       \frac{uv}{n^2}\sum_i N_i^2\le B_{p,t}^{\rm rect}.              \tag{5401}
$$
第二式用 $hg=Dn$。矩形投影的内积由 Cauchy 控制。$m_p^*$ 合法是因为 $W_p(1)=(E/n)^2$，且 $E\le\min(h,g)$。逐颗可同时取这些界。

## 2. 用单端一次价和对角价截断（P-GRH-93 续，PROVED）

写 $\mu_{p,i}$ 为在当前块上的完整命中比例，随先前状态而变，$i=0$ 为活跃的零型，$i=1$ 为非零型。置
$$
 L_{p,i}=\frac{\kappa_q I(r_p)}{D_p}
              \begin{cases}1&i=0,\\m_p^*&i=1.\end{cases}
$$
一次价是 $\kappa_q\mathbf E\mu_{p,i}$ 的上界，由 D-CRIT (4) 还原低位 Haar 即得。又 $\mu_{p,i}\le1/Q_p$，因含整个 $Q_p$ 的那一轴在另一轴固定后至多有一个当前数字满足命中。设 $A_{pt}(i,j)$ 是 (5400)、(312) 的整张表，已乘 $\kappa_q I([r_p,r_t])/(D_pD_t)$，零零异对再乘 (780) 的两个因子，权均为 1。取
$$
 \begin{split}
   d_{p,i}&=\min\{A_{pp}(i,i),L_{p,i}/Q_p\},\\
   U_{pt}(i,j)&=\min\{A_{pt}(i,j),L_{p,i}/Q_t,L_{t,j}/Q_p,
                                  \sqrt{d_{p,i}d_{t,j}}\},\quad p\ne t .
 \end{split}                                                       \tag{5402}
$$
(779) 中的对角为完整命中比例的平方。异对的非负表达式为
$(\mu_{p,i}-\mu_{pt})(\mu_{t,j}-\mu_{pt})$，其中 $\mu_{pt}$ 是交集比例。它被完整命中比例之积所控制。故除 (780) 外还可在**同一扭曲测度**上按一次价和 Cauchy 估计，用 (5402) 截断。其余异对按 (312) 估计也在此积之前只舍掉交集。真实面板没有的标签可补任意一型，因为对角和表项非负。最后在整轮的和式上求上界，不能对实际指派的各对强加 (780)。

## 3. 转移线性项（P-GRH-93 续，PROVED）

每个位置 $i$ 可取 $x_i=0,1$。$x_i=0$ 首选活跃零型，若不活跃则也用非零型。$x_i=1$ 总为非零型。活跃按 $ (3^{c_1}5^{c_2})^{D_i}=-1\bmod p_i$ 取，$C_i=M_i/D_i$ 奇，且 $D_i$ 为生成的平方子群阶。对角和有序异对按 (5402) 组成二次式。每个 $i>j$ 记矩阵为
$\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$，行对应 $i$。写
$$
 Q(x)=Q(0)+\sum_i l_ix_i+2\sum_{i>j}J_{ij}x_ix_j,\qquad
 J_{ij}=a+d-b-c.                                                   \tag{5403}
$$
这里 $l_i$ 除对角之差外，每个 $i>j$ 分别给 $l_i,l_j$ 加 $2(c-a),2(b-a)$。从
$$
        B=Q(0),\qquad h_i=l_i+\sum_{j\ne i}[J_{ij}]_+
$$
出发，按 $i$ 从小到大且同一 $i$ 内 $j$ 从小到大再走一遍。前式对称延拓 $J$。下述更新每条边至多一次。

* $J_{ij}>0$，必要时在此边内交换 $i,j$ 使 $h_i\ge h_j$。取 $v=[\min(J_{ij},h_i,-h_j)]_+$。将 $h_i$ 减 $v$，$h_j$ 加 $v$。
* $J_{ij}<0$，取 $v=[\min(-2J_{ij},h_i,h_j)]_+$。$B$ 加 $v$，$h_i,h_j$ 各减 $v$。

结论为
$$
 \boxed{\quad
 \max_x Q(x)\le \min\left(Q_{\rm row},B+\sum_i[h_i]_+\right),
 \qquad
 B+\sum_i[h_i]_+=Q_{\rm ref}-\sum_{\rm updates}v .
 \quad}                                                            \tag{5404}
$$
右边 $Q_{\rm row},Q_{\rm ref}$ 用 (314) 的同表值。证明逐条验四个顶点。正边的支付为 $(J-v)x_i+(J+v)x_j\ge2Jx_ix_j$。负边为 $v(1-x_i-x_j)\ge 2Jx_ix_j$。未处理的正边用 $v=0$，负边以零控制。线性式的最大值随每次更新恰降 $v$，由所选 $v$ 不跨越两端的零点可见，负边还需算上常数的增加。行上界直接由每个顶点选一行得到。

## 4. 有理实现（P-GRH-84 续，FINITE COMPUTATION）

[程序](code/toptilt.cpp) 复用 [SELECTOR §3.1](SELECTOR.md) 的 $S=2^{61},N=3^{10}2^{84}$，所有表值用 $N$ 作分母。低位和当前方向核到素数幂不大于 4096，(780) 只用当前重合度下界。记 $Z=\lceil S/D\rceil$，$B$ 是原程序中 $\lceil S E^+/(Dn)\rceil$，$E^+$ 取该处稍放大的整数。把 $B$ 与 $\lceil\gamma_p Z\rceil$ 取小得到 $B^*$。矩形根号因子改为
$$
     \left\lceil\sqrt{\left\lceil \rho_{p,t} Z^2D/n\right\rceil
                        +uv\left\lceil Z^2 E^+/n^2\right\rceil}\right\rceil.
                                                                    \tag{5405}
$$
(5402) 的一次价分子用 $4^{b}3^{10-b}2^{23}$ 乘 $Z,B^*$，其中 $b=1+\omega(r_p)$。作除法向上取整，对角平方根也分别向上取整后再乘。程序对角处的两项异型未用。编号按每一轮素数递增，输出每列依次为全非零、首选、行界、初始线性界、最后线性界、两界取小、正边改进次数、负边改进次数和最后正斜率数。

$D<2^{40},\ D/\max(h,g)\le\sqrt{k}$，故 (173) 二分时 $s\le16\sqrt k\le2^{24}$，$s^3D\le 2^{112}$。两维乘法沿用 SELECTOR 的整数检查，$uv<2^{80}$。一次价分子经检查 $<2^{88}$，截断用的幂次至多 27，幂表每步只在当前值 $<2^{41}$ 时再乘 $q\le31$。截断后的对角与异对各小于 $2^{88}$。每轮 $n_q\le26000$，(5403)–(5404) 及中间量绝对值小于 $32n_q^2\,2^{88}<2^{127}$，这里每个异对每端线性初值至多 $4\cdot2^{88}$，移动量至多同样大。程序另核 $B+\sum[h_i]_+$ 恰等于更新前的上界减去移动总量。

### 4.1 抽查与重放

完整输入取自 [FRONT §4](FRONT.md) 的两份相同抽取之一，$10^7<p\le2^{41},\ q\le31$，共 64785 颗的惰性、最大素因子和两轴阶在该处均按 fibrekit 复算过。先按 FRONT 从 0 至 1023 块生成 .work/selplus_1024_3_13.rows.csv，SHA-256 必为 db1c52ec22bbe1ad146af1bf43cec75a72767ff8a9ffa4634a36650b9530fbd5。同一份 2469311 字节的 [标签表](code/receipts/toptilt.rows.csv) 已随本篇保存，和 3–13、17–31 两份完整抽取逐字节一致。常规重放直接读此表，样本核验在 .work 内新编译。复查上游时先按 FRONT 生成两份再用 cmp 比较。在本目录用

~~~sh
export TMPDIR="$PWD/.work"
set -euo pipefail
bash code/toptilt.sh 3 19 | cmp - code/receipts/toptilt_3_19.csv
python3 -I -B -S code/toptilt.py sample
~~~

[独立核验](code/toptilt.py) 按每个 $q$ 取八个分位点、两个最大 $k$、一个最小 $D$ 及一颗 $h=g$（存在时），去重后 105 颗重新核阶。含一颗 $D\le300001$，一颗收紧了 $B$。逐项核 646 个整数表，其中 290 个异对至少有一端满足 $h=g$。计算原矩形上界及新表，并检查每个表值单调。按全选首项和逐个变更直接重建线性系数。四类合计枚举 30760 次选取，每次都核 (5403) 被 (5404) 的最终仿射函数控制。样本和第一批 3–19 的全表均重放通过。

### 4.2 完整十轮

接着 §4.1，在同一目录执行

~~~sh
export TMPDIR="$PWD/.work"
set -euo pipefail
bash code/toptilt.sh 23 29 | cmp - code/receipts/toptilt_23_29.csv
bash code/toptilt.sh 31 31 | cmp - code/receipts/toptilt_31_31.csv
python3 -I -B -S code/toptilt.py | cmp - code/receipts/toptilt.txt
~~~

[3–19](code/receipts/toptilt_3_19.csv)、[23–29](code/receipts/toptilt_23_29.csv)、[31](code/receipts/toptilt_31_31.csv) 三份完整表各生成两次，内容逐字相同。共 64785 颗、542342839 个同轮无序异对、15729 个低位未判同向到最后一层的异对。程序按 §3 顺序走两遍，最大轮 25186 颗。每一轮旧表的计数包含对角，新表只在异对循环中计数，核对时减本轮颗数；不确定数在对角不增加。[合计](code/receipts/toptilt.txt) 按 parity 逐轮取 (5404)，表内平方费用以 $10^{-18}$ 为单位向上，节省用准确分数之差向下。

|parity|旧值|初始线性|最后取小|正边更新数|负边更新数|节省下界|
|---|---:|---:|---:|---:|---:|---:|
|00|5684897283382|4817047444722|4817047444722|0|0|867849838660|
|01|12098966592766|11322301926089|11320573102134|95622|771|778393490631|
|10|41194312904424|40655425313658|40584876673097|2871480|43746|609436231327|
|11|36735272221380|36172944495011|36118071874086|2029686|31733|617200347293|

这里只替换了 (3678) 中 P 的前两片，其他 P 行仍用 (2550) 对应的真实 top 支撑。放进 16 片全质量合计时，用准确分子作整行替换后重算开根，见 [SHAREDNORM (5619)](SHAREDNORM.md)。
