# 共享低位时必须同时达到的两种局部人数

## 1. 计数规则（P-GRH-85 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍按原 D-CRIT (12)、schedule C、相同新旧历史、固定一个 parity、每颗一次选定目标，取 [PRUNE](PRUNE.md) 的 $j\ge 2^{262},\ X=2^j,\ V=\log X,\ L=\lfloor\log_2j\rfloor$ 和惰性 $X<p\le2X,\ D>300001$。这里
$$
 M=(p-1)/2,\quad A\le B\ \text{为排序后的 }M/h,M/g,\quad
 C=(A,B),\quad P=AB,\quad k=P/C^2,\quad n=(h,g),\quad
 D=kn=M/C,\quad q=P^+(D),\quad Q=q^{v_q(D)},\quad r=D/Q.
$$
$\lambda=\log_X$。在 (973) 的同一组表上，允许以下额外操作，所有窗、表合计增加 (12) 的范数或检验内积 $<2^{-500}$，仍属 FRONT §3.2 末项。除已列的前置规则外，§§1–2 只用 [FOURGROUPS (923)](FOURGROUPS.md) 的两域 $([u,v]t,u,v)$，或 §2.3 明列的扩充模数。下文 $w$ 是另选的分裂乘积，不作 (973) 的权。

在每颗上固定任一整数
$$
 w=uv\le X^{.202},\qquad u\mid M/h,\quad v\mid M/g.
$$
包含 $w=1$ 的选择。对 $d\mid r$ 仍用 PRUNE §1.1 的 $b=b_{p,d}$，取 $1\le b\le X$。零型取 1。非零型取 $\Gamma_p$，或同 (974) 取小（当 $Z\ge C$），均满足范围。取
$$
 \nu=2^{34}+4096,\qquad
                   F_{p,d}=\frac{w_p}{j^\nu(C_pb_{p,d})^2}.                   \tag{983}
$$

在每个 $q,d,\theta$ 格，将 $d\mid r$ 的素数按
$$
 v_q(D),\quad\lfloor\log_2 C\rfloor,\quad
          \lfloor\log_2 I(r)\rfloor,\quad\lfloor\log_2 b\rfloor
$$
分组。还可再分至多 $j^{32}$ 个标记。所有分组在任何删除前固定。在当前的 $U$ 上，令 $N_{p,d}$ 为所在组人数，$m_{p,d}$ 为组内同一 $D$ 的人数（都含自己，这里的 $m$ 不乘权）。若对每个 $d\mid r_p$ 至少有一项成立，
$$
       \boxed{ \quad d N_{p,d}\le X F_{p,d}\qquad\text{或}\qquad
                m_{p,d}\le Q C_p F_{p,d},\quad }                              \tag{984}
$$
就可删除这颗并更新人数。允许与 (975) 交替使用。对这个联合规则，删到无法继续所得集合与次序无关。证明同 (975) 的首次删去论证，两条检验在集合缩小时都只会更容易通过。价格用两张子表间的三角不等式，每次使用删除时的原人数，故对其子表中的后来者仍是上界。规则只限制待估计的子集，揭示历史和原并集不发生改变。

## 2. 证明与常数

### 2.1 同时带三次约数权的分裂平均

记 $\tau$ 为约数个数。每颗只取一次 $w$，则
$$
                   \sum_p w_p\tau(M_p)^3
             \le \frac{2^{33} X}{V} j^{64+2^{34}} .                          \tag{985}
$$

确实，固定 $u,v$，令 $m=[u,v]$，$R=M/m$。在每个 $\ell^a\Vert R$ 上放 $a$ 项，第 $i$ 项大小为 $\log\ell$，值为 $\log((i+1)/i)$。按单位大小的值从高到低取到总大小至多 $V/11$，最后一项允许只取部分，若总大小不超过此数就全取。所得总值至少为 $(\log\tau(R))/11$，因为前段平均不低于整体，且 $\log R\le V$。舍去部分项损失至多 $\log 2$。每个素因子都只取了其前缀，故这些整项给出
$$
      t\mid R,\quad t\le X^{1/11},\qquad
      \tau(M)^3\le 2^{33}\tau(m)^3\tau(t)^{33}.
$$
$R=1$ 时取 $t=1$。这不要求 $R$ 或 $M$ 平方自由。

对每个 $m,t,u,v$ 用篇首两域及 (923)，$mtuv\le X^{.404+1/11}$。丢掉 $t$ 的选择要求并允许多计，$uv$ 消掉。每个 $m$ 至多有 $\tau(m)^2$ 对 $u,v$。用 $a/\varphi(a)\le\tau(a)$，所余两和是
$$
       \sum_{m\le X}\tau(m)^6/m\le j^{64},\qquad
       \sum_{t\le X}\tau(t)^{34}/t\le j^{2^{34}}.
$$
如 (924)，对正整数 $h$ 有 $\tau^h\le\tau_{2^h}$，逐素幂相邻比只须 $(1+1/i)^h\le 1+(2^h-1)/i$，再按有序分解求和。

### 2.2 同组两种计费

对 (976) 每格用 Cauchy 分组，共至多 $(j+1)^4j^{32}\le j^{37}$ 组。在同组内按删除时使用 (984) 左式或右式分两部分，左式优先。两部分内的平方和另乘 2。记 $z_p=I(r_p)/D_p$，同组任意两颗 $D$ 相比在 4 倍内，$zb$ 相比在 16 倍内。

* 左式部分按先删端计有序对，组内平方至多 $32\sum_p(z_pb_{p,d})^2 N_{p,d}$。
* 右式部分先按同一 $D$ 作相同估计，得到 $32\sum_p(z_pb_{p,d})^2 m_{p,d}$。Cauchy 合并所有不同 $D$，另乘其个数。对每个 $p$，同组所有 $D$ 都是 $Qd$ 的倍数且 $D\le 2X/C_p$，故乘数至多 $2X/(C_pQd)$。

上式每个 $p$ 的人数均在它删除时取值。用 $J(d)\le d,\ z_p\le2 C_p I(r_p)/X,\ \kappa_q\le4/3$，代入 (984) 得一张表上这次新删部分的
$$
 {\cal N}^2\le
 \frac{2^{12} j^{37-\nu}}X\sum_p w_p I(r_p)^2\tau(r_p)
                           < j^{-100}.                                       \tag{986}
$$
这里 $\tau(r)\le\tau(M)$，$I(r)\le\tau(r)$，末步用 (985)。每窗最多四张表，$4\sum_{j\ge2^{262}} j^{-50}<2^{-500}$。计费中没有在单个分组上假设 Chebotarev 主项。

### 2.3 分裂模数与剩余商有公共因子

(983) 允许加强。取
$$
 a_0\mid (m,M/m),\qquad a_0\le X^{.004},\qquad m=[u,v].
$$
用 $w a_0$ 替代 (983) 分子中的 $w$。理由如下。对 $R=M/(ma_0)$ 再作 §2.1 的选择。在 (3) 取两域 $(ma_0 t,u,v)$。因 $.404+.004+1/11<.499$，同 (923) 仍有系数 1。多出的和被
$$
           \sum_{a_0\mid m}\frac{a_0\tau(a_0)^3}{\varphi(a_0)}
                    \le\tau(m)^5
$$
控制。(985) 改用 $w a_0$ 后，右侧将 64 换成 $2^{11}=2048$，(986) 不变。允许逐颗取 $a_0=1$。

## 3. 应用于 (950) 的两种非零配置

以下取 [OUTERSHAPE](OUTERSHAPE.md) 及 [TWOWINDOWS (960)](TWOWINDOWS.md) 的前置删除，$x=\lambda Y=\lambda Z\le.201$。第一种 I 有八颗不同的大素因子，第二种 II 有 $\ell_0^2$ 及另三颗。大素因子指 $\lambda>.096$。照 (950)–(951) 写
$$
 \begin{gathered}
 P=s\prod_{i=1}^4 b_i,\quad \eta=\lambda s,\quad
 c=\lambda C,\quad \rho=\lambda P=(\lambda M+3x)/2,\quad
 \sigma=x-1/5,\quad f=\lambda q,\quad \delta=\mathbf1_{q\nmid k},\\
 \Delta=2^{13}(L+1)/j,\qquad \epsilon=(\nu+512)(L+1)/j <2^{-219}.
 \end{gathered}                                                                \tag{987}
$$
这里 $b_i$ 只指组积。I 将降序前两颗放一组，其余两两配对。II 每个 $\ell_0^2,\ell_1,\ell_2,\ell_3$ 自成一组。取 $w=s\max b_i$，按两个原指标分配到 $u,v$。从此用 $y=\lambda w$ 避免与根次混用。则
$$
  \rho/4+3\eta/4\le y < x+\Delta,\qquad
  -2\Delta<\sigma\le.001,\qquad
  0\le\eta<.00084,\qquad \eta\le5\sigma/6+2\Delta.                             \tag{988}
$$
上式最后一步由 $3\eta<4(x+\Delta)-\rho$。$\epsilon$ 的界只须比较 $L=262$，且 $\Delta<2^{-20}\epsilon$。

### 3.1 大素因子不能再出现在 $n$ 中

先作以下删除，检验价格合计 $<2^{-500}$。两种表都可要求
$$
                a_0=([A,B],n) \mid s,\qquad (n,\prod b_i)=1 .                \tag{989}
$$
若 I 中有一颗大素因子 $\ell$ 又除 $n$，另取一颗大素因子 $t$，令 $uv=\ell t$，按实际分配；若 II 中为 $\ell=\ell_0$ 又除 $n$ 则取 $u=v=\ell_0$，其余 II 取 $uv=\ell$。此小段的 $u,v$ 只用于这一次计数。在每种情况，$m=[u,v],\ m\ell\mid M$，且
$$
             X^{.194}<uv<X^{.203},\qquad \ell>X^{.097}.
$$
对每一对和指定的 $\ell$ 用 (3) 的两域 $(m\ell,u,v)$，按 FOURGROUPS §4.1，人数至多 $2jX/(m\ell uv)+14\sqrt X$。至多 $2\tau(m)^2$ 种分配和指定（两颗中指定哪一颗）。主项总和至多 $4j^5X^{.709}$，用 $\sum_{m\le X}\tau(m)^2/m\le j^4$。误差至多 $28j^4 X^{.703}$，用 $m\le X^{.203}$。因此人数 $< X^{.71}$。由 OUTERSHAPE §4 的约数估计有 $\tau(M)^3<X^{.013}$，按 (924) 之前的单颗价格 $35 I(D)Y/X$，每窗合计 $<X^{-.08}$。$2^{262}$ 以后的等比尾小于所列预算。这一步另加的两域已明列。

于是 (988) 选的 $m=[u,v]$ 包含 $[A,B]$ 的全部小素数部分，且 $M/[A,B]=n$。所以 (989) 的 $a_0$ 除 $(m,M/m)$，可用 §2.3。记 $\gamma=\lambda a_0$。

### 3.2 结论

在 I、II 分别应用 (984)，可同时用 (975)。附加标记为 $\lfloor\log_2 P\rfloor,\lfloor\log_2 s\rfloor$，$q$ 在 $k$ 的哪侧（按 $M/h,M/g$ 去 $C$ 的原顺序，或两侧都不在），以及对 $d$ 的每颗大素因子作同样的三种标记。至多 $3^{11}(j+1)^2<j^{32}$ 种。由 (950)，$Q=q$。对每颗终未删去的素数 $p$，必有一个 $d\mid r_p$ 见证 (984) 两式同时不成立。写
$$
 \mathfrak a=d/(n,d),\quad \alpha=\lambda\mathfrak a,\quad
 z=\lambda(d q^\delta),\quad N=N_{p,d},\quad m_*=m_{p,d}.
$$
$s$ 如 (987)。令 $B_*$ 为 $d$ 中标作在 $k$ 内的全部大素因子的积，空积为 1。$B_*$ 对同组相同，(989) 给出 $B_*\mid\mathfrak a$。则必为下列之一。每行各下限严格减 $10\epsilon$，上限严格加 $10\epsilon$ 后使用。

|类型|$B_*$ 的素因子数|$\delta$|$z$ 下限|$z$ 上限|$\lambda N$ 下限|
|---|---:|---|---:|---:|---:|
|I|0|0 或 1|$.2-29\sigma/16$|$.2-2\sigma/3$|$.6-\sigma/8+\delta f$|
|I|2|0|$.4-7\sigma/4$|$.4-\sigma/2$|$.5-5\sigma/16$|
|II|0|0|$.3-13\sigma/8$|$.3-7\sigma/12$|$.5-5\sigma/16$|

另外有
$$
 \begin{array}{ll}
 \mathrm{I},\ B_*=1:& f<.1+23\sigma/16+10\epsilon;\\
 \mathrm{I},\ B_*>1:& .2-\sigma/4+\eta/2+2\gamma-10\epsilon
                                      <\alpha<.202876;\\
 \mathrm{II}:&
 \lambda m_*>.1-17\sigma/16+3\eta/8+\gamma+\alpha/2-10\epsilon,\\
 &m_*> C X^{-5\sigma/4+\eta/2+\gamma+\alpha/2-10\epsilon}.
 \end{array}                                                                  \tag{990}
$$
例如 II 要求同阶超过 $X^{.0989374}$ 颗，同时组内超过 $X^{.4996874}$ 颗。I 第一行在 $\delta=1$ 时组内超过 $X^{.69995}$ 颗，因 $f\ge(\rho-\eta)/8\ge .1+\sigma/12-\epsilon$。对每一行同组中任意两颗 $t,t'$（包括 $p$）还有
$$
 \boxed{\qquad
 \begin{array}{cl}
    (n_t,n_{t'})> X^{.1965}&\text{I},\\
    (n_t,n_{t'})> X^{.29669}&\text{II}.
 \end{array}\qquad}                                                           \tag{991}
$$
人数均为仍未付款的素数。这里并没有说每颗的见证 $d$ 相同，更没有用 GRH 推出这些人不可能同时存在。

### 3.3 证明的共同部分

固定一颗和它的见证。$q^\delta(n,d)\mid n$，而同组都满足 $qd\mid M$。取 $b$ 不大于 (974)。有
$$
         dN/X\le1/q,\qquad z\le \lambda M+c-\rho+\alpha .
$$
若 $CZ\ge Z^2/\sqrt{\mathfrak a}$，则 $(Cb)^2\le32CZ$，由 (984) 失效有 $f+y+\gamma<c+x+\epsilon$。I 中 $c\le\eta/2,\ f\ge(\rho-\eta)/8>.0998$，II 中 $c\le y/2,\ f>.1976$，均不可能。故
$$
 \begin{split}
 \lambda(dN/X)&> y+\gamma-2x+\alpha/2-\epsilon,\\
 \lambda m_*&> f+c+y+\gamma-2x+\alpha/2-\epsilon,\\
 \alpha&<2(2x-y-f-\gamma+\epsilon),\\
 \lambda N&>\rho+y-c-2x+\gamma-\alpha/2+\delta f-\epsilon .
 \end{split}                                                                   \tag{992}
$$
最后一式用 $z$ 的上限。给定 $d$，$\mathfrak a\mid k$。I 中 $\mathfrak a/B_*$ 除 $s/C^2$，II 中除 $s/(C/\ell_0)^2$。当 $B_*=1$ 时，I 有 $\alpha\le\eta-2c$，II 有 $\alpha\le\min(\eta,y-2c)$。使用 (988) 即得第一、三行 $z$ 上限（II 用 $c+\alpha\le(y+\eta)/2$）。又从 (992)，第一行 $\lambda N>5\rho/4-2x+\delta f-\epsilon$，第三行 $\lambda N>\rho+y/2-2x-\epsilon$，代 $y\ge\rho/4$ 即给相应下限。

### 3.4 共同一颗另三颗

令 $r_0=\lambda\ell_0,\ S=\rho-\eta$。因 $f\ge(S-2r_0)/3,\ c\ge r_0,\ y=\eta+\max(f,2r_0)$，所以
$$
                  f+y\ge S/2+\eta,\qquad f+c+y\ge 5S/8+\eta .
$$
两式都在 $r_0=S/8$ 分两侧代入即可。由 (992) 得 (990) 两式及
$\alpha<5\sigma/2-\eta-2\gamma+3\epsilon<.002501$。因此 $B_*=1$。用 (3) 两域 $(qd,q,1)$ 或 $(qd,1,q)$，按 (925) 有 $dN/X\le4j/q^2+28d/\sqrt X$。主项小于 (992) 第一行给出的下界的一半，因 $2f>.3952$ 而 $2x-y<.2021$。所以
$$
         z>.5+y+\gamma-2x+\alpha/2-2\epsilon
             \ge .3-13\sigma/8-3\epsilon.                                    \tag{993}
$$

### 3.5 八颗，有大素因子被标记

取一颗被标记的 $\ell\mid B_*$，它在整组中都固定且属于指定轴。对 (3) 只用两域 $(qd,\ell,1)$ 或 $(qd,1,\ell)$。即使 $\delta=1$ 也**无须**逐个枚举到 $q$。有
$$
         dN/X\le 2j/(q\ell)+14d/\sqrt X .
$$
这里 $\alpha>.097$，故 $f+\lambda\ell>.1968>2x-y-\alpha/2+.04$。由 (992) 又须
$$
 z>.5+y+\gamma-2x+\alpha/2+\delta f-2\epsilon,\qquad
 \alpha>2(\rho+y-c-2x-.5+\gamma+\delta f)-4\epsilon.                           \tag{994}
$$
用 $c\le\eta/2$ 和 (988)，后式下限至少 $.2-\sigma/4+\eta/2+2\gamma+2\delta f-6\epsilon$。但 (992) 中 $f\ge(\rho-\eta)/8$，故 $\alpha<.2+23\sigma/8-5\eta/4+3\epsilon<.202876$。只有 $\delta=0$ 可行，且恰好标记两颗（一颗时 $\alpha<.1011+.00084$，三颗时 $\alpha>3\cdot.097$）。

于是 $\alpha\le y-2c$。由 $z\le1+c-\rho+\alpha$ 得第二行上限。将 (994) 后式代回前式，
$z>\rho+2y-c-4x-4\epsilon\ge 3\rho/2-4x-4\epsilon$。由 (992) 得 $\lambda N>\rho+y/2-2x-\epsilon$。代 $\lambda M>1-1/j$ 得表中结论。

### 3.6 八颗，没有大素因子被标记

令 $a=(\rho-\eta)/8$。同组各颗的相应值与 $a$ 之差小于 $1/(4j)$。先按 (952) 的证明，对 $\delta=0$ 用 $(qd,q,1)$ 及交换，$\delta=1$ 用 $(q[d,\ell],\ell,1)$ 及交换，每个三元组均取两域，$\ell$ 为这颗最大的轴内大素因子。因 $\ell\ge X^a/2$ 且至多枚举到 $q$，有
$$
          dN/X\le 128j/(q X^a)+64 X^{z-.5}.
$$
这里第二项小于 (992) 下界的一半（$z<.201$）。故 $f<2x-y-a-\gamma-\alpha/2+2\epsilon$，得 (990) 首行。

再取两个不同的轴内大素因子。若 $\delta=0$，取 $q$ 及最小一颗，最小者 $\le2X^a$。若 $\delta=1$，取最小的两颗，它们的积 $\le 2X^{2a}\le2qX^a$，因 $f\ge a$。按唯一分解，两个情形都至多 $2q^\delta X^a$ 种无序对。以 $T$ 表示该对的积，$u'v'=T$ 按实际轴分配。对篇首两域 $(q[d,T/(q^{1-\delta})],u',v')$ 用 (3)。这保证了分裂模数是 $q,d,T$ 的最小公倍数。各轴分配至多四种，故
$$
                dN/X\le \frac{2048j}{q X^{.194}}
                                    +112 X^{z+a-.5}.                          \tag{995}
$$
事实上每颗自由选的大素因子 $\ell$ 在主项中贡献 $1/\ell$（若除 $d$）或 $1/\ell^2$（其余），因它们互异且与 $q$ 互异。前者至多十颗，后者对整数尾直接求和，两者合计至多 $12 X^{-.097}$。指定 $q$ 时也有 $1/q<X^{-.097}$，故 $8\cdot12^2<2048$。误差按上列对数计算。主项小于 (992) 下界的一半，遂得
$$
                z>.5+y-2x-a+\gamma+\alpha/2-2\epsilon
                         \ \ge .2-29\sigma/16-3\epsilon .
$$
这是第一行的下限。

### 3.7 低位究竟共用了哪部分阶

I 的第一行已有 $z\ge.1981875-10\epsilon$。第二行从 (994) 及 $\alpha\le y-2c$ 得
$z-\alpha>.5+y/2-2x-2\epsilon\ge.1981875-3\epsilon$。故 I 都有 $\lambda(d q^\delta/B_*)>.1981874$。II 由 (993) 得 $z>.2983749$。对任何同组 $t$，$n_t$ 含有
$$
       (d q^\delta/B_*)/(\mathfrak a_t/B_*),
                  \qquad \mathfrak a_t/B_*\le s_t<X^{.00084}.
$$
对两颗只需把分母取最小公倍数，最多损失 $.00168$ 的指数，给出 (991)。这一论证没有将不同素数上的方向视作独立。

## 4. 重放与适用边界

~~~sh
python3 -I -B -S code/dense.py | cmp - code/receipts/dense.txt
~~~

对 (988)–(995) 的分支、常数和指数比较，将各结论的差写成已有仿射不等式与 1 的非负线性组合。程序以有理数找系数后回代原式逐坐标核对，含不可能分支上 $-1\ge0$ 的证书。检查通过 56 项。对 $3,5,7,11,13,17$ 的 435456 种幂次组合，逐个枚举 $t^{11}\le R$ 的约数，验证最优 $\tau(t)$ 满足 §2.1，实测 $\tau(R)/\tau(t)^{11}$ 最大为 108。另用四张六颗的合成面板检验 (984) 和 §2.2（格中 $F$ 取任意正有理数），逐张比较全部 720 个次序，终集各自相同。检查了 38 个不同的带计费分配的删除前缀，其中 7 个同时使用左右两种定价。这里不对合成面板使用分裂估计。真实素数上的投影检查仍见 FOURGROUPS §6 等处。
