# 大轮按约数和零线方向合计

## 1. 角度在不完整时仍可计费（P-GRH-95 · PROVED）

不使用 GRH。采用 [RAYS §§1–2](RAYS.md) 的原 schedule C 和 D-CRIT (12)，任意有限惰性素数面板、任何共同 parity，每颗的目标固定于全部低位与行，历史包括新旧两集。只对所需的一个子面板 $P$ 计费。写 $a_p=I(r_p)/D_p,\ k_p=D_p/n_p,\ n_p=(h_p,g_p)$，并取 [MIXED §1](MIXED.md) 中的 $\gamma_p$，即 $D>300001$ 用 (173)，否则 $D/H$。$E_p^+$ 用 [SELECTOR (312)](SELECTOR.md) 前面的单颗上界，允许向上取整。

对每个 $e\mid r_p$，令 $v=(e,n_p)$，取非负 $R_{pe}$ 满足
$$
 \begin{split}
 R_{p1}&\ge a_p\min(\gamma_p,E_p^+/n_p),\\
 R_{pe}&\ge a_p\,\Lambda(e)
          \min\left(\gamma_p,\frac{\sqrt{p v}}{n_p},
               \sqrt{\frac{k_p}{e}+\frac{v E_p^+}{n_p^2}}\right)
                       \quad(e>1),\\
 \Lambda(e)&=\frac{\sqrt{e\varphi(e)}}{I(e)j(e)},\qquad
 j(e)=\sum_{m\mid e}\mu(e/m)\frac m{I(m)} .
 \end{split}                                                      \tag{316}
$$
可以分别取不同的足够上界，无需各分支有同一个舍入。每个 $q,e$ 任选一张以零线方向 $\theta_p(e)$ 为输入的表，输出编号 $\sigma_{pe}$。**相同方向必须同号，不同方向可以同号。** 也可全同号。对每颗取 $A_p\ge a_p$，$s_p$ 为该 parity 的零目标活跃标志。置
$$
 R_{qe}^*=\sum_{\substack{p\in P:\ q_p=q\\ e\mid r_p}}R_{pe},\qquad
 L_{qe,b}=\sum_{\substack{p\in P:\ q_p=q,\ e\mid r_p\\ \sigma_{pe}=b}}
                   s_p(A_p-R_{pe})_+ .
$$
则该子面板在原历史中的平方费用至多
$$
 \boxed{\quad \sum_{q,e}\kappa_q j(e)
            \left(R_{qe}^*+\sqrt{\sum_b L_{qe,b}^2}\right)^2 .\quad} \tag{317}
$$
用 $s_p=1$ 也成立。给素数各乘非负权时，将 $A_p,R_{pe}$ 都乘相应权。若要对零、非零分别取权，$A_p$ 可乘零权，$R_{pe}$ 可独自乘非零权，只要照式重算正部。

### 1.1 为什么对大轮有效

在低位 Haar 函数 $D\tau_p$ 中，只看最小公共分母恰为 $e>1$ 的所有 Fourier 分量。对非零目标，合计平方模有三个上界。

1. 投到 $e$ 时，整份平方模至多 $e\gamma_p^2$，见 [CAPPED (184)](CAPPED.md)、[UNIFORM §4](UNIFORM.md)。
2. 由坐标周期可用的频率数至多 $(e,h_p)(e,g_p)=e v$，每个系数模至多 $\sqrt p/n_p$，见 (313)。这里排除了常频率。
3. 沿用 SELECTOR §1.2 的比值计数，对这**一颗**取 $u=(h_p,e),\ v'=(g_p,e)$，有 $uv'=ev$，从而整份平方模至多 $k_p+ev E_p^+/n_p^2$。

用 [RAYS §2.2 (164)](RAYS.md) 的非负向量，第二种类型在 $e$ 的带权范数至多 (316) 右端，第一种类型在同一 $e$ 取零线上的一个单位方向乘 $s_pa_p$。旋转原始方向得到零化方向是双射，所以仍按 $\theta_p(e)$ 合并。$e=1$ 只有常数。每颗活跃且实际为零时，留下该方向上不超过 $(A_p-R_{pe})_+$ 的部分，余向量范数不超过 $R_{pe}$。实际非零则整颗归入余向量。三角不等式和非负合并即得 (317)。这个证明先对同一个逐对的真实 Haar 内积用 (164)，在零零对把相合的**所有分母**合并后才得到 $j(e)$，没有将适应后的测度当成独立 Haar，也没有对分母逐项假设折扣。对非负目标份额的末句相同。

### 1.2 方向编号

实际只用 $q\ge37$。给定一个小整数 $L$，对每个 $\ell\mid e$ 取 $m$ 为不超过 $L$ 且整除 $e$ 的最大 $\ell$ 幂。若 $m>1$，取模 $m$ 的方向 $\theta_p(m)$，若第一坐标能归一为 1 就记第二坐标 $y$，否则归一第二坐标后记 $m+x$。整数代表取 $0,\ldots,m-1$。若 $m=1$，只记模 $\ell$ 的方向属于第一坐标为零、第二坐标为零、两者非零的哪一类，分别用 1、2、3。由 SELECTOR §1.2，归一与类型判断分别由 $\ell\mid D/g,\ \ell\mid D/h$ 决定。程序在 $r_p$ 的最大可用幂上直接逐项检验幂剩余，向较低层约化，因归一的单位坐标不变而结果相同。相同的 $\theta_p(e)$ 必定在每个 $\ell$ 上有相同记录。将各 $\ell$ 与其记录代入代码中确定的 23 bit 映射再异或，亦保持这一性质。**不需要**异或后的编号单射或独立均匀。$s_p=0$ 的贡献本来为零，可以跳过编号。

程序的 parity 位取 $2\mathbf1_{p=1\bmod3}+\mathbf1_{p=2,3\bmod5}$。为自足起见，$3^D=3^{(p-1)/2}$，因 $C$ 奇且 $3^{2D}=1$，5 同样。对 $a=3,5$，把 $aj,\ 1\le j\le(p-1)/2$ 的模 $p$ 代表换成绝对值最小的有符号代表，绝对值互异，连乘可得 $a^{(p-1)/2}=(-1)^s$，$s$ 为负号数。$a=3$ 时 $s=\lfloor p/3\rfloor-\lfloor p/6\rfloor$，在 $p=7,11\bmod12$ 时分别为奇、偶。$a=5$ 时
$s=\lfloor p/5\rfloor-\lfloor p/10\rfloor+\lfloor2p/5\rfloor-\lfloor3p/10\rfloor$，在 $p=1,3,7,9\bmod10$ 分别为偶、奇、奇、偶。故 parity 01、10、11 分别合并位值 $(1,3),(2,3),(1,2)$。00 时没有活跃零线。

### 1.3 整数定价

令 $S=2^{64}$、$J=2^{20}$、$F=2^{30}$。以下 $A,G,R$ 都是整数。用 [GRAM §1](GRAM.md) 的 $G=\lceil S a_p\gamma_p\rceil$，另取 $A=\lceil S a_p\rceil$，$E$ 按 SELECTOR §3.1，$z=\lceil1024\sqrt p\rceil$。置
$$
    T=\lceil A z/(1024 n_p)\rceil,\quad
    C'=\lceil A^2 E/n_p^2\rceil,\quad K=A^2 k_p .
$$
单独在 $e=1$ 取 $R=\min(G,\lceil AE/n_p\rceil)$，在 $e>1$ 取
$$
 \begin{split}
 V&=\min(G^2,T^2 v,\lceil K/e\rceil+v C'),\\
 R&=\lceil\lceil\sqrt V\rceil \Lambda^+(e)/F\rceil .
 \end{split}
$$
$\Lambda^+(e)$ 从 $F$ 起，按升序质因子逐次乘以下有理数（每个先乘 $F$ 向上再除以 $F$），每乘完一次再向上取整：
$$
 \frac{\ell-1/2}{\ell-I(\ell)}\ \ (\ell\Vert e),\qquad
 \frac{\ell-1/2}{\ell-1}\ \ (\ell^2\mid e).
$$
分子不小于 $\sqrt{\ell(\ell-1)}$，故 $\Lambda^+(e)\ge F\Lambda(e)$。实际取 $A_p=A/S,\ R_{pe}=R/S$ 即逐项满足 (316)。$T^2v$ 若超过 128 位，直接采用有限的另两项，且可先用 $\min(T,G)^2 v$。先按 $e$ 聚合 $R$，再按 $(e,\sigma_{pe})$ 对正部整数作四次 radix sort 和同号求和。最后一个根号向上到整数，赔率乘 $J j(e)$，共同分母为 $2^{148}$。$q>31$，故 $\kappa_q=1$。标签、除法及 $j(e)$ 的整数取值来自 [GRAM §1](GRAM.md)，$r<2^{38}$，素因子互异个数不超过 10。因 $I(r)$ 及 $I(e)$ 的分子至多 $2^{20}$，$Jj(e)$ 总为整数，大小不超过 $2^{58}$。标志位、乘加、根号、表容量均由代码检查。64 位桶号映射内的溢出按无符号环算，费用没有利用这种溢出。

## 2. 可算部分的核验

本目录运行

~~~sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -Wall -Wextra -DBRIDGE_FRAMES -std=c++17 code/orient.cpp -lzstd -o .work/orient
python3 -I -B -S code/orient.py test
~~~

生成 13 个分段的 710 颗真素数，对 $L=1,127,997$ 各 18217 次约数访问。按 $e$ 的实际所需幂从头重算归一方向，检查 (316) 和定点价格，独立按表而非排序合并。所有分段的 11 个整数均相同，超过 $L$ 的约数访问分别有 17507、2805、881 次。另按四种 parity 直接比较至 50000 的所有惰性素数。
