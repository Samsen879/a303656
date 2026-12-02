# Literal three-phase binomials with exact constant-factor removal

The orientation equivalence and fixed-unit removals take place at the original matched root and truncated physical depth. Only w_i−1 becomes a unit; the remaining d-term sum is not certified a unit. This does not determine the all-top inventory or H_B. The root checker independently reruns all six original and saturated fixed norms.

**原三相位的必要读数已化为带符号二项式，并在两个字面块中精确剔除了它的恒等因子。** 六个 \((a,i)\) 都可在原共同深度上将 \(w_i^d-1\) 换成 \(1+w_i+\cdots+w_i^{d-1}\)。剩余库存阶仍可能很大；原全顶块和 \(H_B\) 仍未知。

### 原相位读数的精确替换

保留字面 \(E,S\)，令 \(G_0=\lambda^{1152}\)、\(O=\beta^E\)。在同一个粗匹配根的共同深度 \(p^k\) 上，\(O=G_0^u\)，其中 \(u=5215595E/g\equiv2\bmod9\)。按原点定向两个折叠谱单位 \(x,y\)，使
\[
x^{3d}=y^{3d}=O^{3d}\pmod{p^k}.
\]
对原相位 \(i=1,2,4\)，取 \(s_i=-2,4,1\)，并令 \(w_i=xyG_0^{-s_i}\)。则有**同深度等价**
\[
H_0-6D_{\ell_i}(z_0)\equiv0\pmod{p^k}
\quad\Longleftrightarrow\quad w_i^d\equiv1\pmod{p^k}.
\]
理由是 \(z=(xy)^d\) 与 \(\eta=G_0^{s_i d}\) 的立方都是原点给出的同一个原始三次单位。在
\[
\operatorname{tr}z-\operatorname{tr}\eta
=(z-\eta)(z-\eta^{-1})/z
\]
中，第二因子因此是 \(p\)-单位。这个替换在检验 \(W_0\) 之前就成立，且保留相位读数的截断赋值。

令 \(H\) 为原相对迹四次式。真实相位因子的固定范数满足
\[
\operatorname{Nm}(w_i-1)=M_{a,i}^{\,2},
\qquad M_{a,i}=H\!\left(D_{1152|s_i|}(38)\right).
\]
配对谱方向的倒数根和物理单位的两种方向，直接得到这个平方。用字面负签名 \(V=D_{15gd}(38)-1\) 精确复验，六个 \(\gcd(V,M_{a,i})\) 全为 1。因此 \(w_i-1\) 在原物理支撑上是单位，且在整环中有精确理想等式
\[
(V,w_i^d-1)=(V,1+w_i+\cdots+w_i^{d-1}).
\]
固定模数的上一轮进位构造可直接用来给出剔除见证。

| 原相位 \(i\) | \(M_{a,i}\) 位长，两块相同 | 257 饱和层 | 字面 gcd / 饱和 gcd |
|---|---:|---:|---:|
| 1 | 48356 | 6040 | \(1/1\) |
| 2 | 96712 | 12080 | \(1/1\) |
| 4 | 24178 | 3020 | \(1/1\) |

饱和读数还分别证明这些固定范数在所有辅助指数 \(d\,257^j\) 上与相应负签名互素。理由是对 \(p\mid M\)，局部倒数根的阶整除 \(p-1\) 或 \(p+1\)，到表中层数时 257 部分已耗尽。早期命中会持续到这一层，后来各层的阶保持不变。辅助指数结论只涉及这些固定范数；字面库存和原轨道未改动。


Fast replay: `g++ -O3 -std=c++17 mod_dickson.cpp -lgmpxx -lgmp -o mod_dickson` then `python3 -I -B check_phase_norm_gmp.py`. The standard-library `check_phase_norm.py` gives the same check more slowly.
