# 任意次 Frobenius 幂的单轴平滑 Chebotarev 界

## 1. 结论（P-GRH-03 续，CONDITIONAL）

> 对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

以下只用第一族，尤其不假设任何新子域的 GRH。动机是 [WITNESS (2692)](WITNESS.md) 中素数二次幂的权在每个远处移位都可能有主项。以下界的误差**同时独立于幂次和素数所在区间的中心**。适用于平滑权，不是任意短区间的相对误差界。文献范围见 [SPLIT §1](SPLIT.md)，另查 [HATSEAL §§2–3](HATSEAL.md)、[SUBFIELD §1](SUBFIELD.md)、[ALLPOWERS](ALLPOWERS.md) 与仓库的理想和零点展开。这里把所需的子群、解析转移与端点常数直接证明。

令 $M\ge3$ 为奇数，$A=9$ 或 $25$，$t=1$ 或 $t=\ell^a\mid M$ 为素数正次幂。$k$ 为任意正整数。只在 $p\nmid30M$ 的素数上定义
$$
 I_k(p)=\mathbf1_{M\mid p^k-1,\ A^{(p^k-1)/t}=1\bmod p}.
$$
先检第一个条件。它表示 $\mathbb Q(\zeta_M,A^{1/t})$ 中 Frobenius 的 $k$ 次幂是单位元。置
$$
 \begin{gathered}
 U=(\mathbb Z/M)^\times,\qquad B=U[k]=\{c\in U:c^k=1\},\\
 B_+=B\cap\{c\equiv1\bmod\ell\},\quad w=t/(t,k),\qquad
 \rho_k=\frac{|B|-(1-1/w)|B_+|}{\varphi(M)} .                       \tag{2705}
 \end{gathered}
$$
$t=1$ 时 $B_+=B$。取 $X\ge64M,\ T\ge4,\ D>0$。实函数 $W\in C_c^4(\mathbb R)$ 支撑在 $[\log(X/2),\log(2X)]$，且
$$
 |W|\le2,\quad
 |\widehat W(y)|\le D\min(1,T^2/y^2),\qquad
 \widehat W(y)=\int W(x)e^{iyx}\,dx .
$$
在 0 处右侧取 $D$。则
$$
 \boxed{\quad
  \left|\sum_p\frac{\log p}{\sqrt p}\,W(\log p)I_k(p)
      -\rho_k\int W(x)e^{x/2}dx\right|
       \le 3\{DT\log(100M^3(T+2))+37\}.
       \quad}                                                        \tag{2706}
$$
和中只取好素数，因支撑自动成立。若 $w=1$，外侧的 3 可改成 1。$X$ 在量词中为区间中心，非位长。

### 1.1 至多三组完全分裂检验

给子群 $S\le U$，若 $v=1$ 或 $v\mid t$ 且 $S$ 逐点模 $v$ 为 1，记
$$
       L_{v,S}(p)=\mathbf1_{p\bmod M\in S,\ A^{(p-1)/v}=1\bmod p}.
$$
有恒等式
$$
          I_k=L_{1,B}-L_{1,B_+}+L_{w,B_+}.                           \tag{2707}
$$
事实上在 $B\setminus B_+$ 上 $\ell\nmid p-1$，幂条件自动满足。在 $B_+$ 上，$e=(p^k-1)/(p-1)$ 满足 $v_\ell(e)=v_\ell(k)$。对 $\ell$ 互素次幂几何和模 $\ell$ 即为该幂次，取 $\ell$ 次幂的步骤由 $(1+u)^\ell-1$ 的二项展开知赋值恰加一，因 $\ell$ 奇。因此 $w\mid p-1$，且
$$
      A^{(p^k-1)/t}=(A^{(p-1)/w})^{e/(e,t)},\qquad
      (e/(e,t),w)=1 .
$$
同一论证对 $B_+$ 中任意整数代表 $>1$ 可作，说明该子群逐点模 $w$ 是 1。$t=1$ 不需赋值论证。三个密度 $|S|/(v\varphi(M))$ 按同一符号相加给 (2705)。

## 2. 子域的零点为什么可用

### 2.1 $v>1$ 时的固定域

写 $K=\mathbb Q(\zeta_M,A^{1/v})$，次数 $v\varphi(M)$。对 $v=1$ 另见 §3.2。每个 $c\in S$ 作 $\zeta_M\mapsto\zeta_M^c$、固定实根。这是在 $K$ 上的中心子群，因 $c\equiv1\bmod v$，在其余共轭根上也只固定根。用 [SPLIT §2.1](SPLIT.md) 的次数可知这些映射均存在。于是 $F=K^S$ 是 Galois 全虚域，含 $\zeta_v$，次数 $d=v\varphi(M)/|S|$。在 $p\nmid30M$ 处，$L_{v,S}(p)$ 等于 $F$ 的完全分裂指示。确实给定 $p\bmod M\in S$，$v\mid p-1$，Frobenius 固定实根等价于其约化在 $\mathbb F_p$，也等价于存在任一根。

取 $K$ 的整数单项式基（基作为有理向量空间的基，根换成 $3^{1/v}$ 或 $5^{1/v}$）。把各项对 $S$ 求和，选出 $d$ 个独立者；可行因求和算子在 $F$ 上为非零标量。每个嵌入下各项模至多 $5|S|$，故
$$
                 |\Delta_F|^{1/d}\le25|S|^2d\le25M^3 .              \tag{2708}
$$

### 2.2 只将真域假设向下传

需要 $\zeta_K/\zeta_F$ 在开临界带全纯。以下对有限 Euler 因子只删除 $p\mid30M$ 的项，记作星号。每个 $S$ 的角色 $\chi$ 延到 $U$，可逐次添一个元 $u$，若其商群中的阶为 $j$，把 $u$ 的值定为原来 $u^j$ 的值的一个 $j$ 次根。亦以 $\chi$ 记模 $M$ 的 Dirichlet 角色。令
$$
       L_F(s,\chi)=\sum_{\mathfrak a\ne0}
               \chi(N\mathfrak a)(N\mathfrak a)^{-s}
$$
对非零整理想求和，$\Re s>1$。$F$ 上方的相对 Frobenius 在 $S$ 上由 $N\mathfrak p\bmod M$ 决定，因其在 $\zeta_M$ 上作该幂且此作用忠实。因此
$$
          \zeta_K^*=\zeta_F^*
                \prod_{\chi\in\widehat S,\ \chi\ne1} L_F^*(s,\chi).
                                                                        \tag{2709}
$$
逐素理想核对时，若 $N\mathfrak p\bmod M$ 的阶为 $f$，则 $|S|$ 个角色在它上面均匀取遍 $f$ 次单位根，给出 $|S|/f$ 个剩余次数 $f$ 的局部因子。剩余次数也可直接按有限域中 $\zeta_M$ 的轨道计，因为 $K=F(\zeta_M)$，素于 $M$ 时单位根两两之差为局部单位，幂基的相对判别式在这里亦为单位。

为证全纯性，按 [SPLIT §2.3](SPLIT.md) 对 $F$ 的每个逆理想类选与 $M$ 互素的整理想 $\mathfrak c$，以 $l=N\mathfrak c$。格上的权改为
$$
           \overline{\chi(l)}\,\chi(N_{F/\mathbb Q}x),\qquad x\in\mathfrak c .
$$
按 $M\mathfrak c$ 的陪集常值，全虚域的单位范数为 1，原点权为 0。该节大端的收敛和小端所有非零频率的界仍成立，只把 $4$ 换为 $M$。**无须证明零频系数为 0**。保留零频率会多一项常数乘 $t^{-d/2}$，在 $(0,1)$ 作该节 Mellin 积分只给 $s=1$ 的可能极点。故在 $0<\Re s<1$ 全纯。这里的 Mellin 因子为无零的 $\Gamma(s)^{d/2}$ 乘非零常数与指数函数。删除的各有限因子于该带均无零无极，(2709) 证明了所需包含。现在只对 $K$ 使用篇首第一族 $(M,v,1)$ 或 $(M,1,v)$ 的 GRH，得到 $F$ 的带内零点全在临界线上。

### 2.3 解析常数

[P205 §§1.1–1.4](../n-tail-20261213/SPLITTING.md) 对全虚域的理想、格及函数方程证明适用于 $F$。第一步生成整数环格的有限指数基已在 §2.1 给出，其余格证明仅用全虚嵌入和次数。当中 (F2) 右侧可取 $(1000M^3)^{3d}|s+3|^{2d+2}$，因 (2708) 在 $\Re s=-1$ 给 $(25M^3)^{3d/2}2^d(1+|\Im s|)^{3d/2}$。在 [SPLIT §3.1](SPLIT.md) 的圆盘上相应改用 $100d(R+5)\log(1000M^3(R+5))$，其余证明不变，故可用 (6) 与 (8)。以 $1/2+T$ 代入，得到
$$
   \frac1d\sum_y m_F(y)\min(1,T^2/y^2)
                     \le T\log(100M^3(T+2)).                         \tag{2710}
$$
因为除以 $T$ 后左侧至多是 $d^{-1}\sum m_F(y)2T/(T^2+y^2)$，再用 $\log(25M^3)+\log((1/2+T)/(2\pi))+2/(1/2+T)+2/(T-1/2)$ 即可。

## 3. 平滑界

### 3.1 $v>1$ 的一项

应用 [TRACEFIT (355)](TRACEFIT.md) 的真域公式，$\Sigma$ 用 (2709) 所得的 $F$ 零点。此处仅继承篇首 $K$ 的 GRH。按§2.3 的增长可以逐字作该文 §1.1 的反演。$W$ 的支撑只在正轴，判别式项为零。归一化后，令 $b_F(n)=c_F(n)/d$。有
$$
 \begin{split}
 \sum_n \frac{b_F(n)}{\sqrt n} W(\log n)
    ={}&\frac1d\int W(x)e^{x/2}dx
          -\frac1d\sum_y m_F(y)\widehat W(y)\\
       &+\int W(x)e^{-x/2}
                  \left(\frac1d-\frac1{2(1-e^{-x})}\right)dx .
 \end{split}                                                         \tag{2711}
$$
最后一行由 $\Psi$ 级数反演，见 [WITNESS (2704)](WITNESS.md)；非偶函数时在 $\Re\Psi$ 的积分出现 $W(x)$ 和 $W(-x)$ 的半和。具体地 (355) 中 Gamma 项的系数在 $F$ 全虚时为 1，$\Re(1/(k+1/2+iy))$ 的逆变换为 $e^{-(k+1/2)|x|}/2$。所以只支撑于正轴时出现 $1/2$。也可从 [SPLIT (6)](SPLIT.md) 在 $\Re s=2$ 对系数为 $d/2$ 的 $\Psi(s)$ 直接作单边反演核对。

(2711) 的零点项至多 $DT\log(100M^3(T+2))$，末项至多
$$
      \frac{2\log4\sqrt{2/X}}{1-2/X}<1                               \tag{2712}
$$
因 $X\ge192$。一次素数项为 $\log p$ 乘 $L_{v,S}(p)$。高次幂最后统一处理。

### 3.2 $v=1$ 的一项

在 $p\nmid M$ 上把子群指示写成 $U/S$ 全部角色的等权平均。来自平凡字符的主项系数 $|S|/\varphi(M)$。对每个非平凡字符取导子 $f\mid M$ 的本原字符 $\chi$，主字符用 $f=1$ 的 Riemann zeta。一次素数不受改变。按 [HATSEAL §2](HATSEAL.md) 只对第一族 $(f,1,1)$ 的 Dedekind zeta 用 GRH。在 (1294) 对 $u=T$ 取实部。令 $a=0,1$ 据角色奇偶，$\lambda=1/2+T$。用 $\Psi(x)\le\log x$（该文 §3），而
$$
   |L'/L(\lambda,\chi)|\le\sum_{n\ge2}(\log n)n^{-4}
                 <1/2
$$
由 $\log n<n$ 及 $\sum_{n\ge2}n^{-3}\le1/4$。故
$$
 \sum_y\frac{2T}{T^2+y^2}\le\log\frac{f(\lambda+1)}{2\pi}+1+
                      \frac2\lambda+\frac2{\lambda-1}
                  <\log(100M^3(T+2)).
$$
最后两个分式只在平凡字符需要。于是 (2710) 去掉 $d$ 后同样成立。

在 (1295) 的反演中直接使用 $\int W(x)e^{(s-1/2)x}dx$。它在固定竖带可四次分部积分，故该处逐项换序仍成立，常数项和导子项因 $W(0)=0$ 消失。每个零点给 $-\widehat W(y)$，有极点时给 $\int W(x)e^{x/2}dx$，负整数处的和为
$$
  -\int W(x)\sum_{\nu\ge0} e^{-(2\nu+a+1/2)x}\,dx .
$$
主字符时从 $\nu=1$ 开始。故其模亦由 (2712) 控制。这里不用实子域的函数方程，也未假设额外的 Dirichlet GRH。

### 3.3 还原一次素数

每处 $|b_F(p^a)|\le\log p$，角色项也同界。令 $z=2X$，由 [HATSEAL §3](HATSEAL.md) 的 $\vartheta(v)\le 2v\log2$，
$$
  \sum_{p^a\le z,\ a\ge2}\log p
       \le 2\sqrt z+2z^{1/3}\lg z\le9\sqrt z .
$$
最后用 $\max_{z\ge1} z^{-1/6}\lg z=6/(\exp(1)\log2)<3.5$。乘 $2\sqrt{2/X}$ 得删去所有高次幂的成本至多 36，独立于 $X$。结合 (2712) 即得 (2706) 的每项界，再作 (2707)。

## 4. 同时约束任意多个混合根

本节改用 P212 中更大的子族，明确写为

> 对每个正奇数 $M$ 及每个正因子 $u\mid M$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/u})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍只用第一族。$M,k,X,W,T,D$ 如 §1（这里 $W$ 是函数）。取 [SUBFIELD (253)](SUBFIELD.md) 的根群 $R\le(\mathbb Z/t)^2,\ t\mid M$，记 $R_\ell$ 为其 $\ell$ 初等分量（即所有阶为 $\ell$ 的幂的元素组成的子群，允许高次幂）。读 $K(R;M)$ 中 Frobenius 的 $k$ 次幂平凡的指示 $I_{k,R}$。用
$$
   R'_\ell=k R_\ell,\quad
   e_\ell=(k,\ell-1),\qquad
   J=\#\{\ell\mid t:\ |R'_\ell|>1,\ e_\ell>1\},\qquad
   \rho_{k,R}=\frac{|B|}{\varphi(M)}
        \prod_{\ell\mid t}\left(1-\frac{1-|R'_\ell|^{-1}}{e_\ell}\right)
$$
（积只过素数）。则
$$
 \boxed{\quad
  \left|\sum_p \frac{\log p}{\sqrt p}W(\log p)I_{k,R}(p)
      -\rho_{k,R}\int W(x)e^{x/2}dx\right|
    \le3^J\{DT\log(1000M^4(T+2))+37\}.
       \quad}                                                        \tag{2713}
$$

**证明。** 先限 $p\bmod M\in B$。若 $p\not\equiv1\bmod\ell$，$R_\ell$ 的幂次条件自动成立。否则由 §1.1 对每个混合有理底数的同一计算，$p-1$ 被 $R'_\ell$ 的指数整除，原要求等价于全部 $R'_\ell$ 在一次素数处分裂。这里具体可在 $(\mathbb Z/\ell^a)^2$ 表示 $R_\ell$，把每个向量乘 $k$ 恰是把分母消去 $\ell^{\min(a,v_\ell(k))}$，再乘一个单位。每个 $\ell$ 的条件在 $B$ 内是
$$
    1-\mathbf1_{c\equiv1\bmod\ell}
       +\mathbf1_{c\equiv1\bmod\ell}\,
                 \mathbf1_{R'_\ell\text{ 的各根在 }\mathbb F_p},
                  \qquad c=p\bmod M.
$$
在 $B$ 中模 $\ell$ 的像有 $e_\ell$ 个元素。事实上 $\mathbb F_\ell^\times$ 循环，每个 $e_\ell$ 次单位根逐层唯一提升为 $e_\ell$ 次单位根，因为导数模 $\ell$ 为单位，CRT 补其余分量为 1 即可。故这些事件在各 $\ell$ 对均匀 $c\in B$ 独立。若 $R'_\ell=0$，括号恒 1。若 $e_\ell=1$，只取最后一项。乘开至多 $3^J$ 项，每一项（除符号外）要求 $c$ 属于某子群 $S\le B$，以及某一批 $R'_\ell$ 的根全在 $\mathbb F_p$。令 $R_0$ 为该批的直和，$S$ 逐点模其指数为 1。

在 $R_0\ne0$ 时，用 $K=K(R_0;M)$，取固定根的 $S$。按 [SUBFIELD §1](SUBFIELD.md) 与 (253) 的基，根嵌入可固定，且 $S$ 作用在有关的单位根上平凡，故仍为中心子群。§2 的证明给 $F=K^S$ 的次数 $d=\varphi(M)|R_0|/|S|$ 和 GRH。这里的包含先用 (2709)，传入 $K$ 的 GRH 用 SUBFIELD 的第一族 $(M,u,u)$，$u$ 整除 $R_0$ 的指数。表示混合根的基元可用 $3^{i/t}5^{j/t}$，$0\le i,j<t$，换回 $3,5$ 因 $t$ 奇，故 (2708) 改成 $225|S|^2d\le225M^4$。在 §2.3 把竖带界中 $1000M^3$ 换为 $1000M^4$，(2710) 的 $100M^3$ 换成 $1000M^4$ 即足。$R_0=0$ 时仍是 §3.2 的 $(f,1,1)$，$f\mid M$。这样每项的主系数为 $|S|/(\varphi(M)|R_0|)$。先对 $c\in B$ 的均匀平均展开，再用各因子独立性，和正好是 $\rho_{k,R}$。证毕。

**适用范围。** 例如 $k$ 与每个相关 $\ell-1$ 互素时，核查的根数再多也只付一次误差。这个结果没有绕开 [JOINTTRACE (2231)](JOINTTRACE.md) 的方法限制。这里每项的分裂指示都是一个商群的正则表示的归一化迹，由 (2707) 或 (2713) 的展开，在共同好素数分别使用 (2231) 的 $t=1$ 即能控制这些检验的改变量，三角放大与上文相同。主用途是**从真的显式公式上移走素数幂**，不是从单域误差得出无限尾价格。

## 5. 检验

从本目录执行

~~~sh
python3 -I -B -S code/powerclass.py | cmp - code/receipts/powerclass.txt
~~~

在 $3\le M\le105$ 中 12 个奇模数与五种根群、16 个不同幂次上取 960 例。对每个 $c\in B$，直接把平移向量乘 $1+c+\cdots+c^{k-1}$ 数消去比例，和 (2713) 的积比较。$M\le27$ 的部分另从 916400 份平移逐个检验。对 126400 个好素数局部幂次以直接模幂核对 (2707)，41759 个为真。

还对 $X=10^6$，$W(x)=(1-4(x-\log X)^2)_+^6$ 测 72 组实际带和。可取 $D=1,\ T=10$，因 $W$ 积分至多 1，$|W'|\le24$，$W'$ 在两侧各一个极值，故 $\int|W''|\le96$。主积分展开到偶次 50，以网格再核。带内共 74951 颗素数，观测的误差与 (2706) 右侧的最大比值约 $.0019995$。该项为浮点自检，没有用它缩小解析常数。归一化时另由 [SPLIT (6)](SPLIT.md) 的单边对数导数核对 (2711) 的 Gamma 项系数 $1/2$。
