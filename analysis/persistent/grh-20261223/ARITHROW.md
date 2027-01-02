# 在 (542) 的每一行保留共同约数及素数限制

## 1. 可在原价内增加的删除（P-GRH-126 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [TWOINDICES §§1–2 (541)–(545)](TWOINDICES.md) 的全部假设和符号。原 schedule C、原 (12) 新旧全体的同一历史，固定 parity，每颗一次固定目标，$j\ge2048,\ X=2^j<p\le 2X$。当 $W$ 指 (544) 的指标分裂权时，只在 (545) 用开头两族 $(m,u,v)$、$m=[u,v],\ u\mid a_1,v\mid a_2$ 的假设；下面的行和本身不需要零点假设。允许 (550) 原样同时使用，它另用两族 $(b,u,v)$。与 [LAYERSHAPE (598)](LAYERSHAPE.md) 同时使用时另取该文列出的 $(b,u,v)$ 两族和第一族 $(1,1,1)$。

固定本行的 $p$，$D=Qr,\ Q=q^a$，记 $S_p(d)$ 为 [AXISCUT (607)](AXISCUT.md)，$B_i=B_{ip}$ 为 (541)。对零型取 $F_0(d)=1$。对非零型可以取
$$
 b=\min\{b_p,R/n\},\qquad
 F_1(d)=\min\{B_1,\ b S_p(d),\ (n,d)b^2,\ v_p(d)+b^2/d\},
                 \qquad d\mid r .                                 \tag{615}
$$
$b_p,v_p(d)$ 见 [BLEND (334)](BLEND.md)。$R$ 可取逐颗上界。若某项不取，保留 $B_1$ 即可。Haar 条件二阶矩 $W_p(d)$ 不超过实际类型的 $F_i(d)$。第 2 项及末项见 (611)、(613)，其中完整均值上界可以取小到 $b$，方差上界仍按原 $v_p$。第 3 项由 (541) 后给定两轴余类的计数证明，以真实命中数不超过 $nb$ 代替 $R$。

选任意奇数平方自由 $1\le z<X$，允许每个 $p,i$ 各自选择。例如 $z=15015$。定义
$$
 \begin{split}
 H(b')&=\#\{t\ge1:t\ {\rm odd},\ X/2\le b't<X,\ (2b't+1,z)=1\},\\
 N_s&=\sum_{a'\mid r/s}\mu(a') H(Qsa'),\\
 \mathcal A_{ip}(z)&=\frac QX\sum_{s\mid r}N_s
                     \max_{d\mid s}\frac{d F_i(d)}{I(d)},\\
 \rho_p&=\frac{4D}{\varphi(D)(1+\log C)},\\
 \boxed{\mathcal B_{ip}}&=\boxed{\min\{\mathcal A_{ip}(z),
          \rho_p B_i T_I(r),\ B_i T_I(r)\}} .
 \end{split}                                                       \tag{616}
$$
$C=M/D$ 为正奇整数。可将 $\log C$ 向下取为 $.69\lfloor\lg C\rfloor$，只使该支变大。若保留真对数，证明只需任何外向有理上界，不必判别对数相等。

**结论**。在 (542) 及 (544) 的左侧，把 $T_I(r) B_{ip}$ 一起换成 $\mathcal B_{ip}$，有多个类型时对值取最大。两条均可原价使用，(543) 及 (606) 仍有效。特别地，自动合格条件扩至
$$
 \boxed{\qquad a^2\kappa_q I(r)^2 C^2\mathcal B_{ip}
                     \le Q W / j^8 .\qquad}                       \tag{617}
$$
任意多个条件同时成立时只对已选的那个实际类型收取一次。同一 (542) 额度下保留一般的逐窗检验时，仍须对**合并**的选择验算。

## 2. 未知另一端的行和

固定一窗、$q,a$ 及面板，设 $\mathcal P$ 为选出的实际类型所在各颗。用 D-CRIT (4) 后在同轮共同低位 $d=(r,r')$ 上作 Haar 条件化，Cauchy 给每对上界
$$
 \kappa_q\frac{d}{I(d)}\sqrt{Z_p(d) Z_{p'}(d)},\qquad
 Z_p(d)=I(r)^2 F_{i_p}(d)/D^2 .
$$
先用 $2\sqrt{uv}\le u+v$，再利用两端互换对称性，包括自项，总和至多
$$
 \sum_{p\in\mathcal P}
 \frac{\kappa_q I(r)^2}{D^2}
 \sum_{p'\in\mathcal P}\frac{d F_{i_p}(d)}{I(d)} .                 \tag{618}
$$
以下各上界只作用于**同一个内层和**，所以可逐颗自由取小。

* 对每个 $p'$，令 $m'=M'/Q$，$M'=(p'-1)/2$，则 $r'\mid m'$。素数 $p'>z$，故通过 $H$ 中的限制。把 $m'$ 按 $s=(m',r)$ 分组，有 $d\mid s$，每个 $m'$ 至多一颗。反演给这一组至多 $N_s$ 个位置，所有 $N_s$ 均非负。因此内和至多 $X\mathcal A_{i_p p}(z)/Q$。这里没有将 $d$ 当成 $s$。若 $F_i$ 下降得快，最大值可以在真约数处取到。
* 对 $\mathcal A$ 本身，以 $F_i\le B_i$、$s/I(s)=\sum_{e\mid s}J_I(e)$ 递增，得
$$
  \mathcal A_{ip}(z)\le B_i\sum_{e\mid r}J_I(e)\frac{Q H(Qe)}X
      \le B_i\min\left\{T_I(r),\frac{T_I(r)}4+\frac{1}{C I(r)}\right\}.  \tag{619}
$$
  第二步分别用 $H(Qe)\le X/(Qe)$ 和 $H(Qe)\le X/(4Qe)+1$，及 $D/X\le1/C$。每个 $d\mid r$ 的倍数同样不超过 $X/(Qd)$，另有 $\mathcal A_{ip}(z)\le\sum_{d\mid r}F_i(d)/I(d)$，由最大值换成和即可。
* 对 (618) 的内和，按 $B_i$、$\sum_{e\mid d} J_I(e)$ 放大。因 $e\mid d$ 时 $Qe\mid M'$，按 [PRICE (43)](PRICE.md) 取 $a=Qe,\ t=X/(Qe)\ge C$，这是**实际素数**的计数。$Qe/\varphi(Qe)\le D/\varphi(D)$，故内和至多 $(X/Q)\rho_p B_i T_I(r)$。本步不能直接给包括合数的 $H$ 同样的估计。

代入 (618)，再对 $a$ 和窗号使用 (543) 即得增强的 (542)。在 (617) 下，如 (545) 后用 $M\ge X/2$，合计至多 $.8j^{-6}$。用 (550) 的一组、(598) 的一组时均不比旧价大。此处只移出合格标签，未对其余部分设零。

## 3. 大共同指标时的统一改进

对奇 $1\le D<X$，有
$$
            \frac D{\varphi(D)}\le\log j+7/4.                    \tag{620}
$$
这是本题所用常数的初等核对。先查基线及 PRICE、DYADIC 中已登记的素数估计，没有用未核实的外部 Mertens 公式。令 $J=D/\varphi(D)$。所有素因子均整除 $D$ 的正整数 $m$（含 1）按 $1/m$ 赋质量，几何级数及其导数给总质量 $J$ 和对数矩
$$
 \sum_m\frac{\log m}m=J S,\qquad
                S=\sum_{\ell\mid D,\ \ell\ {\rm prime}}
                             \frac{\log\ell}{\ell-1}.
$$
因 $\sum_{1\le m\le y,\ m\ {\rm odd}}1/m\le1+\frac12\log y$（每个 $m\ge3$ 用区间 $[m-2,m]$ 的积分），$JS\ge\int_0^{2(J-1)} (J-1-t/2)\,dt=(J-1)^2$，所以 $J\le S+2$。

对每颗 $\ell\mid D$，写 $1/(\ell-1)=1/\ell+1/(\ell(\ell-1))$。第一项把 $j/\ell$ 向下取整，损失合计至多 $(\log D)/j<.70$。保留下来的部分乘 $j$，至多 $\log(j!)$ 减去全部 2 因子的贡献。由 $\log(j!)\le j\log j-j+1+\log j$、$(1+\log j)/j<.005$，以及
$$
 \frac{\log2}j\sum_{h=1}^7\lfloor j/2^h\rfloor
   \ge .69(127/128-7/2048)>.681 ,
$$
第一项合计至多 $\log j-1+.005+.70-.681$。第二项用 $f(u)=\log u/(u(u-1))$ 在 $u\ge3$ 递减，得
$$
   \sum_{\ell\mid D,\ \ell\ {\rm prime}} f(\ell)
     \le f(3)+\tfrac12\int_3^\infty f(u)du
     \le \frac{1.1}6+\frac{1+1.1}4<.709 .
$$
此处用了 $u/(u-1)\le3/2$。两者之和小于 $\log j-1/4$，即得 (620)。

若 $C\ge X^{.2}$，则
$$
 \mathcal B_{ip}\le
    \frac{4(\log j+7/4)}{1+.138j}\,T_I(r) B_i .                    \tag{621}
$$
因 $1/j+.138<.138(\log j+7/4)$，右边系数随 $j$ 递减。以 $\log2<.694$ 向上取整给表中系数。最后一列指 (544) 下面的 $R$ 门槛在该条件下可再乘的因子，每行验证第 2 列乘最后一列平方小于 1。若另用更紧的 $\mathcal B$ 改进则取合格条件之并，不重复相乘。

|$j$ 下端|系数上界|允许的乘数|
|---:|---:|---:|
|2048|.132344231|2.74|
|4096|.071191422|3.74|
|65536|.005684487|13.26|
|$2^{32}$|.000000162|2484|

这只是对数增益。对 (548) 的 $b=1$ 有 $C=1$，没有从本表得到指数上的改进。即使对 $C$ 为大素数的一支，也没有排除 $QW/(j^8 C^2)$ 比 $\mathcal B$ 小一个幂次的情况。

## 4. 核验

~~~sh
python3 -I -B -S code/arithrow.py | cmp - code/receipts/arithrow.txt
~~~

按 $t\mid z$ 作容斥。当 $(t,b')=1$ 时计 $2b' n\equiv -1\bmod t$ 的唯一奇剩余类模 $2t$，否则为 0。按 (616) 求 $N_s$，并以 2480 组小参数直接枚举；在 $9\le j\le14$ 逐窗、按真实 $Q$ 合并，核 5102 个有序项，非零型只用 $B_i=\Gamma_p^2,F_1(d)=\min\{\Gamma_p^2,\Gamma_p S_p(d)\}$，小 $D$ 改取 $D/H$。就前缀而言，以 $j=39$、$(2^{39},2^{39}+32768]$ 全部 548 颗为样本，按整窗宽度计算 $\mathcal A_{ip}(z)/(T_I(r)B_i)$。$z=1,105,15015$ 的逐颗比值的算术平均上界为 $.298175905,.196753050,.180309590$。两种类型数值相同。这里没有用整窗外推计算费用，也没有在 $j<2048$ 动用 (543) 的额度。
