# 多个扭点方向同时加精度

这里沿用 [P455](ANGULAR_RANK.md) 的真实扭点与 Ramanujan 行。新条件是在每个方向的截断环里**允许加一个过真点的倍式**。这样一次升到精度 $s$，若消失初阶为 $r$，每个共轭点的维数代价从 $s(s+1)/2$ 降至至多 $rs$。为使局部整除和全局高度同时成立，用随阶数增长的整数系数盒。只读研究建议把倍式的系数和公共多项式放进同一组整数抽屉。

## 1. 整数精度分配（P-NTAIL-865 · PROVED）

记 $A=(9,25),\ L\ge1,\ e\ge2$ 整数，$A^L=(9^L,25^L),\ J=1+\ln(2e),\ n_j=j(j+1)/2$。取任意有限个不同的轨道
$$
  O=\{(\xi^a,\xi^b):\operatorname{ord}\xi=t\},\qquad
   t\ge1,\ \gcd(a,b,t)=1,\quad d=d_O=\varphi(t).
$$
$a,b$ 取非负代表。指定两两互素的整数 $q_O>1$，要求各 $p^\nu\Vert q_O$ 处存在单位 $z$ 使
$$
    z^t=1\bmod p^\nu,\quad\operatorname{ord}_p z=t,\quad
                        A^L=(z^a,z^b)\bmod p^\nu .                \tag{OD1}
$$
$z$ 可随素数而变。记 $W=W_O=\ln q_O/(dL)$。每个轨道给非零整式 $G=G_O$，实数 $B=B_O\ge e,\ T=T_O\ge J$，使
$$
        G(A^L)=0,\quad \deg G\le B,\quad \ln\|G\|_1\le110T.
$$
令 $r=r_O=\operatorname{ord}_{\theta}G$（任一 $\theta\in O$），$\beta=\beta_O=T+r(1+\ln(B/r))$，$r=0$ 时加项作零。由 [SHIFT_SPACE §2.1](SHIFT_SPACE.md) 的圆分不可约性，轨道大小为 $d$ 且初阶相同。

对各轨道独立给正整数 $s=s_O$，令
$$
 \delta_O=d(n_s-n_{(s-r)_+})\le d s r,\qquad
             d\le e^2,\qquad \sum_O\delta_O\le e^2/4 .
$$
则有同一个 $0\ne P\in\mathbb Z[X,Y]$，使
$$
 \boxed{\quad \deg P<e,\qquad
   \ln\|P\|_1\le3J+\frac{500}{e^2}\sum_O d s^2\beta,\qquad
                           \prod_O q_O^{s}\mid P(A^L).\quad}     \tag{OD2}
$$
此处尚未排除 $P(A^L)=0$。

### 1.1 乘法表

每个轨道用环
$$
 R_O=(\mathbb Z[Z]/(\Phi_t(Z)))[U,V]/(U,V)^s,\qquad
         X=Z^a(1+U),\quad Y=Z^b(1+V).
$$
按普通基 $Z^k U^iV^j$，$0\le k<d,\ i+j<s$，秩为 $M=d n_s$。有理化后乘 $G$ 的像维数为 $M-\delta_O$。事实上底域为 $\mathbb Q(\xi)$，未截断时最低齐次式相乘不消失，故核恰由次数 $\ge(s-r)_+$ 的各层组成。取乘法表中任意极大无关列族，保留原来的整数列。只允许 $H_O$ 在这些列对应的基向量上取系数。

要求各环里 $P-G_O H_O=0$。输出 $U^iV^j$ 的系数 $Y_{ij}$ 用 $d$ 个整数表示，
$$
          \operatorname{Tr}(Z^\ell Y_{ij}),\qquad 0\le\ell<d.
$$
因每个 $Z^m$ 的迹是模至多 $d$ 的整数（按阶从全部单位根的和递减真约数），这些行都是整数。若全零，按所有本原根构成的 Vandermonde 可逆，所有共轭值均为零，原环系数为零。此证明也适用于偶阶和 $t=1$。

### 1.2 高度

记 $n=n_e$。取一个共同正整数 $M_0$，给 $P$ 的 $n$ 个系数各取 $0,\ldots,M_0-1$。当 $r>0$ 时取 $w=\lceil B/r\rceil$，否则取 $w=\lceil B\rceil$。给 $H_O$ 在层 $h=i+j$ 的每个保留系数独立取 $0,\ldots,M_0 w^h-1$。不同轨道只共享 $P$ 的系数。

对输出层 $l$ 的一行，可能值所在区间长度至多
$$
   M_0 w^l\left[d n(1+1/w)^e+
                  d^2\|G\|_1(1+1/w)^B\right].
$$
第一项逐单项式应用二项式定理。对第二项，固定 $G$ 的一个单项式 $X^uY^v$ 后，从目标 $U^iV^j$ 往回取来源 $U^{i-i'}V^{j-j'}$，其权比为 $w^{-i'-j'}$。合计至多 $(1+1/w)^{u+v}$，再付来源 $Z$ 的 $d$ 个选择和迹的 $d$。取去掉部分列后的绝对和仍满足此界。

由 $d,n\le e^2,\ B/w\le\max(1,r)$，含端点的整数个数至多 $M_0 w^l\exp(120T+3r)$。将所有行的上界相乘，与输入盒大小比较。每一层的**全部**乘法列数恰等于该层行数，故失去的权至多是未选列的 $\delta_O s\ln w$。因 $n_s\le s^2,\ r\ln w\le r(1+\ln(B/r))$（$r=0$ 时两端为零），有
$$
    M(120T+3r)+\delta_O s\ln w\le125d s^2\beta.
$$
取
$$
     M_0=\left\lfloor\exp\left(
            \frac{125\sum d s^2\beta}{n-\sum\delta_O}\right)\right\rfloor+1 .
$$
输入数严格大于全部输出数。取同输出的两个输入之差。若差中 $P=0$，各乘法表选列的无关性迫使 $H_O$ 的差全为零，矛盾。由 $n-\sum\delta_O\ge e^2/4$ 和 $\|P\|_1\le n(M_0-1)$ 得高度界。

### 1.3 保留全部素数幂

在 (OD1) 中 $p\nmid t$。逐位用导数 $t z^{t-1}$ 为单位，将 $z$ 提到模 $p^{s\nu}$ 的 $t$ 次根，仍记作 $z$。真约数对应的全部圆分式模 $p$ 非零，故 $\Phi_t(z)=0\bmod p^{s\nu}$。令
$$
        Z=z,\quad U=9^L z^{-a}-1,\quad V=25^L z^{-b}-1 .
$$
$U,V$ 都是 $p^\nu$ 的倍数，给出了从 $R_O$ 到模 $p^{s\nu}$ 的求值。等式右侧 $G_O H_O$ 在此求值为零，因为 $G_O(A^L)=0$。故 $p^{s\nu}\mid P(A^L)$。按互素性相乘即得 (OD2)，未清任何可能被 $p$ 整除的分母。

## 2. 各轨道可付的平方和（P-NTAIL-866 · PROVED）

沿用 (OD1) 和 $G_O$ 的条件。设 $1000J\le H\le L$，且
$$
 \text{没有 }0\ne P\in\mathbb Z[X,Y],\quad
             \deg P<e,\quad\ln\|P\|_1\le H,\quad P(A^L)=0 .       \tag{OD3}
$$
每个 $r=0$ 的轨道有 $W\le110T/L$。取所有满足
$$
        t\le e^2,\quad r\ge1,\quad
        W>10^4 r/e,\qquad W>3\cdot10^6\beta/(eH)
$$
的轨道，记为 $\mathcal I$。则
$$
             \boxed{\quad\sum_{\mathcal I}d W^2/\beta<10^7/H.\quad}  \tag{OD4}
$$

**证明。** 若 $r=0$，乘 $G(Z^a,Z^b)$ 在 $\mathbb Z[Z]/(\Phi_t)$ 上的行列式非零，是 $d$ 个共轭值的积。用伴随矩阵作用于 1，得行列式在该元生成的理想里。对 (OD1) 给的 $z$ 求值，$q_O$ 整除行列式，而模至多 $\exp(110dT)$。

每个轨道有 $dW\le6\sqrt t$。取方盒 $0\le i,j\le\lfloor\sqrt t\rfloor$ 中两个不同的格点使 $ai+bj$ 模 $t$ 相同。两单项式在 $A^L$ 的值之差被 $q_O$ 整除，由底数的素因子不同，此差非零，模不超过 $225^{L\sqrt t}$。

反设 (OD4) 不成立。若有单项至少为 $10^7/H$，只取此项。否则取刚达到此界的前缀，故和 $S$ 至多 $2\cdot10^7/H$。在所取子族对每个轨道置
$$
         y=16e W/(S\beta),\qquad s=\lfloor y\rfloor .
$$
前缀情形 $y>16\cdot3/20=2.4$。单项情形 $y=16 e/(d W)\ge16/6$，包括越界任意大的单项。都有 $y/2\le s\le y$，因而
$$
 \sum d s W\ge8e,\quad
 \sum\delta_O\le\sum d s r\le16e^2/10^4,\quad
                 \sum d s^2\beta\le256 e^2/S.
$$
由 (OD2)，$\ln\|P\|_1\le3J+.0128H\le.016H$。由 (OD3)，整数 $P(A^L)$ 非零。按整除下界和普通求值上界，
$$
      8eL\le\ln |P(A^L)|\le H+(e-1)L\ln25<4eL,
$$
矛盾。

## 3. 一条小曲线上的全部方向（P-NTAIL-867 · PROVED）

取 $C\in\mathbb Z[X,Y]$ 本原、有理不可约，$C(A^L)=0$，总次数 $e\ge2$，令 $T=J+h_0(C)$，$h_0$ 为对数 Mahler 量。若 $L\ge10^4 eT$，则存在同一非零整数倍式 $G$，$\deg G\le3e,\ \ln\|G\|_1\le110T$，使得任意 (OD1) 轨道族都有
$$
 \boxed{\begin{split}
       r=0&\ \Longrightarrow\ W\le110T/L,\\
 \sum_{\substack{t\le e^2,\ r\ge1\\ W>10^4 r/e}}
       \frac{d W^2}{T+r(1+\ln(3e/r))}&<10^8 e/L .
 \end{split}}                                                     \tag{OD5}
$$
**证明。** 用 [P432 (G1)](GRAM_MULTIPLE.md) 取 $G$。置 $H=L/(10e)\ge1000T$。若 (OD3) 有反例，取其经过 $A^L$ 的本原有理不可约因子。其 Mahler 对数至多 $H$，因次数 $<e$ 与 $C$ 不相伴。由 [P848 (MB3)](MAHLER_BRANCH.md)，
$$
     2L\ln9\le2e(\ln(2e)+2(T+H))< L,
$$
矛盾。取 $B=3e$。对 $r\ge1$ 有 $\beta\le T+2Jr\le3rT$，故 $3\cdot10^6\beta/H\le9000r$。由 (OD4) 即得。

## 4. 反查

本目录重放

```sh
python3 -I -B -S code/orbit_drawer.py
```

用 fibrekit 的惰性素数表生成真实模点。对 254 个乘法表直接以整数消元核对余维，216 个缺秩。4050 行核对带权绝对和，2080 个核向量逐个求 $P(A^L)$ 验证整除，其中非零值 1855 个、同时有多个方向 707 个、含素数幂 177 个、精度至少 3 的 1448 个。高次素数幂样本包括人为提升 $L$ 的情况。程序的行界测试用 $w=\lceil e/\max(1,r)\rceil$ 和 $(1+1/w)^{3e}$，与证明同一行估算，未以小例的核向量高度代替抽屉上界。另验 11655 个短差及 75 组模拟前缀，包括 18 个单项超过两倍门槛的输入。

目前 (OD5) 在每个方向扣除 $10^4 r/e$，下文需把这些初阶合并。此处全为底数算术，任意固定 targets 和全部先前 targets 都不改变断言。P-z0 无须删线，P-proj 未传递投影界。没有由算术质量直接宣布 (9) 或 (N)。
