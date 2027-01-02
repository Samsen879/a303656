# 在每个联合同余类里扣掉已知均值

## 1. 从第一窗起的平滑估计（P-GRH-51 · CONDITIONAL）

假设如下。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

令 $X=2^j,\ j\ge38$，用三角形权
$$
       \psi(y)=(1-|\log_2 y|)_+,\qquad
       \sum_{j\ge38}\psi(N/2^j)=1\quad(N\ge2^{38}).
$$
这里只把**计数检验**分窗，原 (12) 的轮和历史不变。以下均令 $M$ 为正奇数，$N=2M+1$。给 $m\le X$ 正奇数，$u,v\mid m$，求和 $\mathscr T(m,u,v)$ 为 [SPLIT §1](SPLIT.md) 的同一条件 $m\mid M,\ u\mid M/h_p,\ v\mid M/g_p$，在所有惰性素数 $p=N$ 上加权 $\psi(p/X)\log p$。$\mathscr L(m,u,v)$ 为其模型版本，即在 $m\mid M$ 的全部奇数上加权 $\psi(N/X)L(M)/(uv)$，$L$ 如 [CALIBRATION (194)](CALIBRATION.md)。写
$d=uv\varphi(m),\ c=3^{1-1/u}5^{1-1/v},\ \xi=1/(4\log 2)>.36$。则
$$
 \begin{split}
  |\mathscr T(m,u,v)-\xi X/d|&\le
                       (2.02\log(2dc)+.70)\sqrt X,\\
  |\mathscr L(m,u,v)-\xi X/d|&\le10\sqrt X/(uv).
 \end{split}                                                       \tag{201}
$$
第一行只对 $(m,u,v)$ 的 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及其加 $i$ 的扩域的 Dedekind zeta 调用 GRH。第二行不需要零点输入。

**证明。** 第一行用 SPLIT (7)–(8)，改用本节权。其 Mellin 变换为
$$
      W(s)=\frac{2^s+2^{-s}-2}{(\log2)s^2},\quad
      W(0)=\log2,\quad W(1)=1/(2\log2).
$$
该式由两段积分得出，反演只需 SPLIT §3.2 中的三个正部。$W$ 在 $\Re s=2$ 上的二次衰减常数取 100 仍成立，且 $\psi(1/X)=0$，故逐对换序、Gamma 差和 (7) 原样成立，$0\le J\le1/(2d)$。在上述两域的 GRH 下按 SPLIT §4 的重数计算，在临界线上
$$
        |W(1/2+i\gamma)|\le\min(.701,5.95/(1/4+\gamma^2)).
$$
第一项用 $W(1/2)$，第二项取分子绝对值。取 $\beta=3,\ s_0=7/2$，则 (8) 的乘子不超过 $(5.95+8.75\cdot.701)/6<2.02$。右端不超过 $\log(2dc)+.12$，由 $\pi>3.1$ 和 $\log(35/62)+2/7+2/5<.12$。

从系数和回到有理素数时，按 SPLIT §2.2，对于每个奇素数，非零差系数必须对应整数 $\equiv3\bmod4$，所以其偶次幂没有贡献。奇素数的所有真高幂至多 $(2X)^{1/3}\log(2X)<.425\sqrt X$，因为底数至多 $(2X)^{1/3}$，每个底数的总对数权不超过 $\log(2X)$。坏素数一次项、2 的幂和 $J$ 总计至多 $\log(30m)+\log(2X)+1<.001\sqrt X$。两处都只需在 $2^{38}$ 检查，对 $X$ 的比值随后递减。其余素数由 P98 (Z1) 倒回分裂条件。因此 $2.02\cdot .12+.425+.001<.70$ 足够。

第二行把 $\psi(N/X)$ 按 $X2^{-s}<N\le X2^s$ 的指示在 $0\le s\le1$ 上积分。按 (195) 的证明，每一层长度换成 $X(2^s-2^{-s})$。单一奇倍数格仍只有至多 1 的取整误差，且 $d'>X/m$ 时奇倍数 $md'$ 都不在区间，该层相应主项至多 $1.5 X/(4md')$。因此仍由 $\sqrt{X/(md')}$ 支配，合计误差不变。长度的积分等于 $XW(1)$，除以 $2uv\varphi(m)$ 即给所需主项。

## 2. 联合类中的总权之比

取任意三个奇正整数 $K,U,V$，$U,V\mid K,\ K\le X$，记 $B=KUV$，$\ell(B)$ 为整数 $30B$ 的二进长度。置
$$
 c_K=\begin{cases}
        4/3,& 3\mid K,\quad9\nmid K,\quad 3\nmid UV,\\
        1,&\text{其余},
       \end{cases}
 \quad
 \boxed{\quad
       c_K B\,(2.02\cdot.7\cdot\ell(B)+.70+10.04)
                                   \le .00144\sqrt X .\quad}        \tag{202}
$$
用 $J_9=M/h,\ J_{25}=M/g$，按
$$
              (\gcd(M,K),\gcd(J_9,U),\gcd(J_{25},V))=(D_0,A_0,B_0)
$$
分组，三参数允许 $D_0\mid K,\ A_0\mid U_0=(U,D_0),\ B_0\mid V_0=(V,D_0)$。**同一分类**适用于形式阶 $h,g\mid M$。每个类 $\sigma$ 有两种非负质量。

* 真质量 $R_{j,\sigma}$ 在该类中的惰性素数 $p=N$ 上加 $\psi(p/X)\log p$。
* 模型质量 $P_{j,\sigma}$ 在所有奇数 $M$ 和所有正约数对 $h,g\mid M$ 上，限该类，加
$$
              \psi(N/X)L(M)\,\frac{\varphi(h)\varphi(g)}{M^2}.
$$

则当 (202) 成立时，每一类（含 $U=1$ 或 $V=1$ 的选择）都有
$$
         \boxed{\quad P_{j,\sigma}>0,\qquad
               .996\le R_{j,\sigma}/P_{j,\sigma}\le1.004 .\quad}     \tag{203}
$$

**证明。** 类指示为以下三个约数和之积。
$$
   \sum_{r\mid K/D_0}\mu(r)\mathbf1_{D_0r\mid M},\qquad
   \sum_{s\mid U_0/A_0}\mu(s)\mathbf1_{A_0s\mid J_9},\qquad
   \sum_{t\mid V_0/B_0}\mu(t)\mathbf1_{B_0t\mid J_{25}} .
$$
第一项成立后 $J_9,J_{25}\mid M$ 保证后两式只须截在 $U_0,V_0$。模型里，给定 $M$，两阶按 $\varphi(h)\varphi(g)/M^2$ 分配，因此两半指数可被 $u,v$ 整除的总比例恰为 $1/(uv)$，这里 $u,v\mid M$。对每个展开项用 (201)，**此处 GRH 正好用于 $(m,u,v)=(D_0r,A_0s,B_0t)$ 的上述两域**。这些参数是奇数，$u,v\mid D_0,\ d\le B$。主项同为 $\xi X\lambda$，其中
$$
 \lambda=\frac{1}{\varphi(D_0) A_0 B_0}
    \prod_{\ell\mid K/D_0}
    \left(1-\frac{1}{\ell-\mathbf1_{\ell\nmid D_0}}\right)
    \prod_{\ell\mid U_0/A_0}(1-1/\ell)
    \prod_{\ell\mid V_0/B_0}(1-1/\ell).
$$
非零项数为
$H=2^{\omega(K/D_0)+\omega(U_0/A_0)+\omega(V_0/B_0)}$。
有
$$
                        H/\lambda\le c_K KUV .
$$
对后两乘积，每个素数用 $2/(1-1/\ell)\le\ell$，连同 $A_0,B_0$ 得 $U_0,V_0$。第一乘积的 $\ell\mid D_0$ 时同样，否则用 $2(\ell-1)/(\ell-2)\le\ell$ 对 $\ell\ge5$。仅有 $\ell=3,\ 3\nmid D_0$ 时需 4 而不是 3。若 $9\mid K$，$K/D_0$ 中的 $3^2$ 足够；若 $3\mid UV$ 则 $UV/(U_0V_0)$ 至少 3。其余用 $c_K$。最后 $\varphi(D_0)\le D_0$。

设 $E=2.02\cdot .7\cdot\ell(B)+.70$。模型误差至多 $10 H\sqrt X$，真误差至多 $E H\sqrt X$，因为 $\log(2dc)\le\log(30B)\le.7\ell(B)$。由 (202)，
$$
 \left|\frac R P-1\right|
   \le\frac{(E+10)c_K B}{.36\sqrt X-10c_K B}\le .004,
$$
且分母严格正。此处 $R,P$ 表示本类质量，不是逐素数的比值。

### 2.1 一个可固定的选择

令 $K=U=V$ 取 $1,3,5,\ldots,b$ 的 lcm，$b$ 为不超过 $j^2$ 且通过 (202) 的最大正奇数。在 $j=38$ 已可取 3。随 $j$ 增大所有固定奇整数最终都整除 $K$。例子如下。

| $j$ | 38 | 48 | 56 | 64 | 96 | 128 | 256 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $b$ | 3 | 3 | 5 | 5 | 9 | 15 | 27 |
| $K$ | 3 | 3 | 15 | 15 | 315 | 45045 | 5019589575 |

## 3. 抽去一整类的常数部分

给定任意非负算术权 $W(M,h,g)$，可含检验参数 $t$。在每个 $j,\sigma$ 里按以上模型取
$$
       \overline W_{j,\sigma}=
         \frac{1}{P_{j,\sigma}}
          \sum_{\text{该类}} \psi(N/X)L(M)
              \frac{\varphi(h)\varphi(g)}{M^2}
                             \frac{W(M,h,g)}{\log N}.
$$
在真素数上用真实两阶，省略其下标。由 (203) 有
$$
 \begin{split}
   \sum_{p=N}\psi(p/X)W(M,h,g)
   &\le1.004\sum_\sigma P_{j,\sigma}\overline W_{j,\sigma}+
                    \operatorname{Err}_j(W),\\
   \operatorname{Err}_j(W)
      &=\sum_{p=N}\psi(p/X)
           \left(W(M,h,g)-(\log p)\overline W_{j,\sigma(p)}\right).
 \end{split}                                                       \tag{204}
$$
这里 $p=N$ 的求和只取惰性素数；模型求和中连 $D=1$ 及 $N$ 合数也按 (189) 的改写取到。$\operatorname{Err}$ 在每个类中完全消掉任何与 $\log N$ 成正比的检验。模型中各类此误差期望严格为零。允许正式计价时把 $N\le2^{38}$、$D\le300001$ 等标签的 $W$ 置 0，**分母 $P$ 和真总权 $R$ 不删这些标签**，特别是首窗的左肩。若目标是上界，首项也可将 $W$ 放大后另计。负的 $\operatorname{Err}$ 分量不取绝对值。

该式确实只剩 (190) 型的分裂误差。给 (190) 取校准版，并用权 $\psi(N/X)(W-\log N\,\overline W_{j,\sigma})$。模型项按定义为零，故对 $M$ 相加即为 $\operatorname{Err}_j(W)$。不用对同一窗的各系数分别假定随机性。

## 4. 检查

本目录运行 `python3 -I -B -S code/atoms.py`。用有理数核最早窗与各变换常数，遍历 $K\le61$ 的全部 $U,V$ 及 2940 个类，11216 个非零项，逐一核主项和 $H/\lambda$ 界。六种模数组、$3\le M<1025$ 上检验模型总概率 5466 次，真素数用模幂和 fibrekit 阶序交叉核集合展开 14694 次。另核 $38\le j<2100$ 的对称选择和边界。此处小数值检验不替代诸数域的 GRH。
