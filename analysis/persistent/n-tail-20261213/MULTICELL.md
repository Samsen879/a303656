# 对全部重格同时计根

同一素数、同一对剩余阶，许多低位格可以共用一次跨素数的整数关系。关键是按**格子数**付恒等式的代价，按**点数**收回。不同素数不必约定目标，各素数内只用一个固定目标。

## 1. 任意两个固定 index 的全部重格（P-NTAIL-475 · PROVED）

取实数 $P\ge3$ 和正整数 $a,b$。对每颗 $P\le p<2P$ 且 $a,b\mid p-1$ 的素数写 $x=(p-1)/a,\ y=(p-1)/b$。把 $\mathbb F_p\setminus\{0,1\}$ 中的点 $S$ 按
$$
               (S^x,(1-S)^y)=(c_1,c_2)
$$
分格。实数 $L\ge10^{10}\max(1,P/(ab))$。只数点数至少 $L$ 的格，合计有 $E_p$ 点。则
$$
     \sum_p E_p \le 10^{30}R^2,\qquad R=P^2/(abL^2).               \tag{MC1}
$$
这里把同一颗的所有格都算入了，没有再对最重格用一次并集界。

### 1.1 同时取系数

设有重格，故 $L\le2P/\max(a,b)$。每格对应一对乘法陪集，和固定为 1。若某颗有 $s$ 个重格，则 $L>2(1+4xy/p)$，由 [COSETS (C1)](COSETS.md) 得 $E_p/s\le8(xy/s)^{1/3}$，即
$$
                     E_p\le512xy/L^2\le2048R .
$$
取 $C=10^6,\ d=\lceil CP/(bL)\rceil,\ e=\lceil CP/(aL)\rceil,\ n=de$。两个上取整前的数均至少 $C/2$，至多分别为 $a/10^4,b/10^4$，所以 $d<a,e<b$，且
$$
                 C^2 R\le n\le2C^2R,\qquad E_p<n<P
$$
（$R\le P/10^{20}$）。设 $\lambda=\ln(4P)$。若 $\sum_p E_p\ln p>5000\lambda n^2$，削到一批使其和 $U$ 在 $[5000,5001]\lambda n^2$，因一项小于 $\lambda n$。

列下标 $l=(i,j),\ 0\le i<d,\ 0\le j<e$。对每颗的每个重格要求同一个整数向量 $A_l(S)$ 满足
$$
    \sum_l A_l(S)(S^x/c_1)^i((1-S)^y/c_2)^j=0
                         \quad\text{在 }\mathbb F_p[S].           \tag{MC2}
$$
取 $\deg A_l\le n$。一个格的输出长度至多
$$
  n+1+x(d-1)+y(e-1)\le (2+4L/C)n\le(5L/C)n
$$
（$x/e,y/d\le2L/C$）。重格数至多 $E_p/L$，故总像数对数至多 $5nU/C<n^3\lambda$。系数从 0 取到 $\lfloor e^{n\lambda}\rfloor$，同像取差即得非全零解，系数绝对值至多 $e^{n\lambda}$。

### 1.2 为什么根不会重计

令 $g_l=S^{-i/a}(1-S)^{-j/b}$，取
$$
   Q_h(S)=((ab)^2 S(1-S))^h[u^h]\sum_l A_l(S+u)g_l(S+u)/g_l(S).
$$
在任何重格点，各列的两项幂值相乘恒为 1。对 $h<p$ 用 $x\equiv-1/a,\ y\equiv-1/b$，(MC2) 给全部 $Q_h(S)=0\bmod p$。同一颗的所有这些 $S$ 互异。此处不需将不同格各自重新平移，且 $Q_h$ 对所有格和所有素数相同。

以下写出复用 [TWO_INDEX §§1.3–1.4](TWO_INDEX.md) 的参数。$a,b<2P,\ \lambda\ge\ln12$，故整系数、次数 $\le n+h$、对数 1 范数 $\le 10\lambda(n+h)$ 的估计逐项成立。两处不同小数阶给独立性，故存在 $Q_*\ne0$ 的阶 $<n$。它的非常数本原不可约因子 $F$（略去 $S,1-S$）首次不整除 $Q_h$ 的阶记 $h_F$。该文 Wronskian 计数取 $a_0=2,C'=20\lambda$ 给
$$
    \sum_F (\deg F)(n+h_F)\le12 n^2,\qquad
    \sum_F (\ln\|F\|_1)(n+h_F)\le280\lambda n^2 .
$$
$Q_*$ 的 content 付 $20\lambda n\max E_p$。余下若 $h_F<P$，按 $F,Q_{h_F}$ 的非零 resultant 计根，共至多 $800\lambda n^2$。若 $h_F\ge P$，每颗至多 $12n^2/P$ 个这样的根，$\sum\ln p\le2P\lambda$，共至多 $24\lambda n^2$。于是 $U\le(20n\max E_p+824n^2)\lambda$，与截取相矛盾。用 $\lambda/\ln p\le3$ 及 $3\cdot5000\cdot4C^4<10^{30}$ 得 (MC1)。

## 2. 低位模数也能并在一起（P-NTAIL-476 · PROVED）

沿用 [TWO_INDEX §2](TWO_INDEX.md) 的 $j=b^2,\ b\ge10^8-4,\ n=e^b,\ V=\sqrt{nb},\ \omega,\ I$。此处 $b,n$ 已与 §1 无关。具体为 $M=(p-1)/2$ 奇，$j=\lfloor(\ln\ln M)^2\rfloor$，$\omega(\ell^i)=i\min(\tfrac12\ln\ell,b/2-2\ln b)$ 按素幂相加，$I$ 为 schedule C。两阶 $H,f$ 按轴交换成 $H\ge f$，记
$$
  K=Hf,\quad u=(H,f),\quad D=[H,f],\quad m=(p-1)/H,\quad r=(p-1)/f,
$$
$$
  Q=(m,r)=(p-1)/D,\quad J=[m,r]/2=M/u,\quad
  E=|F_p|,\qquad W=\max(1,ME/K).
$$
任一 parity，任一有限面板，每颗一个固定**非零**目标。对 $s\mid M$，写
$$
 d_1=(s,H),\quad d_2=(s,f),\quad v=(s,u),\quad
 w_i=d_i/v,\quad t=s/[d_1,d_2],\qquad \theta=s^2/(d_1d_2)=w_1w_2t^2.
$$
将 $F_p$ 依次按两轴模 $d_1,d_2$ 分格。一个格有 $N$ 点，给定此格的 Haar 条件概率及其倍率为
$$
       \eta_s=Nd_1d_2/K,\qquad T_s=M\eta_s/s .
$$
选取所有满足 $N,T_s\ge10^{12}$ 及
$$
  \boxed{\quad \ln\!\left(\frac{Q T_s^4 K^4\theta^2}{(p-1)^6 v}\right)
      +\omega(J)+\omega(v)
      \ge 0.0001 V+\min\{\ln(I(M)/I(J)),4(\ln W)/b\}.\quad}        \tag{MC3}
$$
的格内的**命中点**，在 $p,s$ 上取并。任何按素数递增揭示整块、给定任意前史时块密度均不超过相应 $I(\ell)$ 的过程，其最终落入该并集的概率小于 $2^{-300}$。这是可从事件中剥离、在最后统一结账的一部分。对 $s=1$ 复现 (B6) 的量级，常数和启用下限不同。若 $N<10^{12}$，恒有 $T_s=QNv/(2ut)\le QN/2$。

### 2.1 从真实解到 (MC1)

对 $p$ 将两个非零加数同除以 $z_p$，得 $S,1-S$。完整各轴的幂映射是单射，故命中点给出互异 $S\notin\{0,1\}$。固定格就是大小 $H/d_1,f/d_2$ 的两个陪集，且扫遍陪集。不同格的陪集对互异。所以 §1 可用 $a=m d_1,\ b'=r d_2$，同一颗上只需一次全格估计。这里是子群轨道的直接等式，没有把完整块的估计挪到低位截面。

固定 $j$，对 $p,T_s,W$ 取下端 $P,T_0,W_0$ 的二进箱。给定 $m,r,v,w_1,w_2,t$，即固定了 $s,a,b'$。取
$$
       L=\max(10^{12}, T_0 sP/(ab')) .
$$
$T_0\ge 10^{12}/2$，满足 (MC1) 的下限。因 $T_s=ab'N/(2s(p-1))$，所取格皆有 $N\ge L$。令 $E_{s,p}$ 为箱内这些格的命中数，则
$$
  \sum_p E_{s,p}\le10^{30}\frac{(mr)^2}{\theta^2 T_0^4}
$$
由 $P^2/(ab'L^2)\le ab'/(s^2 T_0^2)$。按点乘以下式
$$
       \frac1K\frac{QT_s^4K^4\theta^2}{(p-1)^6}
          =\frac{QT_s^4\theta^2}{(mr)^3}
          \le \frac{16QT_0^4\theta^2}{(mr)^3}
$$
总计至多 $16\cdot10^{30}/(2J)$，因 $mr=2JQ$。

### 2.2 枚举参数的代价

$(w_1,w_2)=1,\ w_1w_2\mid D/u,\ t=s/(s,D)\mid Q/2$，且 $(D/u)(Q/2)=J$。有序 $(m,r)$ 由乘积 $J$ 的三元组 $(Q/2,m/Q,r/Q)$ 唯一决定，$w_1,w_2,t$ 至多 $\tau(J)^3$ 选。$\tau_k$ 表示有序 $k$ 因子分解数，$\tau=\tau_2$。有
$\tau_3(J)\tau(J)^3\le\tau_{24}(J)$。逐素数把两种分拆作为行列和，从左上逐格放入该行与该列剩余数的较小者，就注入到非负矩阵分拆，迭代即得。只剩 $v$ 另计，正好用 (MC3) 的 $1/v$。

所有可能素因子均为奇数且不超过 $\exp((1+1/b)n)$。依 [FLOW (J8)](FLOW.md) 与 [TWO_INDEX (B8)](TWO_INDEX.md)，
$$
 \ln\left(\sum_J\frac{\tau_{24}(J)I(J)e^{\omega(J)}}J
                \sum_v\frac{e^{\omega(v)}}v\right)
       \le(48+1)\frac52 e^{b/2-2\ln b}(b+13)
       \le 200 V/b^{3/2}.                                         \tag{MC4}
$$
确实置 $y=e^{\omega(\ell)}/\ell\le1/\sqrt3$，两个因子合计至多 $(1-y)^{-49}$，用 $1+2(x-1)\le x^2$ 及 $-\ln(1-y)\le(5/2)y$。放开 $v$ 与 $J$ 的相关限制仅作上界。

### 2.3 两种通过方式

每一点按一个见证 $s$ 和 (MC3) 一个通过项分配。若第一项通过，由逐块条件密度界，单点付至多 $I(M)/K$。用 (MC3) 换掉 $I(M)$，再用 §2.1 和 (MC4)，每箱小于 $e^{-0.00009V}$。若第二项通过，则同法只算 Haar 得每箱至多 $e^{-0.00009V-4\ln W_0/b}$。令 $\mu_p$ 为该箱第二类在 $p$ 的 Haar 质量。对 $k=\lfloor b/2\rfloor$，
$$
    \sum_p I(M)^k\mu_p
         \le 2W_0\sum_M I(M)^k/M
         \le 2W_0\exp(2^{k+1}(b+13)).
$$
此处用最初整张 $F_p$ 的质量及 $M$ 互异，每颗内已取并。Hölder 按 $1-1/k,1/k$ 合并，$1/k\le3/b,\ 1-1/k\ge0.99$，$\ln W_0$ 系数为负，$\ln2+2^{k+1}(b+13)<V/b$，故实际概率每箱小于 $e^{-0.00008V}$。因 $W,T_s\le M$，至多 $(10n)^3$ 箱。$V>j^3$，每个 $j$ 总费小于 $2^{-j}$，总和小于所述界。

## 3. 自检与范围

`python3 -I -B code/multicell.py`（SymPy）。$5<p\le181$ 惰性素数、四 parity、目标 1、2、过原点者（略零）及全部 $s\mid M$，840 例、7375 格，含 618 个同一倍率箱有多格的例次。核验陪集归一、$\theta$、$T_s$ 和 §2.1 的相消。小真实样本不触发 (C1) 的高端，另在 65537、786433 两个素域重复幂子群测试，有三个多格重前缀。再在四批素数上取每颗三格，以三行四列的有符号子式和 CRT 造 (MC2)，24 条恒等式、84 个根前四阶、四个非零 Wronskian、87 个 resultant 根价通过（包括额外根）。后者仅验代数机制，不以 CRT 系数冒充像数法的小解。$10^{12}$ 和指数门槛靠证明。

零目标归一失败，整条线须另处理。对非零目标也仍可能有中等集中且大 $v$ 的剩余点。没有据此对 T 的 $1/H$ 付费打折。
