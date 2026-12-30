# 在同一颗补偿素数上保留全部混合方向

## 1. 用循环方向代替两个坐标的阶（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只用上文两族对 $3\le m\mid n,\ u=v\mid m$ 的 Dedekind zeta 的 GRH。$n\ge3$ 为奇数，$\lambda=\ln X,\ s=\ln T\ge128$。真域上调用 [SUBFIELD (253)](SUBFIELD.md)。以下两种检验均只用**一个混合根**的域。
$$
 \begin{split}
  E_e(m;t,w)&=\mathbb Q\big(\zeta_m,(9^{w_1}25^{w_2})^{1/t},i^e\big),\\
    &e=0,1,\quad 3\le m\mid n,\quad t\mid m,\quad
                        (w_1,w_2,t)=1 .
 \end{split}                                                       \tag{3096}
$$
根取正实，$w$ 是模 $t$ 的向量，$t=1$ 包括在内。$E_e$ 的次数为 $d_e=2^e\varphi(m)t$。记 $\sigma_e(m;t,w)$ 为真零点纵坐标的重数测度。比较表在 $p<X$ 的整行不动，在 $p\ge X$ 指定一对新的非零剩余类，再按同一 Frobenius 规则读所有域。只需要未分歧一次项发生改动，因所用上端小于 $X^2$。要求在每个 (3096) 上以实际 $d,A$ 有一份非负谱 $\tilde\sigma_e$ 通过 [PASTTRACE (3075)](PASTTRACE.md) 的 $[-\lambda-S,\lambda+S]$ 检验。每个域用同一份谱做全部测试。

* 检验 I 不再另加条件。取 $D_*=2n\,\tau_0(n)$，$\tau_0$ 为约数个数。
* 检验 II 另要求下列每个差对比较表也是非负测度。取 $D_*=2n$。
$$
   \sigma_e^\circ(m;t,w)
     =\frac{1}{\varphi(t)}
                \sum_{a\mid t}\mu(t/a)\,\sigma_e(m;a,w\bmod a).       \tag{3097}
$$
两种都**不要求**比较表的谱有整数重数。$S$ 及非谱参数取
$$
 \begin{split}
 &2^{16}D_*s^2\le\lambda\le T^{1/4},\quad
 U=D_*\big(12+\ln(30n^2)+\ln(3+T)\big),\\
 &\tau=1024 U,\quad k=1+\lceil12s\rceil,\quad S=2k\tau,\qquad
             \rho=8\lceil\lambda\rceil/T .
 \end{split}                                                       \tag{3098}
$$
则 $U\le2D_*s,\ S<\lambda$，因为 $n\le\lambda$，$s\ge128$。

对 $p\ge X,\ p\equiv3\bmod4$ 取 $g=(n,(p-1)/2)$，固定任一个乘法群生成元，读出 $3,5$ 的指数对模 $g$ 为 $v_p$。置
$$
       z(p)=(g,\,(\mathbb Z/g)^\times v_p),                          \tag{3099}
$$
$g=1$ 时第二项只有一个值。更换生成元不影响这个值。改表用替换后两剩余类的相应指数。这里包括 [NEARSPLIT (3085)](NEARSPLIT.md) 的全部信息，因为两个真指标就是指数分别和 $M$ 的 gcd。

**定理。** 在检验 I 或 II 通过时，[NEARSPLIT (3086)–(3087)](NEARSPLIT.md) 的结论将 $b,\tilde b$ 换成 $z,\tilde z$，参数换成 (3098)，仍然成立。即在 $[X,e^{3/2}X]$ 的惰性素数中任取 $\mathcal P$ 使每颗有 $z(p)\ne\tilde z(p)$，可丢掉至多
$$
              4\rho|\mathcal P|+\sqrt X T^{-3}                       \tag{3100}
$$
颗，使余下每颗配到一个互异的 $p'\equiv3\bmod4$，$X\le p'\le e^2X$，$|\ln(p'/p)|\le2\rho$，并且
$$
                       z(p')=\tilde z(p)\ne\tilde z(p').
$$
故同一个 $p'$ 检验全部混合方向，不能按方向换补偿位置。若 $\lambda\ge e^{32}$，取 $s=4\ln\lambda$，检验 II 可取**任意**奇 $3\le n\le\lambda/(2^{21}(\ln\lambda)^2)$，检验 I 可取 $n\tau_0(n)$ 不超过同一上界。

## 2. 重数与移位估计

### 2.1 真谱的差

每个 (3097) 在真谱上是非负整数重数的点列。$t=1$ 明显。$t>1$ 时，用 [RAYTRACE §4 (2826)–(2827)](RAYTRACE.md)，底域 $\mathbb Q(\zeta_t)$，母域为 $E_e(m;t,(1,0))$ 再添 $25^{1/t}$，圆分模数为 $m$ 或 $4m$。相对群为 $(\mathbb Z/t)^2\times U_0$，$U_0$ 是圆分单位到模 $t$ 的核。其各个角色的删点乘积 $Z_\chi$ 在 $1/3<\Re z<1$ 全纯，此处只用**真**零点在临界线这一段。下列核对说明为什么该文两轴版本也适用于 (3097)。

在 (3096) 根分母换成 $a\mid t$ 的域上，平移角色恰为 $(t/a)j w\bmod t$，$j\bmod a$，圆分的 $U_0$ 角色任意。因为单根的像之比就是这个线性式给出的 $a$ 次单位根，且映射满。角色的 Euler 乘积按相对剩余次数分组，给该域删点后的 Dedekind zeta，和 (2827) 前相同。在 $1/2+i\gamma$ 处各重数均非负，Möbius 和只保留 $j w$ 中 $j\in(\mathbb Z/t)^\times$ 的部分。每个固定的 $U_0$ 角色上，这 $\varphi(t)$ 项通过按有理素数选的共同删点集和单位共轭得到同一函数。故相加后可整除，且非负。删去的因子在这里全纯无零。其余开带位置没有真零点，由 (253) 所列两族假设即知。以上也证明了真域通过检验 II，不把比较表的额外前提放到 GRH 中。

### 2.2 两种检验可用的不同纵坐标

设 $|\xi|\le T$，$\Phi_\xi(y)=1/(1+(y+\xi)^2)$，$B=12+\ln(30n^2)+\ln(3+T)$。每个 (3096) 用 (253) 给的单域 GRH 和判别式界，按 [NEARSPLIT §2.1](NEARSPLIT.md) 有
$$
 \int\Phi_\xi d\sigma_e\le d_e B,\qquad
 \int\Phi_\xi d\sigma_e^\circ
      \le\frac{2^e\varphi(m)t}{\varphi(t)} B\le2n B.                \tag{3101}
$$
因为 $\sigma_e=\sum_{a\mid t}\varphi(a)\sigma_e^\circ(m;a,w)$，且 $\varphi(m)/m\le\varphi(t)/t$。于是

* 检验 I 用 $\sigma_e/d_e$ 作为非负谱。其加权总质量至多 $B$，**不同纵坐标**各计一次的 $\Phi_\xi$ 和至多 $2n\tau_0(t)B$，因为 (3097) 的各层在真表上有整数重数。无需比较表各层非负。
* 检验 II 用 $\sigma_e^\circ$ 作为非负谱。其加权总质量和不同纵坐标的和均至多 $2n B$。

两项分别有同一个上界 $U$ 时，[PASTTRACE (3077)–(3079)](PASTTRACE.md) 及 §3.1 的证明可用。低质量弧长估计只需不同纵坐标的和，$V$ 上界只需总质量；在 $|\gamma+\xi|\le2$ 的位置数至多 $5U$。检验 II 将 (3075) 作 (3097) 的同一线性组合，极点项对 $t>1$ 消失，次数、判别式对数等也用线性组合。两表此前系数及这些常数相同。应用 (3088) 的移位证明，若 $c^\diamond$ 分别为检验 I 的 $c_e/d_e$ 或检验 II 的 $c_e^\circ$（即 (3097) 的组合），则
$$
 \sup_{|\xi|\le T}\left|\sum_{0\le x_j\le S}
          \frac{\delta c^\diamond(j)}{\sqrt j} f(x_j)e^{-x_j}e^{i\xi x_j}
              \right|\le96 U T^{-6},\qquad x_j=\ln(j/X),             \tag{3102}
$$
$f$ 仍用 (3072) 配 (3098) 的参数。这里 $\delta$ 表示比较表减真表。

## 3. 每个方向只读一次幂剩余

先给 $m$，取 $t\mid m$，$w$ 如 (3096)，记
$$
 R_t(y)=\frac{1}{\varphi(t)}
       \sum_{j\in(\mathbb Z/t)^\times} \exp(2\pi i j y/t)
     =\frac{1}{\varphi(t)}
       \sum_{a\mid t}\mu(t/a)\,a\,\mathbf1_{a\mid y}.                \tag{3103}
$$
用 $(j,t)=1$ 的包含排除再求等比和即得。$R_1=1$。每颗 $p\ge X$ 可选一个生成元，记两个指数为 $\mathbf x_p$。只在 $m\mid M_p$ 上读取 $R_t(w\cdot\mathbf x_p)$，生成元选择无影响。在此条件下，$a\mid w\cdot\mathbf x_p$ 正是单根在模 $p$ 上可取 $a$ 次根的条件，因 $a$ 奇故平方的因子 2 可约。于是
$$
 \frac{c^\circ_0(p)-c^\circ_1(p)/2}{\varphi(m)}
     =(\ln p)\mathbf1_{p\equiv3\bmod4,\, m\mid M_p}
                                   R_t(w\cdot\mathbf x_p).          \tag{3104}
$$
这里每个 $c^\circ_e$ 用 (3097) 的线性组合。对每项的 $p$，一次系数在完全分裂时为 $2^e\varphi(m)a\ln p$，否则为零，故式子对两表同样成立。

用 [NEARSPLIT (3089)](NEARSPLIT.md) 同一权函数，把 $z$ 的指标先换成 $\mathbf1_{m\mid M_p} R_t(w\cdot\mathbf x_p)$，惰性限制照旧。此有符号测度的 Fourier 变换在 $[-T,T]$ 上的模不超过
$$
                         192 U n T^{-6}.                            \tag{3105}
$$
检验 II 直接用 (3104) 与 (3102)，连 $n$ 因子也不需要。检验 I 则把 (3103) 每项按 $c_0/d_0-c_1/d_1$ 读出，系数绝对和至多 $\sum_{a\mid t} a/\varphi(t)\le t$。最后一式的左侧是积性函数，奇素数幂 $\ell^j$ 的局部值小于 $(\ell/(\ell-1))^2\le9/4<\ell$。

现在按 $g\mid n$ 及模 $g$ 的任一单位轨道 $O$，取代表 $v_0$。写 $e_g(b)=\exp(2\pi i b/g)$。对 $v\in(\mathbb Z/g)^2$，
$$
   \mathbf1_{v\in O}
    =\frac{|O|}{g^2}\sum_{\alpha\in(\mathbb Z/g)^2}
                  e_g(-\alpha\cdot v_0)
                  R_{t_\alpha}(w_\alpha\cdot v),\qquad
    \alpha/g=w_\alpha/t_\alpha\bmod\mathbb Z^2 .                    \tag{3106}
$$
分母取最小正数。事实上先以所有 $j\in(\mathbb Z/g)^\times$ 平均 $\mathbf1_{jv=v_0}$，再用两个等比和，乘 $|O|$。单位映到模 $t_\alpha$ 的单位满射（逐素数幂提升），故内平均为 (3103)。等号条件 $(n,M_p)=g$ 用 $\sum_{g\mid m\mid n}\mu(m/g)\mathbf1_{m\mid M_p}$ 读出。$g=1$ 的整个事件不受改动影响，故 $m=1$ 不需任何域。

把 (3089) 的 $z$ 换成 (3099)。对每个 $g$ 全部轨道，在 (3106) 的系数绝对和合计为 $\sum_O|O|=g^2$。整除反演最多 $n$ 项。因 $\sum_{g\mid n}g^2\le2n^2$ 且 $2n^4\le T$，由 (3105) 得
$$
                 \sum_z\sup_{|\xi|\le T}|\widehat\nu_z(\xi)|
                          \le192 U T^{-5}.                          \tag{3107}
$$
同一对 $p,p'$ 在所有方向使用同一个单位轨道，不能从独立配对推出 (3107) 的结论。这里先恢复整个事件才作配对。其余逐字使用 NEARSPLIT §3，因为 $U\ge s,\ k\le13s,\ S<\lambda\le T^{1/4}$，此处每个改动仍至多对应一个正部和一个负部。得到 (3100)。

## 4. 同一首层的深度与斜率

用 [NEARSPLIT §4](NEARSPLIT.md) 的首层记号、[THREECHAIN §2](THREECHAIN.md) 位置供应的逐字假设，及本篇 §1 的两族 $(m,u,u)$。现在用检验 II，取
$$
     s=4\ln\lambda,\qquad
     n=R^2W\,3^c,\quad
     c=\max\{j\ge0:R^2W\,3^j\le\lambda/(2^{21}(\ln\lambda)^2)\}.
$$
仍有 $b\le c<a$。确实 $\ln B\le\sqrt L/1024$，$\lambda>2e^L$，$L\ge1024^2$，故 $R^2W Z$ 小于此上端。设 $\eta_p$ 是首层给 $p$ 的 (3070) 斜率。若保留这批改值且用其它 $p'\ge X$ 补偿使检验通过，则有至少
$$
          (1-\lambda^{-2})N_A                                      \tag{3108}
$$
颗首层位置可配到**互异**的其它改动位置，同时满足 (3095) 的两个真指标值（以本节的 $c,n$ 代入）、$|\ln(p'/p)|\le16\lceil\lambda\rceil/\lambda^4$，且真值须有
$$
                5^{(p'-1)/3^c}\equiv
                       (3^{(p'-1)/3^c})^{\eta_p}\pmod{p'} ,
              \qquad
       3^c>\frac{\lambda}{3\cdot2^{21}R^2W(\ln\lambda)^2}.           \tag{3109}
$$
确实 (3068) 在真表排除 $R\mid M_p/h_p$，而改表令两指标等于 $C$，所以每颗 $z$ 都变。匹配的真轨道给出 (3095) 的三元值，保证 $p'$ 不在首层选定的集合，并将斜率从 $3^a$ 投影到 $3^c$。这次 (3100) 的损失比例至多 $64\lambda^{-3}+4BK_0 t^2\lambda^{-12}<\lambda^{-2}$，用 $\ln(BK_0)\le\sqrt L/1024$。因匹配检验的是轨道，改后的 $p'$ 只须离开原轨道，不能额外要求它的两个 gcd 也一定改变。

(3109) 迫使方向相同的深度可以超过初始的 $Z$，但仍远小于 $D$。本节仅为必要条件。既没有从测度相等推断局部剩余相等，也没有从该匹配直接扣 (2998) 的价格。

## 5. 小表复核

    python3 -I -B -S code/orbitmatch.py | cmp - code/receipts/orbitmatch.txt

两次相同。次数和除数界核到所有奇数 $n\le999$。在 $g=1,3,5,9,15,21,25,27,45,63$ 上按定义遍历单位轨道，以 (3103) 的整数分子组成矩阵（行是字符的轨道，列是点的轨道）。验证矩阵平方等于 $g^2$ 倍单位阵，共 472 个轨道、45362 个乘积元素。另取 $5<p\le6500,\ m\mid p-1$，$m=9,15,21,25,27,45,105$。分别对真底数和指数乘 $3,15$ 后的两底数，用模幂与 fibrekit 的混合底数实际阶交叉核 (3104)，43868 个值中 37824 个用两底数，16945 个为惰性非零混合项。没有用小表推断大参数下补偿实际可行。检索了 MULTIPLICITY、ALLFIXED、RAYTRACE、SUBFIELD 的分解和参考材料，本篇的整除与反演只用已列仓库内证明。
