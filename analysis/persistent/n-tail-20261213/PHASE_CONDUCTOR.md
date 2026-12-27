# 一次式延拓用的局部导子

为把 [PHASE_MIN](PHASE_MIN.md) 的系数次数降到 1，需要处理 3 和 5 两处的非可逆坐标。$A=1-X,\ B=1+X$。给正奇数 $d$，置
$$
          \mathcal R_d=\mathbb Z[A^d,B^d]\subset\mathbb Z[X].
$$
这里只把导子用作通常的「乘任意整式后仍在子环中的元」，不要求给出完整导子理想。只读研究提出下述迹公式，还提出固定一个块后取幂的方式。我核实全部局部零点，分出固定精度和随 $T$ 增长的精度。

## 1. 同时处理所有系数的整迹（P-NTAIL-735 · PROVED）

定义
$$
 D_d(A)=\prod_{\zeta\in\mu_d\setminus\{1\}}
       \frac{(2-A)^d-(2-\zeta A)^d}{(\zeta-1)A}
       =\prod_{\zeta,\xi\in\mu_d\setminus\{1\}}
                          \big(\xi(2-A)-(2-\zeta A)\big) .
                                                                    \tag{PC1}
$$
第二个式子利用 $d$ 为奇数以及所有 $d$ 次根之积为 1，每一内积中除去 $\xi=1$ 因子。$D_d\in\mathbb Z[A]$，在 $A=1$ 不为零，因为两单位根和等于 2 迫二者均为 1。任一 $\deg f\le L$ 的 $f\in\mathbb Z[A]$ 有
$$
   D_d(A) f(A)=P(A^d,(2-A)^d),\qquad P\in\mathbb Z[U,V],
   \qquad \deg_U P\le L/d+d,\quad\deg_V P\le d-1 .              \tag{PC2}
$$
取
$$
    Q(A,V)=\prod_{\zeta\ne1}\{V-(2-\zeta A)^d\}
                    \in\mathbb Z[A,V]
$$
（这里和下文的 $\zeta,\xi$ 都在 $\mu_d$ 中）。两件积的系数均为有理代数整数，来自置换不变性。展开 $A^{1-d} f(A)Q(A,V)$，只保留 $A$ 指数是 $d$ 的倍数的项，把 $A^{jd}$ 改成 $U^j$。指数最低 $1-d$，故没有负幂留下，次数界由最高 $1-d+L+d(d-1)$ 给出。代回 $U=A^d$ 等于在 $A\mapsto\zeta A$ 上平均。再取 $V=(2-A)^d$，除本支外全零；本支分母 $d A^{d-1}$ 正是 $\prod_{\zeta\ne1}(\zeta-1)A$（积中每个因子都含 $A$）。这给 (PC2)，特别地 $D_d(A)\mathbb Z[X]\subset\mathcal R_d$。$d=1$ 时均为空积。

## 2. 3、5 混合幂的全部正赋值根（P-NTAIL-736 · PROVED）

以下 $d=3^a5^b>1$，$p\mid d$，$P=p^{v_p(d)}=p^\alpha$。对 $p$ 进代数闭包取 $v(p)=1$。则
$$
  D_d(1-X)=p^{b_p} H_p(X) Z_p(X),\qquad
   b_p=\frac{p+1}{p-1}(P-1)-2\alpha,                              \tag{PC3}
$$
其中 $H_p,Z_p\in\mathbb Z[X]$，$Z_p(0)$ 为 $p$ 进单位，$H_p$ 首一，满足
$$
 \begin{gathered}
  h_p=\deg H_p=(P^2-1)/(p+1),\qquad
     H_p\equiv X^{h_p}\bmod p,\quad
                 v(H_p(0))=c_p=(P-1)/(p-1),\\
    \{v(x):H_p(x)=0\}_{\rm mult}=
       \coprod_{j=1}^{\alpha}
       \{1/\varphi(p^j)\}^{\,p^{j-1}\varphi(p^j)} .               \tag{PC4}
 \end{gathered}
$$
本篇 $p$ 是 3 或 5，$H_p,h_p$ 仅指本地多项式及其次数，不代替 fibrekit 的阶。

### 2.1 系数的最小赋值

(PC1) 每个因子是 $\xi+\zeta-2+(\xi-\zeta)X$。因 2 可逆，其系数最小赋值是 $v(1-\xi),v(1-\zeta)$ 的最小值。对于积，将各因子除以各自最浅的系数再约化，剩下的多项式乘积非零，故最小赋值相加。只有两者均为非平凡 $p$ 幂根时有贡献。准确阶 $p^j$ 的根贡献距离 $1/\varphi(p^j)$，见 [PHASE_NORM](PHASE_NORM.md) §1.1。按两阶中的较大者相加得到
$$
         b_p=\sum_{j=1}^\alpha
                       \{\varphi(p^j)+2(p^{j-1}-1)\}.
$$

### 2.2 找出全部正赋值

若因子有正赋值根，则在剩余域有 $\bar\xi+\bar\zeta=2$。剩余的阶均整除另一个素数 $l$ 的幂。某个 Frobenius 幂会同时把两者变成逆元。确实 $3^2\equiv-1\bmod5,\ 5\equiv-1\bmod3$，在每次升一层时将指数乘 $l$，二项展开即得。逆元的和也等于 2，故乘积为 1，原来的两者都为 1。于是 $\xi,\zeta$ 都是 $p$ 幂根。这一步用到了混合阶的具体素数对。

先将较大阶的根写为 $\zeta$，阶 $p^j$，另一根写成 $\xi=\zeta^k,\ 1\le k<p^j$。两者相等时为非零常数因子。写 $t=\zeta-1$，$v(t)=1/\varphi(p^j)$，则
$$
           \xi+\zeta-2=(1+k)t+\binom k2 t^2+\cdots .
$$
若 $k\not\equiv-1\bmod p$，常数项的赋值为 $v(t)$，线性项系数的赋值至少为 $v(t)$，无正赋值根。否则 $\binom k2$ 是单位，$v(t)<1$，常数项的赋值恰为 $2v(t)$，线性系数赋值为 $v(t)$。故根赋值为 $v(t)$，且两根同阶。因此不需交换，直接对第一个根取完 $\varphi(p^j)$ 种，再按 $k\equiv-1$ 取 $p^{j-1}$ 种，给出 (PC4) 的重数。

每个选中的根 $x=(2-\xi-\zeta)/(\xi-\zeta)$ 是代数整数。因为分母是 $\zeta$ 乘 $\zeta^{k-1}-1$，后者和 $\zeta-1$ 之比是单位（用 $k-1$ 的模逆元），分子也被 $\zeta-1$ 整除。整批根在全部有理共轭下稳定，故首一积 $H_p$ 整系数。除去 $p^{b_p}$ 后用首一除法，即得整式 $Z_p$。其常数为单位，因为剩余每个一次因子的常数都已经达到系数最小赋值。于是 (PC3)–(PC4) 成立。

### 2.3 截断代价

令 $T\ge1$ 为整数。对 $0\le i<T$ 有
$$
  v([X^i]H_p^{-1})\ge -c_p-\lfloor i/(p-1)\rfloor .
$$
将 $H_p/H_p(0)$ 的一次因子逐个用几何级数展开，每个根的赋值**至多** $1/(p-1)$，且合成后系数在 $\mathbb Q_p$，故可取整。由 (PC2)–(PC3)，记 $\mathcal R_{d,p}=\mathbb Z_p[A^d,B^d]$，则
$$
 \begin{split}
 p^{b_p}H_p(X)\mathbb Z_p[[X]]&\subseteq
                     \mathcal R_{d,p}+(X^T),\\
 p^{b_p+c_p+\lfloor(T-1)/(p-1)\rfloor}\mathbb Z_p[[X]]
                  &\subseteq \mathcal R_{d,p}+(X^T).              \tag{PC5}
 \end{split}
$$
第一行只须将乘子除以 $Z_p$ 再截到 $T$，第二行先除以 $H_p$ 再用第一行。右边在 $\mathbb Z_p[[X]]$ 内读取。特别地第二行在两个素数处共同使用的模数每一阶的增长底数至多 $\sqrt3\,5^{1/4}<4$。这一判断不把所有系数的总代价也当作小量。

## 3. 固定精度的高次式（P-NTAIL-737 · PROVED）

继续 §2，令 $s=d/P,\ L=64s^2,\ R=PL$。存在明确的整式 $Q_p(U,V)$ 满足
$$
 \begin{gathered}
    Q_p(1,1)=0,\qquad Q_p((-3)^d,5^d)\in\mathbb Z_p^\times,\\
    Q_p(A^d,B^d)\in(p,X^R),\qquad
    \deg_U Q_p\le 65s,\quad \deg_V Q_p\le s-1 .                   \tag{PC6}
 \end{gathered}
$$
事实上对 $s$ 用 (PC2)，取 $f(A)=(1-A)^L$，求出 $Q_p$。可先将系数模 $p$ 取小，再调常数使在 $(1,1)$ 取 0，本来这里就精确为零。代入 $A^d,B^d$ 模 $p$ 等价于将 (PC2) 中 $A$ 换为 $1-X^P$，所以有 $X^{PL}$。在 $X=4$，$1-X^P$ 模 3 等于 0，模 5 等于 2，原来的 $f$ 在这里非零。$D_s(0),D_s(2)$ 均为 $p$ 进单位，由 (PC1) 直接代入且 $p\nmid 2s$。这给 (PC6)。

取 $N_p=\lceil T/R\rceil+b_p-1$。则
$$
   Q_p(A^d,B^d)^{N_p}\in(p^{b_p},X^T),\qquad
     d(65s\ln3+s\ln5)\,N_p
            \le \tfrac54 T+b_p d(65s\ln3+s\ln5).                 \tag{PC7}
$$
第一条由二项展开，第二条用 $d=Ps,\ 65\ln3+\ln5<80$（例如 $\ln3<11/10,\ln5<17/10$）。故这些幂中**单项式的最高权**可严格低于 $4^T$ 的指数增长率。还要另行处理系数大小。

## 4. 检验

本目录 `python3 -I -B code/phase_conductor.py`，用 SymPy 算首一分圆式及部分 resultant。102 个迹投影逐项代回，11 个局部首一因子与 1100 个逆级数系数通过，5 次直接除尽原导子并核剩余常数，10 个模 $p$ 高阶表逐系数验证。实际代码以 Newton 恒等式生成 $Q$。第一次试算曾把 $H_p$ 的反向系数界写成按最高根赋值来下界所有根的赋值，准确根表立即否定；(PC5) 只上界逆分母损失。全篇不涉及任何 targets、parity 或先前历史选择，也不用 P-z0 或 P-proj 的额外推论。
