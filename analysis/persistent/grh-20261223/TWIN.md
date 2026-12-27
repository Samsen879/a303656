# 只对一个混合根取两个方向差

## 1. 单一分母的谱条件（P-GRH-101 · CONDITIONAL）

本篇只需 P212 零点假设中的以下部分。

> 对每个正奇数 $M$ 和每个正因子 $u\mid M$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/u})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

[PRIMITIVE (333)](PRIMITIVE.md) 对每个 $N=2M+1$ 能算零型的角度偏差。这里的两份方向差直接给出**整颗标签**，不必先估均值、非零型或哪颗素数落入哪轮，且所用零点全属于次数相同的域。由这些差的有权相关得到 (12) 的一个充分条件。没有证明相关条件。

取任意 $Y\ge2^{39}$，以下对**整数候选** $2^{39}<N\le Y,\ N\equiv3\bmod4$ 求和，跳过所有真幂。取 $b=\lceil\log_2 N\rceil,\ 1\le R\le16,\ T=16Rb$。对每个 $x=(i,k)\in\mathcal R_M$ 取
$$
 E_x=\mathbb Q(\zeta_M,(9^i25^{-k})^{1/M}),\quad
 z_N(x)=-\frac{1}{M\varphi(M)\log N}
            \sum_{\rho\text{ of }\zeta_{E_x},\,|\Im\rho|\le T}
                    N^\rho V(\rho) .                              \tag{339}
$$
只过 $0<\Re\rho<1$ 的零点，含重数。$V$ 为 [PRIMITIVE §2](PRIMITIVE.md) 的原变换，实值核对称截断给实数。$\mathcal R_m$ 为模 $m$ 的原始二元向量同乘单位的类，模 1 取单点。域与代表无关，因为同一阶 $M$ 的循环子群给同一个域。按 [SUBFIELD (253)–(254)](SUBFIELD.md) 用 $t=M$、$W=\langle(i,-k)\rangle$，其次数为 $M\varphi(M)$，只在 $(M,u,u),u\mid M$ 的第一域用开头假设。这里**没有**从混合域的较低次数反推所假设的满平面域次数也小。

对每个 $1<d\mid M,\ \theta\in\mathcal R_d$，以下构造两个总系数为 0、各含 $2^{\omega(d)}$ 项的线性泛函 $L^+,L^-$。对 $\ell^b\Vert M$，临时以 $a=v_\ell(d)$、$b=v_\ell(M)$ 表示局部指数。$\delta_x$ 是在 $x\in\mathcal R_{\ell^b}$ 取值的泛函。

* $a=0$ 时取 $L_\ell^\pm=\delta_{x^\pm}$，使 $x^\pm$ 模 $\ell$ 不同。
* $a>0$ 时，在 $\theta\bmod\ell^{a-1}$ 下，除 $\theta\bmod\ell^a$ 外另取两个互异的模 $\ell^a$ 方向。三种方向都能选到，因为纤维大小是 $\ell+1$ 或 $\ell$。取后两种方向的任意模 $\ell^b$ 提升 $y^+,y^-$。对原方向取两份提升 $x^+,x^-$；$a=b$ 时相同，$a<b$ 时要求在 $\ell^{a+1}$ 已经不同。置 $L_\ell^\pm=\delta_{x^\pm}-\delta_{y^\pm}$。

令 $L^\pm=\bigotimes_{\ell\mid M}L_\ell^\pm$，通过 CRT 作用在 $\mathcal R_M$ 上。所有选择只依赖 $(M,d,\theta)$，也可对允许的选择任取凸平均，**乘积在平均之前**。设
$$
                 U(N,d,\theta)=L^+(z_N)L^-(z_N).
$$
当 $N$ 为素数且 $D_N=[\operatorname{ord}_N9,\operatorname{ord}_N25]=d$，记 $\theta_N(d)$ 为 $9^x=25^y\bmod N$ 的唯一模 $d$ 原始方向。令 $J(N,d,\theta)$ 等于此条件且 $\theta_N(d)=\theta$ 的指示，其余候选一律 0。则
$$
 \boxed{\quad |U(N,d,\theta)-J(N,d,\theta)|
        <\frac{3\cdot 2^{\omega(d)}}{8N^3\log N}R^{-159}.\quad}     \tag{340}
$$

### 1.1 局部消去

设 $I_N(x)$ 是 $N$ 为素数且在 $E_x$ 完全分裂的指示，合数上恒为 0。对素数，(255) 的分裂检验给 $(9^i25^{-k})^2=1\bmod N$。$9^i25^{-k}$ 的阶是奇数，所以恰等价于 $9^i=25^k$。写 $9=w^s,\ 25=w^t$，其中 $w$ 生成两者共同的阶 $D_N$ 子群。$\gcd(s,t,D_N)=1$，所以核由 $(t,s)$ 生成，模每个素数幂至少有一坐标是单位。因此 $I_N$ 正是一个从模 $D_N$ 拉回的单方向指示。由此也见给定 $d,\theta=(i,k)$ 时，对应的两轴阶只能是
$$
                      h=d/(d,k),\qquad g=d/(d,i).
$$

按 CRT 分别看每一素数幂，在该处以 $v=v_\ell(D_N)$ 记实际指数。

1. $v<a$ 时两个差均为零，因为各自看见相同的低位。
2. $v=a$ 时，$a=0$ 两值均为 1。$a>0$ 则两差只有在实际方向正是 $\theta\bmod\ell^a$ 时同时非零，此时两值为 1。
3. $v>a$ 时，正负两份泛函取值的两组点在模 $\ell^{a+1}$ 已互不相交，故至多一份非零。这包括 $a=0$。

乘完各处即得 $L^+(I_N)L^-(I_N)=J$，且各自绝对值至多 1。将 (330) 除以 $\log N$。所有 $E_x$ 同次数，故极点项和实积分都是常向量，被 $L^\pm$ 分别消去。两条差各自误差不超过 $2^{\omega(d)}R^{-159}/(8N^3\log N)<1$，用了 $b\ge40$。乘积误差小于此数三倍，证 (340)。零点只用 §1 指定各域。

## 2. 直接支付整个未切割尾段

对 $d>1$ 令 $q=P^+(d),\ r=d/q^{v_q(d)}$，以上节的 $h,g$ 算 $\Gamma_{d,\theta}$。$d>300001$ 用 [UNIFORM (173)](UNIFORM.md)，其余用 $d/\max(h,g)$。取任意权 $0\le w(N,d,\theta)\le\Gamma_{d,\theta}$，默认全取 $\Gamma_{d,\theta}$。在每个 $q,e$ 上定义
$$
 \begin{split}
   V_{\rm z}(q,e)&=
   \sum_N\sum_{\substack{1<d\mid M:\,P^+(d)=q\\e\mid r}}
     \frac{I(r)}d\sum_{\theta\in\mathcal R_d}
                    w(N,d,\theta) U(N,d,\theta),\\
   \mathcal B_{\rm z}(Y)^2&=\sum_{q,e}\kappa_q j(e)V_{\rm z}(q,e)^2 .
 \end{split}                                                       \tag{341}
$$
$e\ge1$，$j(e)$ 如 (335)。将式中 $U$ 换成 $J$ 得 $\mathcal B(Y)$。则
$$
 \boxed{\qquad|\mathcal B_{\rm z}(Y)-\mathcal B(Y)|
                           <2^{-13}R^{-159}.\qquad}               \tag{342}
$$
这次 $Y$ 任意大，误差不会随 $Y$ 累积到超出所列常数。默认权下 $\mathcal B(Y)$ 就是全体 $p>2^{39}$ 到 $Y$ 的 (299) 投影范数，没有根据 GRH 预删任何标签，也不依赖 parity。

### 2.1 加总误差

$\Gamma_{d,\theta}\le d/\max(h,g)\le\sqrt d$，由 $\sum_{e\mid r}j(e)=r/I(r)$，单个指示变动一个单位在 (341) 中的向量范数不超过
$$
       \frac{\Gamma_{d,\theta}}d\sqrt{\kappa_q I(r) r}
                    \le\sqrt{\kappa_q I(r)}.
$$
$\kappa_q I(r)\le 2^{\omega(d)}$，$8^{\omega(d)}\le 9d$，因为奇素数中只有 $3,5,7$ 小于 8 而 $8^3/(3\cdot5\cdot7)<9$。另有
$$
 \sum_{d\mid M}\psi(d)\le M\left(\sum_{d\mid M}1/d\right)^2
              \le M(1+\tfrac12\log M)^2 .
$$
第一式用 $\psi(d)/d=\prod_{\ell\mid d}(1+1/\ell)\le\sum_{t\mid M}1/t$，第二式对奇数调和和作积分比较。因此对全部形式候选取三角不等式，(340) 所给上界不超过
$$
 R^{-159}\frac98\sum_{N>2^{39}}\frac{\log N}{N^{3/2}}
 \le R^{-159}\frac94\frac{39\log 2+2}{2^{39/2}}
        <2^{-13}R^{-159} .
$$
这里 $1+\tfrac12\log M<\log N$，$N$ 已放大到所有整数。没有在 $\mathcal J$ 范数中假定舍入误差独立。

### 2.2 仅凭第一族的另一条件定理

在开头的假设下，若对每个 $n\ge39$，(341) 用 $Y=2^n,\ R=2,\ w=\Gamma_{d,\theta}$ 时有
$$
                          \mathcal B_{\rm z}(2^n)\le .1624,        \tag{343}
$$
则原 (12) 在每个有限面板的新集部分成立，因而 (N) 成立。确实 (342) 的误差 $<2^{-172}$，用 [BLEND §3.1](BLEND.md) 的无条件前缀范数和 [MIXED (234)](MIXED.md)，同一全体历史的所有新标签合计至多
$$
                .037596738734877+.1624+2^{-172}<.2.
$$
此次不使用任何已付类型的估计，故无需第二族，也无需对较早的桥段分组。与 (336) 的区别是 (343) 只有**同次数单混合根域之间的二次相关**再作加权平方，无逐候选优化，无素性或阶检验。单域和的大小仍不能控制这些相关，(343) 的成立尚未证明。

## 3. 核验

从本目录执行

~~~sh
python3 -I -B -S code/twin.py | cmp - code/receipts/twin.txt
~~~

对 $3,5,\ldots,19999$ 的 9999 个奇模数核对 $\psi$ 的约数和、常数 9 和 (342) 的上整。对程序列出的 44 个奇数 $M$，枚举 6074 对 $(d,\theta)$ 的两种 CRT 泛函。在其中 25 个真惰性位置直接用模幂比较两条差、真实共同阶、两轴和系数。对选定的 41 个模数（$3$ 至 $65$ 的奇数以及 $75,81,91,99,105,135,165,225,315$），包括合数位置的形式赋值，从模 1 至模 $M$ 的全部实际阶与方向均用行列式逐项核对。2233810 组中 5158 次两差都非零，52140 次恰一条非零。全部通过。仅核对 (339) 以后的恒等式与误差常数，未实算任何截断内的零点。
