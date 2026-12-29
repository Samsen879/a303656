# 按约数调整剩余分裂域的次数分界

**(1612) 用域补记。** 涉及该笔预算时，继承的基本付款和圆分域等调用按 [USEFIELDS](USEFIELDS.md) 的完整清单；下文简表中个别分支的“只用”限该分支自身。逐字 GRH 不变。

## 1. 到原 (12) 的独立输入（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保留 [BARE (1608)–(1609)](BARE.md) 的 $2^{41}<p\le2^{256}$ 有限段 $\mathfrak G$。原 schedule C、[D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)，固定 parity，每颗一次指定目标，新旧同一全体历史。每整数窗 $j\ge256$ 取 $X=2^j,\ V=\log X$（自然对数），只计惰性素数 $X<p\le2X$。记
$$
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad C=M/D,\quad A=M/h,\quad B=M/g,\quad P=AB .
$$
下文 $\ell,t$ 取奇素数，$m,u,v,a,d,e$ 均为正奇数，$P^+(1)=1$。对 $u,v\mid m$ 记
$$
 \mathcal H_j(m;u,v)=
       \sum_{\substack{p:\ m\mid M\\
                9^{M/u}\equiv25^{M/v}\equiv1\bmod p}} X/p ,
       \qquad b=uv\varphi(m).                                        \tag{1698}
$$
由 [SPLITROWS §1](SPLITROWS.md) 对基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98 (Z1)–(Z2) 的使用，这是两族 $(m,u,v)$ 完全分裂的加权差，域次数分别为 $b,2b$。

### 1.1 两类域

$a$ 取 1 或满足 $P^+(a)\Vert a$，较小的素数幂可有重数。置
$$
 \begin{split}
 W(a)&=\exp\!\left(\frac1{10}\sqrt{(\log a)\log(\mathrm e+\log a)}\right),\\
 B_j(a)&=\max\left\{
       \frac{X^{2/3} W(a)}{256 V^2},
       \frac{X^{3/4} W(a)^{3/2}}{2560 V^3\sqrt{\varphi(a)}}
                    \right\}.                                       \tag{1699}
 \end{split}
$$
第一类两轴取相同的分母，第二类不带辅助约数，取有序分母对：
$$
 \begin{split}
 F_j(a)&=\frac1X\sum_{\substack{u>X^{1/6}\\ua\le X}}
                         u\,\mathcal H_j(ua;u,u)
                   =F_j^{\le}(a)+F_j^>(a),\\
 F_j^>(a)&\ \text{仅计}\ u^2\varphi(ua)>B_j(a),
       \qquad F_j^\le(a)\ \text{计其余},                             \tag{1700}\\
 Y_j&=\frac1X\sum_{\substack{20000(uv)^2>X\\[u,v]\le X}}
                        \sqrt{uv}\,\mathcal H_j([u,v];u,v) .           \tag{1701}
 \end{split}
$$
允许一颗对应多次分裂事件。

沿用 [MARGINAL §1](MARGINAL.md) 的 $I$ 和 $J(d)=\sum_{v\mid d}\mu_{\rm ar}(v)(d/v)/I(d/v)$。$I$ 对不同素因子乘 $4/3$（至 31）或 2（更大）。令 $w(e)=\prod_{t\mid e}(I(t)-1)$，$e$ 限平方自由数。对非负函数 $F(a)$ 定义
$$
 \begin{split}
     \mathcal L(F)^2&=\sum_\ell\sum_{P^+(d)<\ell}J(d)I(d)^2
       \left(\sum_{\substack{P^+(e)<\ell\\(e,d)=1}}
                              w(e) F(\ell d e)\right)^2,\\
     \mathcal B(F)&=\tfrac43 F(1)+2\mathcal L(F).
                                                                    \tag{1702}
 \end{split}
$$
$J(d)>0$，故 $\mathcal B$ 保序、次可加，正数倍可提出。固定 $j$ 时对 $F_j$ 的和全为有限和。

### 1.2 定理

开头 GRH 加上下面一个算术不等式即得原 (12)、(N)、LP，再加 A2 和 V 得 [REPORT §3.1](REPORT.md) 的密度结论：
$$
 \boxed{\quad
 \sqrt{\mathfrak G}+
      10\sum_{j\ge256}\frac X{X-1}
            \left(\mathcal B(F_j^>)+1.664 Y_j\right)\le .0921 .
       \quad}                                                      \tag{1703}
$$
便于单项估计的较强条件为
$$
 \boxed{\qquad
  \mathfrak G\le.0081,\qquad
    \varphi(a)F_j^>(a)\le\frac{.0025 W(a)}{V^2},\qquad
    Y_j\le\frac{.006}{V^2}
      \quad(\forall j\ge256,\ \forall a\text{ 如上}).\qquad}          \tag{1704}
$$
两种算术输入都未证明。低次数部分的付款至多 .002143575000001。在 (1704) 下再付 .002006168440001 以内，合计的单次上整为 .004149743440001。这里直接到原 (12)，不经 (1610) 的无穷和。

对所有 (1700) 的剩余项，令 $z=X^{1/6}/(100V^2)$，有
$$
 b>B_j(a)\ge\frac{X^{2/3}W(z)}{256 V^2}
              >1900\frac{X^{2/3}}{2j^4}.
 \qquad
 B_j(1)\ge\frac{X^{3/4}}{2560 V^3}
              >1200000\frac{X^{2/3}}{2j^4}.                         \tag{1705}
$$
$W$ 在 $z$ 处用实变量定义。$Y_j$ 中则 $b>X^{3/4}/(1682 V)$。与 [DEGREECASH (1667)–(1669)](DEGREECASH.md) 比，除次数外，域、权和辅助约数范围都换了。$W(z)$ 比 $V$ 的任意固定幂增长快。证明见 §5。

**GRH 使用。** §3 对 $F_j^\le(a)$ 的每个 $u$ 使用两族 $(ua,u,u)$ 的零点假设。(1612) 的既有付款依 BARE §2.3、[EARLYSQUARE §1](EARLYSQUARE.md)，真指标取两族 $(m_b,Cb,Cb)$、第一族 $([60,m_b],Cb,Cb)$，其中 $b,m_b$ 按 EXACTSIEVE 的 $a,m_a$，此处 $b$ 指辅助除数。$a_{256}$ 取两族 $(C,C,C),(Cb,C,C)$、第一族 $([60,Cb],C,C)$，其中 $b$ 按 PLAINPOWER (1526)。虚质量、高幂及补偿取第一族 $(1,1,1)$。没有为 $F_j^>,Y_j$ 假定额外的零点性质。
## 2. 为什么只需两类域

沿用 [EARLYSQUARE §§2–3](EARLYSQUARE.md) 的首次越线轮 $q_*$、本历史下第 $\ell$ 轮实际新旧并集比例 $\alpha_\ell$、$\nu_\ell^2=\mathbf E\alpha_\ell^2,\ \sum_{\ell<q_*}\nu_\ell^2\le1$。$P_p$ 为真实历史给出低位，只在本轮 $q=P^+(D)$ 取 Haar 时的单颗均值。取 $r=D/q^{v_q(D)}$。

按 [ORDSCALE §2.1](ORDSCALE.md)，仍需支付的零目标和 $10000P^2\le M$ 的非零目标都满足 $C^6>X$。对这些目标用 $f_p=D\,\mathbf1_{\{\text{命中}\}}$ 满足 (1037)。零目标由直线给出，非零目标因
$$
      k=D/(h,g)=P/C^2,\qquad 16k^2\le16 M/(10000 C^4)<D
$$
可在 [UNIFORM (173)](UNIFORM.md) 取 $\Gamma=1$。给定 $j$，用 $R(a)=\sum_{p:a\mid r}1/D$ 计本窗这部分实际目标，仍只用 $q\le q_*$ 的素数。按 (1038) 第一行的证明取前缀 $E_p=r$，用 (1687) 的逐点 $1+I(\ell)\alpha_\ell$，所以均值项的系数 $\kappa_q\le4/3$，误差项 $\kappa_q I(\ell)\le2$。从 (1039) 展开 $I(r_{<\ell})$ 中不除 $d$ 的素数得
$$
     \sum_{\ell d\mid r}\frac{I(r_{<\ell})}D
         = I(d)\sum_{\substack{P^+(e)<\ell\\(e,d)=1}} w(e)R(\ell d e).
$$
因此实际 $\sum_p\kappa_qP_p\le\mathcal B(R)$。逐颗取 $u=C$ 则 $ua\mid M$ 且两幂条件均成立，因 $1/D=2C/(p-1)$ 得 $R(a)\le2X F_j(a)/(X-1)$。

其余只剩 $10000P^2>M$ 的非零目标。由 $M\ge X/2$ 有 $20000P^2>X$ 且 $H^3<M^5$（$H=hg$），可按 (1692) 付 $\kappa_qP_p\le1.664/\sqrt H$。在 (1701) 取 $u=A,\ v=B$，$[u,v]\mid M$，两个幂条件成立，且 $H^{-1/2}=\sqrt{uv}/M$。综上用同一上界为 5 的检验函数，本窗这两类目标的余价至多
$$
  10\frac{X}{X-1}
                   \left(\mathcal B(F_j^\le)+\mathcal B(F_j^>)+1.664Y_j\right).
                                                                        \tag{1706}
$$

## 3. 两种次数分界分别计算

这里证明
$$
      \boxed{\quad
       \varphi(a) F_j^\le(a)\le .0045 W(a)/V^2 .\quad}                  \tag{1707}
$$
令 $J_1(t)=t/\varphi(t)$，与 (1702) 的 $J$ 区分。以下用
$$
    W(a)\le1.41 a^{1/32},\qquad
    \varphi(a)\ge\sqrt a,\qquad
    J_1(u)\le1.296(1+\tfrac12 V)<V\quad (u\le X) .                  \tag{1708}
$$
第一式令 $x=\log a$。当 $x\le64$ 时 $\log(\mathrm e+x)<4.21$，故 $\log W(a)-x/32\le .08\cdot4.21<\log1.41$，用二次式取最大值。$x\ge64$ 时 $\log(\mathrm e+x)/x$ 递减，$4.21/64<100/32^2$，故不需要 1.41。第二式逐奇素数幂比较，第三式用 [SPLITROWS (1631)](SPLITROWS.md) 处 $J_1(u)$ 的正项展开，$\sum_{t\ {\rm odd}}\mu_{\rm ar}(t)^2/(t\varphi(t))<1.296$，及奇数调和和上界 $1+\tfrac12\log u$。具体为先用 $\sum_{t\le u,\ t\ {\rm odd}}1/\varphi(t)$，再对 $J_1(t)/t$ 展开。

在 $a\le X$ 上 (1708) 给 $B_j(a)\le X^{3/4}$。对 $b=u^2\varphi(ua)\le B_j(a)$，**仅对两族 $(ua,u,u)$** 用 GRH 和 [LOGSPLIT (1144)](LOGSPLIT.md) 第二行。因 $\log p>V,\ \log(960b)\le(3/4+10/256)V$，所以
$$
  \mathcal H_j(ua;u,u)\le\frac{.351X}{b V}
               +C_0\sqrt X,\qquad C_0=2.221(3/4+10/256).              \tag{1709}
$$
令 $B_*=B_j(a)$。有 $b\ge u^3\varphi(a)/J_1(u)$。用 SPLITROWS (1631) 在 $X^{1/6}>2^{42}$ 的界，主项对 $\varphi(a)F_j^\le(a)$ 至多
$$
  \frac{.351}{V}\sum_{u>X^{1/6},\ u\ {\rm odd}}\frac{J_1(u)}{u^2}
   \le\frac{.351\cdot.64804}{VX^{1/6}}
   <10^{-10}/V^2.
$$
最后一步 $V X^{-1/6}$ 在此范围递减。

误差项只需控制下式，其中 $u$ 满足 (1700) 的低次数限制。**只用两支中与 $B_*$ 所取一致的一支**：
$$
  \frac{\varphi(a)}{\sqrt X}\sum u
     \le\min\left\{
       .64804 B_* X^{-2/3},
       .47 B_*^{2/3}\varphi(a)^{1/3}X^{-1/2}
                       \right\}.                                    \tag{1710}
$$
第一支用 $u\le B_*J_1(u)/(\varphi(a)u^2)$ 和同一尾和。第二支若非空，置 $T=(B_*/\varphi(a))^{1/3}$，有 $T^3\ge u^3/J_1(u)>\sqrt X/V$，所以 $T>2^{39}$。$u\le9T/8$ 的奇数和至多 $(9T/8+1)^2/4$。余部用 $u\le T^6 J_1(u)^2/u^5$ 及 [DEGREECASH (1674)](DEGREECASH.md) 估计，全部至多
$$
   T^2\left((9/8+2^{-39})^2/4+(.24+20\cdot2^{-19})/(9/8)^4\right)
       < .47 T^2 .
$$
这证明 (1710)。当 $B_*$ 取 (1699) 的第一支或第二支时，将对应的上界乘 $C_0$，再除以 $W(a)/V^2$，分别至多 $.64804 C_0/256$ 和 $.47 C_0/2560^{2/3}$，两者均小于 .00444。加上主项得 (1707)。$a>X$ 时 (1707) 自动成立。
## 4. 允许 $W(a)$ 的加权平方和

本节证明一个只与奇数算术函数有关的界
$$
       \mathcal L(W/\varphi)<2.25,\qquad
       \mathcal B(W/\varphi)<4/3+4.5.                              \tag{1711}
$$
不需要任何关于素数阶的分布假设。对每颗 $\ell$ 可取不同的 $0<s<1/2$ 和 $K$，只要所有 $a$ 均有 $W(a)\le K a^s$。用 $v=t^s$，记
$$
 \begin{split}
 Z_t(s)&=1+\frac{I(t)v}{t-v}-\frac1{t-1},\\
 G_t(s)&=1+\frac{I(t)(t-I(t))v^2}{(t-1)^2}
            +\frac{I(t)v^4}{(t-1)(t-v^2)},\\
 T_\ell(s)&=\frac{\ell^{2s}}{(\ell-1)^2}
              \prod_{3\le t<\ell\ {\rm prime}}Z_t(s)^2G_t(s).        \tag{1712}
 \end{split}
$$
则 (1702) 的第 $\ell$ 项至多 $K^2T_\ell(s)$。在内和先取出
$K (\ell d)^s/((\ell-1)\varphi(d))$，余和乘积中各因子至多 $1+(I(t)-1)t^s/(t-1)\le Z_t(s)$。最后一步等于对 $t^s I(t)$ 在各素数幂上的非负差扩展到全几何级数，见 [MARGINAL §3.3](MARGINAL.md)。直接将 $Z_t(s)$ 展成
$1+(I(t)t^s-1)/(t-1)+I(t)(t^{2s}-t^s)/(t(t-1))+\cdots$ 亦可。再对 $d$ 的全正幂求和，$G_t(s)=1+I(t)^2\sum_{i\ge1} J(t^i)t^{2is}/\varphi(t^i)^2$，用 $J(t)=t/I(t)-1$，更高幂取 $\varphi(t^i)/I(t)$。

### 4.1 首段

取 $m_0=2^{20}$，当 $\ell\le m_0$ 时用 (1708) 的 $s=1/32,\ K=1.41$。对 82024 个奇素数逐个算出
$$
      \sum_{\ell\le m_0}T_\ell(1/32)<2.066 .                          \tag{1713}
$$
[degreeweight.py](code/degreeweight.py) 先用五次连续整数平方根取 $2^{96}t^{1/32}$ 的下整，再加一取得上端点。先累积第 $\ell$ 项，后更新两个乘积。$Z_t,G_t$ 用上端点代入，增量、和均向上舍入至 $2^{-96}$ 的倍数。因两式对 $v$ 递增且首项为正，保持上界。

### 4.2 尾段的斜率

$\ell>m_0$ 时写 $L=\log\ell>13.86,\ s=(\log L)/(10 L)<1/50$。全部 $a$ 有
$$
             W(a)\le\ell^{.0505} a^s .                               \tag{1714}
$$
若 $x=\log a\le L^2$，用 $\log(\mathrm e+L^2)\le2.01\log L$，这是因为 $3/L^2<.01\log L$。对 $\sqrt x$ 最大化
$.1\sqrt{2.01 x\log L}-s x$ 得 $.05025 L$。若 $x\ge L^2$，由 $\log(\mathrm e+x)/x$ 递减和 $\log L>2.01$，有 $\log W(a)\le s x$。

用 $v=t^s$，可逐项取
$$
 \frac{Z_t(s)}{Z_t(0)}\le1+2.7\,\frac{v-1}t,\qquad
 \frac{G_t(s)}{G_t(0)}\le1+2.7\,\frac{v^2-1}t.                       \tag{1715}
$$
两项的系数分别为下列第一数和不超过下列第二数：
$$
 \frac{I(t)}{(1+(I(t)-2)/t)(1-v/t)},\qquad
 \frac{I(t)}{(1-1/t)^2(1-v^2/t)G_t(0)} .
$$
第二数由 $J(t^i)\le\varphi(t^i)/I(t)$ 只用于**差** $G_t(s)-G_t(0)$ 后求几何级数得到。以 $s=1/50$ 比较，$t=3$ 用完整分母。$t\ge5$ 以 $G_t(0)\ge1$，分 $I(t)=4/3,2$，其余分母各因子在对应范围递增，只需分别核 5 和 37。

由 [EARLY (65)](EARLY.md) 扣掉 2 得 $\sum_{3\le t<\ell\ {\rm prime}}(\log t)/t\le L+.61-(\log2)/2\le1.02L$。用 $t^{is}-1\le(\ell^{is}-1)\log t/L$（$i=1,2$）可得
$$
 \log\left(\ell^{.101}T_\ell(s)/T_\ell(0)\right)
 \le .101L+.2\log L+2.7\cdot1.02\left(2(L^{.1}-1)+L^{.2}-1\right)<.4L .
$$
除以 $L$ 后三种非常数项递减，在 13.86 处用 $\log L/L<.19,\ L^{.1}<1.302,\ L^{.2}<1.693$，上界 .396715584416。由 (1714) 得 $K^2T_\ell(s)\le\ell^{.4}T_\ell(0)$。按 MARGINAL §1.2、[EARLY (66)](EARLY.md) 后的奇数 Mertens 积界，$T_\ell(0)\le.235 L^4/\ell^2$。

最后对 $g(y)=(\log y)^3/y^{.6}$ 从 $m_0$ 起分部求和。按 (65)，对 $y\ge m_0$，$\sum_{m_0<t\le y,\ t\ {\rm prime}}(\log t)/t\le\log(y/m_0)+3.11$。$g(y)$ 递减，$g(y)/g(m_0)\le(y/m_0)^{3/13-.6}$，故
$$
  \sum_{\ell>m_0}K^2 T_\ell(s)
    \le .235\frac{14^3}{4096}\left(3.11+\frac1{.6-3/13}\right)<.916 .  \tag{1716}
$$
这里 $m_0^{.6}=4096$。于是 $\mathcal L(W/\varphi)^2<1.41^2\cdot2.066+.916<2.25^2$，给出 (1711)。
## 5. 次数和总价

若 $a\ge z$，(1705) 第一式由 $W$ 递增立得。若 $1\le a<z$，第二支给第一式所需的因子至少为 $\sqrt{z/a}\,W(a)^{3/2}$，因 $\varphi(a)\le a$。这不小于 $W(z)$。事实上 $W(y)/\sqrt y$ 在 $y\ge3$ 递减：令 $x=\log y\ge1,\ L=\log(\mathrm e+x)$，则 $1\le L\le 2x$，且
$$
    \frac{d}{dx}\log W(\exp x)
        =\frac{L+x/(\mathrm e+x)}{20\sqrt{xL}}
        \le\frac{\sqrt{2}+1}{20}<\tfrac12.
$$
而 $W(3)<\sqrt3$，由 (1708) 或直接代入。$a=1$ 因此也成立。

$z$ 随 $j$ 递增，在 256 窗已大于 $2^{42}/(100\cdot(.694\cdot256)^2)>1300000$。故 $\log z>14,\ \log(\mathrm e+\log z)>2.6,\ W(z)>\exp(.6)>1.82$。代 (1705) 两个比值，用 $V<.694j,\ X^{1/12}\ge2^{21}$，得所列两界。因 $\log z=V/6-2\log V-\log 100$，$\log W(z)/\log V\to\infty$。最后对 $Y_j$ 取 $m=[u,v]$，有 $m\ge\sqrt{uv}$。按 (1708)，
$$
      uv\varphi(m)\ge (uv)^{3/2}/V
         >X^{3/4}/(20000^{3/4}V)> X^{3/4}/(1682 V) .
$$

由 (1694) 的 $\sum_{j\ge256}V^{-2}<.008166$ 和 (1706)、(1707)、(1711)，低次数部分可付至多
$$
   10\frac{2^{256}}{2^{256}-1}\cdot .008166\cdot
                .0045\,(4/3+4.5)\le .002143575000001 .              \tag{1717}
$$
若有 (1703)，加上该式严格小于 .0943，照 (1612) 的首次越线论证即得定理。若有 (1704)，则高次数部分至多
$$
   10\frac{2^{256}}{2^{256}-1}\cdot .008166\cdot
       \left(.0025(4/3+4.5)+1.664\cdot.006\right)
         \le .002006168440001 .                                    \tag{1718}
$$
这与 $\sqrt{\mathfrak G}\le .09$ 合用给出 (1703)。以上两式相加，末端只上整一次，用 $10^{-15}$ 单位，得 §1 的总价。

## 6. 这条剩余估计和 GRH 之间的距离

采用 [PAIRPROJECTION §1](PAIRPROJECTION.md) 的两窗改动表及其中所有保留约束，用域如该文 §1、[FIRSTCAP §4](FIRSTCAP.md)。只计改动的惰性素数为新面板。各自改后共同指标 $C$ 满足 $C^6>X$，所有目标取零。用改动后的幂判定 (1698)，按 (1501)–(1503)，两族 $(ua,u,u)$ 的 (1144) 数值估计仍然成立，故本篇的 (1707) 及 (1717) 仍然成立。其 (12) 必有首次越线轮。此轮的检验函数给内积至少 $1/5$，但 (1706)、(1717) 和 (1703) 即使不用有限段也只容许小于 .0943，矛盾。也就是说，现有分裂区间、次数与混合高度等保留条件不能保证 (1703) 的**高次数和**，不是因为有限段数值还没测完。没有证明对真正的两个固定底数 GRH 在逻辑上不蕴涵 (1703)。

## 7. 复核

~~~sh
set -euo pipefail
python3 -I -B -S code/degreeweight.py | cmp - code/receipts/degreeweight.txt
~~~

[程序](code/degreeweight.py) 中常数逐项取有理上界，$\log$ 用 [moments.py](code/moments.py) 中归约到 $[1,2]$ 后的 32 项奇次级数加几何尾，正实指数用同处正项级数和余项。整数根步骤如 §4.1。$T_\ell(1/32)$ 首段和的上端为 2.065102679078，(1716) 的上端 .915989762370。程序另核局部因子、两种次数分界、最终两笔常数。

在 $10^7<p\le10500000$ 的 15546 颗上，用 $j=23$ 的支撑测试，不在这段引用 (1709)。直接对 $M$ 的所有除数测试幂，与从 fibrekit 两阶计算的分母集合相同。$10000P^2>M$ 的 1119 颗全部被 (1701) 的 2421 个正项覆盖。$C^6>X$ 的 20 颗，其全部 94 个需要的 $(p,a)$ 均在 (1700) 找到。为使两栏都非空，**仅在点数测试**把次数分界换为 $X^{2/3}$，两侧分别 37、155 项，150 个不同 $a$。对完整 $F_j$，直接以 $M/u$ 的共同前段按有序对算 $\mathcal L^2$，与 (1702) 从 426 个约数项、149 个 $(\ell,d)$ 处合计的有理数完全相同。这里用的是每个分母 $u$ 之后的整个 $M/u$，因 (1700) 定义没有排除最大素因子。

## 8. 两类正权在 16 个早窗的价格（P-GRH-84 续，FINITE COMPUTATION）

用第 23 到第 38 窗的实表，第 23 窗只取 $p>10^7$。各窗用实际的 (1699) 也全在高次数侧。确实 $b\ge u^{5/2}>X^{5/12}$，而按 (1708)，两支上限分别为 $1.41 X^{2/3+1/32}/(256 V^2)$ 和 $2X^{3/4}/(2560 V^3)$，程序逐窗以 32 次和 3 次幂核两者均小于 $X^{5/12}$。这里仅用了 (1708) 中关于 $W$ 和 $\varphi$ 的两式，证明对全部正奇数有效。

在 10575634156 颗中，683352 颗满足 $C^6>X$。第一类的 $(p,u)$ 共 728488 项，在 (1702) 累积 8541008 个 $(p,u,\ell,d)$ 贡献，按窗共 3997551 个非空 $(\ell,d)$ 格。第二类由 [DUALSPLIT §5.1](DUALSPLIT.md) 读出 37277236 项。这里 $\mathcal B$ 用全 $F_j$，末列是 (1703) 的本窗加项。每项向上取整至 $10^{-12}$。

|$j$|$F_j(1)$|$\mathcal L$|$\mathcal B$|$Y_j$|本窗|
|---:|---:|---:|---:|---:|---:|
|23|.000726707007|.001580421147|.004129784969|.030172347637|.543365779138|
|24|.000811822278|.001887219051|.004856867804|.032348793363|.586852634563|
|36|.000139209316|.000344717723|.000875047866|.005704852931|.103679231430|
|37|.000120877024|.000309064129|.000779297623|.004851169399|.088516435006|
|38|.000105451408|.000281645099|.000703892074|.004186278766|.076698599394|

[完整区间](code/receipts/degreeaudit.txt) 最后四个整数为 $V^2 F_j(1)/.0025$ 和 $V^2Y_j/.006$ 的双端，仍放大 $10^{12}$。第 38 窗分别向上到 29.264 和 484.056。早窗里第二类价格较高，不能据此对 $j\ge256$ 下结论。

**算法。** 对第一类的每项取 $s=M/u$，对每个 $\ell\mid s$，令 $A=s_{<\ell}$ 为所有更小素数的全部幂的乘积。按 (1702) 对与 $d$ 互素的 $e$ 完全展开后再合回，每个 $d\mid A$ 给格内贡献 $I(A)u/p$（已含 $I(d)$）。给 $X/p$ 取 $2^{-32}$ 的下端和加一单位的上端，$I(A)$ 乘 59049、$J(d)$ 乘 $2^{32}$ 后为整数。故平方和分母为 $59049^2 X^2 2^{96}$。$s<2^{32}$，对每个因子用试除，记录 $d$ 和 $J(d)$ 时检查 2048 项容量和整数除法。格内用 128 位并查累加，平方用 GMP。一次量至多 728488 项，各项小于 $2^{32+38}$。样本另按共同 $\ell$ 上的 $I([A,A'])(A,A')$ 将全部有序对加回，与收据两个分子逐一比较。全表逐窗比对 DUALSPLIT 的两档之和以及 EARLYSQUARE 的人数。

~~~sh
set -euo pipefail
for g in 0_1_10500000 0_32_0 32_256_0; do
  IFS=_ read -r a b limit <<< "$g"
  bash code/degreeprofile.sh "$a" "$b" "$limit"
  cmp ".work/degreeprofile_$g.txt" "code/receipts/degreeprofile_$g.txt"
done
python3 -I -B -S code/degreeaudit.py | cmp - code/receipts/degreeaudit.txt
~~~

复用 [BRIDGE](BRIDGE.md) 的前 256 块。三个作业的 wall 秒为 2.253、124.196、935.269，CPU 秒为 .653、33.001、242.589，最大 329844 KiB。复核 7.191 wall 秒。
