**得到一个覆盖无穷指数族的原生排除。** 固定原 \(\Xi\) 的两个字面余块 \(C_1,C_2\)。对任意正的 \(4\) 倍数 \(a\)，取
\[
a,a+4,\ldots,a+108
\]
处的两个符号模型。将这 **56 个整数**分别与 \(C_1\) 或 \(C_2\) 取 gcd，所得因子两两互素。证明只用了有限的间隔证书，覆盖所有起始指数和实际素数幂。另一个由原指数真因子构成的间隔族也已完整核验。本轮没有取得新的数值因子。

### 精确的间隔索引

记
\[
F_\sigma(x)=185(x^2+1)+306\sigma x,\qquad
m=34884,\quad T=3^m,\quad \sigma\in\{1,-1\}.
\]
在第 \(i\) 块 \(C_i\) 上，原生符号记为 \(\sigma_i\)。给定指数间隔 \(r>0\)，令 \(s=1\) 表示两个模型同号，\(s=-1\) 表示异号，并定义
\[
G_s(r)=(3^r-s)
  \bigl(153^2(3^r-s)^2+104^2(3^r+s)^2\bigr).
\]
对任意 \(4\mid r\)，有**精确的素数幂支持等式**
\[
\underset{\substack{a>0\\4\mid a}}{\operatorname{lcm}}\,
\gcd\!\left(C_i,F_{\sigma_i}(3^a),
                   F_{s\sigma_i}(3^{a+r})\right)
=\gcd(C_i,G_s(r)).
\]
左侧的最小公倍数只需两个锚点：\(a=m\) 和一个使 \(3^a\equiv T^{-1}\pmod{C_i}\) 的正 \(4\) 倍数。第二个锚点可以直接以 \(T^{-1}\bmod C_i\) 计算。

证明在每个 \(q^v\mid C_i\) 上进行。第一模型的根为 \(T,T^{-1}\)，第二模型的根为 \(sT,sT^{-1}\)。于是两个指数能共同命中，当且仅当
\[
3^r\equiv s,\ sT^2,\ \text{或 }sT^{-2}\pmod{q^v}.
\]
这三根模 \(q\) 两两不同，因为在这些余块上 \(T^4\not\equiv1\bmod q\)。后一对根的二次因子乘上 \(185^2\)，恰是 \(G_s(r)\) 中的平方和部分。因此乘积记录的是实际命中深度。两个锚点覆盖三种比值，取最小公倍数保留全部深度。

### 原生结果与阶限制

对两个实际余块，分别将下列间隔族的两个符号证书相乘再取 gcd，两次均得到 \((1,1)\)。

| 间隔族 | 间隔数 | 证书乘积位数 |
|---|---:|---:|
| \(4,8,\ldots,108\) | 27 | 15193 |
| \(r\mid34884,\ 4\mid r\) | 16 | 548246 |

同一个指数的两个符号也不能共享余块素因子，因为差为 \(612\cdot3^a\)。这补齐了开头的 56 项两两互素结论。

等价地，对任何 \(q\mid C_1C_2\)，令 \(n=\operatorname{ord}_q(3^8)\)。指数 \(4k\) 命中任一符号恰当且仅当
\[
k\equiv \pm8721\pmod n.
\]
因此原生余块的每个素因子都必须满足
\[
28\le 17442\bmod n\le n-28.
\]
这排除的是一族指定余数的阶，适用于所有未知 \(\rho=-1\) 支持。另一个独立的符号门是：在 \(a\equiv4\bmod8\) 的指数族里，原生素因子能转到反号模型，当且仅当 \(v_2(\operatorname{ord}_q(3))\ge4\)。对 \(\rho(q)=-1\) 且 \((q/29)(q/5501)=-1\) 的支路，这进一步要求 \(q\equiv1\bmod32\)。

真实正控为被剥去的 \(1093\)。它在原第二块的指数 \(m,m+8\) 两处均命中同号模型，且 \(G_+(8)\) 从未剥离的块中精确提取 \(1093\)。从实际 \(C_2\) 查询同一个间隔则返回 \(1\)。


## Reproduce

Run `python3 -I -B verify.py`. Both exact gap families are replayed by two anchor gcds and independent order support, with verified noncollision of root ratios and the real prior factor 1093 control. Applies for all starting positive fourth exponents but makes no claim for other arbitrary gap sets. No numerical factor or sixth original row. Depends on #1756, #1804, #1811.
