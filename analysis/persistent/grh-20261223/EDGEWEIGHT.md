# 限制最大素因子时的短约数和

## 1. 常数及用途（P-GRH-34、91 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇用 $j\ge288$，$X=2^j,\ V=\log X$，$\lg$ 为二进对数。所有 $p$ 均为 $(X,2X]$ 中的惰性素数。$M=(p-1)/2$，$D=[\operatorname{ord}_p9,\operatorname{ord}_p25]$，$C=M/D$，$q=P^+(D)$。$I$ 同 [REFILL](REFILL.md)。固定奇数 $1\le C\le X^{1/6}$，在下列和中指标**恰好**为 $C$。用 $B=18,\ldots,64$ 限 $q\le2^B$，另可取 $B=0$ 表示不限制 $q$。定义正泛函
$$
 {\cal Z}(F)=\frac{VC^2\varphi(C)}{.3691}
                   \sum_{p:\ C_p=C,\ q\text{ 如上}}\frac{F(D_p)}{p-1}.
$$
取 $\theta=1$ 或 $1/2$，以及参数
$$
 \begin{gathered}
 H=\lg(X/C),\quad H_0\le H\le H_1,\quad K\ge1,\quad
       36\le u< H_0/2,\quad 2^u C^3 K V\le\sqrt X,\\
 u,K\ \text{取整数},\qquad B=0\ \Longrightarrow\ u\le64 .
 \end{gathered}
$$
用下文定义的 $A_\theta,E_\theta^*$，有
$$
 \boxed{\quad {\cal Z}(I^\theta)\le
 2r A_\theta+\sum_{i\ge2,\ h_i>46} 2(r-1)r^{i-1}
 E_\theta^*(b_i,\max(0,u-\lceil b_i/8\rceil)),\quad}                       \tag{1208}
$$
其中 $r=2$ 或 $1.414214$ 分别对应 $\theta=1,1/2$，
$$
 b=\begin{cases}8B & B>0,\\8u&B=0,\end{cases}
 \quad h_i=\left\lceil8(H_1-2u)/(i-1)\right\rceil,\qquad b_i=\min(b,h_i).
$$

在 $q>31$ 的零目标情形，按 [NEWBANDS (1156)](NEWBANDS.md)，乘 $5\cdot .3691/(VC\varphi(C))$ 即为 $\theta=1$ 时原历史内积的第一矩上界。$\theta=1/2$ 可先与 [BANDS (143)](BANDS.md) 作 Hölder。这个估计逐个 $C$ 成立，无须在实际面板上有任何分布假定。

|$j$|$2^7<C\le2^8$|$u$|$K$|$B=24$|$B=32$|$B=40$|$B=48$|$B=64$|
|---:|---|---:|---:|---:|---:|---:|---:|---:|
|288|$\theta=1$|106|60|1.0292983|8.4078907|26.6517452|54.2085357|125.1147644|
|288|$\theta=1$|110|4|1.4980829|6.5972957|21.5741188|50.5871405|122.9831769|

表用 $H_0=j-8,\ H_1=j-7$。这里扩大 $2^u$ 会增加重复素因子项的误差；第一列中反而是 $K=60$ 较省。$j=320,B=40,u=126,K=4$ 时，右端为 $10.7001667$ 以下。无 top 限制的例子用 $j=288,\ 2^{27}<C\le2^{28},\ u=46,\ K=60$，$\theta=1/2$ 时上界 $46.5193311$。

**GRH 使用处。** 有理素数的加权计数只在 §2 和 §4.3 用第一族 $(1,1,1)$ 的 RH。固定 $C$ 时只用 [LOGSPLIT (1144)–(1145)](LOGSPLIT.md) 的 $(Ca,C,C)$ 两族，$a$ 为 §3 的平方自由 $d\le2^u$ 或 §4 的 $[d,\ell^v]\le X/C$。未使用尚待核对的文献常数。此处所需的素数和已对照 DYADIC、DISCOUNT 和 REFILL；后两篇没有将整个短约数和移到靠近上限的一段。

## 2. 两种素数权的累计上界

### 2.1 从右端累计

用 [DYADIC (121)](DYADIC.md) 的 $\zeta_{\mathbb Q}$ RH 界，$A\ge2^{18},\ R\ge A,\ i=1,2$ 时
$$
       \sum_{A<\ell\le R}\ell^{-i}
      \le\int_A^R\frac{dt}{t^i\log t}+
                  c_i\frac{A^{3/4-i}}{\log A},\quad
                        c_1=2.25,\quad c_2=1.17 .                         \tag{1209}
$$
$\ell$ 只取素数。先放到全体素数幂，再对 $w(t)=t^{-i}/\log t$ 分部求和。误差除 $.45$ 后至多
$$
 A^{3/4}w(A)+R^{3/4}w(R)+\int_A^R t^{3/4}(-dw(t))
 \le \left(2+\frac{3/4}{i-3/4}\right)\frac{A^{3/4-i}}{\log A}.
$$

把 $\lg\ell$ 上整到 $k/8$，$k>144$。记 $x=k/8$。令
$$
       \delta_i(k)\ge
    \begin{cases} 3.25\,2^{-x/4}/x & i=1,\\
                   1.70\,2^{-5x/4}/x & i=2 .
    \end{cases}
$$
取递减的有理上界。给定最终格 $h$，每格 $(2^{(k-1)/8},2^{k/8}]$ 用权
$$
 \begin{split}
 a_1(k;h)&=\frac{2^{18}}{2^{18}-1}
  \left(\frac1{k-1}+\delta_1(k-1)-\mathbf1_{k<h}\delta_1(k)\right),\\
 a_2(k;h)&=\frac{8(2^{-(k-1)/8}-2^{-k/8})}{(k-1)\log2}
                        +\delta_2(k-1)-\mathbf1_{k<h}\delta_2(k).
 \end{split}                                                            \tag{1210}
$$
第一种针对 $1/(\ell-1)$，第二种针对 $1/\ell^2$。从任一格到 $h$ 的和由 (1209) 及两条积分的上界得到，所有内部误差望远镜抵消。因而对任一非负不降检验函数可用这组权。**没有声称各内格单独成立。** 对 $2^{-a/32}$ 用 [CAPACITY §1.3](CAPACITY.md) 的 $2^{-80}$ 尾数上整，先把指数拆成整数与非负分数。第二式的差另加 $2^{-80}$ 覆盖被减数的上整误差，$\log2$ 取有理下界。最终 $a_i$ 上整到 $2^{-92}$。

### 2.2 约数的两个正权

只在奇平方自由数上定义乘法权 $g_\theta$，下表是它在素数处的值，$g_\theta(1)=1$。
$$
\begin{array}{c|cc}
 &\ell\le31&\ell>31\\ \hline
 1&1/3&1\\
 1/2&.154701&.414214
\end{array}
$$
于是 $I(n)^\theta\le\prod_{\ell\mid n}(1+g_\theta(\ell))$。置
$$
 E_\theta(b,t)\ \ge\
   \sum_{\substack{P^+(d)\le2^{b/8}\\d\ge2^t}}\frac{g_\theta(d)}{\varphi(d)}
       \qquad(1\le b\le512,\quad t=0,1,\ldots),                          \tag{1211}
$$
和只取奇平方自由数，$P^+(1)=1$。在 (1211) 取 [edgeweight.py](code/edgeweight.py) 的确定值。具体做法如下。

* $3\le\ell<256$ 逐个转移，$\lg\ell$ 按 $k=\lceil8\lg\ell\rceil$ 入格，权 $x=g_\theta(\ell)/(\ell-1)$，生成因子 $1+xz^k$。其后到 $2^{18}$ 实筛，把同格 $1/(\ell-1)$ 之和在 $2^{-120}$ 单位逐项上整。再往上用 (1210) 及 $h=b$。
* 每一合并格，令 $x$ 为此和的上界乘对应大素数权，使用
$$
       \exp(xz^k)\ \preccurlyeq\ 1+\frac{x z^k}{1-(x/2)z^k}.
$$
这里 $\preccurlyeq$ 为逐系数比较，由 $n!\ge2^{n-1}$。严格地，全部高素数先逐颗用 $1+w\preccurlyeq\exp w$。在指数的每次卷积中，指标和的非负不降函数在每个指标上仍不降，故依次用 (1210)。这样可把高素数整体换成上述合并格。内部格与末格必须区分，末格的额外量不带入下一个上限。
* 存数组 $T_i$ 表示位移至少 $i/8$ 的质量，初始 $T_0=1$ 余项为零，负下标取第 0 项。对 $1+xz^k/(1-yz^k)$ 做 $T\gets T+C$，其中 $C_0=xT_0/(1-y)$，$C_i=xT_{i-k}+y C_{i-k}$，负下标同理。每步 $C$ 在 $2^{-120}$ 单位上整，所有乘子非负。到 $8\cdot256$ 后以末值代替其后全部上界。输出的 (1211) 取 $T_{8t}$。正项递推不需把上界之差视作质量的逐项上界。

## 3. 真共同指标上的谐和权

### 3.1 逐个约数的分裂计数

对奇数 $a$ 写 $Z_a=\mathcal Z(\mathbf1_{a\mid D})$。满足条件时 $Ca\mid M$，而 $C$ 同时整除 $M/h,M/g$（$h,g$ 是两阶）。对 **$(Ca,C,C)$ 两域的 Dedekind zeta 用 GRH**。次数 $d_0=C^2\varphi(Ca)\ge C^2\varphi(C)\varphi(a)$。得
$$
 \begin{array}{ll}
 Z_a\le 1/\varphi(a)
       & (a\le 2^u,\ K\ge60),\\
 Z_a\le (.95+3.1\,a/(K 2^u))/\varphi(a)
       & (a\le 2^u),\\
 Z_a\le 1/\varphi(a)+3.05VC^2\varphi(C)/(.3691\sqrt X)
       & (a\le X/C).
 \end{array}                                                             \tag{1212}
$$
第一行直接 (1145)。后两行用 (1144) 第二式，$1/(p-1)\le(1+2^{-285})/p$。主项系数 $(1+2^{-285})(.35056+2^{-280})/.3691<.95$。第二行 $d_0\le\sqrt X/(KV)$，判别式参数 $c\le15$，故 $\log(64d_0c)/V\le1/2+1.6/199$。用 $C^2\varphi(C)V/\sqrt X\le1/(K2^u)$ 及 $\varphi(a)\le a$ 得结论。第三行 $d_0\le C^2X\le X^{4/3}$，所用比值至多 $4/3+6.9/199$。在 $a>X/C$ 时左边为零，无须 GRH。

固定 $u,K$，对整数 $0\le t\le u$ 定义
$$
 E_\theta^*(b,t)=
 \begin{cases}
 E_\theta(b,t),&K\ge60,\\
 .95E_\theta(b,t)+\dfrac{3.1}{K\,2^u}
 \left(2^t E_\theta(b,t)+\displaystyle\sum_{l=t}^{u-1}2^l E_\theta(b,l)\right),
                &K<60 .
 \end{cases}                                                             \tag{1213}
$$
则 $\sum_{2^t\le d\le2^u,\ P^+(d)\le2^{b/8}}g_\theta(d)Z_d\le E_\theta^*(b,t)$，因为在此区间有
$d\le 2^t+\sum_{l=t}^{u-1}2^l\mathbf1_{d\ge2^l}$。程序先将括号除以 $2^u$ 的结果上整到 $2^{-120}$，再代入并以相同单位上整。

### 3.2 (1208) 的第一笔与补充项

一般可取 $A_\theta=E_\theta^*(b,0)$。对 $\theta=1$ 还可取 §4 的较小值。证明按 [REFILL §1](REFILL.md) 的同一棵约数分支树，说明需要变的部分。由大至小取出 $\operatorname{rad}D$ 的素因子 $p_1>\cdots>p_k$，至剩余积 $R\le2^{2u}$。剩余的互补约数按 $g_\theta$ 付，单素数入选率不超过 $1/2$，故 $d_0\le\sqrt R$ 的总权至少全部的一半。

对每个这样的 $d_0$ 从 $p_k$ 向 $p_1$ 考虑是否放回。当 $wp_i\le2^u$ 时两支合并提供因子 $1+g_\theta(p_i)$。余下一个因子或无因子时用 $2r$ 即足，2 包含互补损失。当 $wp_i>2^u$ 且 $i\ge2$ 时，$P^+(w)\le p_i$，而
$$
 \lg p_i\le(H_1-2u)/(i-1).
$$
因 $p_1\cdots p_{i-1}$ 取出后仍未停止。故 $w$ 在 $2,\ldots,i$ 的补充项支撑内，$\lg w>u-b_i/8$ 在 $b_i$ 未截小时成立；被 $8B$ 截小时用 $p_i\le2^B$，被 $8u$ 截小时直接包含 1。不会跳过 $h_i\le46$ 的有效项，否则 $p_k\le2^{46/8}<55$，$Rp_k\le54\prod_{3\le p\le53}p<2^{72}$（积只取素数），与 $Rp_k>2^{2u}$ 矛盾。由于 $2r+\sum_{a=2}^i 2(r-1)r^{a-1}=2r^i$，足付全部剩余因子及互补损失。不同起点和路径的终点互异，仍由与 $R$ 的 gcd 和其他已纳入的素因子确定。故可逐颗用这套约数权，再以 (1213) 付每个区间。特别地，第一笔只须上界
$$
         \mathcal Z\left(\sum_{d\mid D,\ d\le2^u}g_\theta(d)\right).
$$
这给出 (1208)，无须完整阶满足额外分布律。

## 4. 把小约数的权转给较大约数

现在 $\theta=1$，记 $g=g_1,\ E=E_1$。要求 $B>0,\ t=u-B\ge14$，$\lambda=H_0-1-2t-20>0$。可以取
$$
 \boxed{\quad A_1=\min\left\{E_1^*(b,0),\quad E_1^*(b,t)+
 \frac{(u+20)E_1^*(b,t)+1.09 E(b,0)+6H_1/(K B)}{\lambda}\right\} .\quad} \tag{1214}
$$

### 4.1 只转移一个不同的素因子

设 $R_*=\prod_{3\le\ell\le31}\ell$（只取素数），$\rho(D)=\lg(D/\operatorname{rad}D)$。对每个真实 $D$ 有
$$
 \begin{split}
 &\sum_{\substack{d\mid D\\ d\le2^t}}g(d)
          \big(\lg D-\lg d-\rho(D)\big)\\
 &\quad=\sum_{\substack{w\mid D\\ w\le2^u}}g(w)
         \sum_{\substack{\ell\mid w\\ w/\ell\le2^t}}\lg\ell/g(\ell)
 \le\sum_{\substack{w\mid D\\ w\le2^u}}g(w)\big(\lg w+2\lg(w,R_*)\big).
 \end{split}                                                            \tag{1215}
$$
两边都限平方自由约数，$(w,R_*)$ 是 gcd。左括号是 $\operatorname{rad}D/d$ 的对数。把每个素因子的贡献交给 $w=d\ell\le2^t2^B$ 正得等式。对 $D$ 只用了最大素因子上限，未以 $\operatorname{rad}D$ 代替 $D$ 的下限。

以 $\lg D\ge H_0-1$ 将右边 $w\le2^t$ 的部分移回。右边允许另收所有 $w$ 的 $g(w)(2\lg(w,R_*)-20)_+$，余下只须对 $w>2^t$ 收 $(u+20)g(w)$。应用 $\mathcal Z$ 后，左边得到小约数和乘 $\lambda$，右边除 (1214) 的 $(u+20)$ 一项外，只须计超出 20 的部分和 $\rho(D)$ 一项。

### 4.2 两种多余对数

* 用 (1212) 前两行中可用的一行，均有 $Z_w\le4.1/\varphi(w)$。按 $v=(w,R_*)$ 分解，超出 20 的部分至多
$$
   4.1 E(b,0)\sum_{v\mid R_*}\frac{g(v)}{\varphi(v)}(2\lg v-20)_+
       \le 4.1\cdot .006 E(b,0) .
$$
十颗素数的 1024 项在程序中用 $(\lfloor\lg(v^8)\rfloor+1)/4$ 代替 $2\lg v$。
* $\rho(D)=\sum_{\ell^a\mid D,\ a\ge2}\lg\ell$。与每个 $d\le2^t$ 合并，(1212) 第三行的主项按 $[d,\ell^a]$ 计。去掉 $d$ 中可能有的 $\ell$ 后，$g$ 的两种权合计恰为 $1+g(\ell)$，故该项不超过
$$
        E(b,0)\sum_{\ell\ge3}\frac{(1+g(\ell))\lg\ell}{(\ell-1)^2}
                  \le1.06 E(b,0).                                      \tag{1216}
$$
和限素数。前 $2^{16}$ 以内用 $1/64$ bit 上整。$n=2^{16}$ 以后按所有整数，放大到 $2(1+1/n)^2\int_n^\infty t^{-2}\lg t\,dt$。合计两个主项小于 $1.09 E(b,0)$。

### 4.3 重复幂的误差只收有限次

先由 (121) 的 **$\zeta_{\mathbb Q}$ RH** 对 $B\ge18$ 得
$$
       \pi(2^B)\le 2^{B/2}+2\psi(2^B)/(B\log2)
                \le3\cdot2^B/B .
$$
每颗 $\ell$ 的可行 $a\ge2$ 个数乘 $\lg\ell$ 至多 $H_1$。又有
$$
 \sum_{d\le2^t} g(d)
 \le 2^{t-1}\prod_{\ell\mid R_*}(1-2/(3\ell))+\tfrac12(5/3)^{10}
 \le .24\cdot 2^t .                                                     \tag{1217}
$$
放宽至全部奇数，仅保留 $\ell\mid R_*$ 时的惩罚因子，展开 $\prod_{\ell\mid R_*}(1-\tfrac23\mathbf1_{\ell\mid d})$。每项按奇数倍计数，误差至多 $1/2$，$t\ge14$ 得末式。因此 (1212) 末项贡献不超过
$$
       \frac{3.05VC^2\varphi(C)}{.3691\sqrt X}
            \cdot.24\,2^t\frac{3\cdot2^B H_1}B
            \le\frac{6 H_1}{K B}.
$$
这里 $2^t2^B=2^u$ 是必要的。对 $d>2^t$ 的原和再用一次 (1213)，得到 (1214)。

## 5. 复核

三份收据的原始重放命令如下。单项实测约 4–6 CPU 秒，不读压缩流。

~~~sh
python3 -I -B -S code/edgeweight.py | cmp - code/receipts/edgeweight.txt
python3 -I -B -S code/transferbit.py | cmp - code/receipts/transferbit.txt
python3 -I -B -S code/edgecheck.py | cmp - code/receipts/edgecheck.txt
~~~

(1211) 与 $d<2^{16}$ 的独立筛比较 512 项。(1210) 以 $2^{22}$ 以内的 295947 颗素数和全部可用起止格核查 1056 项。(1215) 另换为逐素数可加的整数权，实算 3283 个小惰性标签及 128 个含幂次的合成数，两种顺序的和相等。后者中取 $u=36,45,55$ 穷举平方自由约数，两列权各核 384 例，最大的补充下标为 12。对 (1213) 的正权直接求和，与前缀递推核对 750 项。各表值只是上界，后续应用可继续取小。
