# 从任意重的扭点整除到更高重的真点

只求 [INVERSE_JETS §1](INVERSE_JETS.md) 中的一次非零真值会浪费扭点重数。本篇把所有低阶导数一起送到大幂点。得到的大幂点消失界中只出现**次数除以重数**及**对数高度除以重数**。因此即使把原有消表式任意乘方，所得重数放大倍率仍有效。只读复核核查了 Euler 算子和开根方式。本文还用不可约因子在奇点处的判别式改善了通用指数。

## 1. 大幂点的齐次估计（P-NTAIL-837 · PROVED）

令 $L,k,m$ 是正整数，$P\in\mathbb Z[X,Y]$ 非零，总次 $\le k$，在 $A^L=(9^L,25^L)$ 处消失到至少 $m$ 阶。消失阶指最低非零 Taylor 项的总次。以 $h_0$ 记 [FIXED_LOGS §5](FIXED_LOGS.md) 的对数 Mahler 量，$\rho=k/m\ge1$。有
$$
        \boxed{\qquad L\le10^{64}\rho^{32/11}
                          (1+h_0(P)/m).\qquad}                    \tag{PM1}
$$

取 $P$ 过该点的本原有理不可约因子 $C$，各因子按重数单列。令 $e=\deg C$，$h_C=h_0(C)$，$t$ 为该因子在点上的阶。按 $t$ 加权，$e/t$ 的均值至多 $\rho$，$h_C/t$ 的均值至多 $h_0(P)/m$，因为 Mahler 对数可加且整数式的 Mahler 对数非负。两项各去掉**严格**超过两倍上界的项，去掉的总权小于总权。故可选同一 $C$ 使
$$
                  e\le 2t\rho,\qquad h_C\le2t h_0(P)/m .
$$
若 $t=1$，由 [P417 (F39)](FIXED_LOGS.md) 即得 (PM1)。

若 $t\ge2$，则 $n=\deg_Y C\ge t$。事实上 $C(9^L,Y)$ 不能恒零，否则 $C$ 是 $X-9^L$ 到符号，阶为 1。由于特征零及不可约性，
$$
                    R(X)=\operatorname{Res}_Y(C,\partial_Y C)
$$
是非零整数式。它被 $(X-9^L)^{t(t-1)}$ 整除。将 $Y$ 平移 $25^L$ 不改 resultant。Sylvester 矩阵按升幂列排，$C$ 的第 $i$ 条平移行（$0\le i<n-1$）在第 $j$ 列至少含 $(t+i-j)_+$ 次 $X-9^L$。导数的第 $i$ 条平移行（$0\le i<n$）至少含 $(t-1+i-j)_+$ 次。用 $(b-j)_+\ge(2t-1-j)_+-(2t-1-b)_+$ 对置换项求和，得下界
$$
       \binom{2t}{2}-\binom t2-\binom{t+1}{2}=t(t-1).
$$
这里允许在 $X=9^L$ 时 $Y$ 次数下降。

[FIXED_LOGS §5.1](FIXED_LOGS.md) 给 $\ln\|C\|_1\le h_C+2e\ln2$。Sylvester 各行的一范数（包括多项式系数）至多 $e\|C\|_1$。因此
$$
 t^2 L\le t(t-1)L\ln9\le h_0(R)\le\ln\|R\|_1
      \le(2n-1)(\ln e+h_C+2e\ln2)\le2e(h_C+3e).
$$
得 $L\le 8\rho h_0(P)/m+24\rho^2$，这也给 (PM1)。特别是高重单个不可约因子可以单独用最后这个较小的上界。

## 2. 碰到合适分母时的线性界（P-NTAIL-838 · PROVED）

在 §1 条件下改用 $h=\ln\|P\|_1$。若互素正整数 $a,u$ 满足
$$
      u\ge4\rho,\qquad |u\ln9/\ln25-a|\le1/(4\rho),
$$
则
$$
           \boxed{\qquad 3L/(4u)\le h/m+\tfrac12\ln(3\mathrm e u\rho)+1/4 .
                  \qquad}                                       \tag{PM2}
$$
所以 $u$ 在 $\rho$ 的常数倍以内时，$L$ 在 $h/m$ 前的因子只要常数倍 $\rho$。无条件存在 $u\le \lceil e^{1040}\rho^{16}\rceil$，但只用这个粗上界时应改用 (PM1)。存在性来自把 $0$ 到上限的整数乘 $\ln9/\ln25$ 取小数部分分等区间后取差，约分后误差至多为上限的倒数。若约分后 $u<4\rho$，则 [P396 (F30)](FIXED_LOGS.md) 给误差 $>e^{-1010}(4\rho)^{-16}/\ln5$，矛盾。

**证明。** 用权 $w=ai+uj$，取支撑最高权 $w_0$，同权中 $i_0$ 最小的一项作主项，其余同权项的横指数为 $i_1<\cdots<i_t$，有 $i_l-i_0\ge ul$，$t\le k/u\le m/4$。写 $D_X=X\partial_X,D_Y=Y\partial_Y$，$b=\lfloor m/2\rfloor$。施行
$$
    \prod_{l=1}^b(aD_X+uD_Y-w_0+l)\prod_{l=1}^t(D_X-i_l).
$$
总阶 $b+t<m$，结果在 $A^L$ 仍为零。主项乘数非零，其余存活项的 $\Delta=w_0-w\ge b+1$。乘数模除以主项乘数模，至多
$$
     \binom{\Delta-1}b (k/u)^t/t!
             \le (3\mathrm e u\rho)^{m/2}\exp(m/4).
$$
因 $a\le u$，$\Delta\le uk$，$b\ge1$ 时 $b\ge m/3$，$b=0$ 时二项式直接取 1。而真幂单项式值模的比至多
$$
     \exp\!\left(-\frac{L\ln25}u(\Delta-k/(4\rho))\right)
                                      \le\exp(-3mL/(4u)).
$$
主项系数为非零整数，三角不等式即得 (PM2)。同权项若用未经归一的次数幂逐个付费，会多出 $m\ln m$，无法统一任意重数。

## 3. 保留逆幂下的所有低阶导数（P-NTAIL-839 · PROVED）

给正整数 $L$、有限个不同的 $p>5$，取
$$
  d_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]\mid L,\quad
  1\le e_p\le\min_{z=9,25}v_p(z^{d_p}-1),\qquad q=\prod_p p^{e_p}.
$$
允许 $p\mid L$。$\theta_p$ 为与 $A$ 同约化的 $d_p$ 次单位根对（各坐标的阶可不同），令 $\gamma_p=\theta_p/A-1$，逐轴计算。由 [P406](INVERSE_JETS.md) 的提升论证，$\gamma_p\in(p^{e_p}\mathbb Z_p)^2$。

非零整式 $F(U,V)$ 的原点阶记为 $r$。取正整数 $s,k,m$，$r,m-1<s$，$n_i=i(i+1)/2$，$R=n_k+n_{s-r}-n_s>0$。要求对每处及每个 $|\alpha|=j<m$ 有
$$
    v_p F^{[\alpha]}(\gamma_p)\ \ge\ (s-j)e_p .                   \tag{PM3}
$$
方括号表示 Hasse 导数。只要求这么多位，特征零 $m$ 重当然足够。令
$$
 C=n_k\binom{Lk+s}s+\|F_{<s}\|_1,\qquad H=\ln n_k+(n_s/R)\ln C.
$$
则存在一个 $0\ne P\in\mathbb Z[X,Y]$，总次 $<k$，$\ln\|P\|_1\le H$，满足
$$
 \begin{split}
 &P((1+U)^{-L},(1+V)^{-L})=F B\bmod (U,V)^s,\qquad B\in\mathbb Z[U,V],\\
 &q^{s-j}\mid \lambda_j P^{[\alpha]}(A^L)\qquad
       (|\alpha|=j<m),\\
 &\lambda_j=L^j\prod_{p\mid(q,L)}p^{v_p(j!)}\le L^{2j}.
 \end{split}                                                       \tag{PM4}
$$

第一行沿用 [P406 (I24)](INVERSE_JETS.md) 的整数抽屉，右乘子总次 $<s-r$。左边每个矩阵元素绝对值至多 $\binom{Lk+s}s$，因为总次 $l<s$ 的一整层绝对值和为 $[T^l](1-T)^{-L(i+j)}$，且 $i+j<k$。故 $C$ 确实界住各行的一范数。抽屉中 $B$ 不能单独给非零解，因非零 $F B$ 的初阶小于 $s$。使用二项式替代 $(Lk+s)^s$ 是为了能任意增大 $m$。

固定一处，在 $\gamma_p$ 展开第一行。总次 $\ge s$ 的误差在第 $j$ 层逐项至少给 $(s-j)e_p$ 位，收敛因为 $\gamma_p$ 两坐标都在 $p\mathbb Z_p$ 中。(PM3) 对乘 $B$ 也成立。所以左侧在该中心有相同精度。要读取 $P(A^L+(Z_1,Z_2))$，逐轴将局部增量换为
$$
      (1+\gamma_{p,i})\Big((1+Z_i/A_i^L)^{-1/L}-1\Big).
$$
这是特征零形式逆映射，只取有限截断，因 $(1+\gamma_{p,i})^{-L}=A_i^L$。若 $p\nmid L$，每一项 $p$ 整，可用非负整数逼近 $-1/L$。若 $p\mid L$，第 $a$ 项的分母在 $p$ 处最多为 $a v_p(L)+v_p(a!)$ 位。相乘取总次 $j$ 时由多项式系数 $j!/\prod a!$ 为整数，损失至多 $jv_p(L)+v_p(j!)$。读数只用原先次数 $\le j$ 的项，得 (PM4)。最后 $v_p(j!)=\sum_{l\ge1}\lfloor j/p^l\rfloor\le j$。若所有 $p\nmid L$，可直接取 $\lambda_j=1$。

## 4. 任意倍率的原点重数（P-NTAIL-840 · PROVED）

沿用 §3。令正整数 $v,M,m$ 满足
$$
           \ln q\ge L/v,\qquad k=24v M m,\qquad s=6v k.
$$
假设非零整数式 $F$ 满足 (PM3)。记
$$
         H_F=\ln\max(1,\|F_{<s}\|_1),\quad
         E=H_F/m+144 v^2 M\ln(10L),\qquad \rho=24vM .
$$
则
$$
 \boxed{\quad \operatorname{ord}_0 F\ge M m\qquad \text{或}\qquad
              L\le10^{72} v^{54/11} M^{32/11} E .\quad}            \tag{PM5}
$$
若有 §2 对 $\rho$ 的一组 $a,u$，(PM5) 中第二项可改为
$$
                3L/(4u)\le 300v^2 E+\tfrac12\ln(3\mathrm e u\rho)+1/4 .
                                                                    \tag{PM6}
$$
对每一组这样的分母都成立。

**证明。** 设 $r<Mm$。则 $R\ge k^2/2-rs\ge k^2/4$，$n_s/R\le144 v^2$。由
$\binom{Lk+s}s\le(\mathrm e(1+Lk/s))^s\le(4L)^s$，$\ln(2n_k)\le2k$，$s\ge6k$，得到
$$
                        H\le 300v^2 m E .
$$
若 $H>mL$，两个替代上界均已成立。否则对 (PM4) 的每个 $j<m$，
$$
 \ln|\lambda_j P^{[\alpha]}(A^L)|\le
        2j\ln L+H+kL\ln26
       \le(3m+4k)L<(6k-m/v)L\le(s-j)\ln q
$$
（零的对数取 $-\infty$）。这里用了 $(1+25^L)^k\le26^{kL}$。故每个读数为零，$P$ 在 $A^L$ 至少 $m$ 重。以 $h_0(P)\le H$ 用 (PM1)，因 $10^{64}\cdot24^3\cdot301<10^{72}$，便得 (PM5)。改用 (PM2) 给 (PM6)。

### 4.1 在真实幂点同时应用（P-NTAIL-841 · PROVED）

设整式 $P_0\ne0$ 总次 $\le B$，$\ln\|P_0\|_1=h$。先取一个正整数 $j$。若 $P_0$ 在各 $\theta_p^j$ 至少 $m$ 重，则用
$$
              F(U,V)=P_0(9^j(1+U)^j,25^j(1+V)^j)
$$
满足 (PM3)，$H_F\le h+j B\ln50$。这一步没有把 $v$ 换成 $jv$，仍在同一个 $A^L$ 读取。原点阶正是 $P_0$ 在 $A^j$ 的阶，局部变换在特征零可逆。若只知完整的本原轨道 $\Theta$，要求 $(j,d_p)=1$ 对所有 $p$ 成立即可。这允许运行多个 $j$，并不要求真点各次幂重合。

进一步取奇数 $b\ge1$，$(b,j)=1$，$(bj,d_p)=1$ 对所有 $p$ 成立。假设 $P_0$ 在所有 $\theta_p$ 的完整有理共轭中至少 $m$ 重。置
$$
 E_{j,b}=(b^2h+jbB\ln50)/m+144 v^2 M\ln(10L).
$$
若
$$
                 L>10^{72} v^{54/11} M^{32/11} E_{j,b},            \tag{PM7}
$$
则
$$
       \boxed{\quad
       \operatorname{ord}_{\epsilon A^{j/b}} P_0
                 \ge\lceil M m/b^2\rceil\qquad(\epsilon\in\mu_b^2).
                  \quad}                                         \tag{PM8}
$$
也可令 (PM6) 在 $E=E_{j,b}$ 时失效以取代 (PM7)。

事实上用下式定义非零的整式 $P_b$：
$$
             P_b(X^b,Y^b)=\prod_{\epsilon\in\mu_b^2}
                                    P_0(\epsilon_1 X,\epsilon_2 Y).
$$
平移不变性使每个指数被 $b$ 整除，共轭不变性和代数整性使每个系数为整数。总次 $\le b B$，$\ln\|P_b\|_1\le b^2h$。每颗 $\theta_p^j$ 至少有一个 $b$ 次根仍在同一个原轨道上，故 $P_b$ 在该点至少 $m$ 重。对 $P_b$ 用上一段，得 $\operatorname{ord}_{A^j}P_b\ge M m$。全部 $b^2$ 个根 $\epsilon A^{j/b}$ 由 [P722](CARTIER.md) 同样的 Kummer 证明互为有理共轭，那里用到底数的指数与 $b$ 互素，这里正是 $(j,b)=1$。于是每点阶相同，并且它们的和是 $P_b$ 在 $A^j$ 的阶。这证明 (PM8)。未要求 $p\nmid b$，因为在扭点处只作特征零操作。

## 5. 检验与缺口

在本目录运行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/power_multiplicity.py
```

以 $L=1,2,3,9$ 检验 192 个平移后的 resultant，96 个在指定横坐标降次，另核 211 组 Euler 参数、15057 个整数幂间隔、344 个同权项代价。用 fibrekit 的准确阶，在 $L=3,5,7,9,15,21,35,45,77,105$ 逐处测试，令
$$
   Z=9^L(1+U)^L-1,\qquad T=25^L(1+V)^L-1 ,
$$
取 $(Z+T)^{m-r}((25^L-1)Z-(9^L-1)T)^r$。对 99 套系统取有理核、逐行清分母及检验 (PM4)，共 1638 个非零读数，1251 次正阶，其中 278 次有 $p\mid L$。小例未出现非取 $\lambda_j$ 不可的读数，故没有把这一分母界当作最优。另查 64 组常数和舍入。用两级首一 resultant 计算 16 个次幂范数，检验所得次数、整系数一范数及真点阶。另查 321 个准确阶扭点的开根分支，其中 55 个有 $p\mid b$。未声称真实小例满足巨大的充分门槛。

只涉及真实阶、同一个扭点的特征零重数以及真幂点的高度。对每个 parity、任意固定 targets 和先前历史均可原样使用，不以 P-z0 或 P-proj 换取节省。$M$ 可以任意指定，代价在 (PM5)–(PM7) 中完全给出。若 $m$ 很大，这比只取一份精度或只能逼近 $2m$ 的放大强。**还没有**证明存在一件在这些扭点高重消失而有某个真点低于 (PM8) 的短式。尤其将一件在真点已经高重的整式乘方不会违反此界。故尚未给出 T。
