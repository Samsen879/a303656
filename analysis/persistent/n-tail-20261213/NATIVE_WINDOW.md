# 非整倍数窗口的原生质量平方和

## 1. 先用任意过幂点的不可约曲线（P-NTAIL-418 · PROVED）

记 $Q=(9,25)$，其幂逐坐标取。设整数 $L\ge1$，实数 $0\le T\le L/2$。取所有整数 $r\ge1,\ |t|\le rT$，写
$$
  j=(r,t),\quad b=r/j,\quad a=t/j,\quad M_0=bL-a,\quad
  M=rL-t=jM_0,\qquad \beta_j=\prod_{p\mid j}(1-p^{-2}).
$$
$t=0$ 时 $j=r$。$\beta_j\in[1/2,1]$，由全整数 $2,\ldots,n$ 的乘积望远镜可得。令
$$
 G(n)=\gcd(9^n-1,25^n-1),\quad
 \alpha_{r,t}=\frac{\sum_{i\mid j}\mu(j/i)\ln G(i M_0)}{M\ln25}.
$$
这一定义计素数幂。令 $D_m$ 为 $Q$ 模 $m$ 两坐标乘法阶的 lcm，仅对 $(m,15)=1$ 使用。逐个 $p^v$ 看 $\sum_{i\mid j}\mu(j/i)\mathbf1_{D_{p^v}\mid i M_0}$，恰选
$$
                 D_{p^v}/\gcd(D_{p^v},M_0)=j .                  \tag{W1}
$$
每一入选项付 $\ln p$。故 $\alpha_{r,t}\ge0$，包含 $D_p=M$ 的全部 $p$ 在 $G(M)$ 中的重数。下文还用
$$
 P(M)=\prod_{D_p=M}p^{v_p(G(M))},\qquad
 A_M=\frac{\ln P(M)}{M\ln25}\le\alpha_{r,t}\le\ln9/\ln25<0.69,
$$
其中 $p$ 是素数。这些量均可包括分裂素数。$P(M)$ 与 $\prod_{i\mid M}G(i)^{\mu(M/i)}$ 要区分，后者还会计 $D_p<M$、$D_{p^v}=M$ 的层。

取任意过 $Q^L$ 的有理不可约整数式 $F$，次数 $d$，对数 Mahler 量 $h_0$。定义
$$
       E=100\sqrt{d(h_0+(1+T)d)/L}.
$$
对全部 $(r,t)$ 共同有
$$
 \boxed{\displaystyle
  \sum_{r,t}\frac{(\alpha_{r,t}-r E-r/d)_+^2}{\beta_j}
           \le 1-\frac1d .}                                      \tag{W2}
$$
亦可把减去的量换成 $2\cdot10^{31}r\sqrt{d(h_0+(1+T)d)/L}$，由 [FIXED_LOGS (F39)](FIXED_LOGS.md)，$d\ge1$。证明只要求每个有限子集的上界，无需先假设收敛。同一斜率的 $j$ 不必不同质，斜率不同也不要求 $r$ 不同。

### 1.1 乘幂像和全部原像的重数

用不定元定义 $F^{[r]}$，
$$
    F^{[r]}(X^r,Y^r)=\prod_{\xi^r=\eta^r=1}F(\xi X,\eta Y).
$$
右端是整数多项式，可对两变量逐次取与首一式 $Z^r-1$ 的 resultant；各自旋转不变，只留 $r$ 的倍数幂。次数 $rd$，对数 Mahler 量 $r^2 h_0$，由单位圆 Haar 及乘法性。它在有理数上只有一个不同的非常数不可约因子。确实，任一此类因子拉回与某个旋转后的 $F$ 共享非常数因子。反向旋转后仍是同一个拉回，故与 $F$ 共享因子。两有理式复互素与有理互素等价，见 [TORSION_RANK §1.1](TORSION_RANK.md)。因此拉回含 $F$。若有两个不同因子，则二者在复环面只有有限个交点，拉回后亦然，但 $F$ 非坐标式且在环面上有无穷多零点，矛盾。

记 $B_{r,t}=\{\theta:\theta^r=Q^t\}$，$m_\theta=\operatorname{ord}_\theta F$。在环面上取 $r$ 次幂局部可逆，因逐次 Taylor 展开的线性主部为非零对角阵。故
$$
   \operatorname{ord}_{Q^t} F^{[r]}=\sum_{\theta\in B_{r,t}}m_\theta=:N_{r,t}.
$$
以 $225^{rd\max(-t,0)}F^{[r]}(9^t(1+X),25^t(1+Y))$ 为整式，次数不变，过 $(9^M-1,25^M-1)$，原点阶为 $N_{r,t}$。其唯一不同的本原不可约因子次数至多 $rd$，原点阶除以次数为 $N_{r,t}/(rd)$。该因子的一范数对数至多
$$
            r^2h_0+rd(|t|\ln225+5\ln2).
$$
这是因为 (i) 代换前由 [FIXED_LOGS §5.1](FIXED_LOGS.md) 加至多 $2rd\ln2$，(ii) 缩放、清分母、平移共加至多 $rd(|t|\ln225+\ln2)$，(iii) 取因子用 Mahler 再加至多 $2rd\ln2$。由 [CURVE_MASS (C25)](CURVE_MASS.md)，
$$
 \left|\frac{\ln G(M)}{M\ln25}-\frac{N_{r,t}}{rd}\right|
 \le 10\sqrt{\frac{rd(r^2 h_0+rd(|t|\ln225+5\ln2)+\ln(2rd)+1)}
                        {\ln(25^M-1)}}+\frac1{M\ln25}
 \le r E/2 .                                                     \tag{W3}
$$
换分母时 $\ln(25^M/(25^M-1))<1$。最后用 $\ln(25^M-1)\ge3M,\ M\ge rL/2,\ \ln(2rd)+1\le2rd,\ |t|\le rT$。

### 1.2 原生层反演

固定既约 $a/b$，有 $B_{bi,ai}=\mu_{bi}^2 Q^{a/b}$，用正实根，$\mu_n$ 表示复 $n$ 次单位根集。把相对扭点 $\theta/Q^{a/b}$ 的联合阶记为 $h$。反演 $\sum_{i\mid j}\mu(j/i)N_{bi,ai}$ 恰得
$$
 \sum_{\theta\in\Theta_{r,t}}m_\theta,\quad
 \Theta_{r,t}=\{\theta\in B_{r,t}:h/(h,b)=j\},\qquad
 |\Theta_{r,t}|=r^2\beta_j .
$$
末式由 $\sum_{i\mid j}\mu(j/i)(bi)^2$。不同 $j$ 互斥，不同有理斜率则点的第一坐标模不同。将 (W3) 对 $i\mid j$ 乘 $i\mu(j/i)/j$ 后求和，误差至多
$$
     (rE/2)\sum_{i\mid j}(i/j)^2\le r E ,
$$
由 $\sum_{n\ge1}n^{-2}\le2$。于是
$$
  (\alpha_{r,t}-rE-r/d)_+
       \le (rd)^{-1}\sum_{\theta\in\Theta_{r,t}}(m_\theta-1)_+ .
$$
右边平方再除 $\beta_j$，由 Cauchy 至多为 $d^{-2}\sum_{\theta\in\Theta_{r,t}}m_\theta(m_\theta-1)$。取 $F$ 的一个非零偏导，它与 $F$ 互素。按 [TORSION_RANK §1.1](TORSION_RANK.md) 的平面相交计数，上述没有重复点的重数积总和至多 $d(d-1)$。这给出 (W2)，无需 Kummer 传递性或 $r$ 奇的限制。

## 2. 去掉曲线存在的假设（P-NTAIL-419 · PROVED）

取 $0<\lambda\le1,\ T\ge0$，整数 $B\ge1$ 满足
$$
        B\le 10^{-16}(\lambda L/(1+T))^{1/4}.
$$
则
$$
 \boxed{\displaystyle
     \sum_{\substack{r\ge1,\ |t|\le rT\\ A_{rL-t}\ge1000r/(\lambda B)}}
       \frac{A_{rL-t}^2}{\beta_{(r,t)}}\le 1+\lambda .}            \tag{W4}
$$
可不引入曲线，直接按右端允许的 $B$ 取最大整数。小参数若无正整数可选则没有断言。若取有限指标集 $\mathcal I$，删掉门槛后其平方和上界为
$1+\lambda+10^6(\lambda B)^{-2}\sum_{\mathcal I} r^2/\beta_{(r,t)}$。允许多个不同 $t$ 在同一个 $r$，也允许相同约分斜率的任意多个分母倍数。

### 2.1 反设后的方程数

所有入选项满足 $r\le B$，有 $2BT<L,\ T/L\le\lambda/100$。故不同指标给不同 $M$，$P(M)$ 两两互素。若 (W4) 不成立，可取有限子集使
$$
             1+\lambda<S=\sum A_M^2/\beta_j\le3,
$$
因每项小于 $2(0.69)^2<1$。下文在此子集求和。令
$$
  u=\frac{B A_M}{r\beta_j\sqrt S}\ge500/\lambda,\qquad
  s=s_{r,t}=\lfloor(1-\lambda/8)u\rfloor .
$$
有 $s\ge(1-\lambda/7)u$，$s+1\le(1-\lambda/9)u$，所以
$$
 \begin{split}
  \sum r^2\beta_j s(s+1)/2&\le(1-\lambda/5)B^2/2,\\
  \sum s\ln P(M)&\ge(1-\lambda/7)(1-T/L)\sqrt S\,BL\ln25
                     >(1+\lambda/7)BL\ln25 .                     \tag{W5}
 \end{split}
$$
用 $(1-\lambda/8)(1-\lambda/9)\le1-\lambda/5,\ \sqrt{1+\lambda}\ge1+2\lambda/5$。

### 2.2 有理投影、清分母和真点上的整除

取待定式 $D(X,Y)=\sum_{i+k\le B}c_{ik}X^iY^k$。对每个 $(r,t)$ 和每个 $e+f<s$，用系数 $c_{ik}\binom ie\binom kf$ 代入以下步骤，相当于在环面点对 Hasse 导数乘回 $X^eY^f$。按 $(i,k)$ 在模 $b$ 下的余数对分成 $b^2$ 份，每份提取余数的公共单项式。其余幂写作
$$
      (9^a Z)^{\lfloor i/b\rfloor}(25^a W)^{\lfloor k/b\rfloor},
          \qquad Z=X^b/9^a,\quad W=Y^b/25^a .
$$
每份在 $Z^j=W^j=1$ 的群环内乘以下式后，要求所有系数为零，
$$
        \Pi_j=\sum_{u\mid j}\mu(u)(j/u)^2
                \sum_{0\le v,w<u} Z^{vj/u}W^{wj/u}.               \tag{W6}
$$
在 $\mu_j^2$ 上它是联合阶恰为 $j$ 的示性函数乘 $j^2$，由两次几何和及 Möbius 反演。对复数系数的群环，在 $\mu_j^2$ 全部点的求值可逆（逐变量次数小于 $j$，用根数）。所以每份至多 $j^2\beta_j$ 行独立有理方程，合计秩由 (W5) 第一式控制。取独立的原行即可。每行统一乘 $225^{\max(-a,0)\lfloor B/b\rfloor}$ 后整系数，一范数至多
$$
        \binom{B+2}2\, 2^B j^3\,225^{|a|\lfloor B/b\rfloor}
             \le \exp(12 B(1+T)).
$$
这里 $(W6)$ 一范数至多 $\sum_{u\mid j}j^2\le j^3$，$j\le B$，$|a|\le bT$。由未知数至少 $B^2/2$，系数各取 $0,\ldots,\lfloor\exp(60 B(1+T)/\lambda)\rfloor$。每行输出数至多为每个未知数选择数乘行范数上界。由 (W5) 的秩差，输出总数小于输入总数，取同像差，得非零整式 $D$ 且
$$
                      \ln\|D\|_1\le64 B(1+T)/\lambda .           \tag{W7}
$$

取 $p\mid P(M),\ v=v_p(G(M))$，则 $M\mid p-1$，$p\nmid 15bj$，后者用 $bj=r\le M$。在 $Q^L$ 上 $Z,W$ 是 $Q^{M_0}$，模 $p^v$ 分别为 $j$ 次单位根，模 $p$ 联合阶为 $j$。这两个值可改成模 $p^{vs}$ 的 $j$ 次根，保持原值模 $p^v$。再取相应的 $X,Y$ 使 $X^b=9^aZ,Y^b=25^aW$，且模 $p^v$ 仍为 $Q^L$。两次提升都可逐位做，因幂导数可逆，负指数在单位群内解释。在新点上 (W6) 取值 $j^2$ 模 $p^{vs}$。确实两几何和的公比模 $p$ 若同时为 1 则 $u=1$，否则至少一个和为零。故所有 $e+f<s$ 的 Hasse 导数在新点为零模 $p^{vs}$。回到旧点的增量被 $p^v$ 整除，得 $P(M)^s\mid D(Q^L)$，包含可能的高重素因子。

### 2.3 从整除到矛盾

合取全部不同 $M$，(W5) 第二式使 $D(Q^L)=0$。否则其对数绝对值至多 $BL\ln25+64B(1+T)/\lambda$，小于 (W5) 下界。取一个过此点的本原不可约因子，$d\le B,\ h_0\le64 B(1+T)/\lambda$。用 (W2) 的替换误差，
$$
  2\cdot10^{31} r\sqrt{d(h_0+(1+T)d)/L}
       \le 2\cdot10^{32} r B\sqrt{(1+T)/(\lambda L)}
       \le (\lambda/500) A_M .
$$
于是 $(1-\lambda/500)^2S\le1$，矛盾。此论证以真点上的整除强迫一个因子，随后用平面相交计数，避开了对每个非单位斜率重付一次平方和常数。

## 3. 自检与使用范围

`python3 -I -B -S code/native_window.py`。用 $G$ 直接反演及另一层按 $D_{p^v}$ 分解的乘积比较 5678 次，5385 次多出了非准确周期的层。两次插值还原直线幂像 45 个，198 组扭点层计数，25 个群环的 $\Pi_j^2=j^2\Pi_j$ 以及 5934 次真实素数幂投影值均通过。另核 (W5) 等 180 组取整参数。小例没有达到 (W4) 的巨大起点。

(W4) 给非整倍数窗口的共同平方和。它不能逐一限制固定 $M$ 上的对数质量到幂次节省。具体地，对 $h_p=g_p=M=3^a5^b$ 且 $a,b>0$ 的一批 $n$ 个惰性素数，原 (9) 的异素数项已经至少为 $n(n-1)3^a/M^2$。即使只看其中一格，$A_M$ 的常数上界最多直接给 $n\le M\ln25\,A_M/\ln(M+1)$，两者仍有指数差距。$P(M)$ 若代为惰性部分只会减小 (W4) 左侧。所有结论是纯算术式，未使用任何 targets、低位历史、P-z0 或 P-proj 的简化。

## 4. 延长窗口（P-NTAIL-420 · PROVED）

对于 (W4) 的结论，可以把对 $B$ 的条件替换为
$$
      L\ge10^{63}\lambda^{-1}(1+T) B^{43/11}.                   \tag{W8}
$$
这是直接用低关系的次数下界。§§2.1–2.2 和 §2.3 首两句仍成立，因 $2BT<L,\ T/L\le\lambda/100$ 且 $64(1+T)/\lambda<(\lambda/7)L\ln25$。最后一式在有入选项时用 $B\ge1000/\lambda$。故 $D(Q^L)=0$，可对整个 $D$ 用 (F39)，推出
$L\le10^{61}B^{32/11}(1+64B(1+T)/\lambda)$，与 (W8) 矛盾。这一更短证明不需要 (W2)，而 (W2) 还保留给定曲线时的几何信息。

### 4.1 零偏移的分层

任取实数 $X\ge1$，$0<\lambda\le1$。若整数 $B\ge1$ 满足
$$
       L\ge10^4 \lambda^{-1} B(1+B/X)\ln(2B),
$$
则有更长窗口的界
$$
      \sum_{\substack{r\ {\rm odd}\\
           2000/(\lambda B)\le A_{rL}/r\le1/X}}
              \frac{A_{rL}^2}{\beta_r}\le4+\lambda .              \tag{W9}
$$
**证明。** 反设取子集使 $4+\lambda<S\le6$。沿用 §2 记号，$u\ge800/\lambda$，改用 $s=\lfloor (1-\lambda/32)u\rfloor$。于是 $s\ge(1-\lambda/30)u,\ s+1\le(1-\lambda/34)u,\ s\le B/X$，最后一式用 $\beta_r\sqrt S\ge1$。因 $\sqrt{4+\lambda}\ge2+\lambda/5$，(W5) 两式的因子分别可改为 $1-\lambda/20,\ 2+\lambda/10$。在 (W6) 的系数行中，不再有任何来自 $t$ 的高度。各行一范数至多 $(2B)^{5+B/X}$，因为 $\binom ie\binom kf\le B^{e+f}$。取同像差得到非零的 $D$，满足
$$
            h=\ln\|D\|_1\le1000\lambda^{-1}(1+B/X)\ln(2B).
$$
取各坐标的上限为 $\lfloor(2B)^{20(5+B/X)/\lambda}\rfloor$ 已足。

于是 $6B(\ln(18B^2)+2h)<2L$，可用 [RANK_LIFT (R4)](RANK_LIFT.md) 得 $D_*$，次数 $\le2B$，一范数对数 $\le h+3B\ln2$，$D_*(Q^L)\ne0$，保留所有奇阶扭点的重数。对 $b=1,\ t=0$，(W6) 等价于在联合准确阶 $r$ 的扭点上重数至少 $s$，由 §2.2 的求值可逆性。故 $D_*$ 仍满足原生投影关系，升到模素数幂后仍有 §2.2 末段的整除。于是
$$
       (2+\lambda/10)BL\ln25
               \le 2BL\ln25+h+3B\ln2 ,
$$
不可能，因为 $B\ge2000/\lambda$ 由非空性保证，而 $h+3B\ln2\le LB\lambda/5$。此处若 $B$ 很小，须先判断有无入选项。

### 4.2 相邻层如何选

为具体起见，令 $n$ 为正整数，$\lambda=1/n$，$J=\lfloor L/(10^6 n(1+\lceil\log_2 L\rceil))\rfloor$。从 $X=1$ 开始，若 $X\ge J/(4004n)^2$ 停止，否则取
$$
       B=\lfloor\sqrt{JX}\rfloor,\qquad X'=B/(2000n).
$$
此时 $B>4000n X$，$B\le J\le L$，$B(1+B/X)\le2J$，可应用 (W9)，再从 $X'$ 开始。每次 $X'$ 至少翻倍。若需要步数上界，设 $Z=J/(4004n)^2>1$，有 $X'\ge 2\sqrt{ZX}$，因为 $\sqrt{JX}>4004 n X$，取整损失至多 1。故 $\ln(Z/X')\le \frac12\ln(Z/X)-\ln2$，至多 $1+\lceil\log_2(1+\ln Z)\rceil$ 步即可。无须继续迭代到取整不动点。

取 $Z>1$ 时，$A_{rL}/r\ge1/Z$ 的全部奇 $r$ 因此合计至多 $(4+1/n)(1+\lceil\log_2(1+\ln Z)\rceil)$，按 (W9) 的权重计。这一段允许按质量大小分层，不要求整个窗口的最大最小质量比有界。它仍是平方和。

**自检。** `python3 -I -B -S code/window_bands.py`。Hasse 系数界 9489 次，取整及预算 700 组，高度参数 84 组（末步另限 $B\ge n$），20 个窗口共 84 步。初版遗漏 $B\ge n$ 的非空限制且迭代到不动点，均被测试拦下。改为上述有保证的停止线后通过。
