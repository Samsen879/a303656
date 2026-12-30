# 同一历史上桥段费用的矩阵上界

## 1. 有理输入（P-GRH-93 续，PROVED）

本篇不加 GRH。基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。取 [REPORT §3.1.3](REPORT.md) 的桥段余表 $\mathcal A=\mathcal B\setminus E_0$ 或其任一子表，固定 parity $c=(c_1,c_2)$。同一新旧全体历史，同一个有限面板，原 schedule C，目标逐颗只指定一次。原 $G_0$ 限制两端在本表，记单个有序项为 $K_{pp'}$，异轮取零。以下有限优化只有真素数、固定底数的幂、整除和有理系数，没有目标或历史变量。

每颗列两格 $i=(p,s)$，$s=0$ 表示零目标，$s=1$ 表示任一非零目标。若
$(3^{c_1}5^{c_2})^{(p-1)/2}\ne-1\bmod p$，
零格不活跃，所有含它的费用均置零，因为 $-1$ 是非平方且 $9,25$ 都是平方。沿用 $M,h,g,D,k,q,Q=q^a,r,\kappa_q,I,\Gamma$，其中 $D>300001$ 由 P208。写 $\lceil\sqrt y\rceil_* = 2^{-48}\lceil2^{48}\sqrt y\rceil$。置
$$
 \begin{gathered}
 n=(h,g),\quad a_1=2M/h,\quad a_2=2M/g,\quad l=2M/D,\qquad
 E^+=\min\left\{h,g,\left\lfloor
 \frac{p-2+(a_1+a_2+l-3)+(a_1a_2-a_1-a_2-l+2)\sqrt p}{a_1a_2}
 \right\rfloor\right\},\\
 m_p=E^+/n,\quad T_p=\lceil\sqrt p\rceil_*/n,\quad
 L_{p0}=\kappa_q I(r)/D,\qquad L_{p1}=\kappa_q I(r)\min(\Gamma_p,m_p)/D .
 \end{gathered}                                                      \tag{4401}
$$
$L$ 是在实际历史中给单格比例积分再乘 $\kappa_q$ 的上界。确实，先用 D-CRIT (4)，单颗只读 $r$ 的低位，到期块已按均匀比例读。零目标活跃时全周期比例为 $1/D$。非零目标用 [SELECTOR §1.1](SELECTOR.md) 和 [UNIFORM (173)](UNIFORM.md) 在 $d=1$ 的式子。

同轮两颗包括自项用
$$
 \begin{gathered}
 d=(r,r'),\quad u=(d,h,h'),\quad v=(d,g,g'),\quad
 w_p=(uD/h,vD/g),\quad B_p=D/n+uv E^+/n^2,\\
 W_{00}=c_+,\quad W_{01}=m_{p'}+(w_p-1)T_{p'},\quad
 W_{10}=m_p+(w_{p'}-1)T_p,\\
 W_{11}=\min\{m_pm_{p'}+(uv-1)T_p T_{p'},\ \lceil\sqrt{B_pB_{p'}}\rceil_*\}.
 \end{gathered}                                                      \tag{4402}
$$
$c_+$ 从 $(w_p,w_{p'})$ 出发。对每个素因子 $\ell$，按 $e=\ell,\ell^2,\ldots$ 依次检验其整除当前数且 $e\le64$ 的幂。比较
$$
    \{(x,y)\bmod e:9^{xD/e}=25^{yD/e}\bmod p\}                       \tag{4403}
$$
与另一颗相应的核。第一次不同时令 $c_+$ 在该素数的指数为 $v_\ell(e)-1$，停止该素数。核由一个坐标为 1 的向量生成，因两幂所生成的循环群阶为 $e$，至少一个单独达阶 $e$。检验一个生成元在另一核内即可。原 [SELECTOR (311)](SELECTOR.md) 的共同频率阶数 $c_{\cap}$ 整除 $(w_p,w_{p'})$。若 $e\mid c_{\cap}$，两个循环频率群的阶 $e$ 子群相同，取正交核即得 (4403) 相同。故 $c_{\cap}\le c_+$。只需固定底数的模幂与枚举 $e$ 个余数。

令 $j=(p',t)$，记
$$
 \begin{split}
 V_{ij}&=\min\left\{K_{pp'},\ \frac{\kappa_q I([r,r']) W_{st}}{DD'},
                      \ \frac{L_i}{Q'},\ \frac{L_j}{Q}\right\},\\
 U_{ij}&=\min\left\{ V_{ij},\
         \frac{\lceil\sqrt{(DD')^2 V_{ii}V_{jj}}\rceil_*}{DD'}\right\}.
 \end{split}                                                        \tag{4404}
$$
异轮、同一颗的不同格、涉及不活跃格均置零。前两项由 [AXISCOUPON §2](AXISCOUPON.md)、[SELECTOR (312)](SELECTOR.md) 丢掉非正修正得出。所有项都在原历史下使用，先对非负乘积作一次 inflation。后两项因为给定低位，一轴的剩余周期等于 $Q$，固定另一轴至多一个命中，故单颗比例逐点至多 $1/Q$。最后在真实内积中另取 Cauchy。这些界也适用于把每颗的坏点任意删除一部分。删除后本身可以读其它位，作 inflation 时先回到未删除的单颗函数。

## 2. 半正定约束（P-GRH-47 续，PROVED）

令 $\Pi$ 为如下概率表的集合。$\pi_i\ge0$ 在每颗两格上和为 1，$\pi_{ij}$ 对称非负，同颗只在对角等于 $\pi_i$，对任意一颗 $p'$ 有 $\sum_{j=(p',t)}\pi_{ij}=\pi_i$。不要求不同对之间来自同一联合分布。记 $\mathrm{Cut}(f)=\max_{\pi\in\Pi}f(\pi)$。置
$$
 \boxed{\begin{aligned}
 \mathbf B_c(\mathcal A)=\max\ &\sum_i b_i\\
 \text{受限于 }&
 \pi\in\Pi,\quad 0\le b_i\le 5L_i\pi_i,\quad
 0\le B_{ij}=B_{ji}\le U_{ij}\pi_{ij},\\
 &5\sum_j B_{ij}\le b_i,\qquad
 \begin{pmatrix}1& b^{\mathsf T}\\ b&B\end{pmatrix}\succeq0 .
 \end{aligned}}                                                      \tag{4405}
$$
空表给 0。集合紧，$\pi$ 任取而 $b,B$ 全零可行。对实际历史，取 [REPORT §4.1](REPORT.md) 的首次越线整轮及以前的 $\alpha$，$F=\alpha/\|\alpha\|$。每个新坏点在其轮选唯一一颗作见证。**以同一个因子** $\lambda=1/(5\|\alpha\|)\le1$ 乘全部见证比例，未读各轮置零。这样得到
$$
       \lambda\alpha=F/5,\qquad
       \langle F,\lambda\alpha\rangle=1/5.                            \tag{4406}
$$
给本表每格的比例记为 $X_i$，面板外及未选格为零。$b_i=\langle F,X_i\rangle$，$B_{ij}=\langle X_i,X_j\rangle$。取实际类型的点质量，面板外任取一格。由 $F\le5$、(4401)–(4404) 有所有逐项不等式。逐点 $5\sum X_i\le F$ 直接推出整行界。最后一个矩阵是 $F$ 和所有 $X_i$ 的 Gram 矩阵。这就证明本表在 (4406) 中的贡献不超过 (4405)。其余费用照旧用未缩小的上界，因都先上界原非负贡献。没有删掉产生历史的任何事件。

对任意可行点和任意实数列 $y$，
$$
 (y^{\mathsf T}b)^2\le y^{\mathsf T}By,\qquad
 0\le \widehat B_{pp'}:=\sum_{s,t}B_{ps,p't}\le K_{pp'},\qquad
 \widehat b_p:=\sum_s b_{ps}\le 5\kappa_q I(r)\Gamma_p/D.             \tag{4407}
$$
第一式在块矩阵上取向量 $(-y^{\mathsf T}b,y)$，其余用每对的概率总和为 1。故
$$
  \mathbf B_c^2 \le \mathrm{Cut}\left(\sum_{ij}U_{ij}\pi_{ij}\right)
        \le \sum_{p,p'}\max_{s,t} U_{ps,p't}\le G_0 .                 \tag{4408}
$$
还可在第一项用任意固定半正定矩阵 $H$ 改为
$$
 \boxed{\quad\mathbf B_c^2\le
       \mathrm{Cut}\left(\sum_{ij}[1+H_{ij}]_+\,U_{ij}\pi_{ij}\right).\quad} \tag{4409}
$$
确实，$\sum H_{ij}B_{ij}\ge0$，分解 $H$ 成列向量外积之和即可。若要分轮分别计算，$B$ 的异轮块恒为零，故可先对每轮 $(\mathbf1^{\mathsf T} B\mathbf1)_q$ 作此估计，然后求和开一次方。不把逐项上界矩阵 $U$ 当成半正定矩阵。

## 3. 上界证书和对偶等式（P-GRH-47 续，PROVED）

对本问题可直接分离两个凸集，无需强可行性条件。令 $u_i\ge0$，$t,z,Z$ 满足
$$
      N=\begin{pmatrix}t&-z^{\mathsf T}\\-z&Z\end{pmatrix}\succeq0 .
$$
有精确等式
$$
 \boxed{\begin{split}
 \mathbf B_c=\inf_{u,N}\Big\{\frac t2+\mathrm{Cut}\Big(
    &5\sum_i[1-z_i+u_i/10]_+L_i\pi_i\\
    &+\frac12\sum_{ij}[Z_{ij}-(u_i+u_j)/2]_+ U_{ij}\pi_{ij}
                         \Big)\Big\}.
 \end{split}}                                                        \tag{4410}
$$
下确界只取有理 $u,N$ 也相同。

**证明。** 左端目标加上 $\sum_i u_i(b_i/5-\sum_j B_{ij})/2$，再加两个块矩阵逐项乘积和的一半。这两项在可行点非负。放松行界与半正定约束，固定 $\pi$ 后各区间独立取最大，得到右端。注意异对在矩阵里出现两次。

反向取 $a>\mathbf B_c$。对保留概率表和所有区间的紧凸集，作仿射映射
$$
 (\pi,b,B)\longmapsto
   \left(\sum b_i,\ b/5-B\mathbf1,\
      \begin{pmatrix}1&b^{\mathsf T}\\ b&B\end{pmatrix}\right).
$$
像与 $[a,\infty)\times\mathbb R_+^{\#i}\times\{S:S\succeq0\}$ 不交。两者有一对最近点，因前者紧而后者闭，搜索后者可限于有界球。由两点分别沿本集内任一线段取平方距离右导数，后者点减前者点为严格分离的法向量，后者的最小内积大于前者的最大内积。法向各部分必在相应正锥中，否则后者内积可趋于负无穷，矩阵部分只须测试 $xx^{\mathsf T}$。首系数严格正，因为 $b=B=0$ 的像在另两个分量已满足条件。归一到首系数 1，余者写作 $u/2,N/2$，于是 (4410) 大括号值严格小于 $a$。对 $N$ 先加小的正数倍单位阵再用对称有理矩阵逼近，$u$ 用非负有理逼近。正定性保持，内积在上述紧集上一致收敛，严格比较仍成立。证毕。

实际提交证书时可只给有理数或整数分子分母。半正定性可由依次取正对角元作 Schur 补检验，遇零对角元必须整行零，这是 $2\times2$ 主子式的要求。无须计算任何近似特征值。

## 4. 两份顶点的割（P-GRH-93 续，PROVED）

每个 $\mathrm{Cut}$ 的线性目标把单格项并入对角，写成 [SELECTOR §2](SELECTOR.md) 的表。目标允许带符号。设点选择 $x_i\in\{0,1\}$ 时的展开为
$$
 Q(0)+\sum_i d'_i x_i+2\sum_{i<j}J_{ij}x_ix_j .                     \tag{4411}
$$
本节 $i$ 表示一颗。对概率表令 $x_i$ 为选 1 的边缘概率，二者同时为 1 的概率区间恰是 $[\max(0,x_i+x_j-1),\min(x_i,x_j)]$。两端代回对应符号后，置
$$
 C_0=Q(0)+\sum_{i<j,\ J_{ij}<0}|J_{ij}|,\qquad
 w_i=d'_i+\sum_{j\ne i}J_{ij}.
$$
最大化的是
$$
 C_0+\sum_i w_i x_i-
  \sum_{i<j}|J_{ij}|
   \begin{cases}
   |x_i-x_j|,&J_{ij}\ge0,\\
   |x_i+x_j-1|,&J_{ij}<0 .
   \end{cases}                                                       \tag{4412}
$$
把 $x_i,1-x_i$ 分别写成 $y_i^+,y_i^-$。令 $\sigma_{ij}$ 是 $J_{ij}$ 的符号，零取正。(4412) 的两倍最大值恰为
$$
 2C_0+\sum w_i+
 \max_{0\le y\le1}\left\{\sum_i w_i(y_i^+-y_i^-)
       -\sum_{i<j}|J_{ij}|\sum_{s\in\{+,-\}}|y_i^s-y_j^{s\sigma_{ij}}|
                 \right\}.                                         \tag{4413}
$$
确实，右边暂放开每颗两数互补的约束，但括号内凹且在 $y_i^s\mapsto1-y_i^{-s}$ 下不变，平均两份就恢复互补。又以同一 $t$ 均匀取于 $(0,1)$，把各 $y$ 换成 $\mathbf1_{y>t}$，括号期望不变。因此只求二元最大即可。最优的二元 $y$ 返回 $x_i=(1+y_i^+-y_i^-)/2$。这也给出最优概率表，不保证它来自同一次全局选择。

取值为 1 的点放源侧，0 放汇侧。源连到 $w_i$ 有利的一份，另一份连到汇，两弧容量各 $|w_i|$。每项绝对差连双向弧，各容量 $|J_{ij}|$。于是
$$
 \mathrm{Cut}=\tfrac12\left(2C_0+\sum w_i+\sum |w_i|-
                                 \text{最小割容量}\right).           \tag{4414}
$$
对任何满足弧容量、内部守恒的流，跨割净流为流值，至多割容量。通分后用整数正残量路增广，每次流值至少增 1，且不超过源总容量。无路时取所有从源可达顶点，跨出残量零，即得相同流值与割容量。程序另行核反向残量对、守恒和等值。对不同 $q$ 间系数为零的情形可逐轮求解，轮间取边缘的乘积即可延拓。

## 5. 数值核验（P-GRH-84 续，FINITE COMPUTATION）

[脚本](code/bridgegram.py) 与 [收据](code/receipts/bridgegram.txt) 用整数和 Fraction。取
$$
 (q,b)=(37,18),(101,16),(251,14),(1009,12),(10007,9),(50021,7),
        (1000003,4),(10000019,3),(100000007,4).
$$
从 $d_0=\lfloor2^{40}/(q3^b)\rfloor$ 的下一个奇数起，递增扫描至 $d_0+200000$，要求 $P^+(d)<q$（包括 1），用 fibrekit 选 $p=2q3^bd+1$，真 top 为 $q$ 且 $C\le4095$。各取前 24 颗，独立复核 [Q31RANGE (4113)](Q31RANGE.md) 及两轴所有去素因子的模幂。这些素数均属桥段余表。选法刻意增加共同因子。以下只对收据中的 216 颗作断言。

对四个 parity 的 82944 个矩阵元核 $U\le K$。程序价格行列出 $q,b,2c_1+c_2$、活跃零格数，然后是 $G_0$、逐对独立取大、(314) 的行界、(4408) 第一上界、所求最优表中 $x_i=1/2$ 的个数。价格单位 $10^{-36}$，逐列在总和后上整。每轮前 6 颗另穷举全部三值点和全部确定选法，共 26244 和 2304 次。12 张带符号表同样检查。三角形三边只奖两端不同的例子给确定选择最大 4、(4414) 为 6，后者三个边缘都是 $1/2$。36 张真表均返回整数选择。

1. $q=37,c=11$ 的逐对、逐行和割依次给
   $134326352672966186732047,\ 134221986713569318625171,\ 134151914342559852311732$ 格。未取整时割小于逐对的 $.999$ 倍，行界大于该倍数。
2. $q=10000019,c=00$ 的三者相同，均至多 $628185453865440$ 格。只需非零格。按收据顺序，在 (4409) 用 $H=zz^{\mathsf T}/4096^2$，
$$
 \begin{split}
 z=(&3328,3328,3328,-5041,-5041,3328,3328,-800,3328,3328,3328,-2435,\\
    &-5041,3328,-5041,-5041,3328,3328,3328,3328,-3236,-5041,3328,3328).
 \end{split}
$$
因 $3328\cdot5041\le4096^2$，系数均非负，直接加权给 $596495750512452$ 格，未上整降幅至少 $50446413806/10^{12}$。收据另有两个向量，分别降 $25936943415/10^{12}$ 和 $49480630644/10^{12}$ 以上。无需相信找向量的方法，也未声称最优。这里比较的是同一小表的平方上界，不能把降幅推广到全部 bridge。

~~~sh
python3 -I -B -S code/bridgegram.py | cmp - code/receipts/bridgegram.txt
~~~
