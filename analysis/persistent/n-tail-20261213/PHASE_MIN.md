# 逐项在 4 取值的极小预算

[PHASE_NORM](PHASE_NORM.md) 用的是复圆。保留全部多项式关系，改成逐项在 4 取真实值，极小值会完全不同。这里先给任意阶的简单版本，只用一次明确的次数截断。只读研究提出用 binomial 平移和低阶修正；我处理 2 部饱和、任意联合重数及误差项。

## 1. 正确的 2 部（P-NTAIL-733 · PROVED）

给任意正整数 $d$。用 $A=1-X,\ B=1+X=2-A$，定义
$$
 a=(-3)^d,\quad b=5^d,\quad g=\gcd(a-1,b-1),\quad G=g/2^{v_2(g)},
 \qquad I=(A^d-1,B^d-1)\subset\mathbb Z[X].
$$
对每个正整数 $u$，有
$$
       \{R(4): R\in\mathbb Z[X],\ \exists T\ge0,\
                              X^T R\in I^u\}=G^u\mathbb Z.          \tag{PM1}
$$
正向因 $g^u\mid 4^T R(4)$。反向不能假设 $g$ 奇。令 $f=(A^d-1)/X,\ h=(B^d-1)/X$。两者在特征零无公共根，因为 $|1-X|=|1+X|=1$ 只可能 $X=0$，而两导数均非零。经 Euclidean 算法清分母得 $0<L=Pf+Qh$，$P,Q$ 整系数，$L=2^l L_0$，$L_0$ 奇。

写 $m=2^{v_2(d)}, M=m-1,\ f_0=(A^m-1)/X,\ f_1=f/f_0$。模 2 有 $f_0\equiv X^M$，且 $f_1(4)$ 奇，因它是奇数个奇数之和。把 $X^M$ 写成 $\pm f_0+2W$，取 $l$ 次幂得
$$
  X^{Ml}=f_0 H+2^l W^l,\qquad
       X^{Ml}L_0 f_1=f L_0 H+L f_1 W^l\ \in(f,h).
$$
零次幂取 1。另有 $R_0\in(f,h)$ 使 $R_0(4)=g/4$，由普通整数 Bézout 等式。上式与奇性说明 $\gcd(R_0(4),L_0 f_1(4))=G$，因为奇部 $G$ 也整除后一个数。因此有可算的 $R$ 和 $p,q\in\mathbb Z[X]$、$t=1+Ml$ 使
$$
               R(4)=G,\qquad X^tR=p(A^d-1)+q(B^d-1).             \tag{PM2}
$$
将这个等式取 $u$ 次幂并乘任意整数得到 (PM1)。

## 2. 最优值（P-NTAIL-734 · PROVED）

给 $r\ge0$，考虑整系数表
$$
    C(X;U,V)=\sum c_{ij}(X)U^iV^j,\qquad \deg c_{ij}\le r,\quad
    C\in J^u,\quad J=(U-1,V-1),
$$
其中 $i,j$ 为非负整数、支撑有限。记
$$
 F(X)=C(X;A^d,B^d),\qquad S(C)=\sum |c_{ij}(4)|3^{di}5^{dj}.
$$
对每个整数 $T\ge0$ 仅允许 $X^T\mid F,\ F(4)\ne0$，令 $m_{T,r}$ 为 $S(C)/4^T$ 的下确界，空集为 $\infty$。所有项约束在代入之前都保留，$T$ 只给最低阶。则
$$
    m_{T,r}\ge G^u,\qquad
    \boxed{\lim_{T\to\infty} m_{T,d-1}=G^u .}                     \tag{PM3}
$$
第一式由 (PM1) 和三角界。下面的上界对每个 $T\ge tu$ 有效。没有限制可以使用的总次数或 $h$。

### 2.1 先分块，不要求在 $J^u$

改用系数变量 $A$，以 $X=1-A$ 代换保持整数和单变量次数。写
$$
 R(1-A)^u=\sum r_k A^k,\quad R(1-A)^u(1-A)^T=\sum f_k A^k
$$
（$R(1-A)$ 表示把 $1-A$ 代入 $R$）。把 $A^k$ 换成 $U^{\lfloor k/d\rfloor} A^{k\bmod d}$ 得 $C_0$。于是
$$
 \begin{split}
 4^{-T} S(C_0)
 &\le 4^{-T}\sum |f_k|3^k\\
 &\le G^u+\frac4{\sqrt T}\sum k|r_k|3^k .                         \tag{PM4}
 \end{split}
$$
事实上带符号的 $4^{-T}f_k(-3)^k$ 是 $r_j(-3)^j$ 与概率列 $P_i=4^{-T}\binom Ti3^i$ 的卷积（范围外置零）。不移位时贡献 $\left|\sum r_j(-3)^j\right|=G^u$，移位 $j$ 的差至多 $2j\max P_i$，因该列单峰。以圆积分取系数，
$$
   \max P_i\le \int_0^1 \big(1-\tfrac34\sin^2(\pi t/2)\big)^{T/2}\,dt
       \le \int_0^\infty e^{-3Tt^2/8}dt\le2/\sqrt{T}.
$$

### 2.2 全部低阶修正由同一条核关系产生

在 $\mathbb Z[A,U,V]/(A^d-U)$ 中取 $A$ 次数 $<d$ 的标准代表，称为化简。化简不增加系数一范数。把
$$
 C_*=(1-A)^{T-tu}\big(p(1-A)(U-1)+q(1-A)(V-1)\big)^u
$$
化简，$p(1-A),q(1-A)$ 在此也是函数代入。得到一件属于 $J^u$ 的表，且在 $V=B^d$ 上和 $C_0$ 相等。该环也就是 $\mathbb Z[A,V]$，故
$$
                 C_*-C_0=(V-B^d)E .
$$
取 $E$ 的标准代表。以 $(V^j-B^{dj})/(V-B^d)$ 的几何和作除法，因 $V$ 次数至多 $u$，有
$$
      \|E\|_1\le u3^{du}\|C_*\|_1,\qquad
       \|C_*\|_1\le 2^T[2(\|p(1-A)\|_1+\|q(1-A)\|_1)]^u.
$$
令 $n=\deg_{U,V} C_*$（已化简）。替换 $V$ 幂时，每引进 $(2-A)^d$ 最多多一次 $U$ 幂，故 $\deg_{U,V} E\le n$。把 $E$ 在 $U=V=1$ 的 Taylor 展开截到总次数 $<u$，仍写回普通幂，得 $E_0$。逐单项式估计得
$$
                   \|E_0\|_1\le u(1+2n)^u\|E\|_1 .
$$
现取 $C=C_0+(V-B^d)E_0$ 再化简。它仍代入为 $X^T R^u$，模 $J^u$ 等于 $C_*$，并已保留 $A$ 次数 $<d$。故合格。修正项的 $U,V$ 总次至多 $u$，所以
$$
     4^{-T} S(C)\le G^u+\frac4{\sqrt T}\sum k|r_k|3^k
          +\frac{5^{d(u+1)}\,2\cdot3^d\,u^2(1+2n)^u\,3^{du}\|C_*\|_1}{4^T}.
                                                                    \tag{PM5}
$$
因 $n$ 至多随 $T$ 线性增大，例如 $n\le T+u(1+\deg R+\max(0,\deg p,\deg q))$，末项可有效压小。$C_*,p,q,R$ 的取得全是整数运算和有理 Euclidean 算法。这完成 (PM3)。原始系数一范数在 (PH1) 范围内没有任何保证，故与 P730 无冲突。

## 3. 核查和适用边界

本目录 `python3 -I -B code/phase_min.py`，用 SymPy 作一元扩展 gcd，其余表用整数运算。$1\le d\le16$ 的 16 个 (PM2) 构造逐项精确验证，其中 8 个除以 4 后还需去 2 部。72 个表的实际代入、全部低阶余数和 (PM4) 等式所需的界通过，63 个需非零修正，45 个 $u\ge2$，15 个归一预算已在下界的 1% 内。这里没有以固定 $d$ 的极限给 $\ln G$ 任何新的上界，尤其构造使用了整数 Bézout 输入。它给出逐项预算这一变分问题的准确强度。结论不依赖 parity、固定 targets 或历史，不改 P-z0 与 P-proj。
