# 不同素数上两个非零目标的共同命中

## 1. 一个不依赖阶比和 top 的平移交集界（P-GRH-28 续，PROVED）

设 $p,t$ 为**不同**素数，$R=\mathbb F_p\times\mathbb F_t$，以下单位均指 $R^\times$ 的元素。取乘法子群 $\mathcal U,\mathcal V\le R^\times$，大小 $H,G$，在两坐标的投影大小分别为 $h,h'$ 和 $g,g'$。不要求子群循环，也不要求两个投影一一对应。令
$$
 \begin{split}
 c_* &=225\cdot250^6,\\
 \beta_g &=\min\left\{1,\left[c_*
                \left(\frac1g+\frac1{g'}+\frac{G}{pt}\right)\right]^{1/55}\right\},
    &\epsilon_h&=\frac1h+\frac1{h'}-\frac1H .
 \end{split}                                                       \tag{2373}
$$
$\beta_h,\epsilon_g$ 交换两群定义。对任意单位 $a,b$，记
$$
    N=\#\{(x,y)\in a\mathcal U\times b\mathcal V:x+y=1\}.
$$
则
$$
 \boxed{\qquad N(N-H\epsilon_h)\le H G\beta_g,\qquad
                N(N-G\epsilon_g)\le H G\beta_h .\qquad}             \tag{2374}
$$
每个右端均可再按 §2.4 缩小。此式对给定 $p,t$ 的两颗素数**同时**估计。特别，取 $z=\min(g,g',pt/G)$ 有 $\beta_g\le(2^{58}/z)^{1/55}$，因为 $3c_*<2^{58}$。第三个量不能遗漏，整个单位群并不满足按 $\min(g,g')$ 衰减的平移交集界。

§§1–3 的组合估计不用 GRH。查了仓库和其中的文献表，未找到适用于上述两种独立子群、非单位差和显式常数的可核引文。外部原文的访问范围见 [SPLIT §1](SPLIT.md) 与 LOG。关于有限域 sum-product、Plünnecke 估计和乘法子群交集的外部文献在这里均标 UNVERIFIED，不依赖其定理。以下给出所需计数的证明。

## 2. 证明

### 2.1 先固定两个解的比

不同解由第一坐标变量 $x$ 唯一指定。对有序解对取 $w=x/\tilde x\in\mathcal U$。若 $1-w$ 是零因子或为零，则 $w$ 在某个投影为 1。这样的 $w$ 恰有 $H/h+H/h'-1=H\epsilon_h$ 个，固定一个 $x$ 后每个至多给一个搭档。其余的每个 $w$ 都有
$$
             y-w\tilde y=1-w.
$$
于是只须证明，对于任意单位 $w,f$，
$$
 m=\#\{(v,u)\in\mathcal V^2:v-wu=f\},\qquad
                \rho=m/G\quad\Longrightarrow\quad\rho\le\beta_g. \tag{2375}
$$
确实把 $y,\tilde y$ 除以 $b$ 即可用 $f=(1-w)/b$。交换两群给另一式。以下假定 $m>0$。

### 2.2 图上的四步路

以两份 $\mathcal V$ 为左右两侧，连接 $v,u$ 当且仅当 $v-wu\in f\mathcal V$。每点度数为 $m$，因为乘 $\mathcal V$ 中同一元素不改变边，每个右端 $f z$ 各有 $m$ 条边且互不重复。右点 $1$ 的左邻集为 $T$。写 $r(x,z)$ 为左点 $x,z$ 的共同右邻点数。则
$$
           \sum_{x,z\in T}\frac1{r(x,z)}\le G .
$$
每个分母至少为 1。对所有右点的邻集求和，每个有共同邻点的有序左点对正好贡献 1，总和至多 $G^2$，而每个邻集的总和相同。故存在 $A\subset T$，$n=|A|\ge2m/3$，使
$$
          \sum_{z\in T} 1/r(x,z)\le 3/\rho\quad(x\in A).
$$
可取恰好所有通过该不等式的 $x\in T$。对每个 $y\in\mathcal V$，在 $yA\subset yT$ 有一样的估计。令
$$
  \mathcal Y=\{y\in\mathcal V:L_y=|T\cap yT|\ge 3m^2/(5G)\}.
$$
若 $y\in\mathcal Y$，任取 $x\in A,x'\in yA$。以 $z\in T\cap yT$ 为中间左点，连接 $x,x'$ 的四步路数至少
$$
 \sum_z r(x,z)r(x',z)
     \ge\frac{L_y^3}{(\sum_z 1/r(x,z))(\sum_z 1/r(x',z))}
     \ge\frac3{125}\rho^8 G^3.                                    \tag{2376}
$$
第一步是 Hölder。用右邻点 $u,u'$ 把差写为
$$
       x-x'=(x-wu)-(z-wu)+(z-wu')-(x'-wu').
$$
四项全在 $f\mathcal V$ 中。对每个差只选一对表示，则四元组反推差、所选两端、$u,z,u'$，因为 $w$ 是单位。允许路上的点重复。因此
$$
               |A-yA|\le(125/3)\rho^{-8}G\quad(y\in\mathcal Y).
                                                                      \tag{2377}
$$
在 $A\times T$ 中，以 $x/a_0$ 为比的配对，至多 $3m^2/5$ 对的比不在 $\mathcal Y$。因 $n\ge2m/3$，有某个 $a_0\in T$ 使
$$
          Y=\mathcal Y\cap (A/a_0),\qquad |Y|\ge m/15 .            \tag{2378}
$$
这里 $Y$ 是元素集，不是窗的上端。

### 2.3 用四个系数扩张

先给一个加法事实。若有限非空集 $A,S$ 满足 $|A-S|\le K|A|$，则
$$
                          |3S-3S|\le K^6 |A| .                    \tag{2379}
$$
多重和指任意取元素之和。选非空 $B\subset A$ 使 $\lambda=|B-S|/|B|$ 最小。对任意有限 $C=\{c_1,\ldots,c_k\}$，令 $B_i$ 为 $B$ 内满足 $b+c_i\notin\bigcup_{j<i}(B+c_j)$ 的元素。将 $B-S+c_i$ 加到此前各项的并时，至多新加
$$
 |B-S|-|(B\setminus B_i)-S|\le\lambda |B_i|
$$
个元素，因为旧元素减去 $S$ 仍然已覆盖。累加得 $|B-S+C|\le\lambda|B+C|$，三次得 $|B-3S|\le K^3|B|$。对 $3S-3S$ 中每个差预选 $x-y$ 一组表示，$(x-y,b)$ 对应 $(b-y,b-x)$ 可逆。于是 $|3S-3S||B|\le |B-3S|^2$，得 (2379)。

在 $R$ 里考虑
$$
            \mathcal D=\{(a-b)/(c-d):a,b,c,d\in Y,\ c-d\in R^\times\}.
$$
若 $\mathcal D$ 非空且不等于 $R$，必有 $\xi\in\mathcal D$ 而 $\xi+1\notin\mathcal D$。**这里用 $p\ne t$**，因为 $1$ 加法生成整个 $R$。令 $Z=a_0Y\subset A$。对 $x,z\in Z$，$x+(\xi+1)z$ 的每个表示与某个固定表示中的 $z$ 之差都不是单位，否则 $\xi+1$ 在 $\mathcal D$。所以每个值至多有
$$
          \kappa=G/g+G/g'
$$
种表示，允许重复计算两个投影都相等的情况。若 $\mathcal D=R$，对 $\xi$ 在 $R$ 上取均匀平均。$x+(\xi+1)z=x'+(\xi+1)z'$ 中 $z-z'$ 非单位的解至多 $\kappa |Z|^2$ 个，而 $z-z'$ 为单位的解平均至多 $|Z|^4/(pt)$ 个。由平方均值下界，无论哪种情形都有某个 $\xi\in\mathcal D$ 满足
$$
            |A+(\xi+1)A|\ge
                  \frac{(m/15)^2}{\kappa+G^2/(pt)}.               \tag{2380}
$$
当 $\mathcal D$ 为空时，$|Y|\le\kappa$，由 (2378) 直接有 $\rho\le15\kappa/G$，足以推出 (2375)，因为 $0<\rho\le1$。

把 $\xi=(a-b)/(c-d)$ 代入 (2380)，乘单位 $c-d$。令 $S=aA\cup bA\cup cA\cup dA$。所得和集包含于 $3S-3S$。由 (2377)
$$
         |A-S|\le (500/3)\rho^{-8}G\le250\rho^{-9} n .
$$
从而由 (2379) 和 $n\le m$，
$$
          \frac{m^2}{225(\kappa+G^2/(pt))}
                        \le250^6\rho^{-54}m .
$$
代入 $m=\rho G$ 即得 (2375)。

### 2.4 精确的修正项

证明中若把 $\mathcal D=R$ 的情形和 $\mathcal D\ne R$ 分开，还可多省一项。对后者 (2380) 分母只需 $\kappa$，对前者只需 $\kappa+m^2/(pt)$。因此
$$
            \rho^{55}\le c_*\left(1/g+1/g'+\rho^2 G/(pt)\right).
                                                                      \tag{2381}
$$
分母项由 $|Z|\le m$ 得到。用 (2373) 的 $\beta_g$ 在右侧代入一次再开方，或从 1 开始有限次迭代，都给有效上界。对 (2374) 第一式，固定 $w$ 的数量至多 $H(1-\epsilon_h)$，故还可在右侧补乘 $1-\epsilon_h$。若 $g=g'=1$ 等退化情况，(2374) 本来就可只用 $N\le\min(H,G)$。

## 3. 应用于共同低位的 Haar 积分

取两个不同的惰性素数 $p,t$，各有按原问题固定的**非零**目标。取 $h,g,D,n,k,C$ 如 [BARE (1608)](BARE.md)，撇号为 $t$ 端。固定任意 $e\mid(D,D')$，写
$$
  U=(e,h,h'),\quad V=(e,g,g'),\quad s=[U,V],\qquad
  H=\frac{hh'}U,\quad G=\frac{gg'}V .                              \tag{2382}
$$
这两个 $H,G$ 是本节的群大小。给定两轴模 $e$ 的余类，按 [FREQMATCH §2](FREQMATCH.md) 令 $f_{p,e}$ 为 $D$ 乘条件命中比例，平均用 Haar。定义
$$
 W_{pt}(e)=\int f_{p,e} f_{t,e}.
$$
若目标由两条指数幂相加给出，系数取 $3^{c_1},5^{c_2}$，移到一侧时也可带负号。将各端同时除以本端目标，得到 $x+y=1$，两边原系数除目标给出两个单位 $a,b$。取
$$
 \begin{split}
 \mathcal U&=\{(9^i\bmod p,9^{i'}\bmod t):i\equiv i'\bmod e\},\\
 \mathcal V&=\{(25^j\bmod p,25^{j'}\bmod t):j\equiv j'\bmod e\}.
 \end{split}
$$
前者的像恰对应 $i\bmod h,i'\bmod h'$ 满足模 $U$ 同余的对，这是因 $h\mathbb Z+h'\mathbb Z+e\mathbb Z=U\mathbb Z$。第二群同理。因此大小为 (2382)。在共同余类均匀、各端其它位独立的 Haar 积分中，全部相容对等重，因它们是均匀群元的同态像。两轴独立。故
$$
                    W_{pt}(e)=DD'\frac{N}{HG}.                    \tag{2383}
$$
没有引入不同模数的目标之间的概率假设。只在 Haar 积分里共用低位。在同 top 的情形用 $e=(r_p,r_t)$，无需再乘较小的 top 幂或枚举 top 的平移。

置 $\mathcal R(a,b)=(a+\sqrt{a^2+4b})/2$，定义
$$
 \begin{split}
 K^{\rm ring}_{pt}(e)=\min\bigg\{
   &\mathcal R\left(\frac{DD'\epsilon_h}{s G},
            \frac{kk'UV}{s^2}(1-\epsilon_h)\beta_g\right),\\
   &\mathcal R\left(\frac{DD'\epsilon_g}{s H},
            \frac{kk'UV}{s^2}(1-\epsilon_g)\beta_h\right)\bigg\}.
 \end{split}                                                       \tag{2384}
$$
由 $D^2/(hg)=k$，(2374) 及 §2.4 给
$$
                        W_{pt}(e)\le s K^{\rm ring}_{pt}(e).
                                                                      \tag{2385}
$$
可迭代 (2381) 后再代入 (2384)。作为另一选择，去掉两处 $1-\epsilon$，则 (2384) 的每一支随 $e$ 换成约数只会增大。因为 $G,H$ 增大，$\epsilon,\beta$ 不减，$V/s,U/s$ 也不减，后两条分素数看被同一指数截断的两个赋值的差即可。§4 会用含 $1-\epsilon$ 的原式，不需要这种单调性。

### 3.1 有效区间

这里只为显示省多少，先取 $h=g=D,\ h'=g'=D'$。写 $d=\min(D,D')$，$\lambda=\sqrt p/n,\lambda'=\sqrt t/n'$。$m_p,m_t$ 取 [LINECHOICE (2239)](LINECHOICE.md) 的均值上界，两个非零型均获准。由 (2384) 和 $G/(pt)\le1/(4CC'e)$，
$$
    \frac{W_{pt}(e)}e
          \le\frac2d+
          \left(\frac{2^{58}}{\min(d,4CC'e)}\right)^{1/110}.
                                                                      \tag{2386}
$$
尤其当 $4CC'e\ge d$ 时，上界是 $2/d+(2^{58}/d)^{1/110}$。当 $e$ 很小时不能指望均值也按这个幂衰减。可以对全部 $e$ 统一得到
$$
              W_{pt}(e)\le m_p m_t
                    + e\left(\frac2d+2d^{-1/111}\right).
                                                                      \tag{2387}
$$
确实 $4CC'e\ge d^{110/111}$ 时由 (2386) 即得。否则用 [SELECTOR (312)](SELECTOR.md) 中非常数频率的界，常数频率改用实际均值上界，
$$
 W_{pt}(e)-m_pm_t\le(e^2-1)\lambda\lambda'
            \le 3e^2\sqrt{CC'}/d
            <(3/4)e\,d^{-1/111}.
$$
这一步按单颗 Fourier 系数的模上界，两个域的 Jacobi 和之间没有假定独立。

更一般地，若 $e$ 为两阶任一公共约数且两端非零，按 (2385)
$$
 \frac{W_{pt}(e)}s
       \le kk'\left(\frac{k}{D}+\frac{k'}{D'}\right)
          +\sqrt{kk'}\left(\frac{2^{58}}{z}\right)^{1/110},
 \quad z=\min(g,g',4CC'V).
                                                                      \tag{2388}
$$
用到 $D/g,D/h\le k$、$U,V\le s$ 和 $G/(pt)\le 1/(4CC'V)$。亦可交换两轴。这里保留的是 $1/110$ 的幂次，不是说对所有 $k$ 都能带来折扣。

## 4. 原 (12) 的单一算术条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保留原 schedule C、新旧共同全体历史、固定 parity 和每颗素数事先给定的目标。沿用 [FREQMATCH (2248)–(2251)](FREQMATCH.md) 的两份清单、参数和求和。在 $p\ne t$ 且两个非零目标均未付款时，用本篇 $e=(r_p,r_t)$ 和 (2382)。只在 $11$ 型系数作如下替换，此处 $11$ 指两个非零型，与 parity 无关，
$$
 \begin{split}
  K^{\rm new,11}_{pt}(u)=\min\bigg\{ K^{f,11}_{pt}(u),\
     K^{\rm ring}_{pt}(e),\
       \frac{m_pm_t+(UV-1)\lambda\lambda'}s\bigg\}
        \qquad(u\mid e).
 \end{split}                                                        \tag{2389}
$$
$\lambda,\lambda'$ 的定义同 §3.1，不限两阶相等。其余系数不变。若不计算最后一项也可以去掉它。$K^{\rm ring}_{pt}(e)$ 在**所有**允许的 $u$ 上按同一个 $e$ 计算。令 $Z^{\rm new}_c(a)$ 为替换后的 (2250)。则以下一个算术条件足够：
$$
      \boxed{\quad\mathbf S_{\rm GRH}^{\rm ring}\colon\qquad
              \max_c Z^{\rm new}_c(a)/s_c^*\le1\quad}              \tag{2390}
$$
其中按 [UNIONCAP (2209)](UNIONCAP.md) 取任一整行，清单 II 一倍时四列 $s_c^*$ 仍可取 $.03072869,.02613056,.02316964,.02445671$。逐项有 $Z^{\rm new}_c(a)\le Z^f_c(a)$。

证明只改 FREQMATCH §2 的非零异对。$s=s_{11}$。令 $B$ 为 (2389) 后两项的较小者。由 (2385) 和 SELECTOR (312) 有
$$
 \frac{W_{pt}(e)}{I(e)}
     \le \frac{s}{I(s)}\min\{K^{f,11}_{pt}(s),B\}
      \le\sum_{u\mid e}J(u)K^{\rm new,11}_{pt}(u) .
$$
第二步只用 $u\mid s$ 的项，因 $K^{f,11}_{pt}(u)\ge K^{f,11}_{pt}(s)$，且这部分 $J(u)$ 之和为 $s/I(s)$。支付 $I([r_p,r_t])$ 后仍有 (2211) 的逐对式，故其余按 FREQMATCH 和 UNIONCAP 原证。GRH 仅由所选清单继承，其中 (2214) 用第一族 $(1,1,1)$，已付的分裂项及其余 RH 分别如 [UNIONCAP §2.3](UNIONCAP.md) 清单 I 和 II 逐族所列，没有对素数对 $p,t$ 的任何额外 $L$ 函数假设。若 (2390) 成立则得原 (12)、(N)、LP，再加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。**(2390) 未证**。两个零目标不允许除以目标，混合对也缺少两个可逆的右端，故此论证没有减小任何零型项。

## 5. 检查与重放

~~~sh
python3 -I -B -S code/ringpair.py | cmp - code/receipts/ringpair.txt
~~~

在本目录运行。整数检查 $c_*=54931640625000000$，(2376)–(2379) 中的分数及 (2387) 的幂次。在四个不同特征的直积环上取循环子群及全体单位构图，1954 张非空图、3861 个选中乘子、17214 组四步路计数通过。另取短邻集里 53 个可逆差非空的例子，5 个比值集已是整个环。

对 $7\le p<t\le67$ 的所有惰性素数对和每一 $e\mid(D,D')$，取 parity 00，用 fibrekit 算阶。独立比较相容的两轴群元直方图和给定低位后的两张整周期表，44 组全部相等，其中 8 组 $e>1$。对 42528 对非零目标检验 (2383) 所用点数。对解数超过两种投影核大小之和的相应阈值的 15880 组，按两个坐标的重数平方和减去对角核退化解对数。又取其中 72 组枚举所有比值直接比较。全通过。这些小例检查恒等式和常数，$c_*$ 很大，并不表示对这么小的域有数值折扣。

## 6. 三步路径与四个集合（P-GRH-28 续，PROVED）

下面的改进把上面单群的 $1/55$ 换为 $1/28$，常数也变小。记
$$
 \beta_g^+=\min\left\{1,
  \left[\frac{2^{42}}{9}
    \left(\frac1g+\frac1{g'}+\frac{G}{pt}\right)\right]^{1/28}\right\}.
                                                                      \tag{2391}
$$
在 (2374)–(2375) 中均可用 $\beta_g^+$ 换掉 $\beta_g$，另一轴同理。也可把 (2381) 的 $55,c_*$ 换为 $28,2^{42}/9$。本节使用的 $Y,B$ 是新选的集合，不沿用 §2.2 的 $A$ 或 $\mathcal Y$。

### 6.1 只要同时管住四个乘子

保持 §2.2 的图、$T,m,G,\rho,r$。$T$ 是右点 1 的左邻集，所以任一右点 $u$ 的左邻集是 $uT$，左点 $x$ 的右邻集是 $xT^{-1}$。群交换，故**两边的共同邻点数完全相同**，
$$
        r(x,y)=|xT^{-1}\cap yT^{-1}|=|xT\cap yT|.
$$
取
$$
     Y=\left\{z\in T:\sum_{v\in T}\frac1{r(z,v)}
                                      \le\frac4{3\rho}\right\},
        \qquad |Y|\ge m/4 ,
$$
后式由 (2376) 以前的倒数总和界得出。给定任意四个乘子 $a,b,c,d\in Y$（可重），定义
$$
        B=\{x\in T:\ r(x,y)\ge \rho^2G/8
                              \text{ 对各 }y\in\{a,b,c,d\}\}.
$$
每个乘子删掉的 $x$ 至多 $(4/(3\rho))\rho^2G/8=m/6$，所以 $|B|\ge m/3$。允许 $B$ 随四元组变。

对每个选中乘子 $y$、每个 $z\in Y,x\in B$，从左点 $yz$ 到右点 $x$，用 $v\in yT\cap xT$ 作中间左点。以 $u$ 记另一右点，至少有
$$
      \sum_{v\in yT\cap xT}r(yz,v)
          \ge\frac{r(y,x)^2}{\sum_{v\in yT}1/r(yz,v)}
          \ge\frac3{256}\rho^5 G^2                                \tag{2392}
$$
条三步路，因为在分母同时约去 $y$ 就是 $z$ 的通过条件。每个差 $yz-wx$ 选一对端点，三元组
$$
                 (yz-wu,\ v-wu,\ v-wx)\ \in(f\mathcal V)^3
$$
作交错和给差。再由端点和单位 $w$ 还原 $u,v$，所以不同的路给不同三元组。得到
$$
             |yY-wB|\le L:=\frac{256}3\rho^{-5}G
                         \qquad(y=a,b,c,d).                       \tag{2393}
$$

### 6.2 四个和项不收四次并集的系数

写 $S_1=aY,\ S_2=bY,\ S_3=cY,\ S_4=dY$。由 (2379) 的同一证明，把三重和改为二重和，结论的 $K^6$ 相应改为 $K^4$。对任意正整数 $j$，取 $A=(wB)^{\times j}$，$S=\bigcup_{i=1}^4 S_i^{\times j}$ 为直积的并。在直积加法群中
$$
 \begin{split}
 |A-S|&\le4L^j,\\
        |S_1-S_2+S_3-S_4|^j
              &\le|2S-2S|
                \le 4^4 (L^4/|B|^3)^j .
 \end{split}
$$
开 $j$ 次根后取极限，得
$$
     |aY-bY+cY-dY|\le L^4/|B|^3
                   \le (2^{32}/3)\rho^{-23}G .                   \tag{2394}
$$
右端与四元组无关。

### 6.3 让枢轴扩张只用四个和项

对加法差 $\delta$，令 $a_\delta,b_\delta$ 分别数 $Y$ 与 $f\mathcal V$ 内差为 $\delta$ 的有序对。若 $z,z'\in Y$，则 $r(z,z')\le b_{z-z'}$，因为共同右邻点 $u$ 给出不同的对 $(z-wu,z'-wu)$。以下只对 $a_\delta>0$ 求和。由 $Y$ 的通过条件，
$$
   \sum_\delta a_\delta/b_\delta\le4|Y|/(3\rho),\qquad
   \left(\sum_\delta\sqrt{a_\delta}\right)^2
        \le\frac{4|Y|G^2}{3\rho}.
$$
Hölder 给 $(\sum a_\delta)^3\le(\sum\sqrt{a_\delta})^2\sum a_\delta^2$，故 $Y$ 中 $x+z=v+u$ 的解至少 $3\rho |Y|^5/(4G^2)$ 个。某个 $u\in Y$ 满足
$$
               \#\{(x,z)\in Y^2:x+z\in u+Y\}
                   \ge\frac{3\rho |Y|^4}{4G^2}
                   \ge \frac3{1024}\rho^5G^2.                    \tag{2395}
$$

以此处 $Y$ 定义 §2.3 的 $\mathcal D$。若非空且不满，选 $\xi=(a-b)/(c-d)\in\mathcal D,\ \xi+1\notin\mathcal D$。仍用 $p\ne t$。只取 (2395) 这些对，$x+(\xi+1)z$ 的每个值最多出现 $\kappa$ 次。乘 $c-d$ 并平移 $-(c-d)u$ 后，值都在
$$
                    (a-b)z+(c-d)(x+z-u)
                        \ \in\ aY-bY+cY-dY .
$$
由 (2394) 和 (2395) 得 $\rho^{28}\le(2^{42}/9)\kappa/G$。

若 $\mathcal D=R$，直接对 $x+\xi z$ 平均，不加 1。由 (2380) 的碰撞计数，有某个 $\xi$ 使像大小至少 $|Y|^2/(\kappa+m^2/(pt))$。乘分母后的像仍包含于同一四项和，且 $|Y|^2\ge m^2/16\ge(3/1024)\rho^5G^2$。若 $\mathcal D$ 为空直接用 $m/4\le\kappa$。故全部情形均有
$$
             \rho^{28}\le\frac{2^{42}}9
                 \left(\frac1g+\frac1{g'}+\frac{\rho^2G}{pt}\right).
                                                                      \tag{2396}
$$
取 $\rho\le1$ 得 (2391)。也可按 §2.4 迭代。

### 6.4 两个共同阶给出的新幂次

在 (2384) 改用 (2391) 后定义 $K^{+}_{pt}(e)$。交换群也改，(2385)、(2389)、(2390) 原样成立。§3.1 的双满阶情形有
$$
 \begin{split}
  W_{pt}(e)/e &\le 2/d+
        (2^{41}/\min(d,4CC'e))^{1/56},\\
  W_{pt}(e)&\le m_p m_t+e\left(2/d+2d^{-1/57}\right).
 \end{split}                                                        \tag{2397}
$$
这里 $3\cdot2^{42}/9<2^{41}$。第二行按 (2387) 的证明，只须将分界改为 $4CC'e=d^{56/57}$。在 (2388) 中也可把 $58,110$ 依次换成 $41,56$。

## 7. 两轴像群相同时，不需要先取两解的比（P-GRH-28 续，PROVED）

仍在 §3 的两个非零目标、$p\ne t$ 下。令
$$
 c=\#(\theta_p(e)\cap\theta_t(e)),\qquad
             J=\#(\mathcal U\cap\mathcal V).
$$
$\theta_p(e)$ 用 [ANGLES (114)](ANGLES.md) 的定义，允许 $e\mid (D,D')$。则
$$
       \frac J{HG}=\frac{c}{DD'},\qquad
       \frac{W_{pt}(e)}s\le
                \frac{kk'UV}{s c}\min(\beta_h^+,\beta_g^+).
                                                                      \tag{2398}
$$
第一式确实是 (2383) 的同一抽样上，改问两个群元相等的概率。对单端 $9^i=25^j$，所有指数对构成 $(\mathbb Z/D)^2$ 内一个大小 $D$ 的核，在模 $e$ 的像正是 $\theta_p(e)$，每个像元的原像数为 $D/e$。在阶 $D$ 的循环群选生成元，两个指数系数与 $D$ 的总 gcd 为 1，故线性式在各层都满射，且模 $e$ 的每个解都可提升。于是一端在可行低位上条件概率为 $e/D$，两端同时可行的低位有 $c$ 个。这给第一式，没有把实际目标改成零。

将 $a\mathcal U$ 分成 $H/J$ 个 $\mathcal U\cap\mathcal V$ 的陪集，放大成 $\mathcal V$ 的陪集。每个陪集和 $b\mathcal V$ 的有序解数由 (2375)、(2391) 至多为 $G\beta_g^+$。交换两群亦然。以 $J=HGc/(DD')$ 代回 (2383) 得第二式。若 $h=g=D,\ h'=g'=D',\ c=e$，则 $\mathcal U=\mathcal V$，此时
$$
          W_{pt}(e)/e
               \le(2^{41}/\min(d,4CC'e))^{1/28}.
$$
即使 $p,t$ 的实际 parity 使得零型完全不可行，仍然可以计算这两个方向是否相合。反过来，若某个实际目标为零，(2398) 的第二式不适用。

在 (2389) 后两项之外可以再同 (2398) 及 [SELECTOR (312)](SELECTOR.md) 的 $\sqrt{B_p B_t}/s$ 取小。这三者同样都是 $W_{pt}(e)/s$ 的上界，整对先取小才按 $J(u)$ 计价。这里 $B_p$ 是 SELECTOR 的单颗方差系数，和上文的图顶点集 $B$ 无关。没有用一个搭档的 $e$ 约束其它搭档。按 §4 原样接 (2390)。

## 8. 两对真实大素数与重放

### 8.1 先固定阶，再核验素性

下表取 $d=3^i5^j7^k11$，$p=2d+1,\ t=6d+1$，$e=d/11$。此处列 $k$ 只指 7 的指数。**每颗严格证明为惰性素数**。两端的 9、25 的阶分别全为 $d,3d$，故 $Q=11,\ s=e,\ H=G=33d$。上表各界的比较单位为 $10^{-12}$，均指 $W_{pt}(e)/e$ 的上界公式值。以下“下端”指该上界公式的下界，不是真有多少对命中。

|$(i,j,k)$|$d,3d$ 的二进位长|(2384) 上端|(2391) 代入后上端|(312) Jacobi 支下端|(312) $B$ 支下端|
|---|---|---:|---:|---:|---:|
|85,49,0|252,254|293916324328|73324055065|104972776216|26243194054|
|116,86,13|424,426|99719237262|8772489147|104972776216|26243194054|

对 $n=d,3d$，分别对 $a=9,25$ 检查 $a^n=1\bmod (2n+1)$ 以及
$$
      \gcd(a^{n/\ell}-1,2n+1)=1\qquad(\ell\mid n\text{ 为素数}).
$$
故 $2n+1$ 的任一素因子模上的阶为 $n$，从而该素因子大于 $n>\sqrt{2n+1}$。这也说明搜索时概率筛不承担证明。两支上端的根各向上取至 $10^{-30}$。Jacobi 支仅取非常数项给下端，$B$ 支用 $(n-1)/(2n)$ 下界其均值上界，因为平均分配到非零目标时，至少 $n^2-n$ 个点落在其中。直接用 (312) 的 $E^+=(n+1)/2$，两行的 $B$ 支均小于 $.026244$。

第一行两颗均在 $2^{256}$ 以下，两个清单的非零型均未付。新式严格优于 (2249) 本身（这些行 $C=1,\ k_p=k_t=1,\ b_p=b_t=.515$，均值系数大于 $.49$）及 Jacobi 支，但 $B$ 支还要更低。第二行三步界优于这两支，却已在清单 II 被删除。**不重复抵扣**。本表证明了局部上界可严格减小，没有据此减去全尾预算或证明 (2390)。

### 8.2 命令

~~~sh
set -euo pipefail
python3 -I -B -S code/ringthree.py | cmp - code/receipts/ringthree.txt
python3 -I -B -S code/ringwitness.py | cmp - code/receipts/ringwitness.txt
# 以下仅重放候选查找，证明不需 GMP 的概率筛
mkdir -p .work
TMPDIR="$PWD/.work" g++ -O3 -std=c++17 code/ringfind.cpp -lgmpxx -lgmp -o .work/ringfind
timeout 1800 .work/ringfind | cmp - code/receipts/ringfind.txt
~~~

三步脚本用小环上 1954 张图验 (2392)–(2395)，枚举 73454 条三步路，2080 组四项和。另取 $7\le p<t\le300$ 的惰性素数对，179 个 $e>1$ 逐项按真实两轴群和方向式核 (2398) 第一式，11 个有 $\mathcal U=\mathcal V$，5 个有 $1<c<e$。后两组不要求互斥。
