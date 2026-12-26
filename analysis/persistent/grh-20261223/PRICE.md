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
