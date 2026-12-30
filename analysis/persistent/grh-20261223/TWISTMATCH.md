# 在幂次大的同余模数内预测小方向

## 1. 真素数上的结论（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定奇数 $3\le n\mid m$。本篇 §§1–2 只用上文第二族
$$
     (m,t,t),\qquad 1<t\mid n ,
$$
即对每个这样的 $t$ 只用 [RAYGAUSS (3122)](RAYGAUSS.md) 的 Dedekind zeta 的 GRH。对 $\lambda,s,L$ 取
$$
 \begin{split}
   &X=e^\lambda,\quad T=e^s,\quad s\ge\max(128,4\ln\lambda),
      \qquad U=2n\big(12+2\ln(30mn)+\ln(3+T)\big),\\
   &256 U\le L\le\lambda\le L\exp(L/(128U)),\quad
       k=\lfloor L/18\rfloor,\quad S=8k,\quad \rho=8\lceil\lambda\rceil/T.
 \end{split}                                                       \tag{3130}
$$
用 [PASTMOMENT (3110)、(3121)](PASTMOMENT.md) 的 $h,f,w$，故一次素数的权 $w(x_p)=(\ln p)f(x_p)/\sqrt p$，$x_p=\ln(p/X)$。以下用 $\mathbf b$ 表示 RAYGAUSS 中的方向向量，以区别于权 $w$。

$\mathcal A_m$ 由满足 $p\equiv1\bmod m,\ p\equiv3\bmod4$ 的素数组成。对 $p\in\mathcal A_m$，取 $3,5$ 模 $p$ 的指数对模 $n$，$O_p$ 是其在 $(\mathbb Z/n)^2$ 中同时乘一个单位的轨道。$O$ 取遍这个作用的所有轨道。所有求和只在 $|x_p|\le S$，因此 $p\ge e^{5\lambda/9}>30m$。令
$$
       A_O(\xi)=\sum_{p\in\mathcal A_m}w(x_p)e^{i\xi x_p}
               \big(\mathbf1_{O_p=O}-|O|/n^2\big).
$$
**定理。** 按 §1.1 仅使用有限射线类角色的导子、$j<e^L$ 的系数和给定参数，存在直接由 (3116) 定义的 $P_O(\xi)$ 使
$$
    \boxed{\qquad
          \sum_O\sup_{|\xi|\le T}|A_O(\xi)-P_O(\xi)|
                           \le 9n^2 U e^{-L/32} .\qquad}             \tag{3131}
$$
这是一条真素数上的估计，不用改表假设。举例，$O=\{(0,0)\}$ 正是 $n\mid C_p$。利用 $\xi=0$ 时权在 $0\le x\le\ln2$ 的下界 [PASTMOMENT §3.3](PASTMOMENT.md)，有
$$
 \begin{split}
 &\#\{X\le p\le2X:p\in\mathcal A_m,\ n\mid C_p\}\\
 &\qquad\le \frac{160\sqrt{Xk}}{\lambda}
 \left(\frac1{n^2}\sum_{p\in\mathcal A_m} w(x_p)
                +\Re P_{\{0\}}(0)+9Ue^{-L/32}\right).                \tag{3132}
 \end{split}
$$
$n\mid m$，因而第一条件已经保留了 $n\mid M_p$。上界保留未经替代的普通进程素数和，**尚未**给 $P_{\{0\}}(0)$ 一个能补 (2998) 的上界。

### 1.1 角色平均

取 $1<t\mid n$ 和模 $t$ 的本原向量 $\mathbf b$。对每个模 $4m$ 的 Dirichlet 角色 $\chi$，以 (3124) 作显式公式。两极点项为零，$\ln Q$ 用该角色的实际值。按 (3125) 及真重数半整数，(3113) 的两项均以 (3130) 的 $U$ 为上界。故可直接按 PASTMOMENT §§1–2 解同一维数的矩问题，得到预测值 $P_{\chi,\mathbf b,t}(\xi)$，其误差至多 $8Ue^{-L/32}$。这里只使用 (3122) 传下来的真零点信息。

取 $r\bmod4m$ 由 $r\equiv1\bmod m,\ r\equiv3\bmod4$ 确定。$r^{-1}=r$。置
$$
        P_{\mathbf b,t}(\xi)=
        \frac{\sum_{\chi\bmod4m}\chi(r)P_{\chi,\mathbf b,t}(\xi)}
                       {\varphi(t)\varphi(4m)} .                    \tag{3133}
$$
$\chi(r)=\pm1$。对 $j=p^a$ 且 $p\nmid30m$，按 (3123)，同样的平均在 $j\not\equiv r\bmod4m$ 时给零；在 $j\equiv r\bmod4m$ 时给 $\Re b_\mathbf b(p^a)/\varphi(t)$。这是有限交换群的正交性，非恒等单位由分离角色乘遍全部角色即知和为零。特别这些好素数的偶次幂消掉。若 $p\mid30m$ 则 $p,p^2\le(30m)^2<e^{5\lambda/9}$，不落在支撑内，**更高的幂仍可落在支撑内**，全部用绝对值估计。一次项读
$$
              (\ln p)R_t(\mathbf b\cdot\mathbf x_p)
                                         \mathbf1_{p\in\mathcal A_m}.
$$
剩余 $a\ge3$ 的贡献（含 $p\mid30m$ 处全部可能的项）由 (3120) 同一整数和估计小于 $5\lambda^2 e^{-5\lambda/54}\le Ue^{-L/32}$，用 $\lambda\ge L\ge1536s$，$s\ge4\ln\lambda$。所以在每个频率
$$
 \left|\sum_{p\in\mathcal A_m}w(x_p)e^{i\xi x_p}
                  R_t(\mathbf b\cdot\mathbf x_p)
                         -P_{\mathbf b,t}(\xi)\right|
                        \le9Ue^{-L/32}.                            \tag{3134}
$$
系数为整个角色组的平均，误差不乘角色数。

最后对轨道 $O$ 取任一代表 $v_0$，置
$$
       P_O(\xi)=\frac{|O|}{n^2}
          \sum_{0\ne\alpha\in(\mathbb Z/n)^2}
               e_n(-\alpha\cdot v_0)P_{\mathbf b_\alpha,t_\alpha}(\xi),
      \qquad \frac{\alpha}{n}=\frac{\mathbf b_\alpha}{t_\alpha}
                                        \bmod\mathbb Z^2 ,           \tag{3135}
$$
其中 $e_n(x)=e^{2\pi ix/n}$，分母取最小值，选定的每个 $\alpha$ 用一次固定的代表。按 [ORBITMATCH (3106)](ORBITMATCH.md) 去掉零频率恰好减去常数 $|O|/n^2$。对任一轨道误差至多 $9|O| U e^{-L/32}$，相加给 (3131)，保留单点轨道的较小误差给 (3132)。

## 2. 同余类内的配对

以下为 (3131) 的应用，**另有**比较表检验条件。在 $p<e^L$ 保留每行，$p\ge e^L$ 可逐处选另一对非零剩余，形成同一个 $\tilde O_p$。要求对以上每个 $t,\mathbf b,\chi$，有下面的实系数和一份非负测度。

* $p<e^L$ 时每个 $\tilde c_\chi(p^a)=c_\chi(p^a)$。其它 $p$ 处一次项按 (3123) 换两个指数，二次项仍为 $\Re(\chi(p^2)\tilde b_\mathbf b(p^2))$ 且 $\tilde b_\mathbf b(p^2)$ 与 $\chi$ 无关。所有改值满足 $|\tilde c_\chi(p^a)|\le\varphi(t)\ln p$，$a\ge3$ 时不再另限。非素数幂处仍为零。
* 用真实的 $Q,d$，对所有支撑在 $[-\lambda-S,\lambda+S]$ 的 $C_c^4$ 测试，(3124) 在该表和对应测度上精确成立。不同角色的谱不要求有相容关系。

真表取 (3123)–(3124) 即通过。此处没有断言只做 (3096) 的比较表自动满足这些新检验。

**结论。** 对 $\mathcal P\subset\mathcal A_m\cap[X,e^{3/2}X]$，要求每颗 $\tilde O_p\ne O_p$。可去掉至多
$$
                         4\rho|\mathcal P|+\sqrt X T^{-3}
$$
颗后，将其余各配到互异的素数 $p'$，使
$$
    \boxed{\quad p'\in\mathcal A_m,\quad |\ln(p'/p)|\le2\rho,\quad
                         O_{p'}=\tilde O_p\ne\tilde O_{p'}.\quad}     \tag{3136}
$$
同一计算 (3131) 对比较表成立，预测值相同。对两表相减，减掉的常数项也相同。因此用 (3121) 加权的一次项有符号测度的 Fourier 误差合计至多 $18 n^2 U e^{-L/32}\le192U T^{-5}$，因为 $n\le\lambda,\ L\ge1536s$。此后按 PASTMOMENT §3.3 及 NEARSPLIT §3 用同一个正核、权比估计和有限整化，可取完全相同的损失上界。两侧只在 $\mathcal A_m$ 选位置，故得 (3136)。

## 3. 给首层补偿的素数必须有幂次大的两条真阶

先给一个 (3130) 的取值规则。设 $\lambda\ge e^{32}$，
$$
   3\le n\mid m,\quad m\ \text{奇},\qquad
    s=\lambda/(4096n),\quad 4\ln\lambda\le s,\qquad
          m\le e^s,\quad L=\lambda/2 .                              \tag{3137}
$$
则 $U\le8ns=\lambda/512$，用 $\ln n\le s/4$ 及 $12+2\ln30+\ln4<s/2$。于是 $L\ge256U$，$\lambda/L=2\le e^{L/(128U)}$。公式只需到 $11\lambda/9$，即 $X^{11/9}$。允许从 $\sqrt X$ 起同时修补所有行。对固定 $n$，同余模数可到 $X^{1/(4096n)}$，相对距离的对数上限为 $32\lambda X^{-1/(4096n)}$。

沿用 [THREECHAIN §§1–4](THREECHAIN.md) 的符号和条件，选定 (3065) 首层全部 $N_A$ 个位置与改后值，保留其它 $p\ge\sqrt X$ 的任意修补自由。取得这些位置时仍用该文 §2 的两族 $(m,u,u)$ 及第一族 $(1,1,1)$。令
$$
 \begin{split}
  &D=3^A,\quad t_0=\ln D,\quad L_0=\ln t_0,\quad
      X=Y/2,\quad\lambda=\ln X,\qquad n=R Z,\\
  &s=\lambda/(4096 n),\qquad
     c=\left\lfloor\frac{s-\ln R}{\ln3}\right\rfloor,\qquad m=R\,3^c .
 \end{split}                                                       \tag{3138}
$$
在本节检验以上述 $m,n$ 用第二族 $(m,t,t),\ 1<t\mid n$，**没有在辅助底数上假设 GRH**。由 (3064)，有 $2t_0<\lambda<3t_0$，$\ln(nK_0)\le\sqrt{L_0}/1024$，$L_0\ge1024^2$，从而
$$
      s\ge16L_0,\qquad 4\ln\lambda\le s,\qquad b\le c<A,
      \qquad
      3^c>\frac{X^{1/(4096n)}}{3R}>\frac{D^{1/(2048n)}}{3R}.
$$
例如第一式只须 $L_0-\sqrt{L_0}/1024-\ln2048\ge\ln(16L_0)$，其余由 $s\ge\ln n$ 与 $s<t_0$。所有首层改动都在 $\mathcal A_m$。设 $\eta_p$ 为首层选择的 (3070) 斜率。

**若通过 §2 的检验**，则至少 $(1-T^{-1/2})N_A$ 个首层位置各有互异的**额外改动位置** $p'$，满足
$$
 \boxed{\begin{gathered}
    p'\equiv3\bmod4,\qquad |\ln(p'/p)|\le32\lambda X^{-1/(4096n)},\\
    3^c\mid(h_{p'},g_{p'}),\qquad R\mid C_{p'},\\
       5^{(p'-1)/Z}\equiv
                   (3^{(p'-1)/Z})^{\eta_p}\pmod {p'} .
 \end{gathered}}                                                   \tag{3139}
$$
这里 $h,g,C$ 全是**真**值。确实按 (3068) 真指数 $x$ 不被 $R$ 整除，两个真指数在 3 处都是单位。首层改完两个指数均被 $R$ 整除，在 3 处仍是单位，比值模 $Z$ 为 $\eta_p$。因此单位轨道变了。按 (3136) 找到的 $p'$ 在 $\mathcal A_m$ 内，真指数也有这两种可除性和该斜率。$R\mid M_{p'}$ 且 $R$ 整除两个真指数，故 $R\mid C_{p'}$。因 $3^c\mid M_{p'}$ 且真指数都不被 3 整除，$3^c$ 必整除两条真阶。这样的 $p'$ 不可能是首层选中的另一颗。至于丢掉的比例，沿用 NEARSPLIT §4 的 $N_A\ge D/(2K_0t_0)$，得到 $4\rho+4 B K_0 t_0^2 T^{-3}<T^{-1/2}$，因为 $s\ge16L_0$。

(3139) 把同余及两阶的 3 部分从对数规模推进到 $D$ 的固定正幂。斜率只在模 $Z$ 上要求一致，不能拿这一次配对替代 (3109) 的深度；(3109) 也没有 (3139) 的大同余条件。此处准许换 $n$，但随之 $s$ 也变。同一个 $p'$ 能否再承担所有更深方向，仍需单独论证。

## 4. 有限检验

    python3 -I -B -S code/twistmatch.py | cmp - code/receipts/twistmatch.txt

两次结果相同。对 $m=9,15,27,45,63,75$，穷举模 $4m$ 全部角色与全部群元，作 15584 次取实部的加权和计算，用圆分多项式的整数余式检查 (3133)。对 $5<p\le6500,\ p\nmid30m$，查到幂次 7，落在 $r$ 的 1158 个幂全为奇次。200 颗次满足指定一次项条件的素数，取所有 $1<n\mid m$，逐个用真混合阶算 (3103) 并按 (3135) 还原单点轨道，15420 个方向、614 个共同指标，27 处 $n\mid C_p$，与 fibrekit 相同。(3130)、(3137) 的界用有理数上下界核对。没有拿缩小参数证明真正的误差不等式。
