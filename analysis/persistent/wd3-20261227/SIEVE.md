# 不附加假设，把小素数端再向右推

## 1. 实际删去的范围（P-WD3-21 · PROVED）

记 $V=\log X$，其余大写量用 [WD3 §1](WD3.md)。对每个固定 $0<v\le.001$，在满足 WD3-count 所有筛选条件的素数里，
$$
 \#\{\ell\le x\}\le\frac{1000x}{\log x\log\log x}
 \quad\left(T\le x\le T V^2,\quad X\text{ 充分大}\right).
                                                               \tag{21}
$$
因而可从 [ARITHMETIC (9)](ARITHMETIC.md) 中再删去
$$
                \ell\le T V\,\frac{\log V}{\log\log V}          \tag{22}
$$
而只损失 $o_v(T)$ 颗。特别，任何固定倍的 $T\log X$ 都已无条件覆盖。这里使用的是**真实的** $9$ 的阶没有小素因子。筛选包含 $P^-(h_\ell)>X^u$，正好保证 $\log^{1/200} x<X^u$ 后可用下文的筛。因 $\log x\ge V/2,\log\log x\ge(\log V)/2$，(22) 的损失至多 $4000 T/\log\log V$。这些是充分大时的界，所引定理的有效绝对常数未数值化。

若把 $e=(\ell-1)/(2d)$ 的因子也保留，可以再处理如下部分。**固定** $0<\sigma<1/3$，以下两项同时成立的素数只有 $o_{v,\sigma}(T)$ 颗：
$$
 \ell\le T V^{1+2\sigma},\qquad
 \exists m\mid e,\quad V^\sigma\log V\le m\le V^{1/3}/(5\log V).
                                                               \tag{23}
$$
允许合数、素数幂。也就是说用 (23) 后，除可忽略的标号外，在这个范围连 $e$ 的小素因子一起积累也达不到下端。精确地，若区间是 $[A,B]$，$A>1$，把 $e$ 中所有 $\le B/A$ 的素因子按重数相乘，积须 $<A$。否则顺次相乘到首次 $\ge A$ 即落入 $[A,B]$。没有把 $e$ 当成无平方的数。

## 2. 在辅助指标上作无条件 Chebotarev 计数

先对任意 $\ell>3$ 惰性置 $D_\ell=[h_\ell,g_\ell]$，$e_\ell=(\ell-1)/(2D_\ell)$，为奇正整数。设 $m$ 为奇正整数，$s$ 无平方因子，$(s,30m)=1$，$n=ms$。记 $A(m,s;x)$ 数 $\ell\le x$ 中满足
$$
 \ell>3,\quad\ell\equiv3\bmod4,\qquad m\mid e_\ell,\qquad
     q\mid\ell-1,\quad 9^{(\ell-1)/q}\ne1\bmod\ell
                       \quad\text{对每个素数 }q\mid s
                                                               \tag{24}
$$
的素数。最后一组条件称为 $E_q$。它要求 $q\mid h_\ell$，因若 $q\nmid h_\ell$ 则 $h_\ell\mid(\ell-1)/q$。不要求反向成立。

用分裂域
$$
 F=\mathbb Q(\zeta_{4n}),\qquad
 L=F(\xi,\psi),\quad \xi=3^{1/n},\quad \psi=5^{1/m}
$$
（正实根）。取 $\zeta_t=\exp(2\pi i/t)$。其 Galois 元的参数恰为所有
$$
   a\in(\mathbb Z/4n)^\times,\quad b\in\mathbb Z/n,\quad c\in\mathbb Z/m,
 \quad
 (\zeta_{4n},\xi,\psi)\longmapsto
       (\zeta_{4n}^a,\zeta_n^b\xi,\zeta_m^c\psi).
$$

给出次数核验以免在 3 或 5 整除 $m$ 时误用互素性。$\operatorname{Gal}(L/F)$ 注入后两个循环群的积。若不满，商群有某个素数 $q$ 阶商（取极大真子群）。因此存在非零线性条件 $u'b+v'c=0\bmod q$，其中 $0\le u',v'<q$，非零系数所对应的模数须被 $q$ 整除。于是 $(3^{u'}5^{v'})^{1/q}$ 落入 $F$，因为它是 $\xi^{nu'/q}\psi^{mv'/q}$，零系数的因子略去。这个实数生成次数恰为 $q$ 的域：对 $q$ 次方等式取域范数，用 3 或 5 处的赋值得次数被 $q$ 整除。由于 $q$ 奇、其余共轭非实，该域不可能是 Galois 域，和它是 Abel 扩张 $F/\mathbb Q$ 的子域矛盾。加上分圆域的全部 $\varphi(4n)$ 个自同构，得
$$
   N=[L:\mathbb Q]=2\varphi(n)nm\le2m^3s^2 .
$$

对于不分歧且 $\ell\nmid30n$ 的素数，(24) 在 Frobenius 上恰是
$$
 a=3\bmod4,\quad a=1\bmod n,\quad b=0\bmod m,\quad c=0\bmod m,
                \quad(b,s)=1.                                  \tag{25}
$$
确实 $m\mid e_\ell$ 等价于 $\ell=1\bmod m$ 且 $3^{(\ell-1)/m}=5^{(\ell-1)/m}=1$。因为 $m$ 奇，$9^{(\ell-1)/(2m)}=3^{(\ell-1)/m}$，第二底数相同。取 $L$ 中 $\ell$ 上方一处，Frobenius 作用模该处是 $\ell$ 次幂。分别看 $\xi^{n/m},\psi$ 和 $\xi^{n/q}$，就会把三个幂条件翻译为 $\zeta_m^b=\zeta_m^c=1,\ \zeta_q^{2b}\ne1$，最后一式因 $q$ 奇等价于 $q\nmid b$。模该处不丢单位根的阶，因 $t^{4n}-1$ 模 $\ell$ 无重根。条件共轭不变，且 $a$ 唯一，$b$ 有 $\varphi(s)$ 个选择，$c$ 唯一。故相应集合 $C$ 满足
$$
                 |C|/N=1/(2m^2\varphi(m)s).                    \tag{26}
$$

记 $d_L$ 为绝对判别式。用基 $\zeta_{4n}^i\xi^j\psi^k$，$0\le i<\varphi(4n),\ 0\le j<n,\ 0\le k<m$。这些代数整数张成 $L$ 且数目为 $N$，判别式为嵌入矩阵行列式的平方，绝对值是 $d_L$ 乘以相对于整基的变基行列式平方。各元素共轭的模至多 15，故
$$
                d_L\le (15N)^{2N}.                             \tag{27}
$$
坏素数至多 $\log(30n d_L)/\log 2$ 个，已把所有分歧处包括在内。

### 2.1 所用无条件定理的版本

M. Ram Murty、V. Kumar Murty、N. Saradha，*Modular Forms and the Chebotarev Density Theorem*，Amer. J. Math. **110** (1988), 253–281，[期刊](https://doi.org/10.2307/2374502)，[作者提供的原页](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/Murty_ModularFormsChebotarevDensity.pdf)，Git blob `93a24582b4cb87d645e483d7c9ca015569d416c4`。核过印刷页 261、262、279。只用该文明确写出的下列三式。$L/K$ 为有限 Galois 数域扩张，$G$ 为群，$C$ 为共轭不变子集，$\pi_C(x)$ 数范数 $\le x$、不分歧且 Frobenius 属于 $C$ 的 $K$ 的有限素位，$N=[L:\mathbb Q]$。此处 $K=\mathbb Q$。

* §3.1，Proposition 3.3，p.261。$\log x\gg N(\log d_L)^2$ 时，
$$
 \left|\pi_C(x)-\frac{|C|}{|G|}\operatorname{Li} x\right|
 \le \frac{|C|}{|G|}\operatorname{Li}(x^{\beta_0})+
 O\!\left(k(C)x\exp\{-c\sqrt{(\log x)/N}\}\right).
$$
$k(C)$ 是 $C$ 包含的共轭类数。无例外实零点 $\beta_0$ 时删第一项，$c>0$ 为绝对常数。
* p.279，Theorem 6.2 证明中明列的 Stark 估计。对 $\mathbb Q$ 的任一正规扩张，若有该例外实零点，
$$
 \beta_0<\max\{1-1/(4\log d_L),\,1-c_1/d_L^{1/N}\},
$$
$c_1>0$ 是有效绝对常数。这里引用该页不编号的式子，不把 Theorem 6.2 本身当作零点定理。
* Proposition 3.4，p.262。存在绝对常数 $C_B,C_0>0$，在 $\log x\ge C_0(\log d_L)(\log\log d_L)(\log\log\log(e^{20}d_L))$ 时有 $\pi_C(x)\le C_B |C|\operatorname{Li}(x)/|G|$。必要时增大常数。这是原页转述的 Lagarias–Montgomery–Odlyzko 上界。

以上常数按原文 p.255 的约定。本文不把更精确的起点归给该论文。

### 2.2 统一使用范围

取 $L_x=\log x$。当 $m\le L_x^{1/10},\ s\le L_x^{1/100}$ 时，(27) 给 $N\le2 L_x^{8/25}$，$N(\log d_L)^2\le4N^3\log^2(15N)=o(L_x)$，因为 $24/25<1$。有例外项时 $1-\beta_0\ge L_x^{-2/3}$ 对充分大 $x$ 成立，因 $d_L^{1/N}\le900 L_x^{16/25}$、$16/25<2/3$。普通误差里 $\sqrt{L_x/N}\ge L_x^{17/50}/\sqrt2$，$k(C)\le N$。故两项和坏素数误差均比 $x/L_x^5$ 小任意固定倍。由 (26) 对充分大 $x$ 统一得到
$$
 \left| A(m,s;x)-\frac{\operatorname{Li}x}{2m^2\varphi(m)s}\right|
                  \le x/L_x^5.                                \tag{28}
$$

第二个范围只取 $s=1$，$m\le L_x^{1/3}/\log L_x$。此时 $N\le2L_x/(\log L_x)^3$，由 (27) 有 $\log d_L\le 4L_x\log(30L_x)/(\log L_x)^3$，所以 Proposition 3.4 所需的三个因子乘积为 $O(L_x\log\log L_x/\log L_x)=o(L_x)$。用 $\operatorname{Li}x\le2x/L_x$（对充分大 $x$，可求导比较），吸收坏素数后有
$$
          A(m,1;x)\le\frac{(C_B+1)x}{m^2\varphi(m)L_x}.           \tag{29}
$$

## 3. 从局部密度到阶的最小素因子

令 $z=L_x^{1/200}$，$m\le L_x^{1/10}$ 为奇数。$A_*(m;x)$ 数 $A(m,1;x)$ 中额外满足 $P^-(h_\ell)>z$ 的素数。对所有 $q\le z,\ q\nmid30m$，这种素数必须避开 $E_q$，不论 $q$ 是否整除 $\ell-1$。把满足 $E_q$ 的这些 $q$ 乘成 $R_\ell$。

用 [WINDOWS §2.1](../n-tail-20261213/WINDOWS.md) 的单式 Selberg 平方系数恒等式，取 $b=30m,\ w=1$，该节 $U$ 可取 $z^8$。以 $\mathcal I$ 表示 $i\le z$、$(i,30m)=1$ 的无平方因子正整数，记
$$
 G_z=\sum_{i\in\mathcal I}\frac1{\varphi(i)},\qquad
 \lambda_i=\frac{i}{G_z}\sum_{j\in\mathcal I,\ i\mid j}
                    \frac{\mu(j/i)\mu(j)}{\varphi(j)} .
$$
该节给出 $\lambda_1=1,\ |\lambda_i|\le1,\ \sum_{i,j}\lambda_i\lambda_j/[i,j]=1/G_z$ 和 $G_z\ge\varphi(30m)\log z/(30m)\ge4\varphi(m)\log z/(15m)$。这里只调用系数恒等式，实际被筛的是 Frobenius 条件。因为 $R_\ell=1$ 时平方恰为 1，而任何时候都非负，
$$
 \begin{aligned}
 A_*(m;x)
 &\le\sum_{\ell\text{ 计入 }A(m,1;x)}
         \left(\sum_{i\in\mathcal I,\,i\mid R_\ell}\lambda_i\right)^2\\
 &=\sum_{i,j\in\mathcal I}\lambda_i\lambda_j A(m,[i,j];x)\\
 &\le\frac{\operatorname{Li}x}{2m^2\varphi(m)G_z}
                + z^2 x/L_x^5
 \le\frac{1000x}{m\varphi(m)^2 L_x\log L_x} .                    \tag{30}
 \end{aligned}
$$
第二行的最小公倍数 $\le z^2=L_x^{1/100}$，所以可以用 (28)。主项常数至多 $15\cdot200/4=750$，余项相对最后的单位尺度至多 $L_x^{.01-5+1+.3}\log L_x=o(1)$。取 $m=1$ 即得 (21)。这一步**没有**假定某个固定 $d$ 的素因子服从 Frobenius 分布。

## 4. 对指标的约数求并集

对任意 $A\ge1$，
$$
 \sum_{m\ge A}\frac1{m^2\varphi(m)}
 \le\sum_{m\ge A}\frac1{m\varphi(m)^2}
 \le \frac{8e^6}{3A^2}.
$$
因为 $(p/(p-1))^2-1\le6/p$，如 [WINDOWS §2](../n-tail-20261213/WINDOWS.md) 按不同素数展开，$\sum_{m\le y}(m/\varphi(m))^2\le y\prod_p(1+6/p^2)\le ye^6$，在 $[2^j A,2^{j+1}A)$ 上乘 $(2^j A)^{-3}$ 相加。

因此在 $P^-(h_\ell)>z$ 下，$e_\ell$ 有约数 $m\in[A,L_x^{1/10}]$ 的 $\ell\le x$ 至多 $3000e^6 x/(A^2 L_x\log L_x)$ 颗。不限粗糙性，把右端点加到 $L_x^{1/3}/\log L_x$，由 (29) 则至多 $8e^6(C_B+1)x/(3A^2 L_x)$ 颗。这里始终只数 $\ell>3$ 惰性，故 $m$ 必奇。代 $x=T V^{1+2\sigma},A=V^\sigma\log V$。这时 $V/2\le L_x<V$，故 $V^{1/3}/(5\log V)\le L_x^{1/3}/\log L_x$。得到至多 $16e^6(C_B+1)T/(3(\log V)^2)$ 颗，证明 (23)。

**这条方法的界限。** 即便取固定 $\sigma$ 任意接近 $1/3$，它还要求 $e$ 有中间大小的约数。例如大素指标不满足。将 (21) 的右边用到 $x=T V(\log V)^{1+\epsilon}$，所得上界和 $T$ 的比已趋于无穷。辅助数域的次数与判别式约束详见 §2.2，不能在 (28) 里直接塞进完整指标 $e>X^{97v/60}$。

## 5. 有限核验（P-WD3-22 · FINITE COMPUTATION）

运行 `python3 -I -B -S code/sieve.py`。枚举 12 组 $(m,s)$ 的 1570486 个仿射群参数，核 (25) 的元素数、共轭条件和 (26)，包括 $3,5,9,25,49$ 作 $m$ 及 $s=77$。用 fibrekit 遍历 $7\le\ell\le200000$ 的 9005 颗惰性素数，81045 次逐颗核对 $m\mid e_\ell$ 与两个幂条件。取比渐近筛限大得多的 $z=11,23,41,71$，用 [switch.py](../wall-20261223/code/switch.py) 的有理系数核 38620 个样本的平方展开。$m=1,z=71$ 时，实际阶无这些小因子者 2091 颗，避开所选 $E_q$ 者 4308 颗，平方权和约 5085.6566。另核次数、判别式指数和至 $10^4$ 的初等均值界。这里只检验局部等价和筛的代数步骤，没有把外部有效定理的起点当成已达到。
