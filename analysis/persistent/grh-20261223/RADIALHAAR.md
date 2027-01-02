# 将每个素数上的全部指数换成分层整除检验

## 1. 两个一维核与正交基（P-GRH-45 续，PROVED）

§§1–4 不用 GRH。这里在 [RADIALMARKOV §2](RADIALMARKOV.md) 的整素数投影之外还按指数截断。第二个核用在 [RADIALLEAD (3287)](RADIALLEAD.md) 的最大素因子上。检查了现有关于分层、Markov 核及局部正交差的证明，未找到这两个核的下列数值界；外部文献访问情况同 SPLIT。给出完整证明。

取奇素数 $l$，$x=1/l,\ t=1/(l-1),\ i=I(l)$。在 $a,b\ge0$ 上定义
$$
 k_0(a,b)=i^{[a+b>0]} x^{\max(a,b)},\qquad
 k_1(a,b)=i x^{1+\max(a,b)}-i^2 x^{2+a+b}.                           \tag{3308}
$$
$k_0$ 是 (3243) 的核。$k_1$ 是去掉 $a=0$ 的 Schur 补，即 $k_0(a+1,b+1)-k_0(a+1,0)k_0(0,b+1)$。故都正半定，也都逐项非负。下文固定 $z\in\{0,1\}$，省去下标 $z$；定义
$$
 \begin{split}
 U&=i(1+t)x^z,\quad s=(2-zi)t,\quad R_a=a-zi t(1-x^a),\\
 m_a&=\sum_b k(a,b),\quad T_h=\sum_{a\ge h}m_a,\quad
 K_{a,b}=\sum_{j\ge a,k'\ge b} k(j,k').
 \end{split}
$$
有
$$
 \begin{array}{ll}
 T_h=U x^h (h+1+s),&\text{例外 } z=h=0\text{ 时 }T_0=B_l\text{ 用 (3243)},\\
 K_{a,b}=T_b-U x^b R_a &(0\le a\le b),\\
 m_a=i x^{a+1}(a+1-(i-1)t)&(z=1).
 \end{array}                                                         \tag{3309}
$$
由几何级数直接相加。具体地 $k_0$ 的行和是 (3243)，$k_1$ 的行和由该行减去 $i x^{a+1}(1+it)$ 得到。$K_{a,b}$ 从 $T_b$ 中逐行去掉前 $a$ 行，这些行的尾和是 $Ux^b(1-zi x^{j+1})$，$0\le j<a$。$k_1$ 的 $a$ 对应原来指数 $a+1$。

记 $\psi_0=1,D_0=T_0$。在 $h\ge1$ 处置
$$
 p_h=T_h/T_{h-1},\qquad
 \psi_h(a)=\mathbf1_{a\ge h}-p_h\mathbf1_{a\ge h-1},\qquad
 D_h=T_h(1-p_h).                                                       \tag{3310}
$$
在未归一化的 $\ell^2(m)$ 中，$\psi_h$ 的范数平方为 $D_h$，而且它们构成正交基。每个新向量支撑在 $a\ge h-1$，在此均值为零，其前的各列在这段为常数。各尾指示从首个常数逐一恢复，所以所有单点指示都在张成中。

## 2. 每层的收缩率（P-GRH-45 续，PROVED）

以下 $\gamma_z(l,0)=1$。对 $h\ge1$，下面给出有理数 $\gamma_z(l,h)$。对任意有限维实向量值 $F\in\ell^2(m)$ 有
$$
 \boxed{\quad
 0\le\sum_{a,b} k(a,b)\langle F(a),F(b)\rangle
   \le\sum_{h\ge0}\frac{\gamma_z(l,h)}{D_h}
                  \left\|\sum_a m_a\psi_h(a)F(a)\right\|^2 .\quad}     \tag{3311}
$$
系数满足
$$
 \begin{split}
 \gamma_0(l,h)&\le1/2,\qquad \gamma_1(l,h)\le .63 ,\\
 \gamma_z(l,h)&\le
     \begin{cases}
         (h+1)^{-1/2},&l\le31,\\
         (h+1)^{-4/5},&l>31 .
     \end{cases}
 \end{split}                                                         \tag{3312}
$$
(3312) 中 $h\ge1$。不能对第二个核也直接用第一个核的常数。例如 $l=3$ 的第二个核的下文 Schur 行上界在 $h=1$ 处超过 .62。

### 2.1 正交基上的矩阵

设 $E_{h,j}=\sum_{a,b}k(a,b)\psi_h(a)\psi_j(b)$。$E_{0,0}=T_0$，常数与其余交叉为零。$A_h=R_h-p_h R_{h-1}$。对 $1\le h<j$，由 (3309) 作两次差分，
$$
 E_{h,j}=\frac{T_j A_h}{(j+s)(j+1+s)}
        =\frac{Ux^j A_h}{j+s},\qquad
 E_{h,h}=K_{h,h}-2p_h K_{h-1,h}+p_h^2 K_{h-1,h-1}.                    \tag{3313}
$$
$R_h-R_{h-1}=1-zi x^h>0$，故 $A_h>0$。取 $c=3/2$ 若 $l\le31$，否则 $c=7/2$。对展开 $F=\sum_h f_h\psi_h$ 中两不同正层的交叉用
$2\langle f_h,f_j\rangle\le c^{j-h}\|f_h\|^2+c^{h-j}\|f_j\|^2$。故只需 $\gamma_z(l,h)$ 不小于
$$
 g_h=\frac{U x^h}{D_h}\left[
   \frac{E_{h,h}}{Ux^h}
  +\frac1{h+s}\sum_{b=1}^{h-1}A_b c^{b-h}
  +A_h\sum_{d\ge1}\frac{(cx)^d}{h+s+d}\right].                       \tag{3314}
$$
先对有限展开作此比较。两侧连续，因为左侧由行和及 $2|\langle v,w\rangle|\le\|v\|^2+\|w\|^2$ 控制，右侧用 (3312) 及正交性，故极限合法。

### 2.2 给出有理数及统一界

当 $l\le31$ 且 $1\le h\le16$，直接用 (3314)，将末和换成
$$
             \sum_{d=1}^{11}\frac{(cx)^d}{h+s+d}
                 +\frac{(cx)^{12}}{(1-cx)(h+s+12)} .                  \tag{3315}
$$
这就是这些 $\gamma_z(l,h)$。有限的 320 次有理计算见 §4。其余层先用以下通用估计。除 $z=0,h=1$ 以外，
$$
 p_h=x\frac{h+1+s}{h+s}\in[x,2x],\quad
 \frac{D_h}{Ux^h}=(1-x)(h+1+s)\left(1-\frac{t}{h+s}\right),\quad
             E_{h,h}\le(1-x)Ux^h .                                    \tag{3316}
$$
前两式由 (3309) 直接得。对最后一式，把 (3313) 展开并除以 $Ux^h$，得到
$$
 1+2t-2p_h(2+2t)+l p_h^2(1+2t)
                   -z l i t x^{h-1}(p_h-x)^2 .
$$
删去最后一个非正项后，代 $p_h=x$ 得 $1-x$，代 $p_h$ 与代 $x$ 的差为
$(p_h-x)[-4-4t+l(p_h+x)(1+2t)]\le0$，因 $2t\le1$。所有 $h\ge1$ 都有
$A_h\le h-(h-1)p_h\le(1-x)(h+t)$，其中 $h=1$ 不用 $p_h\ge x$。因此在 (3316) 的范围内，
$$
 g_h\le\frac{
     1+\sum_{b=1}^{h-1}(b+t)c^{b-h}/h
       +(h+t)c/((h+1)(l-c))}
    {(h+1)(1-t/h)}
 \le\frac{1+1/(c-1)+c/(l-c)}{(h+1)(1-t/h)} .                           \tag{3317}
$$
这里第二个不等式用了 $b+t\le h$。

* 对 $l\le31,\ h\ge17$，取 $\gamma_z(l,h)=4/((h+1)(1-1/(2h)))$。在 $h=17$ 即有 $[4/(1-1/34)]^2<18$，随后也满足 (3312)。
* 对 $l\ge37$，先排除 $z=0,h=1$。在 $1\le h\le9$ 用 (3317) 中间式代 $l=37,\ t=1/36$ 作为 $\gamma$。其第 1 项小于 .542，其余项小于 .412，九项均有 $\gamma^5(h+1)^4<.974$。$h\ge10$ 取 $1.51/((h+1)(1-1/(36h)))$。有 $1+2/5+7/67<1.51$，且 $[1.51/(1-1/360)]^5<11$。
* 对 $l\ge37,\ z=0,\ h=1$，取 $\gamma=1/2-1/(3l)$。此时 $p_1=4x/(1+4x-x^2)$，按 (3313)–(3314)，
$$
 (1-p_1)(1/2-g_1)
 \ \ge\ \frac{p_1}2-\frac x2-\frac{7x(1-x)^2}{8(1-7x/2)}
 \ >\ x/3 .
$$
第一步因为 $A_1=1,\ 2+s=2/(1-x)$，末和分母取 $2+s$。第二步用 $(1-x)^2/(1-7x/2)\le21/20$，等价于 $x(67/40+x)\le1/20$，以及 $74/41-1/2-(7/8)(21/20)>1/3$。第 1 层也满足 (3312)。

## 3. 单素数混合幂偏差只需一族线性检验（P-GRH-98 续，PROVED）

仍不用 GRH。令 $B^+$ 为 [RADIALLEAD §2](RADIALLEAD.md) 的任意固定有限表，按同一 parity 只选活跃者，$q=P^+(M)>97,\ M=q^a u$。使用 (3286) 的实际向量 $\xi_{p,\ell}$。设 $\ell<q$ 也是奇素数，分解
$$
           u=\ell v y,\qquad P^+(v)\le\ell,\quad P^-(y)>\ell
                 \qquad(\ell\mid u),
$$
$1$ 的两种支撑条件均视为满足。对每个 $q,\ell$，在所有 $v$ 上取向量列
$$
 F(v)=\sum_{\substack{p\in B^+,\,q_p=q\\ u_p=\ell v y,\ P^-(y)>\ell}}
                     \frac{I(y)}{q^a y}\,\xi_{p,\ell}.               \tag{3318}
$$
式中 $q_p$ 按 $M$ 取。对奇素数 $l\le\ell$，使用 (3308)–(3312) 的第 $z=[l=\ell]$ 种局部量，每个量均标上 $l$。对所有只含这些素数的正整数 $d$，写
$$
\begin{split}
 m(v)&=\prod_{l\le\ell}m_{l,v_l(v)},\quad D(d)=\prod_{l\le\ell}D_{l,v_l(d)},\quad
 \gamma(d)=\prod_{l\le\ell}\gamma_{[l=\ell]}(l,v_l(d)),\\
 \Psi_d(v)&=\prod_{l\le\ell}\psi_{l,v_l(d)}(v_l(v)),\quad
 L_{q,\ell,d}=\sum_v m(v)\Psi_d(v) F(v),\quad
 V_{q,\ell,d}=\|L_{q,\ell,d}\|^2/D(d).
\end{split}                                                         \tag{3319}
$$
所有乘积包括零指数。$D(d)$ 在这里是正交基的平方范数，无关乎 $D_p$。只对 $l^h\Vert d$ 的正层使用非恒定检验 $\mathbf1_{l^h\mid v}-p_h\mathbf1_{l^{h-1}\mid v}$。不按每个精确指数单独保留一整列。公因子 $m(v)$ 仍须保留，不能将 $L$ 当作无权分裂计数。

对任一整数 $k\ge1$，设
$$
  \mathcal H_k=\sum_{\substack{q,\ell,d\\\gamma(d)>2^{-k}}}
             \big(\gamma(d)-2^{-k}\big)V_{q,\ell,d}.
$$
则
$$
 \boxed{\quad P_1(B^+)
   \ \le\ \sum_{q,\ell,d}\gamma(d)V_{q,\ell,d}
   \ \le\ \mathcal H_k+2^{-k}\mathfrak V_{s,0} .\quad}                \tag{3320}
$$
常数 $\mathfrak V_{s,0}$ 取 [RADIALPUSH (3275)、(3279)](RADIALPUSH.md) 的**第 0 种**单端价。这里每个 $q,\ell$ 的保留检验数有限，即使不先限制 $M$ 也如此。确切地，写 $d=d_0d_1$，$d_0$ 只含 $l\le31$，$d_1$ 只含 $l>31$，$\tau$ 表示约数个数。保留 $d$ 必有
$$
 \boxed{\quad
   \omega(d)\le k,\qquad
   \omega(d)=k\ \Longrightarrow\ \ell\mid d,\qquad
   \tau(d_0)^5\tau(d_1)^8 < 2^{10k} .\quad}                           \tag{3321}
$$
特别每个指数也有上限。这是 (3312) 的直接乘积。$k=16$ 时 $d_0=1$ 的检验还须 $\tau(d_1)<2^{20}$。各列本身对所有候选端点求和，包括未出现在 $d$ 的因子。

### 3.1 最大素数与其余共同乘子

在 (3287) 固定 $q$ 与 $\ell=P^+(e)$，对两个端点设 $g=(u,u')$。将所有这类 $e\mid g$ 的 $j(e)$ 加起来得
$$
  \frac{g_{<\ell}}{I(g_{<\ell})}
       \big(\ell^{v_\ell(g)}/I(\ell)-1\big),
$$
这里要求 $\ell\mid g$，否则取零。前者来自 $\sum_{d\mid n}j(d)=n/I(n)$，后者排除 0 次幂。在两端的系数 $I(u)/M$ 中取出 (3318) 的因子后，较小素数各给 $k_0$，而 $\ell$ 给出 (3308) 的 $k_1$，包括那个减项。因此这批行的精确平方价为
$$
 \sum_{v,v'}\langle F(v),F(v')\rangle
             \prod_{l\le\ell} k_{[l=\ell]}(v_l(v),v_l(v')).           \tag{3322}
$$
由 (3311) 的二次型顺序取张量积，结论即 (3320) 第一式。确实每次只替一因子，两侧其余因子为正半定；先用有限个简单张量，随后由有界性延拓。同时 Parseval 给
$\sum_d V_{q,\ell,d}=\sum_v m(v)\|F(v)\|^2$。

### 3.2 多个最大素数只付一次单端价

对每个 $l<q$ 的**普通**核记 $a_l(b)=I(l)^{[b>0]} l^{-b}$，$\overline m_l(b)$ 为其行和，$w_l(b)=a_l(b)\overline m_l(0)$。有
$$
 \overline m_l(b)-w_l(b)=
 \begin{cases}
  0,& b=0,\\
  m_{1}(b-1),& b\ge1 ,
 \end{cases}                                                        \tag{3323}
$$
其中 $m_1(\cdot)$ 指 $l$ 上第二种核的行和，因为在 (3308) 做的正是减去 $a_l(a)a_l(b)$，且 $\sum_b a_l(b)=\overline m_l(0)$。

固定 $q,\ell,v$，放开 $a\ge1$ 与素因子全在 $(\ell,q)$ 的 $y$，(3318) 中的标量系数之和至多 $\prod_{\ell<l<q}\overline m_l(0)/(q-1)$。同一个 $a,y$ 只给一个候选位置。用加权 Cauchy、$\|\xi_{p,\ell}\|\le1$，在 $\sum_v m(v)\|F(v)\|^2$ 中这一端点的上界为
$$
 \frac{1}{q^a(q-1)}
 \prod_{l<\ell}\overline m_l(b_l)
 \big(\overline m_\ell(b_\ell)-w_\ell(b_\ell)\big)
 \prod_{\ell<l<q} w_l(b_l),\qquad b_l=v_l(u).
$$
对所有 $\ell$ 相加，正是 $\prod_{l<q}\overline m_l(b_l)-\prod_{l<q}w_l(b_l)$ 除以 $q^a(q-1)$。删去负项，再把真实端点放到 (3275) 的 $\mathcal M_s$ 之下，得
$$
           \sum_{q,\ell,d}V_{q,\ell,d}\le\mathfrak V_{s,0}.          \tag{3324}
$$
故 (3320) 第二式成立。关键是 (3318) 已对相同 $\ell$ 上的**全部正幂**取了一份列，用 (3323) 能逐颗相消，不需要再乘以 $\omega(u)$。

## 4. 常数与重放（P-GRH-84 续，FINITE COMPUTATION）

在本目录运行
~~~sh
python3 -I -B -S code/radialhaar.py | cmp - code/receipts/radialhaar.txt
~~~
对 10 个 $l\le31$ 与两种核的 (3315)，每一组的最大 $\gamma$、最大 $\gamma^2(h+1)$ 向上取到 $10^{-9}$。普通核两者至多 .487、.836，第二核至多 .623、.940。后 9 个有理数见 [收据](code/receipts/radialhaar.txt) 的 large 表。程序另对 $l\le241$ 验证 17576 组尾差、Gram 系数与完备性，2184 个 Schur 行；对至 53 的奇素数及 101、239 用有理数消元核验 (3311) 右侧减左侧的前 10 阶主子式均正。无穷核的证明在 §§1–2。

在 $\ell=3,5,7,11$，每个 $v_l(v)=0,1,2$，取列 $F(v)=(7\ell v+19\sum v_l(v))\bmod17-8$，逐一核对原 $j(e)$ 约数和与 (3322)，并查 (3311)、Parseval、(3320) 的截断代数。$\ell=11$ 时保留 256 个可能非零检验中的 67 个（$k=3$）。由 (3279) 给 (3320) 最后一项的上界如下，均乘 $10^{18}$ 上整。
$$
\begin{array}{c|r|r|r|r}
 s&k=10&12&14&16\\\hline
 01&132674115698932&33168528924733&8292132231184&2073033057796\\
 10&291797117599428&72949279399857&18237319849965&4559329962492\\
 11&227407428551998&56851857138000&14212964284500&3553241071125
\end{array}                                                          \tag{3325}
$$

## 5. 代回同一桥段（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仅按 [RADIALLEAD §5](RADIALLEAD.md) 所列范围使用 GRH，即 (370)、(176) 等用第一族 $(1,1,1)$，回到 (3203) 时保持 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 的清单。选择 (3296) 的 B 行时，可取
$$
   \Lambda_1=\mathcal H_k+2^{-k}\mathfrak V_{s,0},                   \tag{3326}
$$
$B^+$ 取该文整个核心扩表或任何允许的扩表。依据为 (3320) 与 (3296) 的单调性。(3326) 不必给 (3287) 的全体行或每个精确指数单独设门槛。以它替代后的 (3203) 仍蕴涵原 (12)、(N)、LP 和另加 A2、V 的密度结论。**未证**剩余检验 $\mathcal H_k$ 的上界，也未控制其余未支付部分。不把 (3298) 当成估计这些有权列的充分依据。
