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
