# 大 top 与大半指数的统一估计

## 1. 跨全部窗的一次 Schur 估计（P-GRH-13 · PROVED）

仍在 [MOMENTS §1](MOMENTS.md) 的原 D-CRIT (12) 接口，固定同一历史。$h,g,M,A,B,C,D,H,f,q,r,I,\kappa$ 的定义同前。本节不需 GRH。任取实数 $Y\ge e^{24}$，令 $U$ 为 $M\ge Y$ 的任意有限惰性面板子集，允许面板中其它素数在任意位置。以下上界一次处理所有 $M$，不按窗开平方相加。

对零目标置 $Z_0=J_0=C$。对非零目标置
$$
 \begin{split}
 a_p&=\begin{cases}41/20,&hg\ge300^3,\\18,&hg<300^3,\end{cases}\\
 Z_1&=\min\{A,\,2+a_p(A^2 B^2/M)^{1/3}\},\\
 J_1&=\min\{A,\,2+18(ABC)^{1/3}\}.
 \end{split}
$$
令 $i=\mathbf1_{z_p\ne0}$，并定义
$$
 L_q=\max(\log Y,\log q),\qquad
 w_i=\frac{\kappa_q I(r)}{M}Z_i,\qquad
 u_i=w_i\cdot\frac{25 J_i\,\tau(r)(\log M)^2}{4(q-1)L_q}.
$$
则
$$
 \boxed{\quad {\cal N}(U)^2\le\sum_{p\in U} b_i(p),
 \quad b_i=\begin{cases}
     u_i,&u_i\le w_i,\\
     2w_i-w_i^2/u_i,&u_i>w_i .
   \end{cases} \quad}                                             \tag{42}
$$
可以逐颗用 $\max_i b_i$ 从而完全摆脱 targets。这个断言估计实际并集在同一历史上的二阶矩，没有改 (9) 的对角。

### 1.1 Brun–Titchmarsh 型单式筛的常数

对奇正整数 $a$ 和实数 $t\ge1$，令 $J(a)=a/\varphi(a)$，有
$$
 \#\{1\le n\le t:\ n\text{ 奇},\ 2a n+1\text{ 素}\}
       \le \frac{4J(a)t}{1+\log t}.                                \tag{43}
$$
为得到较小常数，直接核对 [P135 §2.1 (A11)](../n-tail-20261213/WINDOWS.md) 的单式 Selberg 权。其原结论对偶正 $b,\ t\ge2$ 给 $bi+1$ 的个数上界 $10(b/\varphi(b))t/\log t$。这里取 $b=2a$，仅筛奇 $i$，并改变截断。未核对外部 Brun–Titchmarsh 常数，不以它们为依据。

写 $l=\log t$。$0\le l\le6$ 时用 $(t+1)/2$ 即足够，因 $(1+l)(1+e^{-l})$ 递增。若 $l>6$，取 $z=t^{1/3}$，$\mathcal D$ 为 $\le z$ 且与 $2a$ 互素的平方自由整数。照 (A11)，令
$$
 G=\sum_{\mathcal D}1/\varphi(d),\qquad
 \lambda_d=\frac dG\sum_{d\mid e,\ e\in\mathcal D}
                       \frac{\mu(e/d)\mu(e)}{\varphi(e)} .
$$
这里 $\mu$ 在整数上为 Möbius 函数。P135 的 $\lambda_1=1,|\lambda_d|\le1$ 和
$\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/G$ 只用有限约数封闭性，适用于这个 $z$。对 $[d,e]\mid 2an+1$ 的奇 $n$，CRT 仅一类模 $2[d,e]$，故平方权的总和至多 $t/(2G)+z^2$。素数 $2an+1\le z$ 另付 $z/4+1/2$。

按根基分组，$G\ge\sum_{m\le z,(m,2a)=1}1/m$，因为固定根基 $d$ 的全部倒数和为 $1/\varphi(d)$。依次删去 $2a$ 的素因子，每次至多删当时的 $1/\ell$ 比例。又 $\sum_{m\le z}1/m>\log z+1/2$，因为 $z>e^2>7$，$H_7-\log8>1/2$ 且 $H_k-\log(k+1)$ 递增（$H_k$ 仅在这里是调和数）。故乘以 $(1+l)/t$ 后主项至多 $J(a)(1+l)/(l/3+1/2)<3J(a)$。误差至多
$$
  7(e^{-2}+e^{-4}/4+e^{-6}/2)<1,
$$
因各项在 $l\ge6$ 递减，得到 (43)。

### 1.2 只在惰性素数上放权

以同一奇数 $a$ 和实数 $t\ge1$，有
$$
 \sum_{\substack{n\le t,\ n\text{ 奇}\\ 2an+1\text{ 素}}}I(n)
                      \le6J(a)t .                               \tag{44}
$$
用 $I(n)\le\tau(n)$，约数配对只需按 $d\mid n,\ d\le\sqrt t$ 求和两次。当 $l=\log t\le19$，不筛素数的上界为
$$
 t\sum_{d\le\sqrt t,\ d\text{ 奇}}1/d+\sqrt t
   \le t(1+l/4+e^{-l/2})\le6t .
$$
倒数和的界由首项加步长 2 积分，末式用凸性检查两端。

$l>19$ 时对每个 $d$ 的互补因子使用 (43)（以 $ad$ 代 $a$）。总和除以 $J(a)t$ 后至多
$$
 \frac8{1+l/2}\sum_{d\le\sqrt t,\ d\text{ 奇}}\frac{J(d)}d
 \le 4e\frac{1+l/4}{1+l/2}\le4e\frac{23}{42}<6 .
$$
这里 $J(d)=\sum_{s\mid d}\mu^2(s)/\varphi(s)$，
$$
 \sum_{s\ {\rm odd}}\frac{\mu^2(s)}{s\varphi(s)}
 \le\exp\bigg(\sum_{k\ge1}\frac1{2k(2k+1)}\bigg)=e/2 ,
$$
用 $1/(2k(2k+1))=1/(2k)-1/(2k+1)$ 及交错调和级数。比例随 $l$ 递减。

给定 $a\ge3$ 奇，用 (44) 对 $n\ge\max(1,Y/a)$ 作分部求和。写 $L_a=\max(\log Y,\log a)$。则
$$
 \sum_{\substack{n\text{ 奇},\ an\ge Y\\2an+1\text{ 素}}}
       \frac{I(n)}{an(\log(an))^2}
        \le \frac{6J(a)}a\left(\frac1{L_a}+\frac1{L_a^2}\right)
        \le \frac{25J(a)}{4a L_a}.                              \tag{45}
$$
即从该实下限起把 $1/(t\log^2(at))$ 的负导数乘 $6J(a)t$ 积分，包含下端相等的项。用 $L_a\ge24$。

### 1.3 同时使用整面与条件上界

在同轮的两颗标签（允许相同）上取 $d=(r,r')$。按 [P218 (J1)–(J2)](../n-tail-20261213/PEEL.md) 证明，给定模 $d$ 两个余数后，每颗的完整新块与未读低位合在一起得到两个均匀独立陪集，大小 $x=h/(h,d),\ y=g/(g,d)$。令 $\eta_{p,d}$ 为其条件命中概率。于是
$$
 \int\eta_{p,d}\,d\mu\le Z_i/M,\qquad
 \|\eta_{p,d}\|_\infty\le d J_i/M .
$$
首式取 $d=1$ 计均值。零目标用 $[x,y]=D/d$。非零目标在 $xy\ge300^3$ 时用 P20 (T1)，否则用 $1/\max(x,y)\le18(xy)^{-2/3}$，再以 $4M/p<2$ 及 (J2) 的 $(M/d)^3/(xy)^2\le ABC$ 得到两式。两处均可另用 $d/H$。

在 $P_{q^-}$ 下，用 D-CRIT (4) 先前支撑并的 inflation 转到 Haar，两个新块已经各自平均，余下低位在给定 $d$ 后按 CRT 独立。故
$$
  \mathbb E_{P_{q^-}} \tau_p\tau_{p'}
   \le I([r,r'])\int \eta_{p,d}\eta_{p',d}\,d\mu
   \le I([r,r'])d\frac{\sqrt{Z_iJ_i}}{M}\frac{\sqrt{Z'_{i'}J'_{i'}}}{M'} .
                                                                  \tag{46}
$$
第二步用 Cauchy 和各自的均值乘最大值。自项也成立，此时 $d=r$，只需条件均值平方。

### 1.4 Schur 权与分配

固定 $q$。令 $K_{pt}=I([r,r_t])(r,r_t)$，$g_p=1/(M_p\log^2 M_p)$。用 P209 (W2) 正系数 $j(d)$，$d/I(d)=\sum_{e\mid d}j(e)$，有
$$
 \sum_{t\in U:q_t=q} K_{pt}g_t
 \le I(r)\sum_{d\mid r} j(d) I(d)
     \sum_{\substack{n\text{ 奇},\ qdn\ge Y\\ 2qdn+1\text{ 素}}}
              \frac{I(n)}{qdn\log^2(qdn)}
 \le \frac{25 I(r)\tau(r)}{4(q-1)L_q}.                            \tag{47}
$$
当 $d\mid r_t$ 时 $M_t=qdn$，每个 $n$ 只给一颗素数，且 $r_t\mid dn$。在 (45) 中取 $a=qd$，$q\nmid d$。消去 $J(d)$ 用到
$$
                  j(d)I(d)J(d)/d\le1 .
$$
左边在 $\ell^k$ 处分别为 $(\ell-I(\ell))/(\ell-1)$（$k=1$）或 1（$k>1$），均为非负数。这一步免去了额外的 $M/\varphi(M)$。

对任意 $s_p\in[0,1]$ 以 $x_p=s_p\sqrt{Z_iJ_i}/M_p$ 代入 (46)。用
$$
  2x_p x_t\le x_p^2\,g_t/g_p+x_t^2\,g_p/g_t
$$
及 (47)，乘 $\kappa_q$ 再合并所有轮，得到
$$
 \sum_q\kappa_q\mathbb E_{P_{q^-}}
               \big(\sum_{p\in U:q_p=q}s_p\tau_p\big)^2
             \le\sum_{p\in U}s_p^2 u_i(p).                        \tag{48}
$$

最后若 $0\le\alpha\le1,\ \alpha\le x+y,\ x,y\ge0$，则 $\alpha^2\le 2x+y^2$。当 $\alpha>y$ 用 $\alpha^2-y^2\le 2(\alpha-y)$，否则直接成立。对真实并集比例取 $x=\sum(1-s_p)\tau_p,\ y=\sum s_p\tau_p$。$x$ 用 D-CRIT (4) 和第一矩，$y$ 用 (48)，得
$$
 {\cal N}(U)^2\le\sum_{p\in U}\left(2(1-s_p) w_i+s_p^2 u_i\right).
$$
逐项用 $s_p=\min(1,w_i/u_i)$ 即是 (42)。$s_p$ 只分配估计中的代价，不更改任何目标和实际揭示的事件。这里不需要跨窗三角不等式。若整组只付一次第一矩，仍可直接用 $\sum w_i$。

### 1.5 自检

本目录按 [BRIDGE §2](BRIDGE.md) 准备完数据，最后一次合并取 `bash code/profile.sh 128`，再运行 `python3 -I -B -S code/price.py`。用 P-GRH-05 的有理级数核筛常数，奇数 $1\le a\le53,\ 1\le n<20000$ 的所有素数命中点共 55798 个，逐次核 (43) 和 (44)。另对 10000 个奇数核局部系数恒等式与消去 $J(d)$ 的上界。取 $Y=2^{35}$，在 20289 个边界样本里筛出 14828 颗，按全部同轮配对核 (47)，其中异标签有序项 2774 个。对所有 $7\le p\le180$ 的惰性素数、四类、全部 $d\mid r$ 和所有 targets，核 37634 个非空投影的均值与最大值。最后对 $u_i/w_i=a/b,\ 1\le a,b\le30$ 以及 $s=j/40,\ 0\le j\le40$ 的 36900 次比较核最小值。

## 2. 同时按两轴分裂和短阶高度定价（P-GRH-14 · CONDITIONAL）

本节起，附加假设仅为 $\mathrm{GRH}_{9,25}$。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

令 $X=2^j,\ V=\log X,\ P=1+V,\ L=\log V\ge10$。在 $X<p\le2X$ 上记
$$
 \begin{split}
 R(m)&=\prod_{\ell^a\Vert m}\frac{\ell^{a-1}}{a^4},
      \qquad R(1)=1,\\
 W(p)&=1+B^2/X+\sum_{u\mid A,\ v\mid B}
                (1+R(m))\min(uv,\sqrt X/m),\qquad m=[u,v],\\
 s&=\frac{\log2}{L-3\log L},\qquad
 \epsilon=\frac{42+12\log P}V+\frac{2s(4+\log P)}{L^3}.
 \end{split}                                                       \tag{49}
$$
$W$ 使用每个可分裂因子对，不需要选择唯一的最优一对。$R$ 只给重复幂较多的模数增加权。对每颗标签仍按其目标取 $i=0$ 或 $1$。令 $\mathcal G_j$ 为满足下列条件至少一条的标签。
$$
 \boxed{\qquad
       Z_i\le X^{-\epsilon} W^{1-s}
       \quad\text{或}\quad
       \frac{Z_i J_i}{q-1}\le X^{-\epsilon}W^{1-2s}.
       \qquad}                                                   \tag{50}
$$
于是对任意固定 parity、固定 targets 和任意有限面板，按同一全体历史有
$$
      {\cal N}\left(\bigcup_{j:\,L\ge10}\mathcal G_j\right)
                         <10^{-13}.                              \tag{51}
$$
这里未设 $A,B,C$ 的上限。条件的右边也可换成较小的可算有理数。不想依赖 targets 选择子集时只取 $i=0,1$ 各自都通过 (50) 的标签，可用不同的分支。

### 2.1 估计 W 的均值

固定 $u,v$，用 [P-GRH-05 之后的 (15)](MOMENTS.md) 的 $\zeta_{\mathbb Q(\zeta_m,9^{1/u},25^{1/v})}$ 和加 $\sqrt{-1}$ 的扩域 Dedekind zeta 的 GRH，另计互换 $u,v$ 的轴序。此处 $m=[u,v]$ 奇，$m\mid M$。每对的 $\min(uv,\sqrt X/m)$ 在该窗的总和至多 $2X/(V\varphi(m))+30X/m$，按主项、误差各用一边。对 $m$ 有 $\tau(m^2)=\prod_{\ell^a\Vert m}(2a+1)$ 种 lcm 分解。于是
$$
 \begin{split}
 \sum_{m\le X}\frac{\tau(m^2)}{\varphi(m)}
   &\le(eP)^3,\qquad
 \sum_{m\le X}\frac{\tau(m^2) R(m)}{\varphi(m)}
   \le(e^4P)^4 .
 \end{split}
$$
前式因 $2a+1\le(a+1)(a+2)/2$，用 $\varphi$ 超乘性和 MOMENTS §2.3 的倒数和。后式的 Euler 因子至多
$$
       1+\frac1{\ell-1}\sum_{a\ge1}\frac{2a+1}{a^4}
            \le(1-1/\ell)^{-4}.
$$
保留 $a=1,2$ 两项，之后用从 2 起的积分给级数 $<4$。最后用 P228 §1 的初等乘积界。

此外 $B=M/f<X/f$，每个 $f$ 由 $p\mid(9^f-1)(25^f-1)$ 至多给 $6f/V$ 颗素数，故 $\sum B^2/X\le6X P/V$。合计
$$
         \sum_{X<p\le2X}W(p)\le e^{20} P^4 X.                     \tag{52}
$$
求和始终只过惰性素数。与 [P246 (P3)](../n-tail-20261213/FACTOR_PRICE.md) 的区别在于这里不预留额外模数的长度，不做 $\tau^6$ 的截断装组。以下**直接在所有整数**上付平均矩，释放的长度可用于任意大的 $m$，代价为 (50) 中的 $s$。

### 2.2 inflation 的高矩

有 $s<0.225$。对任意 $r\ge1$，整数 $k\ge1$ 由凸性有 $(1+1/k)^r\le1+(2^r-1)/k$。逐项相乘并用二项式级数非负项，得到
$$
    \sum_{n\le X}\tau(n)^r
      \le X\prod_{\ell\le X}(1-1/\ell)^{-2^r}
      \le X(e^4P)^{2^r}.                                         \tag{53}
$$
前一步用 $\tau(n)^r\le(X/n)\tau(n)^r$。取 $r=1/s$，则 $2^r=V/L^3$。因此 $k=1,2$ 时
$$
 \frac1X\sum_{X<p\le2X} \tau(M)^k W(p)^{1-ks}
 \le (e^4P)^{ks V/L^3}(e^{20}P^4)^{1-ks}.                       \tag{54}
$$
这是 Hölder，$M$ 两两不同。没有在高指标子集上假设 $\tau$ 的条件分布。

### 2.3 结账

在 (42) 固定 $Y=2^{37}$，$\log Y>24$。第一分支用 $b_i\le2w_i$，第二分支用 $b_i\le u_i$。据 $I(r)\le\tau(M)$、$\tau(r)\le\tau(M)$ 和 $\log M<V$，在 (50) 各自条件下依次有
$$
 b_i\le\frac{16}{3X}\tau(M) X^{-\epsilon} W^{1-s},
 \qquad b_i\le\frac{8P^2}{3X}\tau(M)^2 X^{-\epsilon} W^{1-2s}.
$$
由 (54)，单窗合计至多 $8e^{-22}P^{-6}$。在 (42) 直接将全部窗的这些和相加。由于 $\sum_{L\ge10}P^{-6}\le 4(e^{10}-1)^{-5}$，其总和小于 $10^{-26}$，得到 (51)。实际计算指标时如只关心更靠后的窗，可以保留 (54) 的精确费用。

### 2.4 尤其可删去的零目标

置 $a=\log A/V,\ b=\log B/V,\ c=\log C/V$（本小节均为实指数）。设
$$
    c_-=\frac{\epsilon}{1-2s},\qquad
    c_+=\frac{(1-s)/2-\epsilon}{2-s}.
$$
则对全部 $L\ge10$，
$$
 \epsilon<0.014,\qquad c_-<0.026,\qquad c_+>0.21 .
$$
用 $s<0.225$，$\log P\le L+1/V$，各项的上界在 $L=10$ 最大。还有 $s,\epsilon\to0$，故 $c_+\to1/4$。对零目标有
$$
          a\ge c_-,\qquad c\le c_+
                 \quad\Longrightarrow\quad (50).                 \tag{55}
$$
这里允许 $a$ 大于 $1/4$，受限的是 $c$。

若 $c\ge c_-$，取 $u=v=C$，$W\ge\min(C^2,\sqrt X/C)$。两端各升 $1-s$ 后均至少 $C X^\epsilon$，恰是 $c_-\le c\le c_+$。若 $c<c_-$，令 $z=(c+\epsilon)/(1-s)<2c_-<0.052$。若 $a<z$，取 $u=A,v=C$，则 $A^2 C<\sqrt X$，$W\ge AC$。由 $(1-s)a-sc\ge(1-2s)c_-=\epsilon$ 可用第一分支。

最后设 $c<c_-,\ a\ge z$。如果有 $X^z\le m\le X^{1/2-z}$ 的 $m\mid A$，则取 $u=m,v=1$ 即可。否则从 1 开始把带重素因子依次乘入，首次达到 $X^z$ 时乘积必超过 $X^{1/2-z}$。最后乘入的素因子大于 $X^{1/2-2z}$，大于 $C$，故整除 $A/C\mid D$。于是 $q>X^{1/2-2z}$，用
$$
        C^2/(q-1)\le2X^{2c-1/2+2z}\le X^{-\epsilon}
$$
和 $W\ge1$ 即得第二分支。最后一步用 $2c+2z<0.156,\ \log 2/V<0.001$。这就是 (55)。

### 2.5 非零目标、很大的 B 和重复幂

由 $M>X/2$ 可取 $Z_1\le25\max(1,(A^2B^2/X)^{1/3})$。因此非零目标的一个充分判定为
$$
 \max(0,(2a+2b-1)/3)+(\log 25)/V
  \le(1-s)\max\{2b-1,\min(a+c,1/2-a)\}-\epsilon .                 \tag{56}
$$
这里分别用 $B^2/X$ 和 $u=A,v=C$。例如
$$
                  0.115\le a\le0.31,\qquad b\le0.38
$$
满足 (56)。取 $c=0,\ b=0.38$ 作不利端，右边以 $0.775\min(a,1/2-a)-0.014$ 代替，左边对数项上取 $0.001$，两端差为凹函数，只需检验 $a=0.115,0.31$。在右端分别为 $0.13325$ 与 $0.38/3+0.001$。结合 (55)，同一区域内只要 $C\le X^{0.21}$，两类 targets 均通过。

再有两条不分 targets 的判定。第一，$b\ge1/2+(a+\epsilon)/(2(1-s))$ 时，$B^2/X$ 一项已足以承受 $Z_i\le A$。这是极短阶的整除高度在 (49) 中的用途。第二，令 $r_4(C)=\operatorname{rad}(C)\prod_{\ell^k\Vert C}k^4$。若
$$
      C\ge X^{1/6},\qquad A\le X^{-\epsilon}
                 (\sqrt X/r_4(C))^{1-s},
$$
则 $u=v=C$ 处 $R(C)\sqrt X/C=\sqrt X/r_4(C)$，故也可通过。这保留了大公共半指数中的高次幂节省。以上只是 (50) 的若干子集，实际应用可直接用 (49)–(50)。

### 2.6 检查

本目录运行 `python3 -I -B -S code/large.py`。按有理区间验证 $s,\epsilon,c_\pm$ 和总费用。对 45 个 $s$ 值、135 个共同边界、4500 个跳跃情形和 7942 个小指标端点核 (55) 的代数。核前 999 个 lcm 的有序分解数和 3069 个矩系数。取 $j=6,8,\ldots,18$ 的实际惰性标签 14214 个，核 25903 对分裂参数（1188 对 $uv\nmid M$）和 76 个 $C^3\ge\sqrt X$ 的重复幂下界。小窗只检验代数，不作 (51) 的起点。
