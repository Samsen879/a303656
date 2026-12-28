# 停止时还没有处理的素因子

## 1. 保留停止条件（P-GRH-91 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 [SLACKSTEP §1](SLACKSTEP.md) 的条带及 $Z_d$，沿用 (1388) 到 (1396) 的全部条件。令 $u=u_0-d_0\ge36$，$d_0\in\{0,1,2,3,4,6,8\}$，$K$ 按 [CHARGED (1237) 前](CHARGED.md) 向下取整，$u-B\ge14$。记 $Y=2^u,\ \Delta=H_1-2u,\ \delta=\lceil8\Delta\rceil,\ x=u-\lg d$。以下只改 (1361) 中首个 2 **之后**的各个补项。第一笔 $2\sum_{d\mid D,\ d\le Y}g(d)$ 包括它转移后用到的 $P_t$ 均不加新条件。$B$ 一律指 $P^+(D)$ 的对数上界，不用 $B=0$ 的分支。

每一个补项 $i\ge1$（系数 $2^i$，$i=1$ 取 $b_1=8B$）都可另限
$$
 \boxed{\quad\exists\ \text{互异素数 }\ell_1,\dots,\ell_i\mid D,\quad
  \max(P(d),2^x)<\ell_\nu\le2^B,\quad
  \prod_{\nu=1}^i\ell_\nu<2^{\Delta+x}.\quad}                          \tag{1397}
$$
记该层、该 $d$ 下按这个条件限制的 $Z_d$ 为 $Z_{d,i}$。这是对原求和中各个 $p$ 的测试，不是只问在区间里是否有足够多的任意素数。

用 [JOINTCUT §1](JOINTCUT.md) 的剥离顺序 $p_1>\dots>p_k$、余积 $R$、起点 $d_*$ 和终点 $d$。若停止时剩 $m$ 颗且 $1\le i\le m$，$p_i\ge p_m>\max(P(d),Y/d)$。当 $i<k$ 时，$p_1\cdots p_i<2^\Delta$，可取这 $i$ 颗。当 $i=m=k$ 时 $d=d_*$，且只有 $d_*Y<R$ 时才需要这一层，此时
$$
             dYp_1\cdots p_k<Rp_1\cdots p_k\le D<2^{H_1}.
$$
否则初始系数是 1，已有 $2+\sum_{1\le a<k}2^a=2^k$，不再需要最后一层。这也适用于 $k=1$。没有把重素因子作为两个不同的证人。

## 2. 对应的分裂条件

任给 (1397) 中的 $\ell$，有 $d\ell\mid D$。写 $v=\lg\ell-x$。设 $x\ge4,\ 0<v\le T$，则
$$
 \varphi(d)Z_{d\ell}\le
      \frac{s_a}{\ell-1}+\frac{2^{-x}}K(3.15+.027T).                    \tag{1398}
$$
确实，当 $3\mid Cd$ 或无符号时，使用两族 $(Cd\ell,C,C)$ 的 Dedekind zeta GRH 及 (1144)。在 $3\nmid Cd$ 的符号支，$\ell>16$，使用第一族 $([60,Cd\ell],C,C)$ 的同一零点假设及 (1219)。主项如 (1391)，$s_0=.95,\ s_1=.475$。误差不要求 $d\ell\le Y$。由 $\lg(d\ell)\le u+T,\ C^3 V2^uK\le\sqrt X$，在 (1391) 的推导中保留 $K$，并用 $64\cdot15\sqrt{20}<2^{12.1}$，得系数上界
$$
       6.02\left(\frac12+\frac{12.1-7+T}j\right)
                 \le 3.15+.027T.
$$
这里 $\lg(.693147j)>7,\ j\ge224$。$d\ell\ge2^{H_1}$ 时左侧为 0。之后对 (1398) 求和按每个 $d$ 单独扩大右端集合，整份实际历史仍相同。

令 $4\le y\le x$ 为整数，$L=.693147,\ z=.45\cdot2^{-y/4},\ m=(1-2^{-y})^{-1}$。置
$$
 \begin{split}
 U_y(t)&=m\left(\log(1+t/y)+\frac{5z}{Ly}\right),\\
 N_y(t)&=\frac{2^t-1+z(1+2^{3t/4})}{Ly},\\
 \bar U_y(t)&=m\left(\frac{t^2}{2y}+\frac{5zt}{Ly}\right),\\
 \bar N_y(t)&=\frac{(2^t-1)/L-t+z(t+4(2^{3t/4}-1)/(3L))}{Ly}.
 \end{split}                                                         \tag{1399}
$$
在 $2^x<\ell\le2^{x+t}$ 上，$\sum1/(\ell-1)\le U_y(t)$，$2^{-x}\sum1\le N_y(t)$，后两行分别上界前两行在 $[0,t]$ 的积分。第一式用 (1209) 的 $i=1$，第二式直接用 $\psi(2^{x+t})-\psi(2^x)$ 除以 $2^x\log(2^x)$。这里只用第一族 $(1,1,1)$ 即 $\zeta_{\mathbb Q}$ 的 RH。为允许 $2^x\ge16$，在 [DYADIC (121)](DYADIC.md) 的 $2^{16}$ 以下，另核验所有素数幂跳跃两侧及端点的 $|\psi(t)-t|\le.45t^{3/4}$。两个跳跃之间 $\psi$ 固定，两侧界 $t\pm.45t^{3/4}$ 都递增。校验程序以 $\lfloor128\lg p\rfloor$、$\lceil128\lg p\rceil$ 及 $.693147<\log 2<.693148$ 双向夹逼。积分中用 $\log(1+t/y)\le t/y$ 与同一对数下界。

## 3. 在窄区间与全区间取小

定义 $Q_a(y,t)=s_a U_y(t)+(3.15+.027t)N_y(t)/K$，$\bar Q_a$ 将其中两函数换为带横线的版本。对任意整数 $0\le y\le x$ 令
$$
      c=\frac18\min\left(8(B-y),
                  \left\lceil(\delta-8(i-1)y)/i\right\rceil\right).
$$
$c\le0$ 时 (1397) 不可能，取价 0。否则若 $y\ge4$，则
$$
 \varphi(d)Z_{d,i}\le\min\left(
 Q_a(y,c),\ \frac{Q_a(y,B-y)}i,\
 \min_{\tau=1,3/2}\frac{\bar Q_a(y,c+\tau)}{i\tau}
 \right).                                                            \tag{1400}
$$
因为 $v_\nu=\lg\ell_\nu-x>0$，且 $\sum v_\nu\le ic$。至少一颗在 $0<v\le c$，所有 $i$ 颗在 $0<v\le B-y$。又 $\sum_\nu(c+\tau-v_\nu)_+\ge i\tau$。对最后一式逐颗积分从 0 到 $c+\tau$ 的截断指示函数，用同一个误差因子 $3.15+.027(c+\tau)$，就得到带横线的价格。三支在实际计数前均为非负上界。程序允许略去 $c>14$ 的所有正价、$B-y>20$ 的第二支及 $i=1$ 的第三支。

## 4. 两种长度相遇处

设 $h'=b_i,\ t=u-\lceil h'/8\rceil>0$，只在 $46<h'\le512,\ u\le256$ 用本节。仍区分含 3、无 3 两类 (1359) 的虚质量，$A,L$ 分别如 [SLACKSTEP §4](SLACKSTEP.md) 的上、下长度尾，先按每一类的列号 $a$ 单独计算。暂时考虑精确虚质量。记 $p_{-1}=s_a$。在 $y=0,\ldots,u-t-1$，取 $p_y$ 为 $p_{y-1}$ 和该 $y$ 可用的 (1400) 或零价的较小者。写 $\eta_y=p_{y-1}-p_y$。真项还可使用未加 (1397) 时的 $s_a$ 加原 Chebotarev 误差。对每个 $d$，取 $s_a$ 及 (1400) 诸上界中的最小者，另保留原误差，必足以支付 $Z_{d,i}$ 乘 $\varphi(d)$。因此在同一类虚项中，主项可收
$$
   s_a(A_t-L_u)-\sum_{y=0}^{u-t-1}\eta_y(A_t-A_{u-y}).                   \tag{1401}
$$
按 $R=32$ 的格数计，虚项总上长度 $U>Rt$ 且总下长度 $L'<Ru$ 时才收费。若 $U\le R(u-y)$，则 $\lg d\le u-y$，所以可扣到该 $y$。这样的项已自动满足 $L'<Ru$。$u-y=256$ 用 $U<256R$ 的保守扣法。由于 $s_a-\sum\eta_y\ge0$，对 (1401) 中所有 $A$ 用上界，$L$ 用下界仍是正确方向。

当 $i\ge2$ 时还可从 (1401) 减去
$$
         \sum_{l=t}^{u-1} p_{u-l-1}\,w_l,\qquad
         w_l=z_l\ \text{或}\ v_l\quad\text{按是否含 3 取 (1363) 对应列}.   \tag{1402}
$$
被扣的虚项均有 $Rl\le L'<R(l+1)$ 且 $U>Rl$，因此 (1401) 剩价至少 $p_{u-l-1}$。由 (1364) 及 (1397) 这些项不能参与该层。旧价已有 (1332) 的扣减时，本支**不再扣 (1332)**，故能减去 (1402) 全量。各 $w_l$ 直接用 [JOINTCUT §4](JOINTCUT.md) 的下整值。分到多格的真项仍按 (1358) 逐个位置处理。

把两类的 (1401) 减 (1402) 相加，再加
$$
                    e=\min(.848,3.15 M_u)/K.                            \tag{1403}
$$
这是 (1360) 的原误差，对本支仍足够，因为没有把 $Z_{d\ell}$ 的误差遗漏在 (1400) 之外。与原有同一补项的 (1365)、(1396) 等完整价格取小即可。(1398) 和 (1399) 以外的用法保留 SLACKSTEP §1.1 登记的逐项 GRH 假设。不能将新价回填到 (1372) 或 (1395) 的转移。不使用 $i>8$ 的新候选不影响上界。

## 5. 有理重放

~~~sh
python3 -I -B -S code/stopping.py | cmp - code/receipts/stopping.txt
python3 -I -B -S code/stopcheck.py | cmp - code/receipts/stopcheck.txt
python3 -I -B -S code/gapcost.py | cmp - code/receipts/gapcost.txt
~~~

[stopping.py](code/stopping.py) 用二进有理数上界计算 (1399)，各项按 $2^{-120}$ 逐层向上取整。$2^t-1$ 用幂的上界减精确的 1，正分母 $\log 2$ 只用下界；(1401) 用上整的 $s_a,p_y$ 作精确的非负差分。对 $\psi$ 的 13252 个左右极限或端点比较，误差与准许误差之比的四次方均小于 $.772802$。[stopcheck.py](code/stopcheck.py) 在 JOINTCUT §4 同一族中遍历 1563691 个终点，检查了 894344 笔所需的 (1397)，其中末层需要 163671 次、可略去 187722 次。另对 2184 组实区间测试 (1399) 及其积分（以素数实际出现的次数计 6896260 次），并将 336 组 (1401)–(1402) 与短奇平方自由数子集的逐项计算对比，84 组有非空联合排除。

[gapcost.py](code/gapcost.py) 的 308 个参数逐个检查新候选不增加 (1396) 后的价格以及有、无历史扣减的包含关系。示例 $j=236,\ B=22$ 的 $2^6<C\le2^{6.25}$ 条带有符号列从 $.309738$ 降至 $.263577$，同窗 $B=30$ 的 $2^7<C\le2^{7.25}$ 从 $4.094902$ 降至 $3.640711$，$B=48$ 的 $2^9<C\le2^{9.25}$ 从 $31.701442$ 降至 $27.994468$，均在七个 $u$ 中取小、上整到 $10^{-6}$。这些是局部上界，未作跨窗外推。
