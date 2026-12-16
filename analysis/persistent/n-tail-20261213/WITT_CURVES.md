# 大特征的曲线交点与 Teichmüller 坐标

这是 [FINITE_PLACES](FINITE_PLACES.md) 的 §§3–4。采用该文 (VP0) 的 $D,H,K,L,T$。本篇把辅助素数记作 $p>D^{1/8}=H^{12500}$，它未必是原问题面板中的素数。域 $k=\overline{\mathbb F_p}$。给 $k[X,Y]$ 上不可约 $C$，支撑差张满二维，$c=\deg C\le H^3$。记 $A_0=XC_X,\ B_0=YC_Y$，令
$$
           \delta= X B_0\partial_X-Y A_0\partial_Y .
$$
它消去 $C$，给函数域 $k(C)$ 上的非零导子。以下非零性、Witt 导数和幂次谐振的处理采用只读协作者提出的方法。

## 3. 远离短同余时的普通 Stepanov（P-NTAIL-622 · PROVED）

称 $p$ 例外，当且仅当
$$
        p\mid uD-v,\qquad 1\le u\le H^{30},\quad |v|\le H^{120}
                     \quad (u,v\in\mathbb Z)\ \text{有解}.          \tag{WC0}
$$
若不例外，则
$$
                   \#\big(V(C)\cap\mu_D^2\big)\le D/H^4.           \tag{WC1}
$$
本篇的 WC 编号仅用于当前曲线，不同于 [WEIGHTED_CONTACTS](WEIGHTED_CONTACTS.md)。

### 3.1 计数用的线性代数

对平面互素式 $C,Z$，其局部交数和至多 $\deg C\deg Z$。所需版本只用 [P437 §1.1](LOG_DILATION.md) 对仿射商的维数上界。在若干点处各取有限的局部截断，模不同点极大理想幂按 CRT 满射到其直和。在 $C$ 的光滑点可按一个局部参数解另一坐标，每一步除的是同一非零偏导，这些截断只剩一元幂级数。尤其 $Z$ 在一点沿 $C$ 的消失阶不超过上述次数积。两个偏导至少有一个不恒零，因 $c<p$。奇点数至多 $c^2$。在环面光滑点上 $\delta$ 不为零，故若 $\delta^j Z=0$ 对 $0\le j<h<p$ 均成立，则局部阶至少 $h$，因首非零项 $t^j$ 的第 $j$ 次读数为首项系数乘 $j!$ 和参数导数的 $j$ 次幂。

若 $q$ 个多项式总次至多 $M$，在 $k(C)$ 中按 $k$ 线性独立，$cM<p$，则它们的 $q$ 阶 Wronskian（行取 $\delta^j,\ 0\le j<q$）非零。确实在一个环面光滑点作常数消元，得到不同的初阶 $0\le n_1<\cdots<n_q<p$，此处光滑点有无穷多个，由固定一般的 $X$ 值后取 $Y$ 根，并去掉有限例外可见。本地用参数普通微分，最低候选总阶 $\sum n_i-\binom q2$ 的系数由下降阶乘阵的 Vandermonde 给出，非零。换 $\delta$ 只乘非零对角因子。还得到这些函数在 $k(C)^p$ 上线性独立，因为各项乘 $p$ 次幂以后初阶模 $p$ 仍不同。

另用任意微分域的 Wronskian 检验。若一族在导子的常数域上线性独立，Wronskian 非零。把所有列先按函数除以第一函数，Leibniz 公式表明行列式只除以第一函数的列数次幂。首函数化为 1，展开首列，剩余是其它函数导数列的 Wronskian；这些导数若有常数相关，原函数的相应组合是常数。对列数归纳即得。

### 3.2 指数取余不会使需要的导数阵消失

令 $B=\lfloor H^{15}\rfloor,\ A=2B^2,\ b=\deg_Y C\ge1$。从 $0\le i\le 8\lfloor H^3\rfloor B$ 取 $B$ 个不同整数为 $I$，使 $Di\bmod p$ 在同一段长至多 $p/(4H^3)$ 内。把 $[0,p)$ 分为 $\lceil4H^3\rceil$ 个等长半开段即可。将这些余数减去它们的最小值，得非负 $s_i$。由 (WC0) 失败，任二者距离 $>H^{120}$。

对任意 $f_{ij}\in k[X,Y]$，$\deg_X f_{ij}< A,\ \deg_Y f_{ij}< b$，不全为零，断言
$$
      \Psi=\sum_{i,j\in I} X^{Di}Y^{Dj} f_{ij}
                   \quad\text{在 }k(C)\text{ 中非零}.              \tag{WC2}
$$
先用 $s_i,s_j$ 替代两个指数，证明每组给定的非零块在 $k$ 上独立。单块非零，因为其 $Y$ 次数条件使 $C\nmid f_{ij}$。如有最短关系，项数 $2\le q\le B^2$，吸收非零常系数，项记为 $M_l f_l$，$M_l$ 为对应单项式。任取前 $q-1$ 项，其次数至多 $A+c+p/(2H^3)<p/c$，由 §3.1 的 Wronskian 可逆。对关系取 $\delta^j,\ j=0,\ldots,q-2$，每列提出 $M_l$，余下元素次数至多 $A+c+cB^2$，因为 $\delta(M_l)/M_l$ 次数至多 $c$。所得齐次阵以 $(M_l)$ 为核向量。Cramer 公式给
$$
    X^a Y^{b'} =Q/R\quad\text{在 } k(C),\quad
      \deg Q,\deg R\le B^2(A+c+cB^2)< H^{65},
$$
其中左边是两个不同块单项式之比，$Q,R$ 在曲线上非零，$H^{120}<\max(|a|,|b'|)\le p/(4H^3)$。

令 $g=(|a|,|b'|)$，取本原方向 $(a/g,b'/g)$ 补成行列式为 1 的两行整数矩阵，以这两个 Laurent 单项式为新坐标 $U,V$。$C$ 在 $V$ 上的指数跨度 $w$ 是支撑上 $(-b'i+aj)/g$ 的跨度。由两条独立支撑差解线性方程，
$$
       \max(|a|,|b'|)/(2cg)\le w\le 2c\max(|a|,|b'|)/g<p .
$$
去除 $V$ 的最低幂后，视为 $k(U)$ 上的多项式，不可约（Laurent 坐标可逆，再用本原性），且次数在 1 至 $p-1$ 之间，故无重根。除有限多个 $U$ 外有 $w$ 个不同非零根，由首项、常数项和判别式即可。因 $g<p$，对一般的 $\lambda\in k^\times$，$U^g=\lambda$ 在该曲线上有 $gw$ 个不同点，若 (WC2) 的反设成立，它们都消去 $Q-\lambda R$，但 $gw>H^{120}/(2c)>c H^{65}$，矛盾。

所以全部替代块的 Wronskian 非零。还原为 $Di,Dj$ 时每列的函数只乘同一单项式和各自的 $p$ 次幂，Wronskian 只乘非零因子（共同单项式用 Leibniz 行变换），得 (WC2)。

### 3.3 消失条件

取 $h=\lfloor B^2/(4c)\rfloor$。对 $\delta^j\Psi,\ 0\le j<h$，先每块提出原 $X^{Di}Y^{Dj}$，再将提出项置为 1，要求所得多项式模 $C$ 为零。对总次 $\le M$ 的式子，模 $C$ 的像维数至多 $c(M+1)$，由扣去 $C$ 的倍式计算。故齐次条件数至多
$$
       hc(A+c+ch+1)< AB^2\le AbB^2 .
$$
可取非零解，按 (WC2) 不恒消，次数 $\le A+c+16D H^3 B$。在每个所计点上提出的幂原本就是 1，由 §3.1 得点数
$$
       \le c^2+c(A+c+16D H^3B)/h\le D/H^4 .
$$
末步用 $h\ge B^2/(5c),\ c\le H^3,\ B\ge H^{15}/2$。

## 4. 一层 Witt 坐标上的任意低次关系（P-NTAIL-623 · PROVED）

仍取 $p>H^{12500}$。在 [FINITE_PLACES §2.1](FINITE_PLACES.md) 的非分歧环中，任取 $C$ 的同次数提升 $\widehat C$。记 $\sigma$ 为 Frobenius，作用到剩余域系数即 $p$ 次幂。$P=(x,y)\in\mu_D^2\cap V(C)$ 的 Teichmüller 提升 $(\hat x,\hat y)$ 为剩余值固定的准确 $D$ 次单位根对，定义
$$
 z(P)=\widehat C(\hat x,\hat y)/p\bmod p,\qquad
 T_C=\frac{\widehat C^\sigma(X^p,Y^p)-\widehat C(X,Y)^p}{p}\bmod p .
                                                                    \tag{WC3}
$$
后一式逐系数可整除。假定 (WC0) 成立。任取线性形式 $x_*=X+aY$ 在 $C$ 上非常数，对任意非零 $F\in k[S,Z]$，$f=\deg F\le H^{231}$，都有
$$
 \boxed{\displaystyle
      \#\{P\in\mu_D^2\cap V(C): F(x_*(P),z(P))=0\}
                                <D/H^{223}.}                      \tag{WC4}
$$
只须证 $f\ge1$。这是对**任一指定提升**的计数，不允许逐点换曲线系数。

### 4.1 读出第二位

有 $z(P)^p=T_C(P)$，因为在提升处 $\sigma$ 把根送到 $p$ 次幂，(WC3) 第二项除以 $p$ 后仍被 $p$ 整除。先对分子求导再除 $p$ 得
$$
               \delta T_C=A_0^p B_0-B_0^p A_0 \quad\bmod C .      \tag{WC5}
$$
该函数非零。事实上 $A_0/B_0$ 非常数，否则由次数有 $A_0-\lambda B_0=\nu C$，两条支撑差的行列式模 $p$ 为零，违反 $p>c^2$。同理 $A_0,B_0$ 都在曲线上非零。因而 $T_C$ 不是 $k(C)^p$ 的元素。$1,T_C,\ldots,T_C^{p-1}$ 在该子域上线性独立。由 $T_C^p$ 在子域中，极小式若次数 $0<r<p$，在大域上为 $(Z-T_C)^r$，其次高项会给 $T_C$ 本身。

每个所计点都消去
$$
                   F^\sigma(X^p+a^pY^p,T_C).
$$
这是模 $C$ 的非零函数，因为 $x_*$ 非常数，各个 $Z$ 系数代入后不全为零且为 $p$ 次幂，$f<p$。由 $\deg T_C\le pc$，点数至多 $c^2pf$。当 $p\le D/H^{500}$ 时已足够。

### 4.2 谐振的两种符号

余下取 $u,v$ 如 (WC0)，记 $b=(uD-v)/p$。有
$$
           1\le b\le H^{532},\quad 1\le |v|\le H^{120},
                     \qquad p\le D H^{32}.
$$
$v=0$ 不可能，因 $p\nmid D,\ u<p$。记 $[n]$ 为两轴取 $n$ 次幂。在 $P$ 上 $[-v]P=[b]P^\sigma$。若两条像曲线 $[-v]C,[b]C^\sigma$ 不相同，所计点数至多 $2 c^2 |v|^3 b$，因为两像次数分别至多 $2c|v|,cb$，而每个像点至多有 $|v|^2$ 个原像。

核实次数。先令 $n>0,\ p\nmid n$。对 $C$ 的所有 $\mu_n^2$ 旋转，每个不同因子只乘一份，得式子在这组旋转下只差常数。无坐标因子，故其所有幂次在每一轴上都是 $n$ 的倍数。写作 $C_n(X^n,Y^n)$，$C_n$ 不可约，因为任意一个因子拉回后包括的旋转集合稳定，非空即为全体。每个环面点可开根，因此 $C_n$ 在环面上精确描述像。若有 $s_n$ 个保持 $C$ 的旋转，则像次数 $nc/s_n$，$1\le s_n\le c^2$，见 [FINITE_PLACES §1.4](FINITE_PLACES.md)。负号用坐标同时求倒数后清掉负幂，次数至多变成两倍。上述两个像若相同，则由 Frobenius 和幂映射交换，迭代得
$$
                   [v^{2j}]C=[b^{2j}]C^{\sigma^{2j}}
                         \qquad (j=1,2,\ldots).
$$
次数公式强迫 $|v|=b$。

所以只需处理 $|v|=b$。令 $\tau=-v/b\in\{-1,1\}$。在各点有
$$
                   X^p=\omega X^\tau,\qquad Y^p=\omega'Y^\tau ,
                           \qquad \omega^b=(\omega')^b=1.          \tag{WC6}
$$
分至多 $b^2$ 片。若该片的映射 $(X,Y)\mapsto(\omega X^\tau,\omega'Y^\tau)$ 不把整条 $C$ 送入 $C^\sigma$，则至多 $2c^2$ 个点。否则
$$
             R(X,Y,Z)=(XY)^f
              F^\sigma(\omega X^\tau+a^p\omega'Y^\tau,Z)
$$
为总次 $r\le3f$ 且在 $k(C)[Z]$ 非零的式子。因为该映射在环面上可逆，像是整条 $C^\sigma$ 的环面部分，$X+a^pY$ 在它上面非常数。我们要控制这一片 $R(X,Y,T_C)=0$ 的点。若 $r=0$ 则没有点。

### 4.3 独立的一套泛点

令 $B=\lfloor H^{2000}\rfloor,\ A=B^2$。在 $k(C)$ 中
$$
             X^i T_C^j,\qquad 0\le i<A,\ 0\le j<B                 \tag{WC7}
$$
在 $k(C)^p$ 上线性独立。这里 $X,T_C$ 都在同一函数域里，一阶导数非零还不能直接说明 (WC7)。

取独立的 $C^\sigma$ 泛点 $(U,V)$，置 $\lambda=A_0^\sigma(U,V),\ \mu=B_0^\sigma(U,V)$。可在先取 $k(C)$ 再取 $C^\sigma$ 函数域的复合域内计算。用到的是代数闭域上的不可约在常数扩域后仍不可约。若有分解，将有限多个系数及使两因子保次的两个非零系数的逆一起生成有限生成的 $k$ 代数，取极大理想，剩余域仍为 $k$（初等证明见 [STAR_JETS §1](STAR_JETS.md)），即可特化回原域，矛盾。特别是 $\lambda/\mu$ 在第一套函数域上非常数。

在该域上添超越元 $Z$，取导子 $\partial=d/dX$，即在第一套坐标中 $\partial=\delta/(X B_0)$，令它消去 $U,V$ 并规定
$$
                    \partial Z=\lambda/X+\mu\,(\partial Y)/Y .
$$
$\partial^p$ 是导子，因为中间二项式系数在特征 $p$ 消失。它消去 $X,U,V$，因 $C_Y\ne0$ 也消去 $Y$。但
$$
 \partial^p Z=(-1)^{p-1}(p-1)!\lambda/X^p+
                        \mu\partial^{p-1}\big((\partial Y)/Y\big)\ne0 ,
$$
用 $\lambda/\mu$ 与第一套坐标独立即可。它也被 $\partial$ 消去，因为 $\partial^p$ 消去 $\partial Z$。对于 $X^i Z^j$ 的常数域关系，反复用 $\partial^p$ 取出最高 $j$ 的项，再用 $\partial$ 取最高 $i$ 项，阶乘均非零，故没有关系。

按 §3.1，$X^i Z^j$ 的 Wronskian 非零。乘导子以 $XB_0$，在第一套上回到 $\delta$，在 $Z$ 上的值是 $\lambda B_0-\mu A_0$。行列式只乘非零因子。同一 $Z$ 换为 $Z+t,\ t\in k$ 是列三角变换，行列式不变，故它不含 $Z$。第一套坐标的次数至多
$$
                    E=AB(A+cAB)\le2c B^6,\qquad cE<p .
$$
因为每取一阶该次数至多加 $c$。把行列式写成 $\sum P_i(X,Y)Q_i(U,V)$，其中 $P_i$ 在第一套曲线上按 $k$ 线性独立，次数至多 $E$，第二套系数在其曲线上不全为零。代 $U=X^p,\ V=Y^p$ 后，这些系数为不全为零的 $p$ 次幂，因为代入在 $C^\sigma$ 函数域上单射（系数取逆 Frobenius 后再整体取 $p$ 次幂）。由 §3.1 对 $P_i$ 的独立性，行列式仍非零。再代 $Z=T_C$，因 (WC5) 得到 (WC7) 的实际 Wronskian。导子消去 $p$ 次幂，故非零给出所需独立性。

### 4.4 片内的 Stepanov

取
$$
      \Psi=\sum_{a<B,\,i<A,\,j<B} d_{aij} X^{pa+i}T_C^j ,
                 \qquad h=\left\lfloor\frac{B^2}{16cr}\right\rfloor .
$$
指标下界均为 0。令 $X^{pa}$ 暂写为 $U^a$，$T_C$ 写为 $Z$，用 §4.3 的延拓 $\delta$（消去第二套，$\delta Z=\lambda B_0-\mu A_0$）取第 $s$ 次，$0\le s<h$。第一套次数至多 $A+cs$，第二套至多 $B+cs$，$Z$ 次数至多 $B$。再用 (WC6) 的右端替代 $U,V$，乘 $(XY)^{B+cs}$，总次至多 $A+4B+4ch$。要求所得式子模 $(C,R)$ 为零，则该片所计点都消去真实的 $\delta^s\Psi$。这里先求导，再按片中特性代入。

三元次数 $\le n$ 在此商中的维数至多 $cr(n+1)$。在所有多项式中扣去两个倍式空间，其交为乘积的倍式空间。因互素，所得维数上界为 $\binom{n+3}3$ 分别作步长 $c,r$ 的两次后差，负次数空间为零，逐个单位差即得。所需线性条件至多
$$
           hcr(A+4B+4ch+1)<2hcr B^2<B^4.
$$
故可取不全零的 $d_{aij}$，由 (WC7) 得 $\Psi$ 在曲线上非零，各个 $i,j$ 下按 $X^p$ 作多项式不会引入新关系。次数至多 $3cpB$。有 $h<p,\ h\ge B^2/(32cr)$，每片命中数至多
$$
                     c^2+96 c^3 r p/B.
$$
加入没有整条像的片，一共不超过 $H^{1064}(2c^2+96c^3 r p/B)< D/H^{223}$，用 $p\le DH^{32},\ r\le3H^{231}$。§4.2 的两个像互异时 $2c^2 |v|^3b$ 也满足此界，得 (WC4)。

### 4.5 数值反查

本目录 `python3 -I -B -S code/witt_probes.py`。对幂指数按特征取余后的 Hasse 列比较 576 次，108 组直线上的普通块独立。另核了支撑为 $(0,0),(a,0),(0,b)$、$(a,b)=1$ 时两种幂的像次数，在 980 个例子中 170 个只比第一次不能判别，迭代能区分。在 $Y=f(X)$ 的一、二、三次例子上以整数卷积逐系数核对 (WC5) 的 24 个多项式恒等式，另核 2416 个非零坐标 Teich 提升点的第二位。72 组小的 (WC7) 方阵以实际截断导数检验满秩，另用 12、36 组整数不等式检验普通与 Witt 构造中的约束数和次数范围。只检验步骤，没有枚举定理参数以下的全部周期，未把 $p$ 的一次约化当成二次精度。
