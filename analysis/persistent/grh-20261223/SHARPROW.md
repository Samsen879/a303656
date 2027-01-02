# 在单式筛的两边分摊 inflation，再对全部搭档积分

## 1. 适用于每个奇数的估计（P-GRH-13 续，PROVED）

本篇不调用 GRH。记 $a$ 为任意正奇数，$J(a)=a/\varphi(a)$。所有未特别说明的求和变量为正奇数。取 [PRICE §1](PRICE.md) 的 $I$，即 $I(\ell)=4/3$ 对 $\ell\le31$，$I(\ell)=2$ 对 $\ell>31$，每个不同素因子只乘一次。定义
$$
  B_a(t)=\sum_{\substack{n\le t\\ 2an+1\ {\rm prime}}}I(n).
$$
对实数 $u\ge0$，按首行不大于 $u$ 的最后一项取 $b(u)$，两表接续。

|$u$|0|8|44|50|60|70|80|96|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|$1000b$|1223|1211|1208|1190|1133|1084|1045|997|

|$u$|112|128|144|160|192|224|256|320|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|$1000b$|962|934|912|894|867|848|833|815|

则
$$
  \boxed{\qquad B_a(t)\le b(\ln t)J(a)t\qquad(t\ge1).\qquad}         \tag{3600}
$$
令 $Y\ge1$，$L_a=\max(\ln Y,\ln a)\ge176$。合用全部区间有
$$
 \boxed{\quad
 \sum_{\substack{an\ge Y\\2an+1\ {\rm prime}}}
         \frac{I(n)}{an\ln^2(an)}
        \le\frac{.972764 J(a)}{a L_a} .
 \quad}                                                             \tag{3601}
$$
因此 [PRICE (47)](PRICE.md) 在 $Y\ge e^{176}$ 时可用
$$
      \sum_{t\in U:q_t=q}K_{pt}g_t
          \le \frac{.973 I(r)\tau(r)}{(q-1)L_q} .                   \tag{3602}
$$
原位的 $25/4$ 可统一换成 $.973$，含自身、两端完整历史以及所有不同窗的配对。这里只指 PRICE (42)、(47)–(48) 等从 (45) 直接继承的系数。若另在 Schur 权中加入幂次或其它因子，仍需重新估价。

以下把大区间与短区间都写出。已比对 [P135 §§2.1–2.2](../n-tail-20261213/WINDOWS.md)、PRICE §§1.1–1.4、[LOGGRID §§2–4](LOGGRID.md) 和现有短约数筛。外部 Brun–Titchmarsh 常数未经原文核实，本证只用仓库中给出证明的单式 Selberg 权。

## 2. 一个带周期权的筛

### 2.1 权的定义和分解

在奇数上取乘性函数
$$
  \nu(n)=\prod_{3\le\ell\le31,\ \ell\ {\rm prime}}
                       (2/3)^{\min(2,v_\ell(n))}.
$$
有 $I\le\nu*\nu$，星号表示约数卷积。只须验素幂。大素数处为 $2\le 1+j$（$j\ge1$）；小素数在指数 1、2 上右边为 $4/3,4/3$，指数 $j\ge3$ 时为 $40/27+(j-3)16/81$。对实数 $v\ge0$ 定义
$$
 K(v)=\sup_{c\ge1,\ c\ {\rm odd}}
         \frac1{J(c)e^v}
         \sum_{\substack{n\le e^v\\ 2cn+1\ {\rm prime}}}\nu(n).
$$
$e^vK(v)$ 非减。取较小因子 $d\le \sqrt t$ 并在内和用 $c=ad$，由 $J(ad)\le J(a)J(d)$ 得
$$
       \frac{B_a(t)}{J(a)t}\le
        2\sum_{d\le\sqrt t}\frac{\nu(d)J(d)}d\,K(\ln(t/d)).
                                                                    \tag{3603}
$$
先保留卷积两边的系数，再把小因子和变成积分。内和用不同的上界不会要求各列同取上确界。

### 2.2 对 $K$ 可任选的显式界

令 $P$ 为最小的 $r$ 个奇素数的乘积，$y$ 为最后一个（$r=0$ 取 $P=1,y=0$）。置
$$
   h=\prod_{\ell\mid P,\ \ell\le31}
              \left(1-\frac1{3\ell}-\frac2{9\ell^2}\right),
    \qquad E=(23/9)^{\min(r,10)}2^{(r-10)_+}.
$$
有
$$
\begin{split}
   K(v)&\le \min\{(1+e^{-v})/2,\ 4/(1+v)\},\\
   K(v)&\le\frac{h}{2J(P)}+
                    (E+y/4+1/2)e^{-v},\\
   K(v)&\le\frac{h}{\ln z+1/2}+(Ez^2+z)e^{-v}
                          \quad(z\ge\max(8,y)).
\end{split}                                                         \tag{3604}
$$
第一行来自奇数个数和 [PRICE (43)](PRICE.md)。为证后两行，将 $\nu$ 中不属于 $P$ 的因子去掉，在其余位置同时要求 $(2cn+1,P)=1$。对每个 $\ell\mid P$，保留的单个系数为
$$
   1-\mathbf1_{\ell\mid 2cn+1}
     -\mathbf1_{\ell\le31}\left(\tfrac13\mathbf1_{\ell\mid n}
                          +\tfrac29\mathbf1_{\ell^2\mid n}\right).
$$
两类余数不相交。若 $\ell\mid c$，第一指示恒为零。在全部整数上的平均 $\Delta$ 为局部平均的积，每个局部平均是
$1-\mathbf1_{\ell\nmid c}/\ell-\mathbf1_{\ell\le31}(1/(3\ell)+2/(9\ell^2))$。
因而
$$
      \Delta\le h\,J(c)/J(cP).
$$
这是逐素数用 $1-x-y\le(1-x)(1-y)$。若另有 $(m,2cP)=1$、$m\mid 2cn+1$，在奇数 $n\le e^v$ 上总和为 $\Delta e^v/(2m)$ 加一个绝对值至多 $E$ 的误差。确实展开后每一项是一个剩余类或空类，绝对系数和至多 $E$。因此取 $m=1$，补回 $2cn+1\le y$ 的至多 $y/4+1/2$ 个奇数，即得第二行，已用 $J(cP)\ge J(P)$。

取 [PRICE §1.1](PRICE.md) 的平方权，将其平方自由支撑取为 $d\le z,\ (d,2cP)=1$。用 $m=[d,d']$，$|\lambda_d|\le1$，首项为 $\Delta e^v/(2G)$，误差至多 $Ez^2$，其中 $G=\sum 1/\varphi(d)$ 只在支撑上求和。按根基分组给
$G\ge(\ln z+1/2)/(2J(cP))$，与 PRICE 中删去 $2a$ 的各素因子相同。因 $z\ge y$，所有可能漏掉的素数都不大于 $z$，另付 $z$ 已足够。除以 $J(c)e^v$ 得末行。三个上界在固定 $r,z$ 时均非增。

## 3. 外侧求和与中心附近的小约数

令 $P_0$ 为前十个奇素数之积，记
$$
 B(n)=\nu(n)\prod_{\ell\mid(n,P_0)}\frac\ell{\ell-1},
\quad C(x)=\sum_{n\le x}B(n),\quad
           c_0=.394,\quad a_0=.88,\quad S_0=1.017 .
$$
则
$$
 C(x)\le c_0 x+a_0\quad(x\ge1),\qquad
 \sum_{(s,P_0)=1}\frac{\mu^2(s)}{s\varphi(s)}\le S_0.                 \tag{3605}
$$
前者只在 $x<40000$ 枚举奇整数跳点，$\max(C(n)-c_0n)<.879891$。其上用
$$
 B(n)=\prod_{\ell\mid P_0}(1-d_\ell\mathbf1_{\ell\mid n}
                               -e_\ell\mathbf1_{\ell^2\mid n}),
 \quad d_\ell=1-\frac{2\ell}{3(\ell-1)},\quad
 e_\ell=\frac{2\ell}{9(\ell-1)} .
$$
非负的 $d_\ell,e_\ell$ 使绝对系数和等于 $\prod(1+d_\ell+e_\ell)$。每一个整除条件数奇数时误差至多 $1/2$。故斜率 $\frac12\prod(1-d_\ell/\ell-e_\ell/\ell^2)<.393247$，截距至多 $27.887$，足以从 40000 起接上。后式左边取对数，至多 $\sum_{k\ge16}1/(4k^2)\le17/1024$，取指数即可。

现令 $u=\ln t\ge8$。在 (3603) 展开
$$
   \nu(d)J(d)=B(d)\!\sum_{\substack{s\mid d\\(s,P_0)=1}}
                              \frac{\mu^2(s)}{\varphi(s)} .
$$
写 $d=sn$，$B(sn)=B(n)$。对固定 $s\le e^{u/2}$ 置 $w=u-\ln s$，$1\le x\le e^{w-u/2}$ 上 $f(x)=K(w-\ln x)/x$ 非增，因为 $e^v K(v)$ 非减。注意这句话用的是原始 $K$，没有假设拼接的上界给出非增的 $f$。由 (3605) 对前缀用分部求和（也可逐个水平集比较），得到
$$
      \sum_{n\le e^{w-u/2}} B(n)f(n)
       \le(c_0+a_0)K(w)+c_0\int_{u/2}^w K(v)\,dv .                  \tag{3606}
$$
对 $s=1$，另取 $Z=49<e^4$。精确留下前 $Z$ 以内的和，用 $C(x)-C(Z)\le c_0(x-Z)+c_0 Z+a_0-C(Z)$ 于其后，改得
$$
     \sum_{n\le Z} \frac{B(n)}n K(u-\ln n)
           +\frac{c_0 Z+a_0-C(Z)}Z K(u-\ln Z)
           + c_0\int_{u/2}^{u-\ln Z} K(v)\,dv .                     \tag{3607}
$$
两项积分对不连续的 $K$ 同样适用，因闭区间端点值仅另作用于明确写出的点质量。

## 4. 全部实数区间的数值证书

### 4.1 有限网格

$0\le u<8$ 直接对 $n\le3000$ 的奇数用 $\sum_{d\le n} I(d)/n$，最大值小于 $1.222239$，$e^8<3000$。余下至 $512$ 取网格宽度 $1/16$。文件 [sharprow-index.txt](code/receipts/sharprow-index.txt) 每一行是四个整数 $m,r,i,t_m$，表示
$$
        K(v)\le k_m=10^{-16}t_m\quad(v\ge m/16),\qquad
                          0\le m\le8192 .                            \tag{3608}
$$
逐行使用 (3604)，在 $v=m/16$ 检验即可。$r=-1,-2$ 依次指第一行的两种上界；$r>0,i=0$ 用第二行；$r\ge0,i>0$ 用第三行，取 $z=e^{i/16}$。其中 $r\le40$，第三种 $r\le10$。表中参数仅为可行证书，计算不依赖搜索到最优值。

取 $8\le u<512$，$j=\lfloor16u\rfloor$。在 (3607) 用 $k_{j-\lceil16\ln n\rceil}$ 代替 $K(u-\ln n)$，第二项同样取 $n=Z$。末项的积分上界为
$$
              \frac1{16}\sum_{m=\lfloor j/2\rfloor}^{j-\lfloor16\ln Z\rfloor} k_m .
$$
在其后加上其它 $s$ 的和，由 (3605)、(3606) 至多另加
$$
        (S_0-1)\left((c_0+a_0)k_{\lfloor j/2\rfloor}
                      +\frac{c_0}{16}
                        \sum_{m=\lfloor j/2\rfloor}^j k_m\right).
$$
合计乘 2，核对 8064 个 $j$ 均严格小于 §1 相应的 $b(j/16)$，最大值小于 $1.210026$。上界对网格内部也成立，末端的格一次计满。

### 4.2 无穷部分

若 $u\ge512$，只需 $v\ge256$。在 (3604) 末行取 $r=10,\ \gamma=23/50,\ \ln z=\gamma(v+1)-1/2$。于是
$$
 (v+1)K(v)\le h/\gamma+(v+1)(Ez^2+z)e^{-v}<1.44 .
$$
误差两项都递减，在 256 代入后全式小于 $1.439283$。现在对所有 $s$ 使用 (3606)，故 (3603) 右边至多
$$
       2 S_0\cdot1.44\left(\frac{c_0+a_0}{257}+c_0\ln 2\right)
                            <.814419<.815.                           \tag{3609}
$$
这给 (3600) 的末段。

## 5. 同一行取到无穷

按 [PRICE (45)](PRICE.md) 的积分，写 $t_0=\max(1,Y/a)$，$t=t_0 e^x$。在 $n\ge t_0$ 上求和，取 $B_a(t)$ 乘以 $1/(at\ln^2(at))$ 负导数积分，允许从下端起已包含更小的点。$b$ 非增，$b(\ln t)\le b(x)$。除以 $J(a)/(a L_a)$ 后得到
$$
 \int_0^\infty b(x)L_a
          \left((L_a+x)^{-2}+2(L_a+x)^{-3}\right)dx .
$$
以 $x=L_a y$ 换元，$b(L_a y)$ 及新密度 $(1+y)^{-2}+2L_a^{-1}(1+y)^{-3}$ 均随 $L_a$ 非增，故代 176 即可。在表中相邻两起点 $v,w$ 上为
$$
 b(v)\,[Q(v)-Q(w)],\qquad
 Q(x)=176/(176+x)+176/(176+x)^2,\quad Q(\infty)=0 .
$$
总和小于 $.972763611325151$，这证明 (3601)。在 (47) 的推导用 $a=qd$，$J(qd)/q=J(d)/(q-1)$，$L_a\ge L_q$，以及 $j(d)I(d)J(d)/d\le1$，即得 (3602)。此处 $j(d)$ 指 [PRICE §1.4](PRICE.md) 的卷积权。

## 6. 重放

~~~sh
set -euo pipefail
python3 -I -B -S code/sharprow.py --index | cmp - code/receipts/sharprow-index.txt
python3 -I -B -S code/sharprow.py | cmp - code/receipts/sharprow.txt
python3 -I -B -S code/sharprowaudit.py | cmp - code/receipts/sharprowaudit.txt
~~~

第一程序使用分数、$10^{-60}$ 上整和 moments 的级数界。复核程序不导入它，直接读取 (3608) 的四列，以交错级数夹 $e^{-1/16}$，在 $10^{-48}$ 网格逐步定向乘法，另算全部上界、各个对数的网格位置和余项。44 行用基本估计，398 行用小素数筛，7751 行用平方权。另在 $1\le n<8500$ 的全部 4250 个奇数检查 $I\le\nu*\nu$，并对每个 $1\le a\le151$ 的奇数逐前缀检查两个带权计数，共 323000 组。
