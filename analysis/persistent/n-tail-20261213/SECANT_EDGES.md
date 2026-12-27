# 割线的三个端点

[SPV6](SECANT_PIVOTS.md) 以形式子式的整份高度控制系数，要求 $\ln a$ 大于 $m^2\ln D$ 量级。这里把允许的 $m$ 扩大到接近 $\ln a/\ln D$，并保留显式损失。用到只读研究提出的三处统一换元。限制方法的范围仍是 P876–877，不对别的整除法下判断。

## 1. 三次同型展开（P-NTAIL-879 · PROVED）

取 [P878](SECANT_PIVOTS.md) 的任意 $m$ 列，设其形式子式 $F(X,Y)$ 非零。沿用 $r=\binom m2,\ m\ge2$。置 $R=4(D+m)$，记 $X,Y,X-Y$ 在 $F$ 中的次数（各自能整除的最大幂）为 $u,v,w$，则 $u+v+w\le r$。下表每行的 $F_*(z)$ 都等于
$$
      \det_{0\le s<m,\ h=1,\ldots,m}
                \big([T^s](1+zT)^{A_h}(1+T)^{B_h}\big).
$$
其中第 $h$ 列指标写作 $(i,j)$。

| $F_*(z)$ | $A_h$ | $B_h$ | 零点阶 $u_0$ |
|---|---:|---:|---:|
| $F(z,1)$ | $i$ | $j$ | $u$ |
| $F(1,z)$ | $j$ | $i$ | $v$ |
| $(-1)^rF(1-z,1)$ | $i$ | $-i-j$ | $w$ |

最后一行对原变量代入 $-T/(1+T)$，截到 $T^{m-1}$，三角变换的对角为 $(-1)^s$。负指数只在形式幂级数里使用。

令 $K=(k_1<\cdots<k_m)$ 枚举从 $\bigcup_h[B_h,B_h+A_h]$ 选的整数列。定义
$$
  D_K=\det_{h,j}\binom{A_h}{k_j-B_h},\qquad
  V_K=\frac{\prod_{i<j}(k_j-k_i)}{\prod_{s=0}^{m-1}s!},\qquad
  \sigma(K)=\sum_j k_j-\sum_h B_h .
$$
二项式下标越界时取零。$V_K$ 为正整数，因为它是 $\binom{k_j}{s}$ 的行列式，负整数上用多项式定义也为整数。由 $1+zT=(1-z)+z(1+T)$ 和矩阵积的子式展开，
$$
     F_*(z)=(1-z)^{\sum A_h}
         \sum_{D_K\ne0}D_K V_K
                  \left(\frac z{1-z}\right)^{\sigma(K)} .        \tag{SE1}
$$
确有可取的 $K$，否则 $F_*$ 恒零。每个非零 $D_K$ 至少有一个非零排列积，故 $0\le \sigma(K)\le\sum A_h$。

顺序扫描所有整数列标，从小到大选能增加秩的列，取得 $K_0$。对任一非零 $D_K$，每一前缀的列秩都至少为该前缀中 $K$ 的元素数，因此 $k_j\ge k_{0,j}$。只有 $K_0$ 的和最小，所以 $\sigma(K_0)=u_0$，首个系数 $c_*=D_{K_0}V_{K_0}$。对 $\ell=\sigma(K)-u_0\ge1$，有
$$
  1\le |c_*|\le R^{4r},\qquad
  \boxed{\quad \left|\frac{D_K V_K}{c_*}\right|_\nu
                     \le R^{u_0+3m\ell}\quad}                    \tag{SE2}
$$
对任一有理处 $\nu$ 成立。确实 $|D_K|\le m!D^{u_0+\ell}$，$|D_{K_0}|\le m! D^{u_0}$。至多 $\ell$ 个位置改变，所以 $V_K/V_{K_0}$ 约去相同的差后，分子、分母各至多 $m\ell$ 个不超过 $2D$ 的整数。用 $m!\le R^m$，$m+\ell+m\ell\le3m\ell$。有限处只需用约分前的分母，实处用分子。首项用 $m+u_0+r\le4r$。

若 $0<|z|_\nu\le 1/a$ 且 $a\ge R^{2u_0+10m}$，则
$$
 \begin{cases}
 |F_*(z)|_\nu=|c_*|_\nu |z|_\nu^{u_0} &\text{有限处},\\
 |F_*(z)|\ge |c_*|\,|z|^{u_0}/4 &\text{实处}.
 \end{cases}                                                    \tag{SE3}
$$
同一 $\ell$ 至多 $m^\ell$ 项，因可把每次增加 1 的位置依次记录。首项以外相对模之和至多
$\sum_{\ell\ge1}(2m R^{u_0+3m}/a)^\ell<1/2$。剩下的因子 $(1-z)^{\sum A_h-u_0}$ 在有限处为单位，在实处模至少 $1-mD/a>1/2$。

## 2. 不用知道 gcd 的保留项（P-NTAIL-880 · NEGATIVE STRUCTURAL）

取 P878 实际的 $a=9^L,\ b=25^L,\ \mathcal S=\{\infty,3,5\}$。记 $U=(a-1)/a,\ V=(b-1)/b$，对非零子式记 $P=\sum_{\nu\in\mathcal S}\ln|\Delta|_\nu$。无附加条件即有
$$
             P\ge(u+v+w)(\ln a-\ln(10L)).                       \tag{SE4}
$$
因为 $F=X^uY^v(X-Y)^w F_1$ 中 $F_1$ 是整式，$F_1(U,V)\in\mathbb Z[1/15]$ 非零，三处对数和非负。三个线性因子的三处对数和依次是
$\ln(a-1)-v_5(a-1)\ln5,\ \ln(b-1)-v_3(b-1)\ln3,\ \ln(b-a)$。用 P878 的二项展开以及 $a-1,b-1,b-a\ge a/2$。

若 $a\ge R^{2\max(u,v,w)+10m}$，则形式非零已经保证真实非零，且
$$
 \begin{split}
 P&\ge(r-v-w)\ln a+(r-u)\ln b
                 -(u+v)\ln(5L)-12r\ln R\\
  &\ge r(\ln a-\ln(5L)-12\ln R).                               \tag{SE5}
 \end{split}
$$
这里 3 处用 $F(1,V/U)$，5 处用 $F(U/V,1)$，实处用 $F(1-z,1)$，$1/(2a)\le z=1-U/V\le1/a$。各自满足 (SE3)。有限处的首项共损失不超过 $8r\ln R$，实处 $V^r z^w/4\ge 2^{-2r-2}a^{-w}$，再用 $r\ge1$ 即得。若 $i$ 各不同、$j$ 各不同、$i+j$ 也各不同，则三个端点均是非零 Vandermonde 值，故在 $a\ge R^{10m}$ 下有 $P\ge r(\ln a+\ln b-12\ln R)$。

在全列满行秩时，合并前两式，对 P876 的量有
$$
 \boxed{\quad
   \ln a\ge20m\ln R\quad\Longrightarrow\quad
   R_{\mathcal S}(M)\ \ge\
       \min\left(r,\frac{\ln a}{4\ln R}\right)
                       (\ln a-\ln(10L)-12\ln R).\quad}          \tag{SE6}
$$
确实若某个非零子式未达 (SE5) 的条件，则 $u+v+w\ge\max(u,v,w)>\ln a/(4\ln R)$，用 (SE4)。若括号非正，直接用三处价格非负。与 P877 合用时，到 $r\le\ln a/(4\ln R)$ 仍保持全 $r$ 份的下界，再大时只给所写截断。**不推出**在下界较弱处就能构造低费用的基。

## 3. 反查和重放

本目录中执行

```sh
python3 -I -B -S code/secant_edges.py
```

直接重插 $F$，对每行以五个整数点核 (SE1)，枚举 5038 个非零 $D_K$，核 4492 个有理比的既约分子与分母。共 546 个展开，其中 107 个首阶严格大于只按相同起点两两计的值。182 个真实子式用 $L=180$ 整数核 (SE4)–(SE5)。另有 6 个较大 $m=52,80,105$ 的解析样本，列为 $(i,0)$ 或 $(2i,i)$，$0\le i<m$。换基成 $1,(W-1),\ldots,(W-1)^{m-1}$ 立即给 $F=X^r$ 或 $(2X+Y)^r$，程序检查每一份的真实价格。这 6 件都已超出 (SPV5) 的条件。附查 (SPV3) 的 91 对互补子式和 9 个缩放体积，Gram 矩阵先清分母后取整行列式。

以上没有变动 targets、揭示历史、P-z0 或 P-proj，未用猜测的阶分布给尾部定价。
