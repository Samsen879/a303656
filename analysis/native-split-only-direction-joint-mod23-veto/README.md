# A joint local veto on split-only Gaussian directions

构造了一族**只含分裂素数的约分分母**。上一轮的两个内容门在整族上自动通过。用原生两个幂差构造时，整族保留六个物理标记和 \(19427\) 处 \(h_1\) 的精确估值 \(2\)，并有普通实高度的有理解和两条整数位移。然而，**模 \(23\) 排除了这些比例的所有整数共同端点**。不需要增加分母搜索上限。

### 两条差方程的联合排除

写端点为 \(z,z+2v,z+w\)，比例为 \(\rho=w/v\)。设 \(q\) 为奇惰性素数，且 \(\rho\equiv b\in\mathbb F_q\)。若整数坐标存在，消去共同内积后必有
\[
D_2-\frac b2D_1=(b^2-2b)|v|^2\pmod q.
\]
所以，当 \(D_1\ne0\bmod q\) 且 \(b=2D_2/D_1\notin\{0,2\}\bmod q\) 时，这个比例不可能给出整数解。因为右侧强制 \(|v|^2\equiv0\)，惰性又强制 \(v\equiv0\)，与第一条差方程冲突。

原生幂差给出
\[
(D_1,D_2)\equiv(17,4)\pmod{23},\qquad b=14,\qquad b^2-2b\equiv7\pmod{23}.
\]
因此，任何模 \(23\) 可读且等于实数 \(14\) 的比例都被排除。这个结论同时使用两个原生旧标签，对该比例下的所有高斯因子选择成立。

### 分裂分母族与普通高度

取 \(\lambda=a+i\)，其中 \(a\) 为偶数，令 \(\beta=(2+i)\lambda+\epsilon\)，其中固定的 \(\epsilon\) 由 CRT 选定。脚本给出一个等差类，使
\[
\gcd_{\mathbb Z[i]}(\lambda,\bar\lambda)
=\gcd_{\mathbb Z[i]}(\lambda,\beta)=1,\qquad
\gcd(\Re\beta,\Im\beta)=1.
\]
第一项由共同因子必须整除 \(2i\) 得到。第二项由 \(a\) 是 \(|\epsilon|^2\) 的倍数得到。第三项只需处理固定整数 \(\Re\beta-2\Im\beta\) 的素因子，脚本用 gcd 剥离和一次 CRT 完成。

于是 \(\rho=\beta/\lambda=(r+is)/m\) 的约分有理分母恰为 \(m=a^2+1\)。其奇素因子全部分裂，且 \(\gcd(m,r^2+s^2)=m\)、\(\gcd(r,s)=1\)，所以两个内容门都化为除以 \(1\)。CRT 同时固定上一轮的六标记正对照、模 \(19427^2\) 正对照和新的 \(\rho\equiv14\bmod23\)。

对脚本的参数 \(100\le t\le2^{\lfloor C/4\rfloor}\)，可取 \(v=\lambda u\)，使 \(v\) 保持指定剩余类且接近 \((\sqrt{D_1}/2,0)\)。取整误差至多 \(2M\cdot23|\lambda|+2\)，小于原生实尺度的千分之一。因此 \(w=\beta u\) 也是整数位移，且 \(0.99D_1/4<|v|^2<1.01D_1/4\)。代入两条原生差方程，联立有理端点满足 \(0<|z|^2<H/G\)。但选定的 \(v\equiv1\bmod23\) 使 \(z\) 在 \(23\) 处有分母。由于 \(23\) 惰性且 \(23\nmid G\)，连形式目标 \(H+G|z|^2\) 也不是整数。**无限的是比例族；上述明确有限段给出原生普通实高度对照。**

独立的实际整数正控使用原 \(3,5\) 标签 \((206,2,14)\) 和普通目标 \(274\)。三组坐标为 \((-8,-2),(-16,4),(-16,-2)\)，比例为 \((32+24i)/25\)。其分母完全由分裂因子承担，且 \(25\nmid D_1\)，所以旧的 \(v\in m\mathbb Z[i]\) 限制确实会丢掉整数解。


## Replay

Run `python3 -I -S -B replay.py`. The native interval constructed symbolically is only rational at the common endpoint. The smaller integer positive uses actual labels but is independent of the original large native instance.
