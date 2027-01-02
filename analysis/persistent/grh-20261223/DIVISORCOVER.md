# 按随机约数的覆盖概率支付不同真阶

## 1. 不限制 $M$ 的一条高度界（P-GRH-110、126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

原 (12)、原 schedule C、固定 parity、预先选定的逐颗目标，同一份新旧全部历史如 [REPORT §§2–4](REPORT.md)。沿用 [HEIGHTFOUR §2](HEIGHTFOUR.md)、[POWERBOXES §1](POWERBOXES.md) 和 [USEFIELDS](USEFIELDS.md) 的逐项用域说明。本篇另外只在 §2 用第一族 $(1,1,1)$，即 $\zeta_{\mathbb Q}$ 的 RH，通过 [DYADIC (121)](DYADIC.md) 和 [ROUGHORDER (3047)–(3048)](ROUGHORDER.md)。下面的概率只分配约数，**没有**给真素数假设随机模型。

令 $p>2^{256}$ 为真惰性素数，$D=[h,g],\ t=\ln D,\ L=\ln t$，写
$$
          d=\ln D_{>t},\qquad D_{>t}=\prod_{\ell>t}\ell^{v_\ell(D)} .
$$
以下范围的两种类型均可从 (3015) 删除，右侧仍为 $.101430127144$，且可与 (3164) 叠用，
$$
 \boxed{\qquad
    L\ge48,\quad d\le t/5,\quad
    \ln\ln p\ge \frac d2+
           \left(1.388+\frac{5}{L}+1.5\frac d t\right)\frac tL .
              \qquad}                                                \tag{3165}
$$
当 $q=P^+(D)\le\ln D$ 时，$d=0$。此处将 [SMOOTHHEIGHT (3023)](SMOOTHHEIGHT.md) 的主系数 $\tfrac32\ln(1+2^{2/3})>1.42$ 改为 $1.388$，起点从 $L=512$ 提前到 48，并允许 $q$ 很大而 $d$ 受限。若 $d$ 只略大于零，并不把整个 $D$ 当作只有粗部分。没有对 $M$ 中不属于 $D$ 的素因子作限制。这里仍留下大量 $\ln p$ 与 $\ln D$ 可比的标签，尤其不是单独由 GRH 证明了 (12)。

核心为 §3 的同一阶多重覆盖。对于一个以 $T$ 为上界的阶对数区间，写
$$
 T=\lceil t\rceil,\quad H=\ln T,\qquad
 j=\lceil\ln D_{>T}\rceil,\quad 0\le j\le T/5+1 .
$$
固定 $T,j$ 且 $H\ge48$，每个 $D$ 只计实际属于它的素数，子表任取，
$$
 A_D=\sum_{p:D_p=D}\frac{\ln p}D,\qquad
 \boxed{\quad
 \sum_D I(D) A_D\le
 \exp\!\left(\frac j2+
          \left(1.388+\frac{4.8}{H}+1.5\frac jT\right)\frac{T}{H}\right).
        \quad}                                                       \tag{3166}
$$
这里 $D$ 只须为奇数，$T-1<\ln D\le T,\ D_{>T}\le e^j$。$j$ 也可以是满足范围的任意整数上限。**在 (3166) 内不需要 (3165) 的 $\ln\ln p$ 下限。**

## 2. 有限乘积与每个公共约数的估计

### 2.1 素数界与光滑整数的总权

本节取 $H\ge48$，$N$ 表示不超过 $T$ 的奇素数个数。第一族 $(1,1,1)$ 的 (3047) 与 (3048) 倒数第二项给
$$
 \begin{split}
 N&\le(1+1.5/H)T/H,\\
 \sum_{3\le\ell\le T}\ln(H/\ln\ell)&\le 2.2 T/H^2 .
 \end{split}                                                        \tag{3167}
$$
后者只要 $H^2e^{-H/2}\ln H+2/(1-4/H)\le2.2$，从 48 递减。另有 $N\ge T/H+\sqrt T$。为此在 $x=T,T/2,T/4$ 用第一族 $(1,1,1)$ 的 (121)，
$$
  |\theta(x)/x-1|\le .45x^{-1/4}+\frac{(\ln x)^2}{\sqrt x\ln2}
                             \le .05/H .
$$
最后一式用 $x\ge T/4$，在 $H=48$ 乘 $H$ 核对。再在 $T/4<\ell\le T/2$ 用 $1/\ln\ell\ge1/H+\ln2/H^2$，其余取 $1/H$，得
$$
 \pi(T)\ \ge\ \theta(T)/H+
   (\theta(T/2)-\theta(T/4))\ln2/H^2
              \ge T/H+.1T/H^2\ge T/H+1+\sqrt T .
$$

下文只对奇素数建乘积。用 $\widehat I(v)=2^{\omega(v)}\ge I(v)$，
$$
 u=\ln(1+\sqrt2),\quad \delta=u/H,\quad
 Z=\prod_{3\le\ell\le T}\left(1+\frac2{\ell^\delta-1}\right),
 \qquad \ln Z\le (u+3.53/H)T/H .                                    \tag{3168}
$$
因为 $\ln(1+2/(e^x-1))$ 在 $u$ 处等于 $u$，导数为 $-1/\sinh x\ge-1/x$，每一项至多 $u+\ln(H/\ln\ell)$，而 $1.5u+2.2<3.53$。由此 $v\le e^T,\ P^+(v)\le T$ 的所有奇数（含 1）上 $\sum\widehat I(v)\le Ze^{\delta T}<e^{1.84T/H}$。这里 $H=48$ 也满足上界。

### 2.2 任意一个约数

令
$$
   a=\frac13-\frac{1}{H}-\frac{4j}{3T},\qquad
   a_+=\frac13-\frac{.75}{H}-\frac{4j}{3T},
         \qquad a>.04 .
$$
给定任意正奇数 $m$，只计 $m\mid D,\ D/m\le\exp(j+a_+T)$。则
$$
                        \sum_D A_D^2<36 .                            \tag{3169}
$$
确实，非空时 $m>\exp(T-1-j-a_+T)$。写 $D=w v,\ w=D_{>T}$。不同 $D$ 不超过 $\exp(j+1.84T/H)$ 个。用基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 [P-NTAIL-50，BOX §2.1 (B4)](../n-tail-20261213/BOX.md)，取公共整除数 $m$，方向模数 1。总类数至多 $\exp(j+1.84T/H+2j+2a_+T)$。平方根向上取整为 $Z_0$，则 $1200(42 Z_0)^2\le m$，因为
$$
     T-1-4j-3a_+T-1.84T/H=.41T/H-1>\ln(4\cdot1200\cdot42^2).
$$
所以如 (3160) 得 (3169)。一个 $D$ 可能属于很多 $m$，下面不逐个 $m$ 相加其一次费用。

## 3. 给阶可选的所有公共约数分配概率

### 3.1 分开可能妨碍集中的坐标

写 $v=bf$，其中 $b$ 收入所有 $e\ln\ell\ge\sqrt T$ 的精确素数幂 $\ell^e\Vert v$，其余归入 $f$。本篇的 $b$ 表示这些幂的乘积。至多有 $\sqrt T$ 个这样的素数，每个素数和指数都不超过 $T$。因此
$$
       \#\{b\}\le e^{3H\sqrt T},\qquad \widehat I(b)\le e^{\sqrt T}.
$$
固定 $b$，令 $\mathcal S$ 为不超过 $T$ 且不整除 $2b$ 的素数。由 (3167) 有 $\#\mathcal S\ge T/H$。写 $V=\ln f$。在 $V\le T/2$ 时，直接用 $A_D\le\ln9$ 和 (3168) 将导致 $w$ 的总量为 $e^j$ 的损失，因此仍要用 (3169)。取 $m=bf$，给每个 $f$ 分一次组，对 $w$ 用 Cauchy 与 $\widehat I(w)^2\le\tau_4(w)$，再用 (3168)。得到
$$
 \sum_{\substack{D:\ b\ {\rm 固定}\\V\le T/2}} I(D) A_D
 \le 6\widehat I(b)\,e^{j/2}(1+j)^{3/2}\,Z e^{\delta T/2}.           \tag{3170}
$$

### 3.2 在每个素数处把一个指数分成两个

下设 $V>T/2$。给 $\ell\in\mathcal S$，记 $c_0=1,\ c_i=2\ (i>0)$，$Z_\ell=1+2/(\ell^\delta-1)$，给实参数 $\delta\le\sigma\le\delta+4$。写
$$
 \pi_\ell(i)=c_i\ell^{-\delta i}/Z_\ell,\qquad \pi_\ell(-1)=0,\qquad
 z_\ell=\ell^{-\sigma},\qquad
 P_\ell(i)=\frac{\pi_\ell(i)-z_\ell\pi_\ell(i-1)}{1-z_\ell}\quad(i\ge0).
                                                                     \tag{3171}
$$
$P_\ell$ 非负且总和 1。独立取 $K_\ell$ 分布为 $P_\ell$，$R_\ell$ 分布为 $(1-z_\ell)z_\ell^i$，其和的分布由望远镜相消恰为 $\pi_\ell$。各素数也独立。记
$$
        m=b\prod_{\ell\in\mathcal S}\ell^{K_\ell},\qquad
        \mathcal R=\sum_{\ell\in\mathcal S}R_\ell\ln\ell .
$$
为了估算这个 $m$ 的覆盖概率，临时给定**全部** $K_\ell+R_\ell=e_\ell=v_\ell(f)$，包括零指数。此条件下各 $R_\ell$ 仍相互独立，且
$$
 \Pr(R_\ell\ge r\mid e_\ell)=
      (c_{e_\ell-r}/c_{e_\ell})\ell^{-(\sigma-\delta)r}
                    \qquad(1\le r\le e_\ell).                       \tag{3172}
$$
这是将 (3171) 对 $0\le K_\ell\le e_\ell-r$ 相加并除以 $\pi_\ell(e_\ell)$。

当 $\sigma=\delta$，条件均值 $\mathbb E(\mathcal R\mid f)$ 至少 $V/2$；当 $\sigma=\delta+4$ 则不超过 $\sum_{n\ge3}\ln n/(n^4-1)<1$（用 $2/n^3$）。对 $\sigma$ 的导数绝对值至多
$$
  \sum_{\ell\in\mathcal S}(\ln\ell)^2\, e_\ell(e_\ell+1)/2
       \le\sum_{\ell\in\mathcal S}(e_\ell\ln\ell)^2\le T^{3/2}.
$$
条件方差也至多这个末端，因为各项独立且有界。由连续性，某个 $\sigma$ 使均值恰为 $(a+a_+)V/2$。换到下方的 $\delta+i/T^2,\ 0\le i\le4T^2$，均值移动至多 $T^{-1/2}\le V/(16H)$。因此在**这一个格点**有
$$
   \Pr(aV\le \mathcal R\le a_+V\mid f)\ge
                   1-1024 H^2/\sqrt T\ge1/2 .                       \tag{3173}
$$
这是 Chebyshev 不等式，因为新均值到端点的距离至少 $V/(16H)$。对不同 $D$ 可以选不同格点，§3.4 要付格点总数。

### 3.3 从条件分布回到抽取 $m$ 的原分布

现在只按 $P_\ell$ 抽 $K_\ell$。记
$$
 G_D(\sigma)=\Pr\{m\mid bf,\ \ln(bf/m)\le a_+ V\},\qquad
 E(x)=(1+x)\ln(1+x)-x\ln x,\quad E(0)=0 .
$$
事件内 $m\mid D,\ D/m\le e^{j+a_+T}$。固定 $K_\ell\le e_\ell$ 后令 $r_\ell=e_\ell-K_\ell$。从条件概率恢复原概率，要乘
$$
     \prod_{\ell\in\mathcal S}
       \frac{\pi_\ell(e_\ell)}{(1-z_\ell)z_\ell^{r_\ell}}
     =\frac{\widehat I(f)e^{-\delta V}}{\prod_{\ell\in\mathcal S}Z_\ell}
         \left(\prod_{\ell\in\mathcal S}(1-z_\ell)^{-1}\right)
                  \exp\!\left(\sigma\sum r_\ell\ln\ell\right).
$$
这里一个 $K$ 向量恰好对应一个 $r$ 向量。只取 (3173) 内的 $r$，用 $\#\mathcal S\ge T/H$、$\ell\le T$，并在 $x>0$ 上对 $-\ln(1-e^{-x})+aVx/T$ 取最小值 $E(aV/T)$（代 $x=\sigma H$），得
$$
 \begin{split}
 G_D(\sigma)&\ge \frac{\widehat I(f)e^{-\delta V}}{2Z}
                     \exp\!\left(\frac TH E(aV/T)\right)\\
   &\ge\frac{\widehat I(f)e^{-\delta V}}{2Z}
                     \exp\!\left(3a E(1/3)\frac VH\right).
 \end{split}                                                         \tag{3174}
$$
末步在 $[0,1/3]$ 用 $E$ 的凹性。因而可以把覆盖概率的倒数放到第二个 Cauchy 因子内。

### 3.4 多重覆盖不重复付费

仍固定 $b$，把每个 $V>T/2$ 的 $D$ 分给 (3173) 的一个格点。固定格点，先对 (3169) 取 $m$ 的期望，有 $\sum_D G_D A_D^2\le36$。由 (3174)
$$
 \begin{split}
 \sum_D\frac{I(D)^2}{G_D}
 &\le 2 Z\widehat I(b)^2
    \sum_{w\le e^j}\widehat I(w)^2
    \sum_f \widehat I(f)e^{\delta V-3aE(1/3)V/H}\\
 &\le 2 Z^2\widehat I(b)^2e^j(1+j)^3
                   \exp\!\left((2u-3aE(1/3))T/H\right).             \tag{3175}
 \end{split}
$$
内和中的 $f$ 满足 $V\le T$。先提出 $\widehat I(f)e^{-\delta V}$ 用 (3168) 求和，其余指数系数为正。两个界相乘开根。由于 $u-3aE(1/3)/2\ge u/2$，同一上界也覆盖 (3170)，后者单独计一次。故 (3166) 左边至多
$$
 6\sqrt2\,(4T^2+2)e^{(3H+1)\sqrt T}(1+j)^{3/2}\,
 Z\exp\!\left(j/2+(u-3aE(1/3)/2)T/H\right).
$$
根号、格点数、指数大坐标和三份调和和组成的前因子（到 $Z$ 之前）对数至多 $.01T/H^2$，只需 $(4H+10)+(3H+1)\sqrt T\le .01T/H^2$。由
$$
 2u-E(1/3)/2<1.388,\quad E(1/3)<.75,\quad
 3.53+.01+1.5\cdot .75<4.8
$$
代入 $a$ 得 (3166)。此处随机化涉及**共同约数**，不涉及目标、真素数取值或历史。

## 4. 放入 (3015)

按实际 $\ln D_{>T}$ 取 $j$，于是 $j\le d+1$。令 $S$ 为 (3165) 的 $\ln\ln p$ 下限。由 $T-1<t\le T,\ L\le H$，
$$
 S\ge j/2+(1.388+5/H+1.5j/T)T/H-1 .                                 \tag{3176}
$$
此处至多损失 $1/2+(1.388+1.5)/H+5/H^2<1$。零型用 $K\le I(D)$，将每颗的 $5K/D$ 乘上至少是 1 的 $(\ln p)e^{-S}$，按同一 $T,j$ 的下界 (3176) 与 (3166)，总价至多 $5e\exp(-.2T/H^2)$。

非零型按 [OMEGAC §3 (3060) 后](OMEGAC.md) 的逐阶对数估计，以 (3176) 替换 $\ln\ln p$。因为 $\max(h,g)\ge\sqrt D$ 且 $K\tau(D^2)\le\tau_6(D)$，只须估
$$
 34\exp\!\left(-(T-1)/6+1-j/2-1.388 T/H\right)\sum_D \tau_6(D).
$$
对 $w=D_{>T}$ 用六因子计数 $\le e^j(1+j)^5$，对 $v=D/w$ 用 (3028) 的直接乘积，指数 $\ln7/H$。因 $x\mapsto-\ln(1-e^{-x})$ 的导数至少为 $-1/x$，由 (3167) 有
$$
 \ln\sum_{\substack{v\le e^T,\ v\ {\rm 奇}\\P^+(v)\le T}}\tau_6(v)
 \le\frac TH\left(\ln7+6(1+1.5/H)\ln(7/6)+13.2/H\right)
 \le3.2 T/H .
$$
所以本组的非零型总价至多 $e^{-.02T}$，只用 $j\le T/5+1$ 与 $H\ge48$。

每个整数 $T$ 至多有 $T$ 个 $j$。两种价格之和小于 $T^{-4}$，因为 $.2T/H^2>4H+4$、$.02T>4H+4$。因此 $T\ge e^{48}$ 的合计至多 $2^{-60}$。与 [POWERBOXES (3164)](POWERBOXES.md) 相加，
$$
 6\cdot 2^{-44}+2^{-55}+2^{-79}+2^{-48}+2^{-54}+2^{-60}
                        <.000000000000650 .                         \tag{3177}
$$
仍用 (2998) 同一套严格比较的取整余量。这些价直接覆盖 (3014) 的 $H_p$，所以允许从 (3015) 移走整颗。

## 5. 复核与边界

查过基线 BOX 与本目录 TWOMARKS、SMOOTHHEIGHT、POWERBOXES。这里用的是 (3171) 的两个独立变量及其条件化，未引用外部概率不等式的常数。方差尾界来自在离均值至少 $x$ 的集合上平方偏差至少为 $x^2$。

~~~sh
python3 -I -B -S code/divisorcover.py | cmp - code/receipts/divisorcover.txt
~~~

[收据](code/receipts/divisorcover.txt) 验证从 $H=48$ 起的常数，所有乘负指数的多项式误差只用递减性。取有理 $x=\ell^{-\delta}$、$z\le x$ 的局部模型验 525 次 (3172)，包括 $x=z$；对 240 个乘积分布的 4500 个向量逐项以有理数比较还原前后概率。在 $p\le2^{16}$ 的 3283 个真惰性素数上，对 3250 个不同阶按 $m\mid D,\ (D/m)^3\le D$ 的 8111 个包含关系，比较先固定 $m$ 的均方再按 $1/m$ 的归一化概率平均，与直接按每个 $D$ 的覆盖概率加权。两者相等。这些小表只验代数与求和次序，未把其数值当作无穷上界。
