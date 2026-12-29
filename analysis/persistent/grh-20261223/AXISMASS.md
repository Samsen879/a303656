# 两轴分别计重的 top 幂估计

## 1. 适用范围（P-GRH-141 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只在接回 [BLEND §2 (336)](BLEND.md) 时沿用其原有 GRH 及逐项使用点。本篇新增费用的证明不用零点假设。考虑原 schedule C，固定 parity，给每颗素数预先指定一个目标，保留实际新旧全体历史。以下结论对每一有限截断同时有效。

取 $p>2^{39}$ 的惰性素数。沿用 [PAIRDEGREES (2075)](PAIRDEGREES.md) 的 $h,g,D,n,k,C,q,Q,a,r,B,Y$ 及 (2077) 的 $m_p,\theta_p$。即
$$
 \begin{gathered}
 h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad n=(h,g),\quad k=D/n,\quad C=(p-1)/(2D),\\
 q=P^+(D),\quad Q=q^a\Vert D,\quad r=D/Q,\quad B=\lfloor\lg D\rfloor,\quad
 Y=2^B,\quad J_p=\lfloor\lg p\rfloor,\quad m_p=(k^2/D)^{1/3},\\
 \theta_p=\min(1,R_p/(nm_p)).
 \end{gathered}
$$
$\lg$ 底为 2，$R_p$ 为 [POWERSTRIP (679)](POWERSTRIP.md) 的非零表示数最大值，也可直接取 $\theta_p=1$。把含完整 $Q$ 的一轴记为第一轴，两轴都有时任选其一。这里只改变计数用的顺序。用 $\zeta$ 表示 $D$ 除以第一轴阶。

**新增可付类型。** 设 $B\ge512$，$Q\ge r$。非零型若满足 $C m_p<1$，一律能付。其余非零型和零型按
$$
 c_p=
  \begin{cases}
    \theta_p^{1/4}&\text{非零型},\\
    \zeta^{1/4}/(5m_p)&\text{零型}
  \end{cases}
 \qquad
 \boxed{\quad \frac{B c_p}{J_p}
       \le L_{B,a,q}=\frac{q^{a-1/2}}{2^{62} B^{11}Y^{2/3}} .\quad} \tag{2087}
$$
可分别将通过者从 (336) 余表置零。若两型都通过，按实际类型只计一次。新增范数 $<2^{-42}$，可与 [TOPPOWER §2](TOPPOWER.md)、POWERSTRIP、RADICAL 和 PAIRDEGREES 一起用，合计仍在原 $.0000011$ 以内。

特别地，对所有 $a\ge3$，只要
$$
 \boxed{\qquad Q^{\,2-1/a}\ \ge\ 2^{124} B^{22}Y^{4/3},\qquad B\ge512,\qquad}  \tag{2088}
$$
**所有非零型都可付**，无 $C$ 限制，不问有一轴少几次 $q$，不限制阶比。同时还可付 $5m_p\ge\zeta^{1/4}$ 的零型。事实上 (2088) 蕴涵 $Q\ge r$，并有 $J_p\ge B$。若 $L\ge512,\ B\ge L$，用
$$
       Q\ge D^z,\qquad
       z=\frac{4/3+(124+22\lg L)/L}{\,2-1/a\,}                     \tag{2089}
$$
即可，因为 $(124+22\lg t)/t$ 在 $t\ge512$ 递减。也可用整数 $A\ge3$ 替代 (2089) 中的 $a$，一并处理所有 $a\ge A$。主指数为 $4A/(6A-3)$。例如 $A=3,4,5,6,16$ 对应 $4/5,16/21,20/27,8/11,64/93$。用的是 (2088) 或含余量的 (2089)，没有在端点等号处去除对数因子。

## 2. 拆开两轴的计数

固定 $B,a,q$，写 $R=Y/Q$，则 $R\le r<2R$。非空时 $1/2<R\le\sqrt Y$，$1+\ln(2R)\le B$。第一、二轴阶分别写成
$$
 Qx,\qquad D/s,\qquad \zeta=r/x,\qquad s=q^b\xi,\quad
   0\le b\le a,\quad \xi\mid x,\quad(\xi,\zeta)=1,\quad k=s\zeta .
                                                                    \tag{2090}
$$
这里 $x\mid r$。确实 $s\zeta=D^2/(hg)=k$，$[Qx,D/s]=D$ 给 $(s,\zeta)=1$，而 $s\mid D$。于是 $n=q^{a-b}x/\xi$。两种轴序允许混在一起，每颗只选一次。在普通非零型（$Cm_p\ge1$）及零型取实际采用的 (2087) 标签，记
$$
  \alpha_{r,x,\xi,b}=\sum_p\frac{\ln p}{D},\qquad
  \alpha_i=\sum_b\alpha_{r,x,\xi,b},\quad i=(r,x,\xi).
$$
这两种计数都只在当前固定的 $B,a,q$ 之内。空组给零。下面两个不等式的左侧**同时**适用于这一分配：
$$
  s\,\alpha_{r,x,\xi,b}\le6,\qquad
          \sum_{i:\,x\ {\rm fixed}}\zeta\alpha_i\le6.              \tag{2091}
$$
前式固定第二轴阶 $D/s$，每颗整除 $(9^{D/s}-1)(25^{D/s}-1)$。后式只固定 $x$，$D/\zeta=Qx$ 已固定，全部这些不同素数都整除 $(9^{Qx}-1)(25^{Qx}-1)$。用 $\ln225<6$。后式中 $r,\xi,b$ 都可以变动，这一点给出下面的指数改进。

取 $\alpha_i>0$。把 $s\le6/\alpha_i$ 的项直接相加，其余用 $s\alpha_{r,x,\xi,b}\le6$，并利用 $s$ 每次至少乘以 3。得到
$$
 \sum_b s^{2/3}\alpha_{r,x,\xi,b}
 \le 6^{2/3}\left(1+\frac1{1-3^{-1/3}}\right)\alpha_i^{1/3}
 <16\alpha_i^{1/3}.                                                 \tag{2092}
$$
故这个 $i$ 上的 $\sum_p k^{2/3}(\ln p)/D$ 至多 $16\zeta^{2/3}\alpha_i^{1/3}$。本步骤不以 $\max(h,g)$ 的大小重新选第一轴。

## 3. 低位投影与相同 top 的有序对

记 $W_p(d)$、$I(r)$、$\kappa_q$ 为 [PAIRDEGREES §2](PAIRDEGREES.md)、[BARE (1608)](BARE.md) 的量。对 $d\mid r$ 记 $v=(n,d)$。有
$$
           W_p(d)^{1/2}\le5m_p c_p\,((x,d)/d)^{1/4} .             \tag{2093}
$$
**非零型**用 (2078) 的原推导，现核实扩展所需的各步。令 $U=q^b,\ \rho=q^{a-b},\ k_0=k/U$。有 $v\le(x,d)$，$v/n\le1/\rho$，$d/v\mid k_0$，并且
$$
      \rho^3 m_p^3=Q^2 k_0^2/(Ur)\ge k_0^2 .
$$
所以 $v/n\le m_p\sqrt{v/d}$。另 $1/C\le m_p$。由 [UNIFORM (167) 证明](UNIFORM.md) 的第一式，完整均值 $b_*\le4.1m_p\theta_p$ 时，$d>1$ 有
$$
 W_p(d)\le \tfrac43 b_* v/n
       +\max\{4m_p^{3/2}\sqrt{b_* v/d},\,8 b_*/(3Cd)\}
       \le25m_p^2\sqrt{\theta_p v/d}.
$$
完整均值界来自 (685) 上的 $b_*$，$d=1$ 用 $b_*^2$。**零型**用 [TOPPAIR §1 (773)](TOPPAIR.md) 的零线，$W_p(d)\le1$。$d/(x,d)\mid\zeta$ 所以仍有 (2093)。这也是 (2087) 零型保留 $\zeta^{1/4}$ 的原因。

写 $E$ 表示本组条件命中比例之和在同一全体历史下的二次矩乘 $\kappa_q$，记
$$
        A_i=\zeta^{2/3}\alpha_i^{1/3},\qquad t_i(d)=((x,d)/d)^{1/4}.
$$
由 (773)，每对的核至多为 $I([r,r'])d\sqrt{W_p(d)W_{p'}(d)}/(DD')$，其中 $d=(r,r')$。特别地对角也在内。因为 $c_p\le L_{B,a,q}(\ln p)/(.69 B)$，由 (2092)–(2093) 得
$$
 \begin{split}
 E&\le \frac{(4/3)\,25\cdot16^2}{.69^2}\frac{L_{B,a,q}^2}{B^2 Y^{2/3}}\,\mathcal K,\\
 \mathcal K&=\sum_{i,i'} I([r,r'])d A_i t_i(d)A_{i'}t_{i'}(d).
 \end{split}                                                        \tag{2094}
$$
按固定 $r$，可能的 $i$ 数为 $\tau(r^2)$。每个 $\ell^e\Vert r$ 在 $x$ 中的指数小于 $e$ 时不许 $\ell\mid\xi$，等于 $e$ 时有 $e+1$ 种 $\xi$ 的指数，共 $2e+1$ 种。

### 3.1 给同轮核加权

用 $\omega$ 表示不同素因子数，取权
$$
     f_i=\frac{8^{\omega(r)}}{I(r)\tau(r^2)}.
$$
在核中把 $(A_i t_i)(A_{i'}t_{i'})$ 用 $(A_i t_i)^2 f_{i'}/(2f_i)$ 及对称项代替，因而两项合并后仅需对 $i'$ 求行和。对 $d\mid r$ 用 $r'=dj$ 放宽 $(r,r')=d$，每个原项都有 $I([r,r'])/I(r')=I(r)/I(d)$。以 $\tau_\ell(j)$ 表示乘积为 $j$ 的有序 $\ell$ 元组数。因 $8^{\omega(j)}\le\tau_8(j)$，
$$
 \sum_{j\le V}8^{\omega(j)}\le V(1+\ln V)^7,\quad V\ge1.
$$
固定前七项，对末项计数即可。故
$$
 \begin{split}
 \mathcal K
 &\le 2R B^7\sum_i A_i^2\,\tau(r^2)
       \frac{I(r)^2}{8^{\omega(r)}}
       \sum_{d\mid r}\frac{8^{\omega(d)}}{I(d)}\sqrt{(x,d)/d}\\
 &\le 2R B^7\sum_i A_i^2\,\mathcal H(x,\zeta),                       \tag{2095}\\
 \mathcal H(x,\zeta)&=\prod_{\ell^{u}\Vert x,\,\ell^{v}\Vert\zeta,\ u+v>0}
        (2u+2v+1)\left(\tfrac12+2u+2\sum_{j=1}^v\ell^{-j/2}\right).
 \end{split}
$$
末行按每个素数取 $u=v_\ell(x),\,v=v_\ell(\zeta)$，允许其中一个为零。用 $I(\ell)\le2$。没有假定 $x,\zeta$ 互素。

### 3.2 每个第一轴阶的容量

现在用 (2091) 的后式。只对 $x$ 固定时的所有 $i$ 用 Hölder，记 $V_x=2R/x$，得
$$
 \begin{split}
   \sum_{i:\,x\ {\rm fixed}} A_i^2\,\mathcal H(x,\zeta)
   &\le 6^{2/3}
      \left(\sum_{\zeta,\xi}\zeta^2\mathcal H(x,\zeta)^3\right)^{1/3}\\
   &\le6^{2/3} V_x^{2/3}\left(\tau(x)
      \sum_{\substack{\zeta\le V_x\\\zeta\ {\rm odd}}}
                         \mathcal H(x,\zeta)^3\right)^{1/3}.
 \end{split}                                                        \tag{2096}
$$
这里 $A_i^2=(\zeta\alpha_i)^{2/3}\zeta^{2/3}$。§4 将证明对 $x$ 奇有
$$
 \begin{split}
 \sum_{\substack{\zeta\le V\\\zeta\ {\rm odd}}}\mathcal H(x,\zeta)^3
       &\le 2^{39}V(1+\ln V)^3\,P(x)^3,\quad V\ge1,\\
 \sum_{\substack{x\le V\\x\ {\rm odd}}}\tau(x)^{1/3}P(x)/x
       &\le2^{23}(1+\ln V)^{10}.
 \end{split}                                                        \tag{2097}
$$
故在 (2096) 上求和得到 $\sum_i A_i^2\mathcal H(x,\zeta)\le6^{2/3}2^{36}\cdot2R B^{11}$。从而
$$
 \boxed{\qquad E\le2^{54} B^{16}R^2 Y^{-2/3} L_{B,a,q}^2
                  =2^{-70} B^{-6}/q.\qquad}                         \tag{2098}
$$
最后的常数由 $(4/3)25\cdot16^2\cdot4\cdot6^{2/3}/.69^2<2^{18}$ 给出。

## 4. 两个显式乘积

为给 (2097) 核常数，以下一律只用奇素数 $\ell$。写 $t_+=\max(t,0)$，定义
$$
 \begin{split}
 U_\ell&=\sum_{j\ge2}(2j+1)^3\ell^{-j},\\
 V_\ell&=1+\left(1+\frac4{5(\sqrt\ell-1)}\right)^3
                   \sum_{j\ge1}(1+2j/3)^3\ell^{-j},\\
 A_\ell&=1+\frac{((3/2+6/\sqrt\ell)^3-4)_+}{\ell}
                +\left(\tfrac12+\frac2{\sqrt\ell-1}\right)^3 U_\ell,\\
 E_\ell&=1+\frac{((15/2)(2V_\ell)^{1/3}-10)_+}{\ell}+V_\ell^{1/3}U_\ell,\\
 P(x)&=\prod_{\ell^u\Vert x,\,u\ge1}
                  (2u+1)(\tfrac12+2u)V_\ell^{1/3}.
 \end{split}                                                        \tag{2099}
$$
我们用
$$
                  \prod A_\ell<2^{39},\qquad\prod E_\ell<2^{23}.    \tag{2100}
$$

先说明这足以给 (2097)。对非负乘性 $f$、整数 $t\ge1$，若 $f(1)=1$，记 $g(1)=1$，$g(\ell^v)=(f(\ell^v)-\tau_t(\ell^v))_+$ 对 $v>0$，乘性延拓。则 $f\le g*\tau_t$，因在素数幂上卷积至少有首尾两项。故
$$
 \begin{split}
  \sum_{j\le V,\ j\ {\rm odd}} f(j)&\le V(1+\ln V)^{t-1}
       \prod_\ell\left(1+\sum_{v\ge1}g(\ell^v)\ell^{-v}\right),\\
  \sum_{j\le V,\ j\ {\rm odd}} f(j)/j&\le (1+\ln V)^t
       \prod_\ell\left(1+\sum_{v\ge1}g(\ell^v)\ell^{-v}\right).
 \end{split}
$$
第一式的计数同 (2095)，第二式在有序因子每个位置用调和和上界。

固定 $x$，取 $t=4$ 和 $f(\zeta)=(\mathcal H(x,\zeta)/\mathcal H(x,1))^3$。这是 $\zeta$ 的乘性函数。若 $\ell\nmid x$，局部积的 $v=1$ 项用 $f(\ell)=(3/2+6/\sqrt\ell)^3$，其余项将和延至无穷，连 1 在内得上界 $A_\ell$。若 $\ell^u\Vert x,\ u\ge1$，有
$$
      \frac{2u+2v+1}{2u+1}\le1+2v/3,\qquad
      1+\frac{2\sum_{j=1}^v\ell^{-j/2}}{1/2+2u}
                      \le1+\frac4{5(\sqrt\ell-1)} .
$$
连 1 在内上界为 $V_\ell$。故得到 (2097) 首行。换 $t=10$ 和 $f(x)=\tau(x)^{1/3}P(x)$，对 $u\ge2$ 用 $(u+1)^{1/3}(2u+1)(1/2+2u)\le(2u+1)^3$，局部积上界是 $E_\ell$，得到第二行。

**(2100) 的纯有理核验。** 对 $\ell\le65536$，以下 [axismass.py](code/axismass.py) 第一段将 $\sqrt\ell$ 下整到万分之一，$V_\ell^{1/3}$ 上整到万分之一，$2^{1/3}\le1.26$。级数用
$$
 \sum_{j\ge1}(1+cj)^3z^j
 =\frac z{1-z}+\frac{3cz}{(1-z)^2}+\frac{3c^2z(1+z)}{(1-z)^3}
   +\frac{c^3z(1+4z+z^2)}{(1-z)^4}
$$
（对几何级数重复作用 $z\,d/dz$），$U_\ell$ 取 $c=2$ 再减首项。两个部分积每乘完一个因子便上整至 $10^{-18}$，上界乘 $10^{18}$ 分别为
$$
      185196249747016404032646370112,\qquad 2486615260058439104366658 ,
$$
即各小于 $2^{38},2^{22}$ 乘 $10^{18}$。$\ell>65536$ 时 $U_\ell\le130/\ell^2$（后项比至多 $(7/5)^3/\ell$），$V_\ell<1.01$（级数首项 $\le5/\ell$，后项比至多 $3/\ell$）。两个正部都为零，所以两因子各不超过 $1+260/\ell^2$。尾积小于 $\exp(260/65536)<2$，证毕。

## 5. 全部组的预算

一个 $B,a$ 内的不同 $q$ 直接加平方价。非空时 $2^{B/(2a)}\le q<2^{(B+1)/a}$。有
$$
                \sum_{q\ \text{在此范围内}}\frac1q\le8.             \tag{2101}
$$
令 $j_0=\lfloor B/(2a)\rfloor$。对 $2^j<q\le2^{j+1},\ j\ge1$，这些素数的积整除 $\binom{2^{j+1}}{2^j}\le2^{2^{j+1}}$，本段和至多 $2/j$。只需从 $\max(1,j_0)$ 到 $2j_0+2$，因 $(B+1)/a<2j_0+3$。$j_0=0$ 时至多 3，$j_0\ge1$ 时至多 $2(j_0+3)/j_0$。故由 (2098)，再按所有 $1\le a\le B$ 和 $B\ge512$ 取同一历史下的三角不等式，范数至多
$$
       2^{-67/2}\sum_{B\ge512}B^{-2}<3/(2^{35}\cdot511).
$$

还要付 $C m_p<1$ 的非零型。此时 (2093) 之前的论证中用 $b_*\le4.1/C,\ v/n\le m_p,\ m_p<1/C$，得 $W_p(d)^{1/2}\le6/C$。对每个 $D$，这些 $C$ 不重复且 $C\le D^{1/3}$，故各颗 $\sqrt{W_p(d)}/D$ 合计 $\le6B/Y$。在固定 $B,a,q$ 上，
$$
 \sum_{r,r'\le2R} (r,r') I([r,r'])
 \le\sum_{d\le2R}d I(d)\left(\sum_{j\le2R/d}I(j)\right)^2
 \le4R^2 B^4
$$
（只取奇数），最后用 $I(j)\le\tau(j)$ 及有序因子调和和。由 (773) 这一批的平方价至多 $2^8 B^6/q^{2a}$。对 $q\ge Y^{1/(2a)}$ 用全整数上界，首项加积分给
$\sum q^{-2a}\le2Y^{-1+1/(2a)}\le2Y^{-1/2}$。于是范数合计
$$
          \le 2^5\sum_{B\ge512}B^4\,2^{-B/4}
          \le 8\cdot2^5\cdot512^4\,2^{-128}
$$
因相邻项比小于 $7/8$。与上一批合计 $<2^{-42}$。最后
$$
 .000001096261885+2\cdot2^{-34}+2^{-40}+2^{-42}<.0000011.
$$
在 (336) 的首次越线论证中，(2087) 只需用于实际支付标签，与其它途径同时可用的标签只分配一次。

## 6. 端点与独立小表

~~~sh
python3 -I -B -S code/axismass.py | cmp - code/receipts/axismass.txt
~~~

下表为 (2089) 的 $z$ 上整至百万分之一。$A$ 给出允许的最小幂次，任意大于等于 $A$ 的幂次都可用这一列。

|$\lg L$|3|4|5|6|8|16|32|
|---:|---:|---:|---:|---:|---:|---:|---:|
|12|.856836|.816035|.793367|.778942|.761632|.737064|.725364|
|16|.804358|.766056|.744776|.731235|.714985|.691921|.680938|
|20|.800323|.762213|.741040|.727567|.711398|.688450|.677522|
|24|.800024|.761927|.740763|.727294|.711132|.688193|.677269|
|32|.800001|.761905|.740741|.727273|.711112|.688173|.677249|

例如 $\lg L=16,\ A=4$ 的 $.766056$ 包含所有 $b=0,\ldots,a$。相比 [POWERSTRIP (678)](POWERSTRIP.md)，当 $A$ 很大时主指数由 $3/4$ 降至 $2/3$。本估计在 $a\le2$ 的整段指数不如原有的细分，(2087) 仍可单独检查。

除 (2100) 的必要计算外，程序用 287 行、1151 个 $x$ 和 5379 个公因子组合核对 (2095) 的因子分解和行和。对 $7\le p\le360000,\ p\equiv3\bmod4,\ Q\ge r$ 的 11883 颗，47 颗有一轴缺少部分或全部 top，逐颗检查 (2090)、零型折扣补偿式 $d/(x,d)\le\zeta$、(2091)–(2092) 的离散向下对数样本。再取缺幂且 $C m_p\ge1,\ hg\le300000$ 的 11 颗，逐个非零目标、四个 parity 和所有 $d\mid r$ 核对 (2093)，包括 344696 个 $v<d$ 的组合。数值核对不替代真实无限段的余项估计。
