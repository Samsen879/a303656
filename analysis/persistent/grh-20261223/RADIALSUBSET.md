# 分开参与方向的素数和只读指数的素数

## 1. 解开联合方向（P-GRH-98 续，PROVED）

§§1–3 不用 GRH。沿用 [RADIALJUMP §§1、3](RADIALJUMP.md) 的扩表与首次非平凡检验，取 $h=\infty$，即每个 $e$ 上 $S$ 取 $e$ 的全部不同素因子。**用 (3340) 原式**，未读方向只在本素数上取均匀列。这里给出 $\mathcal P_\infty(L)$ 的正交分解，目标是使大素数上与方向无关的指数变化可以直接估价。已查本库 [RADIALHAAR](RADIALHAAR.md)、[RADIALDEGREE](RADIALDEGREE.md)、[RADIALMARKOV](RADIALMARKOV.md) 和有关矩阵核的推导，以下核的 $1.23/\ell$ 常数另作证明。

记 $\mathcal L_q$ 为 $q$ 以下奇素数集，$q=P^+(M)>97$，$M=q^a u$。在素数 $\ell\in\mathcal L_q$ 令 $i=I(\ell)$，指数 $b,c\ge0$，
$$
\begin{split}
 d_b&=i^{[b>0]}\ell^{-b},\quad
 k(b,c)=i^{[b+c>0]}\ell^{-\max(b,c)},\\
 H(b,c)&= k(b,c)-d_b d_c,\qquad
 N(b,c)=d_b d_c+H(b,c)/(\ell+1).
\end{split}                                                        \tag{3347}
$$
$H$ 在第零行列为零，正部是 (3308) 的第二核，指数各减 1。$H,N$ 皆逐项非负且正半定。为免混淆，本篇的 $N$ 是核，非避点命题 (N)。记 $U_\ell$ 为 $\ell+1$ 点均匀列，$\xi_{p,\ell}=\nu_{p,\ell}-U_\ell$，在 $\ell\nmid u_p$ 时也定义为零。每个非空 $T\subseteq\mathcal L_q$ 用一张向量表
$$
         F_{q,T}(u)=\sum_{p\in B^+:\ q_p=q,\ u_p=u}
                    q^{-a_p^*}\bigotimes_{\ell\in T}\xi_{p,\ell},
        \qquad a_p^*=v_q(M_p).                                      \tag{3348}
$$
取核的张量积时各坐标分别读 $b=v_\ell(u),c=v_\ell(u')$。记 $\langle F,GF\rangle$ 表示按 $u,u'$ 直接把核系数乘向量内积再求和，**不再加权**。则
$$
 \boxed{\quad\mathcal P_\infty(L)=
    \sum_{q,T\ne\varnothing}
      \left\langle F_{q,T},
             \left(\bigotimes_{\ell\in T}H_\ell
                       \otimes\bigotimes_{\ell\notin T}N_\ell\right)
                         F_{q,T}\right\rangle .\quad}                \tag{3349}
$$
补集都在 $\mathcal L_q$ 取。

**证明。** 在 (3340) 展开 $\bigotimes(U_\ell+\xi_{p,\ell})-U_S$，对应非空 $T\subseteq S$ 的列彼此正交。选入 $T$ 的素数读中心化列，其余选入 $S$ 的各有均匀列内积 $1/(\ell+1)$。两端各去掉 $q^{-a_p^*}$ 后本地系数是 $d_b d_c$。对 $\ell\mid e$ 的正幂求和后，变为
$$
 d_b d_c\big(\ell^{\min(b,c)}/i-1\big)=H(b,c)
                    \quad (b,c\ge1),
$$
若有一端指数为零则为零。因此要求 $\ell\in T$ 给 $H$，其余允许 $\ell\notin S$ 或 $\ell\in S\setminus T$ 给 $N$。这证明 (3349)，没有假定同一颗上不同素数给出的方向互相独立。

## 2. 未参与方向的指数核按素数大小收缩（P-GRH-45 续，PROVED）

用 $h_b,\mu_b,\bar m_b$ 分别记 $H,N,k$ 的行和，$B_\ell$ 为 (3243) 中 $k$ 的总和。置
$$
 \begin{gathered}
 A=1+i/(\ell-1),\qquad Z=i(\ell+1-i)/(\ell-1)^2,\qquad
 B_*=A^2+Z/(\ell+1),\\
 h_0=0,\qquad h_b=i\ell^{-b}\big(b-(i-1)/(\ell-1)\big)\ (b\ge1),\\
 \mu_b=A d_b+h_b/(\ell+1),\qquad
 \bar m_b=\mu_b+\ell h_b/(\ell+1).
 \end{gathered}                                                      \tag{3350}
$$
由 (3309) 或几何和直接得到。$A,Z,B_*$ 是 $d,H,N$ 的总质量。写
$$
         C(b,c)=\mu_b\mu_c/B_*,\quad R=N-C,\quad
         \lambda_\ell=\frac{123}{100\ell}.
$$
则按二次型次序，
$$
            \boxed{\qquad
             0\preceq R\preceq
                 \lambda_\ell(\operatorname{diag}\mu-C).
            \qquad}                                                  \tag{3351}
$$

**证明。** 下界是正半定 $N$ 中对常向量的投影。两边都杀掉常向量，故只需证 $\sum_b\mu_b f_b=0$ 时
$\langle f,Nf\rangle\le\lambda_\ell\sum_b\mu_b f_b^2$。由此零均值和 $H$ 的 Cauchy 不等式，
$$
 \langle f,Nf\rangle
 =\frac{\langle f,Hf\rangle}{\ell+1}
       +\frac{|\sum_b h_b f_b|^2}{(\ell+1)^2 A^2}
 \le \frac{B_*}{(\ell+1)A^2}\langle f,Hf\rangle .                    \tag{3352}
$$
公用权是 $\mu$，所以此处不能直接消去 $d$ 的整项。$H,N$ 的绝对双线性和在 $\ell^2(\mu)$ 上收敛，用 $2|f_bg_c|\le f_b^2+g_c^2$ 与行和即可。

取 $1<r<\ell$。在 $b,c\ge1$，用 $2f_bf_c\le r^{c-b}f_b^2+r^{b-c}f_c^2$，每行的精确倍数为
$$
 \frac{1}{d_b}\sum_{c\ge1}H(b,c)r^{c-b}
     =\frac r{r-1}+\frac r{\ell-r}
         -r^{1-b}\left(\frac1{r-1}+\frac i{\ell-r}\right)=U_b .
$$
代回 (3352)，只须对每个 $b\ge1$ 核对
$$
      \frac{\ell B_*\,U_b}
       {(\ell+1)A^2\big(A+(b-(i-1)/(\ell-1))/(\ell+1)\big)}
                         \le 1.23 .                                 \tag{3353}
$$
若 $\ell\ge101$，取 $r=\sqrt\ell$，$U_b\le(\sqrt\ell+1)/(\sqrt\ell-1)<11/9$。因 $Z=2/(\ell-1)$，$B_*/A^2\le1+1/\ell$，(3353) 成立。以下是所有小素数的核验，$r=\lfloor\sqrt{10000\ell}\rfloor/100$。$1\le b\le8$ 用原式，从 9 起在 $U_b$ 删去减项，分母取 $b=9$。各段最大值向上保留六位小数如下。

|$\ell$|3|5|7|11|13|17|19|23|29|31|37 至 97|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|上界|1.007404|1.119271|1.170288|1.211555|1.219952|1.226682|1.227235|1.225805|1.220433|1.218271|1.192214|

完整有理核验及另外 110 个正定差的重放见 §4。

## 3. 两个支撑截断可以同时做（P-GRH-98 续，PROVED）

记 $\Delta_\mu$ 为对角矩阵，元素 $\mu_b$，$\Delta_h$ 类似。分解 $N=C+R$。对每个非空 $T\subseteq\mathcal L_q$，再取 $E\subseteq\mathcal L_q\setminus T$，包括空集。分配如下三种局部核，乘积的二次型作用在 (3348)。
$$
\begin{array}{c|c|c|c}
 &\ell\in T&\ell\in E&\ell\notin T\cup E\\\hline
 P_{q,T,E}&H&R&C\\
 V_{q,T,E}&\Delta_h&\Delta_\mu-C&C
\end{array}                                                         \tag{3354}
$$
对 $P$ 的一行，非 $T\cup E$ 处的 $C$ 是秩一，所以只要记录
$$
 \sum_{\substack{p\in B^+:\,q_p=q\\
               v_\ell(u_p)=b_\ell\quad(\ell\in T\cup E)}}
 q^{-a_p^*}\left(\prod_{\ell\notin T\cup E}\mu_{\ell,v_\ell(u_p)}\right)
                     \bigotimes_{\ell\in T}\xi_{p,\ell} .            \tag{3355}
$$
乘上 $\prod_{\ell\notin T\cup E}B_{*,\ell}^{-1}$ 的操作是在组成二次型后做一次。只需 $T$ 各处方向，不读 $E$ 的方向，仍须保留补集的公用算术权。$V$ 的同一列也足够。只须有限表中实际允许的指数向量。

令 $\lambda(E)=\prod_{\ell\in E}1.23/\ell$。有
$$
 \begin{split}
 \mathcal P_\infty(L)&=\sum_{q,T,E} P_{q,T,E},\qquad
          0\le P_{q,T,E}\le\lambda(E)V_{q,T,E},\\
 \sum_{q,T,E}V_{q,T,E}&\le\mathfrak V_{s,0}.
 \end{split}                                                         \tag{3356}
$$
第一行由 (3349)、(3351)、$H\preceq\Delta_h$ 及正半定张量积得到，其中 $H$ 的界由行和与对称性。第二行先对各 $E$ 求和使 $T$ 外因子相加为 $\Delta_\mu$。在 (3348) 的固定 $q,u$ 上对 $q^{-a_p^*}$ 加权 Cauchy，固定同一 $M$ 只可能有一颗，故第一因子至多 $1/(q-1)$。对每个端点，$\|\xi_{p,\ell}\|^2\le\ell/(\ell+1)$，对 $T$ 求和并放开空集，该端至多
$$
 \frac1{(q-1)q^{a_p^*}}\prod_{\ell<q}
       \big(\mu_{\ell,b_\ell}+\ell h_{\ell,b_\ell}/(\ell+1)\big)
       =\frac{\prod_{\ell<q}\bar m_{\ell,b_\ell}}{(q-1)q^{a_p^*}} .
$$
$\ell<q$ 只计奇素数，$b_\ell=v_\ell(u_p)$。真实位置全通过 [RADIALPUSH (3275)](RADIALPUSH.md) 的 $\mathcal M_s$，取该式第 0 种权即得 (3356)。

现在给整数 $K\ge1$。对每个 $q$，在 $2<\ell<q$ 取**形式上独立**的指示量 $X_\ell$，参数
$$
        \rho_\ell=\frac{\ell Z_\ell}{(\ell+1)B_\ell}
                  =\frac{\ell\pi_\ell}{\ell+1},\qquad
 \mathcal U_K(Q)=\sum_{97<q\le Q}
         \frac{B_{<q}}{(q-1)^2}
              \Pr\left(\sum_{2<\ell<q}X_\ell\ge K\right) .           \tag{3357}
$$
$\pi_\ell$ 是 (3341) 的数。此处独立性只为表示一个明确的正系数乘积。若 $|T|\ge K$，在上面求 $V$ 的证明中放开筛条件、区间及素性，对所有 $u$ 和 $a_p^*\ge1$ 按正权求和。每个入选的 $\ell$ 上因子为 $\ell Z_\ell/(\ell+1)$，未入选的因子为 $B_{*,\ell}$，相加为 $B_\ell$。故这些 $V$ 的和至多 $\mathcal U_K(Q)$。

给正整数 $k$，取
$$
 \mathcal B=\{(q,T,E):0<|T|<K,\quad\lambda(E)>2^{-k}\},
 \qquad P_{\mathcal B}=\sum_{\mathcal B} P_{q,T,E},\quad
 V_{\mathcal B}=\sum_{\mathcal B} V_{q,T,E}.
$$
合计得同一条件内的双侧界
$$
 \boxed{\quad 0\le\mathcal P_\infty(L)-P_{\mathcal B}
    \le 2^{-k}(\mathfrak V_{s,0}-V_{\mathcal B})+
                        (1-2^{-k})\mathcal U_K(Q).\quad}              \tag{3358}
$$
因为所有未取项先统一按 $2^{-k}V$，其中 $|T|\ge K$ 的再补至 $V$。下界同样重要，不能据此免除对 $P_{\mathcal B}$ 的控制。在 $k=16$ 时，(3355) 只须
$$
              |E|\le5,\qquad \prod_{\ell\in E}\ell<184504,          \tag{3359}
$$
因 $3\cdot5\cdot7\cdot11\cdot13\cdot17=255255>2^{16}1.23^6$，且 $2^{16}1.23^5<184504$。这个乘积界未包含 $T$，也没有给 $E$ 中各个幂次相乘的上界。

## 4. 显式尾表和真实数据（P-GRH-84 续，FINITE COMPUTATION）

本节不用 GRH。对每个 $Q$ 给出 (3357) 的上界，全部乘 $10^{18}$ 后向上取整。

|$K$|$2^{24}$|$2^{28}$|$2^{32}$|$2^{40}$|
|---|---:|---:|---:|---:|
|10|345376287148676|923906643895686|1427845137344809|3213883697725913|
|12|18935000199857|95274264232426|179587533855120|528007248898313|
|14|816113483679|8169243392078|18292795591217|67473434403062|
|16|28275613666|564166349917|1471280171461|6684700215958|
|18|801160402|31227210306|93856396892|521930646522|
|20|18825976|1397296426|4817598503|32748160034|

**重放方法。** 令 $A_0=2^{24}$，取 $t_0=1$、$t_1=\cdots=t_{20}=0$。升序遍历不超过 $A_0$ 的奇素数 $\ell$。先在 $\ell>97$ 时向各累计量加 $t_j/(\ell-1)^2$，再用旧值更新
$$
 t'_0=B_\ell t_0,\qquad
 t'_j=B_{*,\ell} t_j+\ell Z_\ell t_{j-1}/(\ell+1)\quad(j\ge1).
$$
按 (3357) 的指示量是否入选，$t_j$ 正是已用因子全积乘至少 $j$ 次的概率。乘加后每个数向上到 $2^{-102}$ 的倍数。另把 $t_0$ 向下重算得终值严格大于 $516764$。

对更高轮，$Q=2^n$，外层总质量由 (3252) 的证明至多 $.018303938049052$。由 $\rho_\ell\le2/\ell$ 与 [EARLY (65)–(66)](EARLY.md)，$A_0<\ell\le Q$ 的 $\rho_\ell$ 之和至多
$$
                  D_n=2\ln(n/24)+6.22/(24\cdot.693).
$$
欲在新增坐标至少 $r$ 次入选，取全部 $r$ 元子集的指示之和，概率至多 $D_n^r/r!$。故只须给 (3357) 的有限部分再加
$$
           \frac{.018303938049052}{516764}
                     \sum_{r=0}^K t_{K-r}D_n^r/r! .
$$
对 $\ln(n/24)$ 取 $2\sum_{j=1,3,\ldots,39}x^j/j+2x^{41}/(41(1-x^2))$，$x=(n-24)/(n+24)$。以上计算和 (3353) 的有理表在 [radialsubset.py](code/radialsubset.py)，还对 55 个素数的指数 $0,\ldots,9$ 核 110 个正定主块。

**实际四轮。** 对 [RADIALJUMP §2](RADIALJUMP.md) 同一表按 $|T|$ 展开 (3349)。列 I 为所有 $E$ 的总价，列 II 为 $E=\varnothing$ 的总价，列 III 为 I 的异对。以下为 10 类，乘 $10^{27}$ 后向下取整，误差小于 1。

|$\#T$|I|II|III|
|---:|---:|---:|---:|
|1|15008721908979|480415485771|−5055225379|
|2|326190350041193|39158519648841|−3736147540|
|3|3154270609683839|887039472551494|−3224581964|
|4|14936512373742006|6932271606231116|−692515503|
|5|31758039823550650|21116005530680979|47318778|
|6|25855301768819139|21489361981834185|128149|
|7|6513764040633825|5977003958704629|0|
|8|445350397966306|432596067529402|0|

逐对将 $\otimes (N+z H\langle\xi_p,\xi_t\rangle)$ 的局部标量相乘，$z^j$ 系数给第 $j$ 行。列 II 的 $N$ 换为 $C$，未整除任一端的那些素数也须保留 $C(0,0)$。各系数变成有理数后按 $2^{-168}$ 下整，上界另加一单位。三类 I 各自的总价均与 (3345) 的 $h=\infty$ 结果吻合。不能把该短样本的度数分布当作所有轮的估计。

~~~sh
python3 -I -B -S code/radialsubset.py | cmp - code/receipts/radialsubset.txt
# 依 RADIALJUMP §2 先取得同一份首块
python3 -I -B -S code/radialsubsetreal.py | cmp - code/receipts/radialsubsetreal.txt
~~~

## 5. 在桥段内使用（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇的价格和上界表本身不用 GRH。代回 [RADIALJUMP (3346)](RADIALJUMP.md) 的 $R_s,U_>,w_2,t$ 按该文 §3 只用第一族 $(1,1,1)$，再接 (3203) 及 (3337) 时用 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 和 [REPORT §4.1](REPORT.md) 的逐项清单。

取相同 $Q,j_0$ 和核心扩表。在 (3346) 的 $h=\infty$ 版本，可直接换为
$$
        \mathcal P_\infty(L)\ \longleftarrow\
             P_{\mathcal B}+D,\qquad
          D\ge 2^{-k}\mathfrak V_{s,0}+\mathcal U_K(Q) .           \tag{3360}
$$
这是由 (3358) 再略去两个非正修正项所得。也可用原式。相反，单独 $P_{\mathcal B}$ 已超过为联合方向分配的额度时，该分配不能成立。这里**没有证明** $P_{\mathcal B}$ 满足所需的估计。

下表是 10 类。$E$ 乘积列是不含等号的上界，$D$ 向上取整，最后一列另假设 $P_{\mathcal B}\le.02^2$ 后给 (3346) 开根的上界，不含 (3202) 的其余项。为展示保留规模，前两行放宽误差使 $E$ 至多有 3 个成员、乘积小于 477；证明同 (3359)。$K$ 始终是不含等号的 $|T|$ 上界。

|$K$|$k$|$E$ 乘积|$Q$|$j_0$|$10^{18}D$|范数示例|
|---:|---:|---:|---|---:|---:|---:|
|9|8|477|$2^{28}$|160|3899274138837766|.079459165046821|
|10|8|477|$2^{28}$|160|2091095114293398|.065438092224663|
|12|12|9376|$2^{28}$|160|168223543632283|.044578134859484|
|16|16|184504|$2^{28}$|160|5123496312409|.042085301298399|
|16|16|184504|$2^{32}$|192|6030610133953|.038629428128879|
|16|16|184504|$2^{40}$|0|11244030178450|.036929295413484|
|20|20|3631037|$2^{28}$|160|286355419082|.042007328146789|

核验用 (3279)、§4 和 (3346) 的向上端点，从本目录执行

~~~sh
python3 -I -B -S code/radialsubsetcost.py | cmp - code/receipts/radialsubsetcost.txt
~~~
