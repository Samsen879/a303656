# 用逆幂把长局部商送回实际的幂点

关键是把一个可能有任意多分支的局部商先压到 [PLATEAU](PLATEAU.md) 的短表，再按每个实际的准确阶分别取一次整数值。下述长度界允许对所有匹配素因子保留重数。它不假设真点处为单弧或完全交。

## 1. 参数

用 [FAN_SCALES](FAN_SCALES.md) (FS0)–(FS1) 的 $\Theta_q,Q_q$ 和 $A=(a,b)=(9^q,25^q)$。以 $G,W=\ln G,\theta_p,\Delta_p$ 为 [RELATIVE_JET](RELATIVE_JET.md) §3 的准确匹配数据。记 $\mathcal E$ 为 $\Theta_q$ 的阶集合，$M=|\mathcal E|\le K$，$W\le3KD$。$p^e\Vert G$ 时 $\theta_p$ 的准确阶记作 $d(p)\in\mathcal E$，故 $D/2<qd(p)\le D$，$\min_i v_p(\Delta_{p,i})=e$。这里不强制同一轨道只列一个素数。所有 $p$ 均与 15 互素。

在 $A$ 的平移变量 $x,y$ 中取任意有理局部商 $R=\mathbb Q[x,y]/\mathfrak b$，其行空间为 $\mathcal B$。$L=\dim R>0$，$s$ 为最小的使 $(x,y)^s\subseteq\mathfrak b$ 的指数，$s\le L$。记
$$
 H=h(\mathcal B),\quad m_p=\min_{F\in\mathfrak b\cap\mathbb Z[x,y]}v_p F(\Delta_p),
 \quad Z=\ln\Xi(\mathcal B)=\sum_{p^e\Vert G} m_p\ln p .
$$
本篇假定
$$
        \boxed{\qquad L\le D,\quad C\ge D/(2U^{10}),\qquad
                                  Z\ge H+CL .\qquad}             \tag{PO0}
$$
由 $Z\le sW$，必有 $W\ge C$。置
$$
             v=W/C,\qquad A_0=M\max(1,D/C),\qquad S=Z/W.
$$
因此 $1\le v\le6K U^{10}$，$1\le A_0\le 2K U^{10}$，$L/v\le S\le s\le L$。$S$ 可以不为整数。

## 2. 选择一段并把低次式提升回去（P-NTAIL-672 · PROVED）

有需要时交换两个变量及其对应底数，使
$$
           \sum_{p^e\Vert G,\ v_p(\Delta_{p,x})=e}m_p\ln p\ge Z/2 .
$$
以下把这部分素数称为选中的素数。若 $S\ge10^5 v$，则 P668 的等宽段可取到
$$
  S/8\le t,\quad t+k-1\le S/4,\quad
       1\le w\le 8v,\quad k\ge S/(200v),\qquad
                H/k^2\le 320000 W v^3/L.                         \tag{PO1}
$$
确实，$x^i\in\mathfrak b$ 时在选中的素数上有 $m_p\le ie$，对 $i\le S/4$ 不可能。因此区间内 $w_i\ge1$（层长为零后各层全零）。$w_i\le L/(i+1)\le8v$。区间含至少 $S/10$ 个整数，非增给出所需的一段。末式用 $H\le S W$ 和 $S\ge L/v$。

取任意整数 $1\le n\le k/(2w)$，$r=\lceil3\sqrt{wn}\rceil$。对每个 $d\in\mathcal E$，存在非零整数式 $P_d$，总次 $\le r$，在 $\mathcal M/(x^n)$ 中有
$$
     P_d\big((a/(a+x))^d,(b/(b+y))^d\big)=0 .
$$
它的 $h=\ln\|P_d\|_1$ 满足
$$
 \boxed{\quad
       h+1\le 8wn H/k^2+100 wn K .
           \quad}                                                   \tag{PO2}
$$
若它们都满足 $P_d(a^d,b^d)\ne0$，用 $h_{\max}$ 记最大对数一范数，则
$$
          Z/4\le (2L/n) M\,(4rD+h_{\max}).                         \tag{PO3}
$$

### 2.1 逆幂列的高度

在 (PL1) 的短截断 $\mathcal M/(x^n)$ 中有 $y^{wn}=0$，因为 $y^w$ 被 $x$ 整除。对 $u+z\le r$，以矩形 $0\le i<n,\ 0\le j<wn$ 的单项式写
$$
          (1+x/a)^{-du}(1+y/b)^{-dz}.
$$
相应两组系数在 $du,dz>0$ 时分别为
$$
               (-1)^i\binom{du+i-1}i/a^i,\qquad
               (-1)^j\binom{dz+j-1}j/b^j .
$$
指数为零时用常数 1。乘同一个 $a^n b^{wn}$ 即得整列，记所有列为矩阵 $P$。有
$$
                      \ln\max(1,\|P\|_{2\to2})\le 25wnK.
$$
事实上 $wn\le k\le L\le D$，$r\le4\sqrt{wn}$，$\ln(dr+wn+1)\le 2K$，$\ln\max(a,b)\le4q<K$。两项二项式的对数之和至多 $4wnK$，公分母再加 $2wn K$；矩阵两边尺寸分别 $\le D^2$ 和 $\le 20D$，用最大元乘尺寸乘积的平方根即足够。

以 $M(n)$ 为 (PL5) 的矩阵。所需关系即 $M(n)P$ 的右核。秩至多 $wn$，由 (SF3) 到零比较空间，
$$
 h(\operatorname{row}M(n)P)\le8w^2(n/k)^2 H+
           20w^2 n\ln(2kw)+25(wn)^2 K.
$$
这里左端指乘后行空间的高度。正交补高度相同，核秩至少 $\binom{r+2}2-wn\ge3wn$。按 P668 §1.1 的方盒取短整向量，再以坐标数开方换到一范数，得 (PO2)，用 $\ln(2kw)\le3K$、$\ln(20D)\le2K$。小秩或退化不影响此步。这个过程本身尚不保证真值非零。

### 2.2 保证真实整除

清掉逆幂的变量分母，令
$$
       R_d=(a+x)^{dr}(b+y)^{dr}
                P_d\big((a/(a+x))^d,(b/(b+y))^d\big)\in\mathbb Z[x,y].
$$
它在 $\mathcal M/(x^n)$ 中为零，故在原商 $R$ 中
$$
                  x^t R_d\in x^{t+n}R.
$$
因 $n\le k$，这一步从模 $x^{t+k}$ 的结论回到原商成立。反复乘，得 $x^t R_d^j\in x^{t+jn}R$。取同一个 $j=\lceil L/n\rceil\le2L/n$，则 $x^t R_d^j\in\mathfrak b\cap\mathbb Z[x,y]$。不需要为任意有理表示清分母。

在选中的 $p$ 处用 $d=d(p)$。$a+\Delta_{p,x}$ 和 $b+\Delta_{p,y}$ 正是两个 $d$ 次单位根。因此 $R_d(\Delta_p)=P_d(a^d,b^d)$，得到
$$
           jv_p(P_d(a^d,b^d))\ge m_p-te .
$$
这个性质用到了实际的两个底数和完整的匹配位移。按 $\ln p$ 加权，选中的部分至少给 $Z/2-tW\ge Z/4$。各 $d$ 的非零整数值的对数绝对值至多 $r qd\ln25+h_{\max}\le4rD+h_{\max}$。各准确阶分别求和即得 (PO3)。只有在最后取值时使用 $d$，没有将不同阶的 $p$ 误认为某一个阶的因子。

## 3. 统一长度上界（P-NTAIL-673 · PROVED）

在 (PO0) 的条件下
$$
   \boxed{\qquad
          L<10^{100}\frac W D\,v^{87/11} A_0^{54/11}.
          \qquad}                                                  \tag{PO4}
$$
特别地，$L<K^{14}$；若 $W\le2D$，则 $L<K^5$。这是全局长度，包括所有分支。这里的 $M$ 可以是实际出现的阶种数，无需替换成 $K$。

**证明。** 反设 $L$ 至少为 (PO4) 右端。因为 $(W/D)A_0\ge v$，有 $L\ge10^{100} v^4 A_0^2$。可用 (PO1)。取
$$
          n=\lceil 10^7 w A_0^2\rceil,\qquad r=\lceil3\sqrt{wn}\rceil.
$$
则
$$
   wn\le 2\cdot10^9 v^2 A_0^2,\qquad r\le2\cdot10^5 v A_0,\qquad
   k\ge L/(200v^2)> 2wn.
$$
由 (PO2)、(PO1)，有
$$
          h+1\le 10^{16}
               \left( W v^5 A_0^2/L+ v^2 A_0^2 K\right).
$$
若 $P_d(a^d,b^d)=0$，将变量按原序还原，用 [P417 (F39)](FIXED_LOGS.md) §6 对 $qd$、总次上界 $r$ 的非零整式。其对数 Mahler 量不超过 $h$。故
$$
 \begin{split}
       D/2< qd
       &\le10^{61}r^{32/11}(h+1)\\
       &\le10^{94}\big(W v^{87/11} A_0^{54/11}/L
                        + (v A_0)^{54/11} K\big)<D/2 .
 \end{split}
$$
第一项以反设代入至多 $10^{-6}D$，第二项用 $vA_0\le12K^2 U^{20}$ 及 P656 §1.1 的 $D$ 下界。可见每个真值非零，且上述数值比较本身给 $h_{\max}<D$。

由 (PO3) 得
$$
       C/4\le Z/(4L)\le 10 M D r/n
           \le\frac{40 M D}{\sqrt{10^7}A_0}< C/4 .
$$
矛盾。这最后一步若把多支局部商的整体原长度直接当作扭点的准确接触长，会得到错误结论；这里只用 $S=Z/W$ 选平台，原长度在 (PO3) 的指数上支付。两条简化的长度界由 $M\le K$、$C\ge D/(2U^{10})$、$U=K^{1/100000}$ 分别代入 $W\le 3KD$ 和 $W\le2D$。例如前者右侧至多 $10^{110} K^{1+141/11}U^{1410/11}$，后者至多 $10^{110} K^{54/11} U^{1410/11}$。

## 4. 对真实极小者的含义（P-NTAIL-674 · PROVED）

取 P667 的 $c\ge D/U^{10}$ 和满足 (FS5) 的 $i$。对于 $A$ 处的局部模 $\mathcal A$，(PO4) 在非零时适用，取
$$
                          C=c-D/U^{18}.
$$
确实 (FD2) 给 $L\le D$，(RJ3) 取零子模给 $Z\ge H+CL$。故任意此种极小者的真点分量长 $<K^{14}$，$W\le2D$ 时 $<K^5$。零分量两条长度界也成立。

若只想检测 $W\ge D/U$，可以无损选一张子表使新匹配积满足
$$
                     D/U\le W\le 2D/U.                            \tag{PO5}
$$
这里“无损”是指从任一满足前提的表能产生另一张需要排除的表。具体在 $\Theta_q$ 的每条轨道选一个原轨道作为代表。一个像轨的阶 $d\le D/q$，有长度 $\le\sqrt d$ 的非零无穷范数关系 $(r,t)$，见 P655 §2.1。于是属于该像轨的所有匹配素数幂之积整除 $9^{qr}25^{qt}-1$ 的非零分子，由匹配到完整的 $p^e$ 次数可知。其对数至多 $6q\sqrt d\le6\sqrt{qD}<D/U$。不同像轨的匹配积互素，若按像表的公周期初始化后再取子表，各保留因子的重数不变，因去掉的公周期因子只含 3、5，与匹配素数互素，且准确阶仍在保留表内。逐个加入像轨，首次到 $D/U$ 时取对应原代表的并即可。原 (FS0) 条件和 $q$ 不变。子表需重新作极小化。不能把选后的小 $W$ 反向当成原表的上界。

## 5. 核验及下一障碍

本目录 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/power_plateau.py`（SymPy）。48 个小矩阵以整数和有理数取核并核实公分母。对 $(9,25)$、$(9^3,25^3)$，选择 $p=2,7,11$ 的匹配，用精确的 $p$ 进截断比较真值与多支关系。576 次整数幂整除通过且各次真值非零，未由这些例子假定一般非零。先试松的 $K^{40}$ 界，再按实际的 $M,v$ 计算。96 组 (PO4) 端点在 Decimal 下通过数值反查，使用 P656 同样的形式下界处理 $D$，证明中未用浮点作为证书。(PO5) 的关系取法另见 `python3 -I -B -S code/fan_fibres.py` 与 `python3 -I -B -S code/fan_scales.py`。

这些算术界同时容许任意 parity、固定 targets 和先前历史，没有用零目标删项或投影概率。它们把一个候选反证中的局部长度由与 $D$ 同阶的余秩界压到 $\ln D$ 的固定次幂，**没有**将 $W$ 压到 $D/U$ 以下。普通的 $(x,y)^r$ 商就可能在短范围内满足两侧局部比较。仍须利用原扭点表与整数短式的特殊关系。
