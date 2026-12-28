# 按约数分裂之后剩下的位数递推

## 1. 逐约数的约束（P-GRH-91 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [BOTH §§1–2](BOTH.md)、[POWERWALK §1](POWERWALK.md) 的 (12)、原 schedule C、固定 parity、逐颗一次选定目标和同一新旧实际历史。本篇只为 $224\le j<768$ 的条带改价，$X=2^j,\ V=\log X$，$X<p\le2X$，指标 $C=M/D$ 仍取**真值**。$l<\lg C\le h,\ h-l\le1/2,\ h\le j/6-121/8$，$H_0=j-h,\ H_1=j-l$。限制 $q=P^+(D)\le2^B,\ 18\le B\le64$，$B$ 为整数。记
$$
 u_0=\left\lfloor j/2-\lg(.693148j)-3h\right\rfloor,\quad
 H=8\lfloor(H_0-1-u_0)/8\rfloor,\quad
 E=\lceil2h\rceil+\lceil\lg j\rceil .                                 \tag{1388}
$$
只对 $36\le u_0\le256$ 用本篇，$H\ge100$。这里 $\lg$ 以 2 为底。固定 $C$、固定一份子集，可在同一份子集上乘任意固定 $0\le\rho_p\le1$，在 [EDGEWEIGHT §1](EDGEWEIGHT.md) 的 $\mathcal Z$ 取
$$
 Z_d=\frac{VC^2\varphi(C)}{.3691}
          \sum_{p:\,d\mid D}\frac{\rho_p}{p-1}.
$$
可不带任何符号条件，或限于一个 [PARITYEDGE §1](PARITYEDGE.md) 的可解零型必要符号条件。无符号，或 $3\mid Cd$ 时用第 0 列，其他情况用第 1 列，分别记 $s_0=.95,\ s_1=.475$。用 $a$ 表示当前列号。下面给出数表 $F_a(n)$，对每个奇正整数 $d\le2^{u_0-n}$ 同时有
$$
             \boxed{\quad\varphi(d)Z_d\le F_a(n),\quad 0\le n\le u_0.\quad} \tag{1389}
$$
$n$ 为整数。基本转移对任一 $d$ 有
$$
 (H_0-1-\lg d) Z_d
 \ \le\ \mathcal Z\big(\rho_p\mathbf1_{d\mid D}\lg(D/d)\big)
 \ =\sum_{\ell\le2^B,\ r\ge1}(\lg\ell) Z_{d\ell^r}.                     \tag{1390}
$$
这里 $\mathcal Z$ 的括号外不再乘 $\rho_p$，$\ell$ 只取奇素数。因 $X/(2C)\le D<X/C$，直接对 $D/d$ 逐幂求和即可。即使 $\ell\mid d$，也要用乘积。每次应用只把右侧的每一项扩大到相应分裂条件，左侧一直取原子集。

### 1.1 使用 GRH 的范围

* 对实际代入的 $w=d,d\ell^r$（只须 $w<2^{H_1}$），在 (1144) 中使用开头两个域 $(Cw,C,C)$ 的 Dedekind zeta 零点假设。第 1 列在 (1219) 另取第一族 $([60,Cw],C,C)$。后者仅用于 $3\nmid Cw$ 的符号情形。单位格、相对分裂数不另作假设。
* 对首幂的累计和、(1371) 的素数个数、(121) 的 $\psi$ 用第一族 $(1,1,1)$，即 Riemann zeta 的 RH。整数上界、(1390) 和正系数运算无新假设。与 (1365)、(1372) 等合用时保留原文逐处登记的 GRH。

### 1.2 三个直接上界

由 (1314)、(1323) 同一代入（$K=1$，用 $u_0$），对 (1389) 的左端可用
$$
       s_a+3.15\,2^{-n}.
$$
对 $w=d\ell^r<2^{H_1}$，记 $x=\lg d$，$a(\ell)=0$ 若 $\ell=3$，否则为 $a$。由 (1144)、(1219)，
$$
 \begin{split}
 \varphi(d) Z_w
 &\le \frac{s_{a(\ell)}}{\varphi(\ell^r)}
     +\frac{6.02\,(13+3h+\lg w)}{j}2^{x-u_0},\\
 \varphi(d) Z_w
 &\le 1.88\,j\,2^{2h}\ell^{-r}.
 \end{split}                                                         \tag{1391}
$$
第一行无符号时可把 13 换成 10。因 $C^2\varphi(Cw)\ge C^2\varphi(C)\varphi(d)\varphi(\ell^r)$，用 $p/(p-1)\le1+2^{-220}$ 后主项系数至多 $.95$（有符号可减半）。误差同 POWERWALK §3.2，取 $64\cdot15\sqrt{20}<2^{13}$。第二行按 $w\mid D$，固定 $C,D$ 最多一个 $p$，故只需计 $X/(Cw)$ 个整数，再用 $p-1\ge X$ 和 $.693148/.3691<1.88$。若 $w\ge2^{H_1}$ 左端直接为零。

## 2. 可用完整的 $B$ 位时

先令 $F_a(n)$ 为 §1.2 首式和已有的 $F_a(n-1)$ 的较小者，$n=0$ 时略去后者。下面每得到一个上界即再取小，最后第 1 列还与第 0 列取小（相同的子集可丢弃符号要求）。从 $n=0$ 向上递推。记 $k(\ell^r)=\lceil\lg(\ell^r)\rceil$。$n\ge B$ 时，$F_a(n)$ 还可取
$$
 \frac{\displaystyle
  J_B+.001107+
  \sum_{\substack{\ell^r\le2^B\\r=1\ {\rm or}\ \ell\le2^{16}}}
   \frac{\lg\ell}{\varphi(\ell^r)} F_{a(\ell)}(n-k(\ell^r))}
       {H+n}
       +\frac{12.5}{B}2^{B-n}.                                       \tag{1392}
$$
$J_B$ 取 (1369) 对 $\ell^r>2^B,\ r\ge2$ 的上界。确实 (1390) 左侧系数至少 $H+n$。每个保留的子项可用 (1389) 的已知较小下标，因为 $d\ell^r\le2^{u_0-(n-k(\ell^r))}$。遗漏的 $\ell>2^{16},r\ge2,\ell^r\le2^B$ 用 $F_{a(\ell)}(0)\le4.1$，由 POWERWALK §3.1 的 $.00027$ 尾得 $.001107$。

对 $\ell^r>2^B$ 用无符号 (1391)，主项给 $J_B$。固定 $\ell$，从各 $t=\lg w$ 起的区间 $[t,t+\lg\ell]$ 内部不交，均在 $[x+B,H_1+B]$。用 $10+3h+t$ 的积分给全部 $(\lg\ell)(10+3h+t)$ 之和上界，再用 $\pi(2^B)\le1.623\cdot2^B/B$。保留 (1390) 的**原**分母，得到的误差系数至多
$$
   6.02\cdot1.623\,
   \frac{H_1-x}{H_0-1-x}
   \frac{10+3h+(x+H_1)/2+B}{j}<12.5.
$$
这是因为 $H_0-1-x\ge111$ 且 $x\le j/2-3h$，最后一个分数至多 $1+(10+64-3\cdot121/16)/224$。这里不引入转移的总次数因子。

## 3. 在截断附近用整数计数

对任一 $n$，尤其 $n<B$，还可在 §1 同样的条件下用
$$
 \begin{split}
 f_i(t)&=\begin{cases}s_i&t<0,\\\min(s_i,F_i(t))&t\ge0,\end{cases}\\
 F_a(n)&\longleftarrow\min\!\left(F_a(n),
 \frac{
   \displaystyle\sum_{\ell\le2^B}
      \frac{\lg\ell}{\ell-1} f_{a(\ell)}(n-k(\ell))
             + 7.5\,2^{B-n}+1.06+23\,2^{(E-n)/2}
 }{H+n}\right) .
 \end{split}                                                        \tag{1393}
$$
这是可选更新。若后者已在常数项超过第 0 列，程序不选用。只需到 $n=B+12$ 试这一支。

首幂用前式中两种可用的主系数取小，保留 (1391) 的全部误差（若 $n<k$ 就只用 (1391)）。由 $6.02(1/2+77/224)<5.08$，$\sum_{\ell\le2^B}\lg\ell\le 2^B(1+.45/22)/.693147$，误差小于 $7.5\cdot2^{B-n}$。高次幂的主项同 (1371) 前 $\sum_\ell(\lg\ell)/(\ell-1)^2\le1.06$。其余只需估
$$
    \sum_{\ell,\ r\ge2} (\lg\ell)\min\{8.5\cdot2^{-n},\,1.88\cdot2^E/\ell^r\}.
$$
这用到 $6.02(4/3+13/224)<8.5$ 和 (1391) 的整数界。记 $\Theta(t)=\sum_{\ell^r\le t,r\ge2}\lg\ell$，则 $\Theta(t)\le2.81\sqrt t$。$t\ge2^{18}$ 用 [HATSEAL §3](HATSEAL.md) 的 $1.39\cdot1.4/\log2$，其下直接遍历 133 个奇素数幂（含重合底数）。因此对 $a',b'>0$ 有
$$
 \sum_{\ell,\ r\ge2}(\lg\ell)\min(a',b'/\ell^r)
   =b'\int_{b'/a'}^\infty\Theta(t)t^{-2}dt
   \le5.62\sqrt{a'b'}.                                                \tag{1394}
$$
因 $5.62\sqrt{8.5\cdot1.88}<23$ 得 (1393)。这一步不对每个大幂重复支付同一项平方根误差。

## 4. 计入短段与终段

首幂至 $2^{18}$ 及 $r\ge2,\ \ell\le2^{16},\ \ell^r\le2^B$ 用直接枚举，$\lg\ell$ 用 $\lceil64\lg\ell\rceil/64$。其余首幂按 [EDGEWEIGHT (1210)](EDGEWEIGHT.md) 的权 $a_1(k;8B)$，$\lg\ell$ 用 $k/8$，同一整位合并。因为 $F_i$ 对 $n$ 不增，(1392) 中的检验随 $k$ 非降。$f_i$ 在 $t=0$ 处取小后跨过 0 也对 $t$ 不增，故 (1393) 有同一性质。这里的大素数均与 3 不同，不会中途换列。所有分量非负，乘法和除法向上取至 $1/S,\ S=2^{120}$，(1393) 中的根式直接用整数平方根再加一个网格单位。

**计价公式。** 实际用 $u=u_0-d_0,\ d_0\in\{0,1,2,3,4,6,8\}$，$K$ 同 (1237) 前。取 $t=u-B\ge14$。沿用 (1359) 的两种虚长度。写 $A_i^{(0)},A_i^{(3)}$ 为不含 3、含 3 的上长度严格超过 $i$ 位的质量上界，$i=0$ 例外，含单位项。$i=256$ 可用不小于 $i$ 的质量上界。$L_i^{(0)},L_i^{(3)}$ 为下长度至少 $i$ 位的质量**下**界。上、下长度已含 3 对应的位移。即 [intervalmass.py](code/intervalmass.py) 的 $A,B,D,F3$ 四列。固定第 0 列支付时，两类都用 $F_0$；有符号且 $3\nmid C$ 时分别用 $F_1,F_0$。下列式子对这两类分别算，再相加，省略上标。

* 对 $\lg d\le t$，$P^+(d)\le2^B$，$\sum g(d) Z_d$ 的上界为
$$
 F_a(u_0)(A_0-L_t)+
  \sum_{i=1}^t\left(F_a(u_0-i)-F_a(u_0-i+1)\right)(A_{i-1}-L_t).        \tag{1395}
$$
  因为 $\lceil\lg d\rceil\ge i$ 等价于 $\lg d>i-1$，$i=1$ 处允许多计单位项。每个差的乘子是 (1359) 中一个整段的上界。特意保留上整格不等于真实整位的可能性。
* 对 $P^+(d)\le 2^{h'/8},\ t'=u-\lceil h'/8\rceil,\ 2^{t'}<d\le2^u$，取 $46<h'\le8B$。在该 $h'$ 的虚分配中，记 $f(i)=F_a(u_0-i)$。$\sum g(d)Z_d$ 的上界为
$$
 f(t'+1)(A_{t'}-L_u)+
    \sum_{i=t'+2}^u(f(i)-f(i-1))(A_{i-1}-L_u).                        \tag{1396}
$$
  同时也可用 $f(i)=\min(s_a,F_a(u_0-i))$，在两类加总后**加一次** $3.15 M_u/2^{d_0}$，$M_u$ 取 (1359) 的上界。这是因为实际 $Z_d$ 也满足 §1.2 首式的逐 $d$ 版本 $s_a+3.15d/2^{u_0}$（对 $\varphi(d)Z_d$ 而言）。此处仍对 $D$ 用 $B$，$h'$ 只限制本次的约数 $d$。

把 (1396) 与 (1360) 及旧的联合扣减后上界取小，允许 $h'=8B$ 及 (1361) 的各 $b_i$。新式没有另减 (1332) 或 (1365)。$h'=8B$ 的新上界替代 $P_t$ 后可照常计算 (1214) 及 (1372)，并可把 $P_t$ 加 (1395) 作为另一个总和上界。这里 $P_t$ 所用的是原来同一份 $\rho_p$，转移到扩张计数只在证明每个右端时作上界。两种加权在 (1315)、LIFTCREDIT §3.3 中仍按各自原价格合成。若 $u_0>256$ 或 $u-B<14$ 或 $B=0$，只用旧方案。对 $i\ge2$，当 $\lceil b_i/8\rceil+d_0<B-6$ 时允许略去 (1396)。这些选择只决定取小的候选数。

## 5. 复算

~~~sh
python3 -I -B -S code/slackstep.py | cmp - code/receipts/slackstep.txt
python3 -I -B -S code/slackcheck.py | cmp - code/receipts/slackcheck.txt
python3 -I -B -S code/slackcost.py | cmp - code/receipts/slackcost.txt
~~~

(1390) 在 11526 个真实惰性素数的 88807 个约数上以任意可加整权代对数核验，21434 次转移不互素。另核对 190 条首幂或全幂尾和、192 组完整窗参数、18216 次积分上界及 4608 次取小的切换点。slackcost.py 在 308 个 $u,B$ 等取值上核对新价不大于 (1372) 后的旧价。$j=236,B=22,\ 2^6<C\le2^{6.25}$ 的有符号分裂和从 $.488681$ 到 $.309738$；$B=30,\ 2^7<C\le2^{7.25}$ 从 $5.246463$ 到 $4.094902$；$B=48,\ 2^9<C\le2^{9.25}$ 从 $35.125421$ 到 $31.701442$。均向上至 $10^{-6}$，属于局部上界，未据此直接修改 (336) 的额度。
