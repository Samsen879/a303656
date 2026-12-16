# 用全部较小幂的余秩给分数幂收费

[P609](WEIGHTED_CONTACTS.md) 给每一个分数幂单独取值。这里固定分母，改变分子，同时计算所有前缀留下的秩。行列式的真位移由 [P614](NILPOTENT_CONTACTS.md) 给出。最后对前缀的起点再求和。等权情况下对 [P606](FRACTIONAL_PACKETS.md) 多省一个对数，同时允许不同的奇阶扭转共用一次高度。涉及的素数幂要求子格相对指数整除 $p-1$，各素数的完整关系核总是可用。

## 1. 对所有幂点通用的一对方程（P-NTAIL-616 · PROVED）

记 $Q(a,b)=9^a25^b$。母格 $\Lambda\subseteq\mathbb Z^2$ 指数 $d$，按 [P117 (L2)](SKEW.md) 取基 $v,w$，记
$$
   r=\|v\|_\infty\le s=\|w\|_\infty,\quad d/2\le rs\le 2d,
   \quad x=Q(v),\ y=Q(w).
$$
有理数 $x,y$ 正且乘法独立，$2s\ln2\le\ln H(y)\le 6s,\ \ln H(x)\le6r$，$H$ 为最简分子分母的较大绝对值。非空有限表给出子格 $U_i\subseteq\Lambda$，相对指数 $n_i$ 为奇数，$q_i>1$ 为两两互素的整数，$(q_i,15)=1$。本篇假设
$$
       \forall u\in U_i,\quad Q(u)=1\bmod q_i,\qquad
              p\mid q_i\ \Longrightarrow\ n_i\mid p-1 .           \tag{PF0}
$$
$H_i$ 表示满足 $\xi^a\zeta^b=1$ 对全部 $av+bw\in U_i$ 成立的复点 $(\xi,\zeta)$，即相应的 $n_i$ 元扭点群，按整数基消元可见。取正整数 $m_i$，置
$$
 N_0=\sum n_i,\quad m=\max m_i,\quad N=\sum n_i m_i^2,\quad
 \ell_0=\ln(64N_0),\quad D_*=\sqrt{dN},\quad W_2=\sum m_i^2\ln q_i .
$$
由于 $n_i v\in U_i$，$\ln q_i\le6rn_i$，故 $W_2\le6rN$。若 $s/r\ge N_0$，则 $W_2/(mD_*)\le 6\sqrt2$。在 §§1–2 以下设 $s/r<N_0$。

取 $A=\lfloor8\sqrt{Ns/r}\rfloor,\ B=\lfloor8\sqrt{Nr/s}\rfloor$。存在非零整式 $F,G$，分轴次数至多 $2A,2B$，一范数对数至多 $6(A+B)$，在 $H_i$ 每点的总消失阶至少 $m_i$，具有如下性质。

对 $P=(\alpha,\beta)$，$|\alpha|=x^c,|\beta|=y^c,\ c>0$，记 $I(P)$ 为在 $P$ 处将 $F,G$ 平移到原点后，再模掉它们及极大理想的 $K$ 次幂所得的复维数对 $K\ge1$ 的上确界。则 $I(P)$ 有限。令 $\eta=(\eta_1,\eta_2)$ 遍历 $\cup H_i$ 每个互素幂轨道的一名代表，$l=\operatorname{ord}\eta$。取
$$
     I_{\eta,j/t}=I(\eta_1 x^{j/t},\eta_2 y^{j/t})\quad
       (j\ge t\ge1,\ (j,t)=1,\ (t,2dl)=1),
$$
正实幂为准。则有
$$
 \boxed{\displaystyle
        \sum_{\eta,j,t}\varphi(l)jt I_{\eta,j/t}
                    \le600\,m\ell_0\sqrt{N/d}.}                    \tag{PF1}
$$

### 1.1 分组

按 [P609 §1.1](WEIGHTED_CONTACTS.md) 取原式 $P$（在本小节不指点），分轴次数至多 $A,B$，$\ln\|P\|_1\le\min(7m\ell_0,4(A+B)\ln 2)$，将每个本原有理不可约因子 $C$ 的重数截到 $m$ 得 $P_0=\prod C^{b_C}$，删掉整数内容。记 $[2]C=C(X^2,Y^2)$。在奇阶扭点处 $C,[2]C$ 重数相等。

只取在某个所列模长 $(x^c,y^c),\ c>0$ 上有复零点的 $C$ 为顶点。当 $C\mid [2]D$ 时画边 $C\to D$。不同 $D$ 的拉回互素。对正 $X$ 次数的因子按 [P609 §1.2](WEIGHTED_CONTACTS.md) 在 $\overline{\mathbb Q(Y)}$ 上直接看根，拉回不增加非平凡 $Y$ 内容。纯 $Y$ 因子只需一元互素性。故出度至多一。若有有向圈，长为 $k$，则 $C\mid[2^k]C$。以顶点定义中的点反复取 $2^k$ 次幂，唯一绝对值最大的单项式最终不能被消掉，矛盾。因此也无无向圈，因为圈边要求圈上每点恰供一个出度。

把各树按到根的距离奇偶染两色，未入图的因子任取一色。第一色的 $C^{b_C}$ 放到 $F$，$[2]C^{b_C}$ 放到 $G$，另一色互换。乘积 $FG=P_0[2]P_0$。每一边都保有扭点重数。若 $F,G$ 的公共因子在所给模长处能消失，则有 $C\mid[2]D$，且 $C,D$ 均为顶点（对 $D$ 把点平方），两份应在同边，矛盾。这也处理了有理不可约式在复域分裂的情况，先在有理数上取 gcd，余下两式的非零 resultant 排除公共非竖直复因子，公共竖直因子则会给共同的有理内容因子。次数界直接，一范数用 [P48 (S1)](SQUARE.md) 得 $\ln\|F\|_1,\ln\|G\|_1\le( A+2B+4(A+B))\ln 2\le6(A+B)$。

### 1.2 包含竖直因子的高度

将 $F,G$ 的 gcd 从两边除去，再各除去 $X$ 的幂，得 $\widetilde F,\widetilde G$，在所列模长的每个局部截断中除去的是单位。设 $a=\deg_X(FG)\le3A$。若 $a=0$ 则无交点。否则令
$$
            Z_0(Y)=\operatorname{Res}_X(\widetilde F,\widetilde G)
$$
（两边 $X$ 次数都零时取 1，此时无交点）。对同一 $\beta$ 上任意有限组相异 $\alpha$ 有
$$
        \operatorname{ord}_\beta Z_0\ \ge \sum_{\alpha} I(\alpha,\beta). \tag{PF2}
$$
确实，两式模 $Y-\beta$ 至少有一个不恒零，否则有公共竖直因子。取任意截断 $K$，按 [P609 (WC5)](WEIGHTED_CONTACTS.md) 的 Sylvester 映射，把对应目标空间映到全部局部截断之和。模 $Y-\beta$ 的总长度不超过那个非零特化的原次数，故由一元 CRT 满射，逐次补 $(Y-\beta)$ 的系数到 $K$ 即止。Sylvester 像映到零，余核复维数为行列式赋值。当一个 $X$ 次数为零时映射是乘该式，同证。让 $K$ 增大即得断言，因各维数单调。

保留 $FG$ 全部正 $X$ 次数的本原因子，除去单项式 $X$，称乘积为 $V$，其余的 $Y$ 内容写成 $B_0(Y)$。每一泛非零根的重数至多 $2m$，由拉回的互素性和无重性。用 [P609 (WC3)](WEIGHTED_CONTACTS.md) 在 $V$ 上造整式 $Z$，$V$ 无因子时取 1。则 $Z_0^2\mid B_0^{2a}Z$。这是因为两边剩下的不同正 $X$ 次数因子的相互 resultant 在 (WC3) 已按全重数乘积平方计入，而竖直因子的次数乘数至多 $a$。故由 (WC4) 的首个界，用 $\mathfrak h(V)+\mathfrak h(B_0)\le2\ln\|P\|_1$，有
$$
 \begin{split}
 2\mathfrak h(Z_0)&\le 2a\{\mathfrak h(V)+\mathfrak h(B_0)\}
             +a\ln a+4am\ln(3eA/(2m))\\
     &\le 100 A m\ell_0 .
 \end{split}                                                       \tag{PF3}
$$
$\mathfrak h$ 表示对数 Mahler 量。这里 $A\le8m N_0,\ \ln a\le m\ell_0$，高度对非零整因子非负。

### 1.3 逐轨计费

由 [P424 §1.1](ODD_CONTACT.md)，可在全部所需奇阶单位根上任意独立旋转 $9^{1/t},25^{1/t}$。格行列式 $\pm d$ 和分子 $j$ 都与 $t$ 互素，故固定的 $\eta,j/t$ 产生 $t^2\varphi(l)$ 个共轭点。因 $(t,l)=1$，角度的任意两个共轭之比若为 $t$ 次根只能为 1，同样证明不同的所列轨道之间不重合。不同分数按模长分离。每点的 $I$ 相同，因截断秩共轭不变。

对任一这样的第二坐标 $\beta$，其全部共轭的对数高度平均（本原极小多项式的 $\mathfrak h$ 除以次数）为 $(j/t)\ln H(y)$。事实上 $\beta^{lt}=y^{lj}$，本原极小式的所有根有相同模，对常数项与首项之比取绝对值再升 $lt$ 次给 $y^{lj}$ 的次数次幂。两端系数可能有公因子，此论证已给所需的**下界**。等号也可由对 $Y^{lt}-y^{lj}$ 清分母后的全部本原因子用这个下界，总和恰好取等得到。用 (PF2) 对不同 $\beta$ 求和，相同 $\beta$ 的各 $\alpha$ 合计，以 (PF3) 得
$$
 \ln H(y)\sum_{\eta,j,t}jt\varphi(l) I_{\eta,j/t}
            \le\mathfrak h(Z_0)\le50 A m\ell_0 .
$$
用 $A/s\le8\sqrt{2N/d}$ 即得 (PF1)。

## 2. 共用分母，沿分子逐行递增（P-NTAIL-617 · PROVED）

固定所列 $\eta$ 和 $t\ge1,\ (t,2dl)=1$。令
$$
 M_t=M_{\eta,t}=\frac1{mD_*}
 \sum_{\substack{i:\ \eta\in H_i\\(t,n_i)=1}}
 m_i^2\sum_{p^e\Vert q_i,\ p\nmid t}e\ln p .
$$
$M_t=0$ 时以下右端按零。则
$$
 \boxed{\displaystyle
 \sum_{j\ge t,\ (j,t)=1}jt I_{\eta,j/t}
    \ \ge\ \frac{m^2 M_t^2}{10^8}\frac{\varphi(t)}{t^2}
                 \ln^+\left(\frac{M_t}{10^4 t^2}\right).}          \tag{PF4}
$$
与 [P609 (WC1)](WEIGHTED_CONTACTS.md) 相比，分母内多出的调和和来自对**不同起点**的重叠检验。

### 2.1 每处用同一位移

置 $\alpha=x^{1/t},\beta=y^{1/t}$，$E=\mathbb Q(\eta_1,\eta_2,\alpha,\beta)$，次数为 $t^2\varphi(l)$，由 §1.3。对所有整数 $j\ge t$，包括未既约的 $j/t$，取
$$
      F_j= c_j F(\eta_1\alpha^j(1+U)^j,\eta_2\beta^j(1+V)^j),
             \quad c_j=x_0^{\lceil 2Aj/t\rceil}y_0^{\lceil 2Bj/t\rceil},
$$
$x_0,y_0$ 为正分母，$G_j$ 同样。系数为代数整数，因清分母后的每项升至 $tl$ 次即整。这里及下文用到的闭合性可由有限多个整元的有界次单项式张成有限生成的整数模，对其乘法取首一特征式得到。对有理数，整性等价于属于 $\mathbb Z$，清分母可见。

固定参与 $M_t$ 的 $p^e\Vert q_i$。取非负 $o$ 使 $ot=1\bmod n_i$。可令 $\alpha,\beta$ 在 $\mathbb Q_p$ 中的像模 $p^e$ 为 $x^o,y^o$，因为幂 $t$ 的导数为单位，可逐位提升。用 $\theta_1,\theta_2$ 记 $x^o,y^o$ 提升的 $n_i$ 次单位根，两者模 $p^e$ 等于所选的 $\alpha,\beta$。它们的每条 $U_i$ 关系在模 $p$ 成立，故在 $\mathbb Q_p$ 中精确成立，因为 $n_i$ 次单位根中模 $p$ 等于 1 者只有 1。$l\mid n_i\mid p-1$，所以在上述固定选择下，所有 $\varphi(l)$ 个角度像都可取在 $\mathbb Q_p$，生成元在剩余域的选择按同一提升得到。这些选择彼此独立，因为 §1.3 给出的次数已达到三个生成步骤的次数乘积。由 $\eta\in H_i$，对任何这样的嵌入，
$$
   (\eta_1\theta_1^j,\eta_2\theta_2^j)\in H_i,\qquad
   \gamma=(\theta_1/\alpha-1,\theta_2/\beta-1)\in(p^e\mathbb Z_p)^2
                                          \setminus\{(0,0)\} .
$$
此处 $H_i$ 按同样的单位根关系读作 $p$ 进群。特征零上的整式消失关系对它仍成立，可把每颗根作为同一 $n_i$ 次本原根的幂后作嵌入。故所有 $F_j,G_j$ 在 $\gamma$ 都至少 $m_i$ 重。非零性用 $x,y\ne1$ 及其为正有理数。没有用 $p\nmid j$。

### 2.2 满秩行列式

取整数 $T\ge t,\ m\le K\le m M_t/t$。在 $E[U,V]/(U,V)^K$ 上，从 $j=T$ 起依次加入 $F_j,G_j$ 的所有单项式倍，每步只留新增的独立行。记到 $j$ 后余秩为 $R_K(j)$，起始 $R_K(T-1)=n_K=K(K+1)/2$。终会满秩，因为对所有充分大的 $j$，$F_j(0,0)$ 中最大模长的单项式唯一且压过其余之和，常数项不为零即是截断环中的单位。不要求算出这一步发生在哪个 $j$。

记取出的方阵的行列式为 $\Delta$。每个 §2.1 的嵌入下，$v_p(\Delta)\ge e E(K,m_i)$，这里 $E(K,m_i)$ 是 [P614 (NC1)](NILPOTENT_CONTACTS.md) 的和式，非数域。实际只需该证明的 §1.1。取出的行都是在 $\gamma$ 至少 $m_i$ 重的整系数式的截断，其像在 $m_i$ 阶局部商中属于 $(U,V)^K$ 的像，故行格指数至少是该局部余核的基数。各处的其它嵌入不能产生负赋值，因为 $\Delta$ 整。等价地在 $\mathbb Q_p$ 上除掉已指定的根后，$\Delta$ 的首一共轭积式仍有整系数，由逐个首一除法可见。遂得
$$
 \ln|\operatorname{Norm}_{E/\mathbb Q}\Delta|
          \ge \varphi(l)\,\frac{K}{3} mD_* M_t,                    \tag{PF5}
$$
用 $E(K,m_i)\ge K m_i^2/3$。这个范数非零。逐嵌入相乘得有理数可在根的分裂域中用置换不变性，乘整性后即为整数。

在任一复嵌入下，每个 $j$ 的截断行一范数的对数至多
$$
 6(A+B)+(2Aj/t+1)6r+(2Bj/t+1)6s
     +2j(A+B)/t+K\ln t\ \le\ 700jD_*/t .
$$
这里把 $U,V$ 的半径先取 $1/t$，二项展开的绝对和用 $(1+1/t)^a\le\exp(a/t)$，截断后恢复半径付 $K\ln t$。单项式倍可在截断后平移。末式由 $rA+sB\le16\sqrt{2}D_*$ 和 $K\le6rN/(D_*t)\le12D_*/t$。故按实际组秩求和，有
$$
 \ln|\operatorname{Norm}\Delta|\le 700 D_*t\varphi(l)
            \left(T n_K+\sum_{j\ge T}R_K(j)\right),               \tag{PF6}
$$
因为括号恰是所选各行 $j$ 的和。

### 2.3 前缀到单项，再对起点求和

若 $(j,t)=1$，则 $R_K(j)\le I_{\eta,j/t}$。只留本次两式，变元代换在截断环上可逆，因为线性部非奇异。一般 $j$ 用 $R_K$ 的单调性。在前 $t$ 个位置付 $tn_K$，从 $j=T+t$ 起，每项至多是**此前** $t$ 个位置中与 $t$ 互素者的平均值。故
$$
 \sum_{j\ge T}R_K(j)
       \le tK^2+\frac{t}{\varphi(t)}
                  \sum_{j\ge T,\ (j,t)=1} I_{\eta,j/t}.
$$
比较 (PF5) 和 (PF6)，对 $t\le T\le M_t/(10^4 t)$ 取 $K=\lfloor m M_t/(10^4 tT)\rfloor$，有 $K\ge m$ 且至少为取整前的一半。于是
$$
 \frac{t}{\varphi(t)}
     \sum_{j\ge T,\ (j,t)=1} I_{\eta,j/t}
   \ge \frac{K m M_t}{2100t}-2TK^2
   \ge \frac{m^2 M_t^2}{10^8 t^2 T}.
$$
末式先提出 $KmM_t/t$，余下至少 $1/2100-2/10^4$。对所列全部整数 $T$ 相加，一项最多出现 $j$ 次，右端用 $\sum_{t\le T\le u}1/T\ge\ln(u/t)$（$u\ge t$）。这证明 (PF4)。本步可对每个起点另选 $K$，因为 $I_{\eta,j/t}$ 始终是同一对 $F,G$ 在该点的截断上确界。

## 3. 双对数和任意实权（P-NTAIL-618 · PROVED）

去掉 $s/r<N_0$ 的限制，允许任意正实权 $m_i$。沿用 §2 的 $M_\eta=M_{\eta,1}$，令
$$
   \mathcal B_*=\max_{i,i',\,p\mid q_i,\,p'\mid q_{i'}}
                  \prod_{z\mid 2d n_i n_{i'}p p'}(1+1/z),
$$
积取不同素数。则
$$
 \boxed{\displaystyle
 \sum_{\eta:\ M_\eta\ge10^{32}}\varphi(l) M_\eta^2\ln^2 M_\eta
       \le 2\cdot10^{13}\,\mathcal B_*
                     \frac{\ell_0}{m}\sqrt{N/d}.}                  \tag{PF7}
$$
特别地可只取 $\eta=(1,1)$，$M_\eta=W_2/(mD_*)$。还可用门槛较低的版本
$$
 \sum_\eta\varphi(l)\sum_{(t,2dl)=1} M_{\eta,t}^2
          \frac{\varphi(t)}{t^2}\ln^+\left(\frac{M_{\eta,t}}{10^4 t^2}\right)
     \le 6\cdot10^{10}\,\frac{\ell_0}{m}\sqrt{N/d}.                \tag{PF8}
$$
这些是关于任意同一母格的同时估计，并无跨母格复用右端的断言。

先证 (PF8)。整数情形由 (PF1)、(PF4) 相加，$s/r\ge N_0$ 时所有左项为零。两边对 $m_i$ 同比放大都不变，故有理数时也成立。固定有限多左项时连续，取逼近后再取有限和上确界，得实数情形。**先**延拓 (PF8) 再切门槛，故 (PF7) 在门槛相等处亦适用。

固定 $M=M_\eta\ge10^{32}$，置 $U=\lfloor M^{1/8}\rfloor,\ \sigma_t=M_{\eta,t}/M$。则
$$
  \sum_{\substack{t\le U,\ (t,2dl)=1\\ M_{\eta,t}\ge\sqrt M}}
       \sigma_t^2\frac{\varphi(t)}{t^2}\ge\frac{\ln M}{32\mathcal B_*}.
$$
证明同 [P606 (FP6)](FRACTIONAL_PACKETS.md) 但把 $q_i$ 展开到 $p^e$，以 $m_i^2 e\ln p$ 作权。每对标签要求的互素对象是 $2d l n_i n_{i'}p p'$，其中 $l$ 已整除这两个 $n$。全和用 $\sum_{a\mid t}\varphi(a)=t,\ \sum_{b\ge1}b^{-2}\le2$ 得至少 $\ln(U+1)/2$，互素部分至少为全和除以 $\mathcal B_*$，因为对每个禁用素数 $z$ 的幂求和正是 $1+1/z$。去掉的部分至多 $(1+\ln U)/M<1/2$，而 $t=1$ 已有 1，故至少保留一半。保留项的对数至少 $(\ln M)/4-4\ln10\ge(\ln M)/8$。代回 (PF8) 得 (PF7)，因为 $256\cdot6\cdot10^{10}<2\cdot10^{13}$。

## 4. 共同因数和方向（P-NTAIL-619 · PROVED）

假定 $H_i$ 全是循环群。设 $M=W_2/(mD_*)\ge 10^{66}$。对所有 $n_i$ 的公因子中形如 $3^a5^b\le\sqrt M$ 的不同整数（含 1）计数为 $R$。则
$$
 \boxed{\displaystyle
          R M^2\ln^2 M\le4\cdot10^{15}\,\mathcal B_*
                         \frac{\ell_0}{m}\sqrt{N/d}.}              \tag{PF9}
$$
事实上对每个这样的 $l$，每个 $H_i$ 有一个且只有一个阶 $l$ 的生成元轨道。所以 $\sum_{\eta:\operatorname{ord}\eta=l}M_\eta=M$。轨道数至多 $l^2/\varphi(l)\le 2l$，因 $\varphi(l)\ge8l/15$。去掉 $M_\eta<M/(4l)$ 者，余下质量至少 $M/2$。其对数至少 $(\ln M)/3$，且 $M_\eta\ge 10^{32}$。Cauchy 给
$$
  \sum_{\eta\ \text{余下}}\varphi(l) M_\eta^2\ln^2 M_\eta
           \ge (l/2)(M^2/(8l))(\ln M/3)^2 .
$$
相加后用 (PF7)。例如若 $d$ 和各 $n_i$ 只含 3、5，则 $\mathcal B_*\le(12/5)(3/2)^2$，每个 $3^a,5^b\le M^{1/4}$ 若均整除全部 $n_i$，则 $R\ge(\ln M)^2/(16\ln3\ln5)$。

### 4.1 反查与范围

本目录 `python3 -I -B code/power_filtration.py`，用 SymPy 及 fibrekit。对两轴和混合的平方链测试染色，含无关的自环。32 组局部长度核 (PF2)，24 组为正，含两组须删公共因子。648 组在真实 $h_p,g_p$ 上测试 (PF5) 的整除及 (PF6) 的秩恒等式，做法为取
$$
     (X^h-1)^m\prod_{r=T}^{T+3}(X^{ht}-9^{rh})^{a_r}
$$
及 $Y$ 轴对应式，直接计算各幂步所得单轴主元的全部共轭积的 $p$ 赋值。每一个角度在所给循环子群内时其 $h,g$ 次幂为 1，故这些测试每个角度共轭支付相同。264 组主元涉及未既约分数。另有 448 个整部与高度比较，9 组有向取整的互素和及 225 个方向投影样本。大门槛处只作公式测试，未在真实 $p$ 上声称达到该门槛。

本篇不使用 parity、固定 targets 或揭示历史，对任何输入面板给纯算术必要不等式，未删 $z=0$，无模块投影。其局限在于 (PF7) 即使 $\eta=(1,1)$、$d=1$、$m_i=1$，右边仍有 $\sqrt N$。例如同一大阶 $n$ 有约 $n/(\ln n)^2$ 个方向，各带对数质量约 $\ln n$，则 $M$ 仅为常数量级。上述多对数节省本身排不掉这一分布。没有得到 T 或 (N)。
