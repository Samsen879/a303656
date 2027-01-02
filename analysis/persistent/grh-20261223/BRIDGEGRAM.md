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

## 6. 哪些分表可以一起用（P-GRH-47、98 续，PROVED）

本节只用 (4405) 的约束，故可检验有限算术量 $\mathbf B_c$ 本身。按真 $q$ 分组，记 $G_0(S)$ 为两端都在 $S$ 内的原价。对任意可行点，$\widehat B$ 是 $B$ 把同一颗的两格相加后得到的半正定矩阵。对支撑在 $S$ 的非负数列 $z$ 写
$$
    \|z\|_{\widehat B}^2=\sum_{p,p'}\widehat B_{pp'} z_p z_{p'}
                  \le\sum_{p,p'}K_{pp'}z_p z_{p'} .                   \tag{4415}
$$
左边的根号满足三角不等式。右边的逐项不等式只用于非负向量。真 $q$ 不同在左边也正交。记 $G_{31}=G_0(q\le31)$，$G_L=G_0(37\le q\le241)$。

### 6.1 先按真 top 用完整子段

* 对 $37\le q\le241$，用 [LOWDIRECT (3881)、(3894)](LOWDIRECT.md) 的 $\mathcal D$，取
$$
 P_L=\min\{G_L,(.030279871447+\mathcal D)^2\}.
$$
这两个数都上界本组的 $\|\mathbf1\|_{\widehat B}^2$，第二个甚至直接上界 $G_L$。其中每个 $d$ 只扣半份 $F_d$，另一半已用于压低已付数。
* 把 $241<q<2^{24}$ 分为若干不重叠且有上界的完整子段 $S$。取 [BRIDGESIFT (3973)–(3974)](BRIDGESIFT.md) 的 $A,\rho,G_*$ 和 $\mathcal A(S)\le b_S$。可取该文 §6 的 28 段。置
$$
 \begin{split}
 P_S&=\min\left\{G_0(S),\ b_S+\sum_{p,p':\ q_p=q_{p'}\in S}
       [K_{pp'}-A_{pp'}]_+,\ (\sqrt{b_S}+\sqrt{G_*(S)})^2\right\},\\
 P&= P_L+\sum_S P_S+ G_0(q\ge2^{24}).
 \end{split}                                                        \tag{4416}
$$
前两项上界 $G_0(S)$。第三项用 (4415) 分 $\rho,1-\rho$，分别由 (3974) 的逐项比较给两平方界。只给 $\widehat B$ 取三角，不能推出 $G_0(S)$ 本身满足第三项。由真 top 正交，$P$ 上界 $q>31$ 的平方和。
* 对 $q\le31$，在 (4407) 的 $\widehat b$ 上先整颗付 [Q31RANGE (4110)、(4120)](Q31RANGE.md) 并集，用 $a_L=.000001017270502340$。在其余同组标签上取 $N_D=\sum_{p:D_p=D}\Gamma_p$。选任意非负 $h_D$，$\mathcal B(h)$ 见 (4117)，对 $N_D>0$ 的真阶令 $\tau_p=\min(1,h_D/N_D)$。置
$$
   M_{31}=5\sum_D \frac{I(D)}D[N_D-h_D]_+,\qquad
   V_{31}=\sum_{q_p=q_{p'}\le31}(1-\tau_p)(1-\tau_{p'})K_{pp'} .        \tag{4417}
$$
此处两端都在删掉上述并集的同组余表。由 (4407)，$\tau$ 份至多 $\mathcal B(h)$，余份至多 $M_{31}$。也可对余份与全体 $q>31$ 一起用 (4407) 的第一式及 (4415)。

由此同时有
$$
 \boxed{\mathbf B_c\le\min\left\{
 \sqrt{G_{31}+P},\
     a_L+\mathcal B(h)+\min\{M_{31}+\sqrt P,\sqrt{V_{31}+P}\}
                                 \right\}.}                         \tag{4418}
$$
例如 $h=H_{5,63}$，则 $a_L+\mathcal B(h)\le.000095757180879718$。无须预设其余素数也满足 $C\Gamma_p\le M^{1/5}$。本式的优点是说明还有哪些真价需要支付。单看 (3972) 的上界已大于 (4400) 的最小 $a_c^2$，所以这里没有合出所需总上界。

### 6.2 不同分组重叠时的一次抵扣

可把 (4410) 与不同的平方表合用。设有非负数 $v_{\alpha p}$，行号分成不交的组 $g$，每组给出
$$
       x_\alpha=\sum_p v_{\alpha p},\qquad
                       \sum_{\alpha\in g}x_\alpha^2\le b_g .         \tag{4419}
$$
行只须留非零的有限个。**同一素数可以出现在多组中**。任取对称实矩阵 $W$ 和非负数 $\lambda_g$，只要求
$$
               \operatorname{diag}(\lambda_{g(\alpha)})-W\succeq0 .
                                                                    \tag{4420}
$$
一个初等的充分条件是给出 $z_\alpha>0$ 满足
$$
     W_{\alpha\alpha}+
          \sum_{\beta\ne\alpha}|W_{\alpha\beta}|z_\beta/z_\alpha
                                  \le\lambda_{g(\alpha)} .
$$
逐对用 $2|s_\alpha s_\beta|\le s_\alpha^2z_\beta/z_\alpha+s_\beta^2z_\alpha/z_\beta$ 即得。更一般也可只要求 (4420) 的差矩阵在非负向量上非负。对任意有序项表 $T_{ij}=T_{ji}$ 写
$$
       A_{pp'}=\sum_{\alpha,\beta}v_{\alpha p}W_{\alpha\beta}v_{\beta p'}.
$$
则对任意单格系数 $l_i$ 都有
$$
 \boxed{\begin{aligned}
  \mathrm{Cut}\Big(\sum_i l_i\pi_i+\sum_{ij}T_{ij}\pi_{ij}\Big)
       \ \le\ \sum_g\lambda_g b_g+
   \mathrm{Cut}\Big(\sum_i l_i\pi_i+
                         \sum_{ij}[T_{ij}-A_{pp'}]_+\pi_{ij}\Big).
 \end{aligned}}                                                     \tag{4421}
$$
证明只需观察每个有序素数对的概率和为 1，故对**同一张表**有
$\sum_{ij} A_{pp'}\pi_{ij}=x^{\mathsf T} W x\le\sum_g\lambda_g b_g$。$W$ 取非负矩阵时，$A$ 也非负，无需保留任何 $T=0$ 的位置。允许负系数时，包括异轮在内的所有位置都要参加，或者先要求这些 $A$ 非负。若有多个 $W$ 分开使用，允许把它们的抵扣先相加再取正部，须同时付各自的 $\lambda_g b_g$。相同 $b_g$ 不能无代价重复使用。

可在 (4409) 取 $T_{ij}=[1+H_{ij}]_+U_{ij}$，也可在 (4410) 取
$$
 l_i=5[1-z_i+u_i/10]_+L_i,\quad
 T_{ij}=\tfrac12[Z_{ij}-(u_i+u_j)/2]_+U_{ij}.
$$
在后一情形要另付 $t/2$。抵扣再算割，不直接对未必半正定的核作相减。若正部中费用仍未知，保留其逐项余表即可。这也允许以一条带真 $q$ 的表和另一条带 $P^+(M)$ 的表同时支持同一颗。

**三种可复用的行。** 每个表都以当前余表的任意子集为输入，故也可以先付 (4123) 及 (4417) 的额度，再对未付比例用 (4421)。使用比例 $0\le y_p\le1$ 时在 (4409) 的证明里把 $1$ 换成 $y_py_{p'}$，内积的 Cauchy 用 (4407) 里逐颗复制的 $y$。

* 在小 top，给任意 $\rho_p\in[0,1]$，取 $v_{(q,d),p}=\mathbf1_{q=q_p,d\mid r_p}\sqrt{\kappa_q j(d)}\,\rho_p\Gamma_p I(r_p)/D_p$。这里 $j(d)=\sum_{e\mid d}\mu(e)d/(eI(d/e))$。若已知每个 $D$ 的 $\sum_{p:D_p=D}\rho_p\Gamma_p\le h_D$，则可直接用
$$
     b_g=\sum_{q\le31}\kappa_q\sum_d j(d)
             \left(\sum_{D:\ P^+(D)=q,\ d\mid r}
                           I(r)h_D/D\right)^2 .                     \tag{4422}
$$
  $D$ 限 (4117)。内层按 $D$ 定义 $r=D/q^{v_q(D)}$，$d$ 奇。这里的平方额度与该份额的一次额度是两个选项。取 $\rho_p=\tau_p$ 时也可在 (4418) 把 $a_L+\mathcal B(h)$ 中第二项改为与 $\sqrt{b_g}$ 的较小者。
* 在 $37\le q\le241$ 用同形的 $v$，在 (3860) 的 $\mathcal L_q$ 取 $\rho_p=1$，其余取 (3880) 的 $\rho_p^\sharp$。可用 $b_g=.000915824368320$。确实由 LOWDIRECT §§8.2、9，约数列在 $\mathcal U_q$ 至多 $b_d-F_d$，合并低表后由 (3891)–(3892) 的 $\alpha=1$ 列可得。此用法不另扣 $F_d$。
* 在 [BRIDGESIFT (3970)](BRIDGESIFT.md) 取行 $(q,d)$，其值为 $\mathbf1_{p\in\mathcal P_q,d\mid v_p}\sqrt{j(d)}\,y_p$，此处 $v_p,y_p$ 是 (3970) 的去顶幂数和权。相应 $b_g$ 可取 (3972) 的整个上界或原文 §6 各子段上界。此时 (4420) 取 $W=I$、$\lambda_g=1$，便回到 (3973) 的 $A$。这里 $\sqrt{j(d)}$ 只是表示已知非负常数的写法，最后的不等式若用有理上整，需对负项向相反方向处理。

在前两种情形，（4419）确为这些份额的平方上界所需的表。把 $K$ 的两个 $Z$ 中较小的折扣改成 1，由 $I([r,r'])=I(r)I(r')/I((r,r'))$ 得
$$
  \rho_p\rho_{p'}K_{pp'}\le
   \frac{\kappa_q\Gamma_p\Gamma_{p'}I(r_p)I(r_{p'})\rho_p\rho_{p'}}
        {D_p D_{p'}}J((r_p,r_{p'}))=\sum_\alpha v_{\alpha p}v_{\alpha p'}
$$
（同轮时）。在 (4422) 展开并按 $D$ 合并即得第一种的预算。

### 6.3 复核（P-GRH-84 续，FINITE COMPUTATION）

[gramjoin.py](code/gramjoin.py) 读取 (4123)、(4117)、(3892) 和 (3972) 的原收据，以分数重核 (4418) 示例和三个分段。28 个小段各自上整的和为 $82863251275032705\cdot10^{-18}$，比 (3972) 的大段合计多 13 格。对两个支撑互斥的单位行、每项 $T=2$ 的两颗例子，原价 8。$W=4I$ 时付 8 还剩 4，$W$ 各项均取 2 时同付 8 且无余项，因 $4I-W\succeq0$。再在 4 颗、5 个相交支撑的 48 个例子中逐一穷举割核对 (4421) 和去正部的精确平移，其中 24 个含负的 $A$ 项。本例不是全桥段的节约量。

~~~sh
python3 -I -B -S code/gramjoin.py | cmp - code/receipts/gramjoin.txt
~~~

### 6.4 在完整 top 上混用多种行（P-GRH-98 续，PROVED）

[SIFTREAL (4625)–(4627)](SIFTREAL.md) 给出第四种行。此处暂记 $Q=P^+(M)$，不指 (4404) 的 $q^a$。按 $Q$ 的不交段 $S\subset(241,2^{24})$ 取 $g=S$，令
$$
  v_{(q,Q,e),p}=
    \mathbf1_{q=q_p,\ p\in\mathcal U_Q,\ e\mid\widehat v_p}
                  \sqrt{j(e)}\,\widehat y_p .                       \tag{4423}
$$
(4419) 的左边先在 $q$ 求平方和，再放大成和的平方，便不超过 (4630) 的 $b_S$。同一张表可按 (4420) 在不同 $e$、不同 $Q$ 之间转移。$Q>q$ 时 $q$ 的整幂还在 $\widehat v_p$ 中，§7 给出具体用法。在 (4416) 只取 $Q=q$ 时直接改用 (4625) 的上界。取完整的 (4423) 时，对每个 $Q$ 只有一次额度，不能再按真 $q$ 完整付第二遍。举例说，全段可用 $.074415236937793817$。分段时按 (4626)、(4638) 另取上界，尤其后四段相加不与 (4625) 高段共用。

## 7. 去掉最大素因子后仍保留真阶的整幂（P-GRH-98 续，PROVED）

本节只用 (4423) 的非负平方上界。取同一 $S$，对 $p\in\mathcal U_Q$，令
$$
  i_p=v_{q_p}(\widehat v_p),\qquad v_p^\circ=\widehat v_p/q_p^{i_p}.
$$
$Q=q_p$ 时 $i_p=0$，$Q>q_p$ 时 $i_p=v_{q_p}(M)\ge v_{q_p}(D)\ge1$。两种情形都有 $r_p\mid v_p^\circ$。在同一 $q$ 下选若干二元组 $(Q,i)$ 为一个组，组间 $Q$ **不能**重叠。每组只允许同组内的有序对抵扣。记
$$
     J_h=J(q^h),\qquad j_h=j(q^h)=J_h-J_{h-1},\quad J_{-1}=0.
$$
给每组、每个 $Q$ 各自选一列 $z_{Q,h}\ge0$（$h\ge0$），令
$$
  c_{Q,i}=\sum_{h\le i} z_{Q,h},\qquad
  \sum_{Q,h} z_{Q,h}^2/j_h\le1
          \quad\text{（在每组内）}.                                  \tag{4424}
$$
只须给到 $q^h<2^{255}$。设 $c_p$ 为相应的 $c_{Q,i_p}$，不在表内的端点系数为 0。若两端均在同组，用以下金额，否则 $A_{pp'}=0$。
$$
     A_{pp'}=c_p c_{p'}\,\widehat y_p\widehat y_{p'}
                         J((v_p^\circ,v_{p'}^\circ)).
     \qquad\qquad\sum_{p,p'}A_{pp'}\le b_S.                         \tag{4425}
$$
式中同组要求真 $q$ 相同。这里组的选择与列可以另按 $d\mid(v_p^\circ,v_{p'}^\circ)$ 变，此时要把 $J$ 写成 $\sum_{d\mid(v_p^\circ,v_{p'}^\circ)}j(d)$，逐项用该 $d$ 的组和系数。

**证明。** 每个 $q,d$ 有 $q\nmid d$。在 (4423) 的行 $e=q^h d$ 上，按每组选向量 $z_{Q,h}/\sqrt{j_h}$。以它的外积为该块 $W$，由 (4424) 有 (4420)，$\lambda_S=1$。同一 $q,d$ 下组间支撑不交，不同 $q,d$ 也用不同的行。乘回 $v$ 得 (4425)，因为 $j(q^h d)=j_h j(d)$。省略某个 $(Q,i)$ 时直接删掉相应端点的 $v$，平方和不会变大。可代入 (4421)，或者用 $G_0\le b_S+\sum[K-A]_+$。这一做法中，同 $Q$ 的 $i$ 不应拆到两个独立组重复取额度。

在列固定且与 $d$ 无关时，取
$$
    \rho_p=\min\left(1,
      \frac{c_p I(\widehat v_p)}
            {\sqrt{\kappa_q}\,C_p\Gamma_p I(r_p)}\right).
$$
不在表内取 0。逐同组有序对用 (4415) 及 §6.2 末的逐项式，得
$$
    \rho_p\rho_{p'}K_{pp'}\le A_{pp'} .                              \tag{4426}
$$
这里用 $r_p\mid v_p^\circ$ 的整除单调性。因此在同一 $q$ 内若只用一组，(4416) 的三角式可将其已付份改为 $\rho$。若 $q$ 内用多组，组间交叉仍须单独控制。只用 $z_{Q,0}$ 时即回到 (4630a) 的权在去掉 $q$ 幂后的版本。

### 7.1 指定一组想要的倍率时的确切代价

对每个 $Q$ 给有限个指数 $i$ 要求 $c_{Q,i}\ge b_i\ge0$。从原点开始，反复在其右侧标出的点 $(J_i,b_i)$ 中取与当前点连线斜率最大者。并列取最右点，斜率不正时停。把路径最后接水平线，记函数为 $f_Q$。则 (4424) 的最小左端为
$$
    E=\sum_Q\sum_{h\ge0}
                 \frac{(f_Q(J_h)-f_Q(J_{h-1}))^2}{j_h}.             \tag{4427}
$$
而且 $E$ 是使下式对所有 $x_{Q,i}\ge0$ 成立的**最小非负常数**，$i$ 只跑要求中的点。
$$
 \left(\sum_{Q,i} b_i x_{Q,i}\right)^2
       \le E\sum_Q\sum_{i,k}J_{\min(i,k)}x_{Q,i}x_{Q,k}.             \tag{4428}
$$
这里 $b_i$ 随 $Q$ 变化。因最大斜率的选择，连接线覆盖每个被越过的点，下一段斜率严格下降，否则从原点或前一个点会看到更大的斜率或更远的并列点。因此 $f_Q$ 非减、凹，$f_Q(J_i)\ge b_i$。取其增量为 $z$，对 $\sum_{Q,h} z_{Q,h}\sum_{i\ge h}x_{Q,i}$ 用 Cauchy，得 (4428)。此证明对任何可行增量都成立，常数换成相应的能量。反向，令 $x_{Q,i}$ 为 $f_Q$ 在 $J_i$ 处左斜率减去右斜率。只在所选点上非零，且每段斜率是 $\sum_{i\ge h}x_{Q,i}$。故左边括号与右边不含 $E$ 的二次式都等于 (4427)。$E>0$ 时即给下界，零时结论直接成立。这里的最优性只对 (4428) 要求的全部非负输入成立，真素数的各 $x$ 不一定能独立取值。

### 7.2 不用真分布即可整笔抵扣的两类

对 $241<Q<2^{24}$ 用 (4625)，$\mathcal U_Q$ 及桥段余表的限制照旧。每个真 $q$ 先把 $Q=q$ 单列一组，取 $c_{q,0}=1$，保留 (3973) 的全部抵扣。另把全部 $Q>q$ 同列一组。令
$$
 \lambda_q=I(q)/\kappa_q=\begin{cases}1&q\le31,\\2&q>31,\end{cases}
 \qquad R_3=\begin{cases}0&q\le31,\\2q&q>31,\end{cases}\qquad
 R_h^3=\frac{\lambda_q(1-1/q)q^h}{(h-2)(h-1)}\quad (h\ge4).
                                                                    \tag{4429}
$$
以下两类内部的 $K$ 项可在**同一次** (4625) 付款中全部删掉。
$$
 \begin{array}{ll}
 Q=q,\quad C_p=\Gamma_p=1,\\
 Q>q,\quad\exists h\in[3,i_p]\cap\mathbb Z:\quad C_p\Gamma_p\le R_h .
 \end{array}                                                       \tag{4430}
$$
第二类内两端的 $Q,h$ 都可以不同。两类之间的项留在余价。举例说，真 $q\ge 127$，$q^3\mid M$，$q<Q\le2q$，$C_p=Q,\Gamma_p=1$ 即可用第二类。这里必须有 $3\mid M_p$，两类都限 (4627) 的支撑。

**证明。** 第一类由 (4426)。第二组对每个 $Q$ 在 $h=0,1,2,3$ 上取
$$
 z_{Q,h}=\frac{\sqrt{\kappa_q}R_3}{I(q)}\mathbf1_{Q\le R_3}\frac{j_h}{J_3},
$$
在 $h\ge4$ 上取
$z_{Q,h}=\sqrt{\kappa_q}R_h\mathbf1_{Q\le R_h}/I(q)$。当 $q>31$，$(q,2q]$ 内的素数至多 $(q+4)/3$ 个。确实按模 6 的两个剩余类计，每六个整数至多两个，余下 1 或 5 个时也满足此界。故前三幂连同常数项在 (4424) 的合计至多
$$
       \frac{q+4}3\frac{(2q)^2}{2 q^3}
                 =\frac{2(q+4)}{3q}\le\frac34 .
$$
小 $q$ 此项是 0。在 $h\ge4$，允许的 $Q$ 个数至多 $R_h/2$，按不超过 $R_h$ 的正奇数中排除 1 即得。此项至多
$$
      \frac{R_h^3}{2\lambda_q(1-1/q)q^h}
                     =\frac1{2(h-2)(h-1)} .
$$
从 4 求和为 $1/4$。所以 (4424) 成立。若 (4430) 第二类通过，$Q\mid C_p$ 因而 $Q\le R_h$，且
$I(\widehat v_p)\ge I(q)I(r_p)$。相应 $c_p\ge\sqrt{\kappa_q}R_h/I(q)$ 使 (4426) 的 $\rho_p=1$，证毕。本节少算的行或 $Q$ 支撑仍可在同一个 (4424) 内分配剩余金额。

### 7.3 保留实际的端点重数

再给一个分母按 $q,d$ 计算的版本。取 (4423) 的固定一段 $S$，支持限桥段余表内任意子集。仍可分组，同一 $q$ 的不同组不能重用 $(Q,e)$ 行。对组内端点取 $0\le u_p\le1$，令
$$
 \begin{gathered}
 t_p=\sqrt{\kappa_q}\Gamma_p I(r_p)/D_p,\qquad
 T_d=\sum_{d\mid r_p}u_p t_p,\qquad (d,q)=1,\quad d\text{ 奇},\\
 X_{Q,i,d}=\sum_{\substack{Q_p=Q,\ i_p=i\\d\mid v_p^\circ}}\widehat y_p,
 \qquad
 U_d=\sum_Q\sum_{i,k} J_{\min(i,k)} X_{Q,i,d}X_{Q,k,d}.
 \end{gathered}                                                      \tag{4431}
$$
以上各和限同一组。不同的 $q$ 各自取组。允许计算 $X$ 时比 $T$ 用更多已知端点，只要同一行的同一颗仍只用一次。选非负 $\phi_d$（各组另选），$T_d=0$ 时取 0。对同组置
$$
 A_{pp'}=u_pu_{p'}t_pt_{p'}\sum_{d\mid(r_p,r_{p'})}j(d)\phi_d .
$$
其余位置为零。对任意 $\eta\ge0$，
$$
 \boxed{\quad\sum_{p,p'} A_{pp'}\le
     \eta b_S+\sum_{\rm groups}\sum_d j(d)[\phi_d T_d^2-\eta U_d]_+ .
       \quad}                                                        \tag{4432}
$$
确实，左边就是 $\sum j(d)\phi_d T_d^2$。展开 $J_{\min(i,k)}$ 得
$$
    j(d) U_d=\sum_{Q,h} j(q^h d)
                      \left(\sum_{i\ge h} X_{Q,i,d}\right)^2 .
$$
所以 $\sum j(d) U_d\le b_S$，再逐项用正部即可。右边可直接作为 (4421) 的第一笔，用同一个 $A$，其证明只需总量比较。与 (4420) 同时用时各自按实际系数付费。

特别地，逐 $d$ 取 $\phi_d=1$（$T_d>0$），得 $A_{pp'}\ge u_pu_{p'}K_{pp'}$，只须按 (4432) 付超额。若已知 $\max_{T_d>0} T_d^2/U_d\le\eta$，超额为零。此时的 $\eta$ 可能严格小于 (4428) 只用各指数下的最大单颗比值
$b_i=\max_{p:Q_p=Q,i_p=i}u_pt_p/\widehat y_p$
得到的常数。直接用 (4428) 比较也可看出 (4431) 的比值不会更大，因为 $d\mid r_p$ 蕴涵 $d\mid v_p^\circ$。若只对抽样子集检验此比值，不能将所得 $\eta$ 用在整个段上。

### 7.4 两组真素数与一条未过的检验（P-GRH-84 续，FINITE COMPUTATION）

[程序](code/gramrows.py) 只用分数、整数和整数幂。$\Gamma_p,Z_p$ 由 [bridgegram.py](code/bridgegram.py) 计算。用 $u_p=1$，每个真 $q$ 单独一组。对 $Q$ 在 $(241,2^{24})$ 的辅助表，先用 (4625) 与 (4626)、(4638) 的收据核大段和八个小段的和分别为 $.074415236937793817$、$.076057322350167841$。下面只选已知真素数构造两张子表，均在桥段余表支撑上。

1. [gramdrop.cpp](code/gramdrop.cpp) 取 $241<Q\le311$，$2^{40}<M<2^{41}$，$M=3Qk$，$k$ 奇，素因子均小于 $Q$。在 $p=2M+1$ 上要求 $9^{M/Q}=25^{M/Q}=1\bmod p$。先去掉小素因子，再作两次模幂。共 34634322 个筛前标签，另按 (4624) 的递推独立计数逐段相等。67 个候选中 61 个为素数，$i_p>1$ 的仅 2 颗。其余六个逐个给出真因子。特别 $4149663015151=2683\cdot13411\cdot115327$，底数 2 到 399 的全部 Fermat 检验通过，不能按这些检验计作素数。
2. [gramlift.cpp](code/gramlift.cpp) 取 $M=3q^a Q k$，$Q=251,257,263,269,271$，$a=3$ 取 $q=137,149$，$a=4$ 另加 $97,101,103,107,109,113,127,131$。在 $2^{41}<p<2^{64}$ 按所选素因子不增的顺序递归乘入 $k$ 的各个小于 $q$ 的奇素因子（即沿路径从先选的较大素数往小素数走）。每个三元组在获得三个通过筛和模幂判断的候选时即可停，共走过 33144698 个标签，得 46 颗真素数，分别 29 和 17 颗。全部 $q=P^+(D),q^a\Vert D,\Gamma_p=1$，其中 38 颗 $C_p=Q$，5 颗 $3Q$，2 颗 $5Q$，1 颗 $9Q$。这批只用来检验高幂情形。

两组均用 fibrekit 取素性、阶和 top，再独立认证素性与实际阶。对每个报为素数的 $p$ 完整试除核 $p-1$ 分解中的各基素数，逐个 $\ell\mid p-1$ 检查存在 $2\le a'\le999$ 有
$$
      (a')^{p-1}\equiv1\bmod p,\qquad
      \gcd((a')^{(p-1)/\ell}-1,p)=1.
$$
因而任意素因子 $t\mid p$ 上这个元素的阶含 $p-1$ 的全部 $\ell$ 幂，故 $p-1\mid t-1$，只能有 $t=p$。两阶均另验达到和去掉任一素因子即未达到。模乘采用 128 位无符号积。第一组 $3k<2^{41}/251$，第二组用 $(2^{63}-1)/(3q^aQ)$ 给 $k$ 上限，递归下探前乘一个小于 $q$ 的素数也不溢出 64 位。

下表 $E$ 取 (4427) 的各 $q$ 最大值，要求 $b_i$ 如 §7.3 末。比值取 (4431) 各个 $T_d>0$ 的最大值。均上整至 $10^{-12}$。有序对含对角，表中“异”指同一真 $q$ 而 $Q$ 不同。

|子表|非空 $(q,d)$|其中 $T_d>0$|有序对|其中异 $Q$|$E$|最大比值|
|---|---:|---:|---:|---:|---:|---:|
|第一组 61 颗|3906|3815|141|74|20787.598794843050|20615.560678251122|
|第二组 46 颗|4918|4615|518|402|1.167728553252|.771336105847|
|第二组中过 (4430) 的 38 颗|4140|4140|344|260|.066894938191|.034035263421|

第二组只对 $q=149$ 已有 $E>1$，用实际重数则每个 $d$ 都过 (4432) 的 $\eta=.772$ 比较。第一组同样的检验严重不足。这里“未过”只指这个辅助比较，不能给 (4400) 的任何反例。表中每行都将 $\sum j(d)T_d^2,\sum j(d)U_d$ 分别与直接枚举有序对的金额逐项或合计比较，另以 3072 组五点序列验 (4427) 的最优性向量。

~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
bash code/gramdrop.sh | cmp - code/receipts/gramdrop.txt
bash code/gramlift.sh | cmp - code/receipts/gramlift.txt
python3 -I -B -S code/gramrows.py | cmp - code/receipts/gramrows.txt
~~~
