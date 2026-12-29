# 固定全部未受影响的根分母，高度 32 的联合检验仍可失败

## 1. 所检验的条件（P-GRH-142 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

以下取 [JOINTTRACE §1](JOINTTRACE.md) 的真位置和局部替换，$j_0\ge2^{2^{2000}}$ 为任意整数，$j_1=j_0^{1000000}$，$X_i=2^{j_i}, V_i=\log X_i$。令 $\Delta$ 为 (2229) 所删除的所有不同素数 $\ell$ 的积。这里 $\Delta$ 不是判别式。所有 $\ell>X_0^{.445}$。只在 $E_0\cup E_1$ 改局部底数，两轴改后的阶均大于 $p^{.554}$。

对所有正整数 $m$ 和两正奇因子 $u,v\mid m$，取 [FLATHEIGHT §1](FLATHEIGHT.md) 的 $K_{m,u,v}$。约去多余的因子 2，即 $m\equiv2\bmod4$ 时置 $n=m/2$，其余置 $n=m$。这称为规范模数。第二族添 $i$ 相当于换为 $[4,n]$。在 $p\mid30n$ 保留真系数，在其余处按同一对局部底数计算。即 $k=p^s$ 时，系数为
$$
    c_{n,u,v}(k)=d_{n,u,v}\log p\ \mathbf1_{
      n\mid k-1,\ u\widetilde h_p\mid k-1,\ v\widetilde g_p\mid k-1},
    \qquad d_{n,u,v}=uv\varphi(n).                                 \tag{2325}
$$
未改的 $p$ 用原阶。公式在真域由 (2315) 及单位根和两根的约化得到，$p\nmid30n$ 时基的判别式为单位。同一处须对所有 $s$ 使用同一选择。若 $(uv,\Delta)=1$，**即使 $n$ 有 $\Delta$ 的因子**，(2325) 也全为真。因为 $\widetilde h_p,h_p$ 仅在 $\ell$ 的指数上不同，而二者本来都整除 $k-1$，另一轴同理。相应的 $n$ 条件未动。

**定理。** 所有域可同时配上实轴的对称、局部有限、正整数重数的纵坐标多重集 $\mathcal Z_{n,u,v}$。次数和判别式均是真值。

1. 若 $(uv,\Delta)=1$，纵坐标用该域的全部实际非平凡零点，显式公式不限制紧支撑。固定 $u,v$ 增加任何单位根时，小域的点按每个重数包含在大域中。对下文的每个 $(a,b)$ 满足 $(ab,\Delta)>1$，两轴和规范模数反演后的新层非负，各点重数均可要求被 $\varphi([a,b])$ 整除。
2. 若 $(uv,\Delta)>1$，令 $L=\log n,\ U=\log L$，则 $L\ge2^{1024}, U>700$。用 (2325) 及上述坏处规则，有 [TRACEFIT (355)](TRACEFIT.md) 对所有 $g\in C_c^4(\mathbb R)$，支撑限制为
$$
         [-B_n,B_n],\qquad B_n=2L+2\log L-12\log U,\qquad
         e^{B_n}=n^2 L^2/U^{12}>n^2 .                              \tag{2326}
$$
   另有 (356) 对 $1\le T\le\sqrt n$，即按次数归一后的 $\sum_{\gamma\in\mathcal Z}2T/(T^2+\gamma^2)$ 小于 $5L$。
3. 以所配的 $1/2+i\gamma$ 代入 (2317)，原样做 (2321) 的线性组合及 (2292) 中可比分母的差分，得 $\mathcal Q^{32}_{\rm form}$。对所有 $Y\ge2X_1$，
$$
          \mathcal Q^{32}_{\rm form}(Y)>
                       \tfrac12\exp(V_0^{3000}).                   \tag{2327}
$$
   在该表上 (2312) 对按 (2325) 读取的素数分裂位依然成立。亦保留 (2230) 对原 (12) 的超支结论。

[FIXEDSPECTRUM §1](FIXEDSPECTRUM.md) 只处理奇部和添 $i$，支撑上端小于模数平方，且目标为 (2037)。这里允许任意高的 2 部，$n^2$ 以上也作检验，直接测试 (2322)。[LONGTRACE](LONGTRACE.md) 的更长支撑使用许多其它位置的随机化。这里除指定的两个有限窗中一批位置外，**每一项局部系数都不动**。另一项区别是这里没有要求所有混合根的点列相容，仅检验分轴的根，已不限于可比分母。

**限制。** 正整数重数点列不要求是改动后 Euler 乘积的零点。改有限个 Euler 因子不改变开带内的真零点。若要求同一乘积和完整函数方程，不可用以下形式构造，见 §6。本定理只划定所列信息的边界，未证明 GRH 在逻辑上不能推出 (2322)。

**GRH 清单。** 取两窗真位置及证明 (2229)–(2230) 用 JOINTTRACE §1、[JOINTBINS §1](JOINTBINS.md) 所列两族。未动根分母的真显式公式、真点位置和高度，用第一族 $(n,u_0,v_0)$ 自身，$u_0,v_0$ 为去掉 $\Delta$ 中素因子全部幂后的分母。添 $i$ 后用新规范模数的同一族。$\mathbb Q$ 用 $(1,1,1)$，按其本身的实 Gamma 因子。以下构造新点列不用其它零点假设。

## 2. 不需小模数初值的反演

写 $A=\log|\operatorname{disc}K_{n,u,v}|$。对 $g=d,A,c(k)$ 及常数 1，令
$$
    \bar g_n(a,b)=\sum_{u\mid a,\ v\mid b}\mu(a/u)\mu(b/v)g_{n,u,v},
                \qquad t=[a,b].
$$
这里 $a,b$ 为奇数，$t\mid n$。只对 $(ab,\Delta)>1$ 作新层，故 $n\ge t>X_0^{.445}$ 在递推中始终成立。固定 $a,b$ 后略去。用 $\mathscr M$ 表示规范模数 $t\mid m\mid n$ 上的整除反演。奇部取系数 $\mu(n_{\rm odd}/m_{\rm odd})$。2 部按链 $1,4,8,16,\ldots$ 取本项减前一项，无前项时只取本项。于是求和恰好还原。常数 1 经横竖两轴差分后为零，故不处理极点。由 (2313)，
$$
 \bar d_n=\varphi(a)\varphi(b)\varphi(n),\qquad
 D_n=\mathscr M\bar d_n=\varphi(a)\varphi(b)\prod_{p\mid n}P_p,
 \quad
 \frac{\mathscr M\bar A_n}{D_n}\ge L/4-2,\qquad
 \prod P_p\ge n/(72U^2).                                           \tag{2328}
$$
其中 $z=v_p(n)$ 时，$P_2=2^{z-2}$，奇 $p$ 则在 $p^z\mid t$ 时取 $\varphi(p^z)$，其余取 $\varphi(p^z)-\varphi(p^{z-1})$。

### 2.1 判别式

奇 $n$ 时按 [LAYERS (349)–(351)](LAYERS.md) 先求循环子群的和。子群在矩形内恰当且仅当两个投影的阶分别整除 $u,v$。所以 $\bar g_n$ 只留下投影阶**恰为** $a,b$ 的循环子群，阶均为 $t$，作第二次反演的范围相同。故 (351) 可以按正次数相加给所列判别式界。

令 $n=2^z w,\ w$ 奇，$z\ge2$。从 $K_{w,u,v}$ 添 $\zeta_{2^z}$ 的次数是 $r=2^{z-1}$，由 (2313)。旧域在 2 不分歧，这是奇模数的圆分基、两根幂基的判别式均奇。新圆分域的整数基可用 $1,\zeta,\ldots,\zeta^{r-1}$，其中 $\zeta=\zeta_{2^z}$。确实 $X^r+1$ 的导数在根处的范数为 $r^r$，只需查 2。由 [FLATHEIGHT §2.2](FLATHEIGHT.md)，$1-\zeta$ 生成唯一上方素理想，且 $(2)=(1-\zeta)^r$。整元写为 $1-\zeta$ 的前 $r$ 个幂的有理线性组合，各非零项的赋值模 $r$ 互异，最小者非负迫使分母均奇，故基成立。

两域整数基的乘积是合成域的整数基。事实上把整元在第二域基上展开，系数可由向第一域取迹并用第二域的迹对偶求出，乘第二域判别式后属于第一域整数环。反向同理，故展开到积基的有理分母只能同时整除两个互素判别式。迹矩阵为张量积，于是
$$
            A_{2^z w,u,v}=r\big(A_{w,u,v}
                           +d_{w,u,v}(z-1)\log 2\big).
$$
在 2 部作差，$r$ 的差是 $P_2$，$r(z-1)$ 的差是 $zP_2$，包括从 1 到 4 的一步。故归一化后在奇部下界上增加 $z\log 2$，足得 (2328)。

### 2.2 次数

[EARLY §1.2](EARLY.md) 给奇素数至 $L^2$ 的 $(1-1/p)^{-1}$ 乘积至多 $e^{.17+1/1009}2U<2.4U$。其余整除 $n$ 的至多 $L$ 个，乘积至多 $\exp(2/L)<1.01$。记 $J=w/\varphi(w)$，于是 $J\le3U$，$\varphi(n)\ge n/(6U)$。奇部有
$$
 \prod_{p\mid w}\frac{P_p}{p^{v_p(w)}}\ge
 \prod_{p\mid w}(1-2/p)=J^{-2}\prod_{p\mid w}(1-(p-1)^{-2})
        \ge \tfrac12 J^{-2},
$$
因所有整数 $j\ge2$ 的 $(1-j^{-2})$ 乘积望远镜至 $1/2$。2 部损失至多 4，得 (2328)。还用 $\tau(n)\le96 n^{1/4}$，奇部见 TRACEFIT §3.3，2 部 $z+1\le3\cdot2^{z/4}$ 用前六项及相邻比。

## 3. 支撑可略过模数平方

置 $P(s)=\Re\Psi(1/2+is)-\log(2\pi)$ 如 TRACEFIT §3.1，$s$ 为实数。设
$$
 \begin{split}
  2\pi\lambda_n(s)&=\bar A_n+\bar d_n(P(s)+R_n(s)),\\
  R_n(s)&=-\frac2{\bar d_n}\sum_{2\le k\le W}
                        \frac{\bar c_n(k)}{\sqrt k}\cos(s\log k),
           \qquad W=e^{B_n}.
 \end{split}
$$
按 (355) 的 Fourier 约定，其右端先乘次数再作两轴差，等于 $\int h(s)\lambda_n(s)ds$，$h(s)=\int g(u)e^{isu}du$。以下证明
$$
             \max(|R_n|,|R_n'|/B_n)\le2048 L/U^5.                 \tag{2329}
$$
只须界无余弦的绝对和。$2L<B_n\le2.02L$，因为 $U>6\log U$ 且 $100U<L$。

**未分歧的一次幂。** 当 $p\nmid 30n$ 时必有 $p\equiv1\bmod n$。设 $A_1=(p-1)/\widetilde h_p$。则
$$
       \left|\sum_{u\mid(a,A_1)}\mu(a/u)u\right|\le\varphi(a).
$$
因逐个素数幂 $p_1^j\Vert a$ 的因子只能是 $\varphi(p_1^j),-p_1^{j-1},0$ 之一。对 $b$ 同样处理，故 $|\bar c_n(p)|/\bar d_n\le\log p$。至 $n^{3/2}$ 对 $p=1+jn$ 全数求和给 $\le3L n^{-1/4}$。在 $n^{3/2}\le y\le W$，用 [LONGTRACE (554)](LONGTRACE.md) 得进程内至 $y$ 的素数数目至多 $16 y/(\varphi(n)L)$。对 $p^{-1/2}$ 分部求和，取 $\log p\le3L$，该段至多
$$
                  96\sqrt W/\varphi(n)\le576 L/U^5 .
$$

**其它幂。** 由 $|c(k)|\le d\log p$ 一律有
$$
 \frac{|\bar c_n(p^j)|}{\bar d_n}\le
 \log p\prod_{\ell\mid a}\frac{\ell+1}{\ell-1}
       \prod_{\ell\mid b}\frac{\ell+1}{\ell-1}\le(3U)^4\log p.
$$
下面暂不乘 $(3U)^4$。

* 若 $p\nmid n$ 仍须 $n\mid p^j-1$，即使 $p\mid30$ 也由单位根约化得到，故余下的 $j\ge2$。若 $j=2$，平方根 1 的类数至多 $2\tau(n)\le192 n^{1/4}$。奇素数幂时由 $(p-1,p+1)\mid2$ 得至多二类，$2^z$ 时必有 $p\equiv\pm1\bmod 2^{z-1}$，至多四类。每类首项 $p>\sqrt n$，故该类贡献至多 $3L(n^{-1/2}+(1+3L)/n)$。
* 若 $p\nmid n,\ j\ge3$，有 $j\le5L$。所有整数 $y>n^{1/j}$ 的 $y^{-j/2}$ 和至多 $n^{-1/2}+2n^{-1/6}$，由首项加积分。故至多 $45L^2 n^{-1/6}$。
* 若 $p\mid n$，仍有 $n/p^{v_p(n)}\mid p^j-1$。当该商 $\ge\sqrt n$，所有幂总计至多 $8L^2 n^{-1/4}$，因逐素数取首项和几何级数，$n$ 至多有 $L$ 个不同素因子。其余至多一颗，贡献至多 $\log p/(\sqrt p-1)<4$。

后一组所有含 $n$ 负幂的量在 $L\ge2^{1024}$ 时合计小于 1，可把各项除去指数后用 $10^4 L^2$ 合并，并用 $2^{L/6}>10^8 L^{10}$，从 $2^{20}$ 起比较导数。再代回 $(3U)^4$，用 $10^4 U^9<L$（从 $U=700$ 起成立），合并首段并乘 2 即得 (2329)。与 (359) 不同，允许右侧随模数增长，留给第二次反演的余量看 $U^{-3}$。

## 4. 每个模数共用的整数层

对固定的 $a,b$，所有 $n$ 从 $t$ 起递增。照 [TRACEFIT §§2、3.3](TRACEFIT.md) 构造简单对称点列 $\sigma_n$，密度 $f_n$，区间误差 $\mathcal E_n=\sigma_n-f_n\,ds$。核 $K_B$ 取该文 §2.1 的平顶核。在当前一步只用真因子数据，定义
$$
    U_n^* =K_{B_n}*
       \sum_{\substack{t\mid m\mid n,\ m<n\\m\ \rm 规范}}\mathcal E_m,
       \qquad f_n=(\mathscr M(\lambda-U^*))_n .                      \tag{2330}
$$
其中 $U_n^*$ 是函数，和 §1 的标量 $U$ 无关。用 (2329) 时 $L/U^5$ 是递增的、$\sum_{m\mid n}\varphi(m)=n$，故由 (2328) 得
$$
 \begin{split}
   2\pi(\mathscr M\lambda)_n/D_n
      &\ge L/4-7-72\cdot2048 L/U^3\ge .24 L,\\
   2\pi|(\mathscr M\lambda)_n'|/D_n
      &\le6+3\cdot72\cdot2048 L^2/U^3\le6+.003L^2 .
 \end{split}
$$
已用 $P\ge-5,\ |P'|\le6$。对过去每层，(357) 的区间误差至多 3，故 (360) 后的分部积分对 $i=0,1$ 给
$$
   \|(\mathscr M U^*)_n^{(i)}\|_\infty
       \le384\tau(n)^2 (3L)^{i+1} <D_n/1000 .
$$
由 $\tau(n)\le96 n^{1/4}$ 及 (2328) 即得严格号，$1000\cdot384\cdot96^2\cdot9\cdot72 L^4<2^{L/2}$ 自 $2^{20}$ 起成立。

因此用 (357) 的参数 $L'=B_n/2\in[L,1.01L]$，有 $f_n\ge D_n L'/40,\ |f_n'|\le 2D_n L'^2$，$D_n\ge2^{40}$。偶性、连续可微性及至多对数增长来自 $P$ 的同样性质、有限三角和及上述卷积界。得到所需点列。对任意所给支撑，把层相加恰有
$$
        \sum_{t\mid m\mid n}^{\rm 规范}\sigma_m
                =(\lambda_n-U_n^*)\,ds+
                           \sum_{t\mid m\mid n}^{\rm 规范}\mathcal E_m .
$$
右边中本层误差对 $h$ 为零，真因子误差由 $K_{B_n}*h=h$ 恰好抵消，理由与 (362) 相同。不能把 (2330) 的整除反演放在卷积之前。

最后取
$$
 \mathcal Z_{n,u,v}=\mathcal Z^{\rm true}_{n,u_0,v_0}
      +\sum_{\substack{a\mid u,\ b\mid v\\(ab,\Delta)>1}}
                    \sum_{[a,b]\mid m\mid n}^{\rm 规范}\sigma_m(a,b).
                                                                      \tag{2331}
$$
新层两次还原给 (355) 的大域减 $u_0,v_0$ 域的右边，均先乘相应次数。后域全是真值，其 (355) 由开头所列该真域的 GRH 及 TRACEFIT §1.1 得到。固定根分母时所有新层只能增加，真部分的包含按 [FIXEDSPECTRUM §2](FIXEDSPECTRUM.md) 引用的 [POWERCLEAN §2.1](POWERCLEAN.md) 任意添单位根的证明，$\mathbb Q$ 边界亦按 FIXEDSPECTRUM §2 最后一段。因此 §1 的包含成立。

为取所述重数，作以下一次性调整。固定 $a,b$，置 $d_*=\varphi([a,b])$。在 §4 从头把每个 $\lambda_n,D_n$ 除以 $d_*$，对缩放后的密度做完整校正和简单点列构造。因为 $\varphi(a)\varphi(b)/d_*=\varphi((a,b))\ge1$，用到的 $D_n\ge n/(72U^2)$ 在缩放后仍成立，所有余量原样可用。最后放进 (2331) 前把每个点列连重数乘回 $d_*$。两种反演都从 (2331) 还原该层，因为真部分只依赖去 $\Delta$ 后的分母，在这些矩形上差为零。这也检验了 [MULTIPLICITY (869)](MULTIPLICITY.md) 在奇模数各投影阶上的整除要求，按 LAYERS 的循环子群相加即可。没有由此断言真 zeta 的各个反演都非负。

### 4.1 高度

对 $w_T(s)=2T/(T^2+s^2)$，由 TRACEFIT §4 的积分，$\lambda_n$ 部分除以 $d$ 后至多
$$
 \frac{A-A_0}d+\frac{d-d_0}d
          \big(3+\log(2+T)+2048 L/U^5\big)
$$
其中下标 0 对应 $u_0,v_0$。其它新层贡献的绝对值除以 $d$ 后至多
$$
     \big(2\pi\cdot384\tau(n)3L+12\tau(n)/T\big)/\varphi(n)<1 .
$$
因按新重数 $\sum_{a\mid u,b\mid v}\varphi([a,b])\le\sum_{a\mid u,b\mid v}\varphi(a)\varphi(b)=uv$，区间误差用 $\|w_T'\|_1=4/T$。严格号由 §2.2 及 $L\ge2^{1024}$。真部分用第一族 $(n,u_0,v_0)$ 的 GRH 在 [SPLIT (8)](SPLIT.md) 取 $s_0=1/2+T$，至多 $A_0/d+(d_0/d)(6+\log(2+T))$。由 $A/d\le3L+\log15$ 及 $T\le\sqrt n$，总计小于 $5L$。

## 5. 从全部纵坐标到 (2327)

对 [FLATHEIGHT §§2–5](FLATHEIGHT.md) 的任一行 $m,x=m+1,b=\lceil\lg x\rceil$，每个 $d'\mid\operatorname{rad}m$ 取 $m d'$ 的规范模数 $n$，故 $m/2\le n\le m^2$。原 (2314) 仍成立。对 $p\mid30m$ 直接用真式（$p\mid m$ 时右侧为零），其余若 $p^s=1+mj$，就在 $d'\mid j$ 时归一化后的 (2325) 与 $mj$ 域相同，因 $p\nmid mj$。$m d'$ 的多余因子 2 对奇 $p$ 不影响这个判断。此时无需排除 $p\mid j$ 的情形，因为 $p^s=1+mj$ 直接排除了该整除关系。

取 $g(y)=e^{y/2}v_x(y-\log x)$，$v_x$ 见 (2316)。支撑左端正，若用到新层，右端满足
$$
 \log x+2b/3\le(1+2/(3\log2))(L+\log3)+2/3<2L<B_n.
$$
故 (355) 适用。$h(s)=x^{1/2+is}V_x(1/2+is)$。常数项因 $g(0)=0$ 为零，Gamma 项按 TRACEFIT §5.1 为 $-\frac12\int v_x(t)/(1-e^{-t}/x)\,dt=0$，极点项在 $d'$ 求和中消去。得到 (2318)。$T=32k\le32b$ 时，新层所在域满足 $T\le\sqrt n$，§4.1 可把 FLATHEIGHT §3.3 的 $6T d_{md'}\log x$ 改为 $10T d_{md'}\log x$。未动的真域仍用第一族 $(n,u,v)$ 自身的 GRH 和原估计。故 (2319) 的最后比至多 $(10/6)\cdot.026<1$，(2320)–(2321) 完全相同。证明了表上的 (2312)。

对改过的两个窗取 $k=1$。每颗的 $9,25$ 仍是平方，故两阶均整除 $M$。在 (2229) 有 $D>300001$，低位、top 及 $\Gamma$ 的推导仍适用，因为只用各素数上两阶、同一对局部底数及原历史的点态上界。未改的行仍有 P208 的小阶排除。按 [COMPARABLE §§2–3](COMPARABLE.md)，在 $Y\ge2X_1$ 时非负平方价 $\mathcal Q^*_{\rm form}$ 先包住 (2230) 的该面板并集平方。因此它大于 $\exp(V_0^{3000})$。按 (2323) 有 (2296) 的 $\eta=2^{-74}$，所以 (2327) 成立。

## 6. 真函数方程排除此表的具体位置

在任一改过的 $p$ 取域 $K_{\ell,\ell,1}$。据 (2229) 及 (2221)，$\ell\Vert M$，$\ell\mid h_p$，$\ell\nmid\widetilde h_p$，故一次幂的完全分裂位从 0 变成 1。固定此域，若新 Euler 乘积有与真域相同的完整函数方程（含判别式和 Gamma 因子），将两者相除。所得有限 Euler 商 $R$ 必满足 $R(s)=R(1-s)$，而它是若干 $(1-p^{-js})$ 的整数次幂的乘积。由 [LAYERS §1.1](LAYERS.md) 最大 $j$ 处的原始单位根检验，此商只能是 1，与改动的一次系数矛盾。这里对每个局部选择仍有这样的因子形式，因为 (2325) 的非零位置恰是相应群元素阶的倍数，见 JOINTTRACE §4。若只要求改后乘积用其开带内自己的零点，在任一覆盖该变动素数的单项测试上也不能通过 (355)，因为这些零点全部未变。具体可取 $n=2M$ 的规范模数 $M$ 和同样的分母，$\log p<B_M$，在 $\log p$ 周围取不含其它对数的光滑小区间即可。

所以本例止于 §1 所列约束。把测试拉长到任意紧支撑或把纵坐标与 Euler 乘积逐域绑定是实质性新增信息。这里没有得到对真表相应全局误差的上界。

## 7. 重放

本目录运行

~~~sh
set -euo pipefail
python3 -I -B -S code/evenspectrum.py | cmp - code/receipts/evenspectrum.txt
~~~

以有理界核 §§2–5 关键余量。至 500 的规范模数核 1326 个次数差、6044 个矩形、18132 个 Ramanujan 和界。至 600 在含 $4\to1$ 的反演上查 (2330) 的校正顺序，8862 层中 4365 个指定频率复原。另在 46 颗小惰性素数上按 fibrekit 选真阶，把最大素因子在两轴同时删去，测 4968 组幂和分母，1242 组受互素条件保护的全部不动，另有 1551 组的分裂位确实变化。小例只查局部恒等式，未检验巨大尺度上合成点列的每个点。
