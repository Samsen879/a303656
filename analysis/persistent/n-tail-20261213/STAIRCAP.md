# 带每端 H/L 上限的约数平方和

## 1. 从原 (9) 构造一个更小的正核（P-NTAIL-40 · PROVED）

使用 [TARGET.md §2](TARGET.md) 的原 schedule C 和 $\bar w_p=1/H_p$，沿用 [ENERGY.md §1](ENERGY.md) 与 [GROWTH.md §1](GROWTH.md) 记号。同轮的 top 为 $q$，$D_p=[h_p,g_p]=r_p L_p$，$r_p$ 为奇数且所有素因子小于 $q$。令
$$
 c_p=H_p/L_p\in[1,r_p],\quad
 F(e)=e/I(e),\quad b(e)=\sum_{a\mid e}\mu(e/a)F(a),\qquad
 b_c(e)=\left(b(e)-\frac{(e-c)_+}{I(e)}\right)_+ .              \tag{S1}
$$
这里 $c$ 是实数，不指 parity。$F(1)=b(1)=1$；$b$ 乘性，$b(\ell)=\ell/I(\ell)-1>0$，$b(\ell^k)=(\ell-1)\ell^{k-1}/I(\ell)$ 当 $k\ge2$。每个 $b_c(e)$ 随 $c$ 单调不减且至多 $b(e)$。

**引理。** 对所有奇数 $d\ge1$、实数 $c\ge1$，
$$
 \frac{\min(d,c)}{I(d)}\ \le\ \sum_{e\mid d}b_c(e)
 \ \le\ \min\left(\frac d{I(d)},c\,\tau(d)\right),             \tag{S2}
$$
其中 $\tau(d)$ 是约数个数。更强地，若每个 $0\le w(e)\le b(e)$，且对每个奇 $d$ 都有 $\sum_{e\mid d}w(e)\ge\min(d,c)/I(d)$，则每个 $w(e)\ge b_c(e)$。即在这个约数展开类内，对所有 $c$ 的削减均已逐项最优。

**证明。** 当 $d\le c$ 时求和得到 $F(d)$。否则按 $d$ 归纳。若有真约数 $a\mid d,\ a\ge c$，用归纳和非负性，约数和至少 $c/I(a)\ge c/I(d)$。若没有，所有真约数上的项都未扣减，而 $d$ 本身至多被扣 $(d-c)/I(d)$，同样成立。上界用 $0\le b_c(e)\le b(e)$、$b(e)\le F(e)$，故也有 $b_c(e)\le c/I(e)\le c$。最后，取 $d=e$，只将真约数上 $w(a)$ 放宽到 $b(a)$ 就得 $w(e)\ge b(e)-(e-c)_+/I(e)$。再用非负性，得到最优性。这里最优的含义限于 (S2) 的下界及逐系数上限，不是说所有二阶矩界中都最优。

对每个有限面板和非负权 $\lambda_p$，定义
$$
 X_{q,e}(z)=\sum_{\substack{p:\ \mathrm{top}(p)=q,\ e\mid r_p\\b_{c_p}(e)\ge z}}
 \frac{\lambda_p I(r_p)}{H_p}\quad (0<z\le b(e)),\qquad
 \mathcal K(\lambda)=\sum_q\kappa_q\sum_{e\in\mathcal R_q}
 \int_0^{b(e)} X_{q,e}(z)^2\,dz .                               \tag{S3}
$$
$\mathcal R_q$ 是奇的、素因子严格小于 $q$ 的正整数集，含 1。也写 $\mathcal K(V)$ 表示权为面板的指示函数。令 $B(\lambda)$ 是对 (9) 的**有序项**乘 $\lambda_p\lambda_t$、对角乘 $\lambda_p^2$ 后的原归一化费用。$A_D(\lambda)=\sum_{p:D_p=D}\lambda_p D/H_p$。有
$$
 B(\lambda)\le\mathcal K(\lambda)\le\mathcal E(A(\lambda)).      \tag{S4}
$$
而且两个比较都**逐项**成立，含交叉及对角。

**证明。** 在同轮令 $d=\gcd(r_p,r_t), u=\gcd(m_p,m_t),v=\gcd(n_p,n_t)$。从 (E4) 取最小值，$H_pH_t C^*_{pt}\le d$，因为至少一条长轴给出 $u$ 或 $v$，二者都整除 $d$。又取 $p$ 端含完整 top 幂的轴，例如 $h_p=L_pm_p$，可得 $uH_p/h_p\le H_p/L_p$。同理对 $t$，故
$$ H_pH_t C^*_{pt}\le\min(d,c_p,c_t). $$
将 $I([r_p,r_t])$ 写为 $I(r_p)I(r_t)/I(d)$。对 $c=\min(c_p,c_t)$ 用 (S2)，左侧正好可控制 (9)，中项是
$$ \sum_{e\mid d}\min(b_{c_p}(e),b_{c_t}(e)). $$
这是两个指示函数在 (S3) 的积分。右侧取 $d/I(d)$ 就是 (G2)。每个比较都保留 $\kappa_q$。对角 $p=t$ 仍用 (E4)，$H_p^2 C^*_{pp}=c_p$。若 $h_p=g_p$ 和 $h_t=g_t$，三种费用相等。若两端仅有 $H=D$，后两种仍相等，第一次可能有损失。全程按最大允许价格计，零目标、所有低位和所有先前固定 targets 都在范围内。

**对角损失的大小。** 原 (G2) 对角是 (9) 的 $D_p/H_p$ 倍；由 (S2)，新对角最多是 (9) 的
$$ \min(D_p/H_p, I(r_p)\tau(r_p)) $$
倍。例 $p=1930728203,\ (h,g)=(332999,298597),\ D=965364101,\ q=223$，两种真实比值分别为 $2899$ 和 $13874716/998997$。不能直接把 (G2) 的 $d$ 换成 $\min(d,c_p,c_t)$ 就使用 Cauchy。本篇使用的是经 (S2) 放宽后的正平方和。

## 2. 四亿前缀（P-NTAIL-41 · FINITE COMPUTATION）

置 $A$ 为 $10^7<p\le400000000$ 的全部惰性素数，P-NTAIL-13 已给 $B_A<0.002790843004144$。重新筛出 $10336320$ 个素数，对每个 $e\mid r_p$ 登记一次，共 $63813399$ 项，$63513548$ 项的 $b_{c_p}(e)>0$。下表末列向上到 $10^{-15}$，总数另行取整。

| top | 素数 | 轮数 | 登记项 | 正项 | $\mathcal K$ 上界 |
|---|---:|---:|---:|---:|---:|
|3|2|1|2|2|0.000000000000002|
|5–31|4858|9|205500|204313|0.000581918938562|
|37–97|49135|14|1614751|1606839|0.002206912063345|
|101–997|838960|143|13649247|13592075|0.003672645168143|
|1009–9973|2040203|1061|18444043|18363177|0.000404637522082|
|大于 9973|7403162|2082588|29899856|29747142|0.000021902437981|

$$
 0.006888016128942<\mathcal K(A)<0.006888016130113,\qquad
 0.015614485089505<\mathcal E(A(A))<0.015614485090761 .
$$
第二个量的 $A(A)$ 指前缀按 $A_D$ 聚合，和 P-NTAIL-36 的独立逐对桶区间相交。两者之间的差没有从原始 $B_A$ 扣第二次。

**算法。** 相同 $q$ 内按 $c_p$ 降序。每条约数行记录此前所有该行 $w_t=I(r_t)/H_t$ 之和 $s$。由于 $b_c(e)$ 随 $c$ 增，添加 $p$ 的贡献正好是
$$ \kappa_q b_{c_p}(e) w_p(2s+w_p) . $$
这一步含此前两方向及本次对角，自身 $b_{c_p}(e)=0$ 时后续也为零。旧量以 $b(e)$ 代替。若 $I(e)=U/V$ 用逐因子分子分母之积，不要求约分，则 $b(e)=J/U$，且
$$ b_{c_p}(e)=\frac{\min(L_p J,(V H_p-L_p(Ve-J))_+)}{L_p U}. $$
$J$ 的局部因子在一次幂为 $\ell V_\ell-U_\ell$，更高幂为 $V_\ell\varphi(\ell^a)$，其中 $\varphi$ 为 Euler 函数。程序在 $w_p$、$w_p(2s+w_p)$、最终贡献上分别以二进格 $2^{-56},2^{-78},2^{-72}$ 向两边取整。和及乘法对各输入单调，降序只比较整数交叉积。

**规模。** `code/staircap.cpp` 共用 `exterior.cpp` 已检的奇素数筛及阶删除。$D\le(p-1)/2$，乘法先约分，限制的上端点至多 $1100000000$，所有 $2D$ 适合 32 位。前 10 个奇素数之积超过 $550000000$，所以 $U\le4^{10}, V\le3^{10}, J\le Ve$。$L_pe\le D$，其余涉及 $L_p U\cdot 192$ 及 $VH_p$ 的项均小于 $2^{64}$。格点乘加有 128 位溢出检查，累重及各转换也实际检查。无浮点断言依赖。

## 3. 连同参考行扣除的充分条件（P-NTAIL-42 · CONDITIONAL）

固定 $Y=400000000$，$V_M$ 为所有惰性 $p>Y,\ D_p\le M$。取 (S3) 中的权为 $V_M$ 的示性函数，记行和 $X_{q,e;M}(z)$。它仅用实际阶，同一 $D,H$ 的项可用 (H1) 的不同惰性因子数相加，或对相同 $D,H$ 的全部 $(h,g)$ 合并。以下每一行有一个与 $M$ 无关的参照值
$$
 T_{q,e}=\sum_{\substack{a\ge1,\ r\in\mathcal R_q\\e\mid r}}
 \frac{I(r)}{rq^a} U(rq^a) ,                                   \tag{S5}
$$
这里只用 [GROWTH.md (G12)](GROWTH.md) 的 $U$。它对所有 $(q,e)$ 都有显式有限式。令 $\sigma=s_q/2,\ y_\ell=\ell^{\sigma-1}$，由局部几何级数
$$
 T_{q,e}=\frac{1}{64\log q\sqrt{\kappa_q q P(q,s_q)}}
 \prod_{3\le\ell<q}\left(1+\frac{I(\ell)y_\ell}{1-y_\ell}\right)
 \prod_{\ell^j\Vert e}\frac{I(\ell)y_\ell^j}{1+(I(\ell)-1)y_\ell}. \tag{S6}
$$
两个乘积均按素数。$U$ 的 $q^{1-\sigma}-1$ 正好被 $a$ 的求和抵消。将同一 $T_{q,e}$ 用于 $0<z\le b(e)$ 的全行，(G2) 的正展开与 (G13) 给
$$
 \sum_q\kappa_q\sum_{e\in\mathcal R_q} b(e) T_{q,e}^2
 =\mathcal E(U)<1/64^2 .                                        \tag{S7}
$$

**唯一新增假设 $S_{\rm cap}$ 逐字。** 对每个正整数 $M$，以 $V_M$ 及 (S1)、(S3)、(S6) 计算，有
$$
 \mathcal R_M=\sum_q\kappa_q\sum_{e\in\mathcal R_q}
 \int_0^{b(e)}\left(X_{q,e;M}(z)-T_{q,e}\right)_+^2 dz
 \le (120/1000)^2 .                                              \tag{S8}
$$
尽管 (S7) 涉及无限几何列，(S8) 对每个 $M$ 只须有限多个非空行。每个积分为有限阶梯和，$b_c(e)$ 为有理断点，$T_{q,e}$ 为显式可计算实数。

**推论 $S_{\rm cap}\Rightarrow$ T。** 由 $X\le T+(X-T)_+$ 及 (S7)，在带权平方和中对两部分作三角不等式，得 $\sqrt{\mathcal K(V_M)}<x=1/64+120/1000$。任意有限后段包含在某个 $V_M$ 中。前段内用原 (9) 界，在交叉项才用 (S4) 及 (S3) 的 Cauchy，得到
$$
 B_V\ \le\ 0.002790843004144+2\sqrt{0.006888016130113}\,x+x^2
 <0.043697125893<0.044.                                         \tag{S9}
$$
所以结合 P-NTAIL-04 的旧集重放可得 (N)。式中第二项已经包含两个方向。此处没有从 $B$ 本身假设正定性，没有删任何真实解线，也没有假定之前的低位在扭曲概率下独立。

**和前一充分条件的关系。** (S8) 的左端至多为 (G16) 的左端。证明时对每个 $D$ 依 $c_p$ 递减，依次从 $D/H_p$ 中扣去累计最多 $U(D)$，余权比例记 $\lambda_p\in[0,1]$。于是每个 $(q,e,z)$ 行内被扣的量至多 (S5)，行内剩余量支配 $(X-T)_+$。按 (S4)，$\mathcal R_M\le\mathcal K(\lambda)\le\mathcal E(R(M))$。实际上在每个 $D$ 中，固定 $e,z$ 的参与者按上述排序恰为一个前缀，故此次扣除对所有行同时实现了该 $D$ 内能扣的最大量。在 (S8) 还允许不同 $D$ 的空余相互补充。由 (G15)，凡被该节的指数上限全部接纳的成员，单独取时不产生剩余。P-NTAIL-43 已否定 (G16) 的门槛，(S8) 仍须另判。

## 4. 重放与边界检验

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra code/staircap.cpp -o .work/staircap
timeout 540 .work/staircap 10000000 400000000 > .work/cap400.txt
cmp .work/cap400.txt code/receipts/cap400.txt
python3 -I -B code/staircap.py
python3 -I -B code/staircap_check.py .work/staircap .work/cap400.txt code/receipts/ex400.txt
python3 -I -B code/staircap_pool.py code/receipts/native200.csv
```

主收据 SHA-256 为 `97178fa0de428d3f323534189fbae4864ff07a570626f999fa4e392142aefbd8`。`staircap.py` 对 $d\le399$ 的全部奇数及 4 个较大奇数检查合计 1323 个折点，两个真实面板和一个含分数权的混合面板对照全部 pair 与积分；另查 4 个互不整除的大例。`staircap_check.py` 以原 fibrekit 重算 5 个小窗，换求和顺序后逐格复核 4 个二进输出。`staircap_pool.py` 对所有 $3\le\ell<100$ 的素数在指数 $0$ 到 $8$ 验证 (S6) 局部式与 (S7)，用有理替代值测试两个真实面板和一个形式面板的行扣除。最后复核 (S9) 的印出常数。$D\le200001$ 的 $V_M$ 只有 2 个素数，top 不同，**未扣**的 $\mathcal K(V_M)<0.000000004914983956$。未将此数外推到无穷。
