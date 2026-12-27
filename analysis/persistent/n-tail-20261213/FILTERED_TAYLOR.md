# 把高精度模条件归到真幂点的 Taylor 系数

[FREE_VALUES](FREE_VALUES.md) 的精度截至 $e_p$。[LABEL_BASIS](LABEL_BASIS.md) 允许分别指定各个位置，但没有升到 $p^{2e_p}$。这里把精度倍数 $s$ 放到任意大，允许移心，给出在小次数整式中实现全部局部读数的充分必要条件。只在本篇使用 $t=D^{.998}$，比 $D/K$ 小一个实幂量级。

## 1. 较小的次数窗口（P-NTAIL-905 · PROVED）

设 $K=\ln D\ge10^8$，$D$ 为整数。$A=(9,25)$，$\mathcal P$ 是任意有限惰性素数集，$p>5$，
$$
 d_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]=3^a5^b\in(D/2,D],
 \quad e_p=v_p\gcd(9^{d_p}-1,25^{d_p}-1),\quad W=\sum_p e_p\ln p .
$$
保留关系格最短无穷范数 $\ge D^{.32}$ 的素数。P769 对舍去部分有 $54D^{.96}$ 上界。令 $\theta_p$ 为与 $A$ 匹配到 $e_p$ 位的 $d_p$ 次单位根对，$\Gamma_p=\langle\theta_p\rangle$。置
$$
 t=D^{.998},\quad L=\lceil t\rceil,\quad
 R=(2^{33}K^{20}D/t)^6<D^{.0121}.
$$
取 P794 (LA1) 的全表 $\mathcal T$，参数用这里的 $R$，即取全部
$$
 Z^b=A^a\xi,\quad a\in\mathbb Z,\quad b\ge1,\quad(a,b)=1,\quad
 |a|\le2R^2,\quad b\le2R,\quad \operatorname{ord}\xi\le2R^2 .
$$
此处 $a,b$ 与阶的两个指数无关。每个当地嵌入下全表约化互异，匹配任意 $\eta\in\Gamma_p$ 一位即匹配到 $e_p$ 位。任取 P780 证明给出的 $\mathcal V$，其支撑包含于 $\mathcal T$。有 (LA4) 的共同正整数 $C$ 和各轨道整式 $J_{\mathcal O}$，$C$ 在每个 $p$ 都是单位，且
$$
 N=|\mathcal T|\le R^{12},\qquad
 \deg J_{\mathcal O}\le N,\qquad
 \ln(C+\max_{\mathcal O}\|J_{\mathcal O}\|_1)\le R^{60}.
                                                                  \tag{FT1}
$$
对于每个**未匹配** $\mathcal T$ 的 $(p,\eta)$，存在整式 $U_{p,\eta}$，满足
$$
  U_{p,\eta}|_{\mathcal T}=0,\qquad
  U_{p,\eta}(\eta)\equiv1\bmod p^{e_p},\quad
  U_{p,\eta}(\zeta)\equiv0\bmod l^{e_l}\quad
       ((l,\zeta)\ne(p,\eta),\ \zeta\in\Gamma_l),
$$
$$
             \deg U_{p,\eta}\le 5t/2,\qquad
                 \ln\|U_{p,\eta}\|_1\le 5t/4 .                  \tag{FT2}
$$

### 1.1 检查放宽点表所需的指数

P780 已允许这里的窗口。P784 的 (HP2) 两行仅用 $r,X\le R$，同一证明给每个支撑点的接触质量 $M(Z)\ge t-R^3$，且无边界点。这里 $M$ 是 P784 按全部嵌入平均、每处截至 $e_p$ 的量。对非特殊点有
$$
   [\mathbb Q(Z):\mathbb Q],h(Z)\le R,\quad Z\notin A^\mathbb Q\mu_\infty^2
           \ \Longrightarrow\ M(Z)<D^{.961}.
$$
详核 P792 所需改动如下。秩二情形 P786 给 $10^4K^2R^4\sqrt D$。秩三、四时 P789 改在 $(\lfloor3K\rfloor/20,\lfloor3K\rfloor]$ 选开根素数，P659 给对数和至少 $\lfloor3K\rfloor/10$。坏素数的对数和仍至多
$\ln(30R^2)+4\ln(8\cdot10^8 R^4)$，小于此界。P790 的开根分解与 P791 的投影不变，仍取最小素数幂 $f\ge D^{.3075}$ 如 P792 §5。代入该处的表长 $<D^{.923}$、次数 $<D^{.231}$、对数一范数 $<20K$，由 (KF3) 每个 $d_p$ 的费用不超过
$$
       40K^2D^{.923}+20K(3K)^4+8(3K)^3R^3D^{.9235}.
$$
乘 $4K^2$ 仍小于 $D^{.961}$，用 $\ln K/K\le\ln(10^8)/10^8$。故支撑点全特殊。P794 用 $b\mid2[\mathbb Q(Z):\mathbb Q]$ 和 $\varphi(\operatorname{ord}\xi)\le R$ 得所需包含。约化分离及 (LA3) 只需 $32R^7< D/2$。P795 的投影与 Bézout 证明对本表原样适用，因 $2R^{30}<D/2$。这给 (FT1)。

对 $(p,\eta)$ 用 P796 证明中的某个 $H_j$，它在 $\mathcal T$ 消失、在 $\eta$ 为单位，次数 $N$，对数一范数 $\le R^{20}$。按 P780 只在该处填 $H_j(\eta)^{-1}$，其余填零，允许这样做是因为该处 $\beta=0$。所得式乘 $H_j$，次数至多 $2L+N$，对数一范数至多 $t+20K+R^{20}$，即 (FT2)。不要求其余位置的 $\beta$ 为零。

## 2. 逐级 Taylor 值（P-NTAIL-906 · PROVED）

取任意整数 $s\ge1$。每个位置 $(p,\eta)$ 选一个中心 $z_{p,\eta}\in\mathbb Z_p^2$ 满足 $z_{p,\eta}\equiv\eta\bmod p^{e_p}$，允许全体中心同时任意移动。给任意 $J\in\mathbb Z[X,Y]$。在每个位置，对 $i+j<s$ 给定读数
$$
       f_{p,\eta,i,j}\in\mathbb Z/p^{(s-i-j)e_p}.
$$
求整式 $F$，要求
$$
 \begin{split}
  &\operatorname{ord}_{Z}(F-J)\ge s\qquad (Z\in\mathcal T),\\
  &[u^iv^j]F(z_{p,\eta}+(u,v))\equiv f_{p,\eta,i,j}\pmod{p^{(s-i-j)e_p}} .
 \end{split}                                                       \tag{FT3}
$$
**唯一相容条件**为在匹配 $\mathcal T$ 的位置，$J$ 已经给出同一组读数。若相容，则可同时做到
$$
         \deg F\le\max(\deg J,3st),\qquad
         \|F\|_1\le\|J\|_1+\exp(2st).                             \tag{FT4}
$$
特别地所有不相交素数、标签都可用不同的右端，术语“任意”包括对先前已知数据的任意依赖。

### 2.1 局部理想与修正

在 $\mathbb Z_p[u,v]$ 中令 $\mathfrak a=(p^{e_p},u,v)$，则读数为零等价于移心后落入 $\mathfrak a^s$。中心改动 $p^{e_p}$ 的倍数保持这个理想。若 $Z$ 与 $\eta$ 匹配，P905 给同精度匹配，扩到当地整数环后，$F-J$ 在 $Z$ 展开只含总次至少 $s$ 的项。移回指定中心，每个低次项的赋值至少 $(s-i-j)e_p$。这是必要性，包括 $Z$ 不在底域的情形。

在未匹配处取 (FT2) 的 $U$。$U^s$ 在其余所有位置移心后均属于相应的 $\mathfrak a^s$，在表上有真重数至少 $s$。在本处 $U^s$ 的常数项为单位。按总次递增解
$$
     U(z_{p,\eta}+(u,v))^s B(u,v)
       = f(u,v)-J(z_{p,\eta}+(u,v))\bmod(p^{se_p},(u,v)^s),
$$
其中 $f$ 的各项任取提升。令 $B(u,v)$ 总次 $<s$。换回 $X,Y$ 后再将**普通单项式**系数取模 $p^{se_p}$ 的非负代表，所得整式 $\widetilde B$ 仍合格。于是 $J+\sum U^s\widetilde B$ 满足 (FT3)。

对每颗素数在 $[0,\lfloor\sqrt{d_p}\rfloor]^2$ 中取一个非零差向量 $w$，使 $\theta_p^w=1$，按字符值抽屉可得。因 $9,25$ 乘法独立，$p^{e_p}$ 整除 $A^w-1$ 的非零分子，故 $e_p\ln p\le6\sqrt D$。又 $\sum e_p\ln p\le3KD$，位置个数 $<D^3$。于是修正部分次数至多 $5st/2+s-1$，一范数的对数至多
$$
     5st/4+6s\sqrt D+2\ln(s+1)+3K<2st .
$$
这给 (FT4)。仅有某点上 $U\equiv0\bmod p^{e_p}$ 时，$U^s$ 的 $r$ 阶系数一般只有 $(s-r)e_p$ 位，例如 $U=p^{e_p}+u,\ s<p$。证明未把一阶系数也算成 $se_p$ 位。

## 3. 单个真点上没被其它位置看到的部分（P-NTAIL-907 · PROVED）

取原本的扭点作中心。在 $\mathbb Z[U,V]$ 中任给总次 $<s$ 的 $B$，令 $c_s=C^{2s-1}$。记 $\Delta_p=\theta_p-A$。对 $1\le m\le s$，以下条件等价。

1. 每个 $p$ 和 $|\alpha|<m$ 满足
$$
         v_p B^{[\alpha]}(\Delta_p)\ge(s-|\alpha|)e_p.            \tag{FT5}
$$
2. 有整式 $F$，$F(A+(U,V))\equiv c_s B(U,V)\bmod(U,V)^s$，并在**所有** $\eta\in\Gamma_p$ 满足
$$
       v_p F^{[\alpha]}(\eta)\ge(s-|\alpha|)e_p
                       \quad (|\alpha|<m).
$$
这里还可要求 $\deg F\le3st$，
$$
         \|F\|_1\le \exp(2st)+\exp(sD^{.74})\|B\|_1.              \tag{FT6}
$$
方括号记 Hasse 导数，即普通平移展开的系数。特别 $m=1$ 只需在指定位置验一个值。

从 2 到 1 用 $p\nmid c_s$ 和 (FT3) 的必要性。反向写
$$
    S_s(T)=\sum_{j=s}^{2s-1}\binom{2s-1}j T^j(C-T)^{2s-1-j}.
$$
它被 $T^s$ 整除，与 $c_s$ 模 $(T-C)^s$ 相同。用 $J=S_s(J_{\{A\}})B(X-9,Y-25)$。该式在 $A$ 有指定截断，在其它表点均为 $s$ 重。$\theta_p$ 是每个 $p$ 唯一与 $A$ 匹配的位置。在所有未匹配处将 (FT3) 全填零，在匹配处照 $J$ 填，应用 P906。次数用 $2sN+s$，一范数除 $\|B\|_1$ 后用 $(C+2\|J_{\{A\}}\|_1)^{2s-1}26^s\le\exp(sD^{.74})$，即 (FT6)。

### 3.1 双精度的秩

取 $s=2,m=1$，$B=uU+vV$。定义
$$
   \mathcal L=\{(u,v)\in\mathbb Z^2:
          (u,v)\cdot\Delta_p/p^{e_p}=0\bmod p^{e_p}\ \text{对全部 }p\}.
$$
它的指数正好 $e^W$，因为每个向量 $\Delta_p/p^{e_p}$ 至少一项是单位，按中国剩余可同时给出任意右端。具体的方向为
$$
    \frac{\theta_{p,i}-A_i}{p^{e_p}}
          \equiv -\frac{A_i}{d_p}\cdot
                  \frac{A_i^{d_p}-1}{p^{e_p}}\pmod{p^{e_p}} .
$$
这是在 $A_i$ 展开 $\theta_{p,i}^{d_p}=1$，$p\nmid d_p$。因此所有在 $A$ 为零且在各 $\Gamma_p$ 模 $p^{2e_p}$ 消失的整式的梯度皆在 $\mathcal L$。反过来每个这样的格向量乘同一 $C^3$ 均可作梯度，代价为 (FT6)。

例如 $\lambda_i$ 为 $\mathcal L$ 的第 $i$ 个逐次极小值（向量一范数），$H_i$ 为实现 $i$ 个独立梯度所需的最小最大整式一范数，整式满足上述两个消失条件且总次至多 $\lfloor6t\rfloor$。则
$$
           \ln\lambda_i-21t\le\ln H_i
                  \le\max(4t,\ln\lambda_i+2D^{.74})+\ln2 .
$$
左边用常系数范数到梯度的一范数算子界 $6t\,25^{6t}$，右边代 (FT6)。只要两向量独立便有 $\lambda_1\lambda_2\ge e^W$。若强制两件极短的独立梯度，障碍已经集中于一张二维格。若将模消失换成在整张**复**扭点表真消失，第二方向的构造不再成立。

## 4. 核查与限制

本目录运行 `python3 -I -B -S code/filtered_taylor.py`。在 fibrekit 的周期上取扭点提升及其移心，小规模逐处做 294 次单点修正，含 $e=2,4$ 的人工厚度，只检验当地代数。10584 份分层读数通过，其中 9665 项在其它位置仅有部分精度。128 次两端截断检查。20 颗真实惰性素数的共同指数有 199 bits，300 组双精度方向测试通过。另核五组大参数余量。没有构造巨大参数下的整式，存在性仍使用 P780 的格论。初验将开根素数上界放到 $2K$，P789 的坏素数乘积上界超过可用余量，已改为 $3K$。

以上为原生双阶算术，适用于所有给定 targets、全部先前 targets 和 parity，不牵涉 P-z0、P-proj。将模精度倍增本身未给 $W$ 的上界。尤其高精度的局部价格可能已经由一般系数格支付，不能再把所有其它标签的次数重复算作额外独立障碍。
