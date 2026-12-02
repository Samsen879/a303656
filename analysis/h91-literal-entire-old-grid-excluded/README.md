# Two independent literal local obstructions remove the whole old H91 phase grid

This exact two-prime condition is about the original rational ordinate on the specified exponent grid, not the residual-only modular square condition. Original (7,44) mod R remains unknown; rationally the whole grid is eliminated independent of R. The standard library replay certifies both literal nonsquare readings, the period residues, the actual mod-41 positive and negative even-depth lifts, and the nonzero residue classification. Antecedent #2549.

**原粗格的有理纵坐标可以整格排除，无需分解 \(R\)。** 字面 \((7,44)\) 的**模 \(R\)** 开平方仍是 **UNKNOWN**。新证书来自与 \(R\) 互素的 \(19\) 和 \(41\)。

### 整格排除与精确的两素数分类

沿原轨道 \(a+b\sqrt{250}=\gamma^j\beta^n\)，令 \(d=a^2-250b^2,\ u=ab+wd\)。原纵坐标要求
\[
F(a,b)=11u^2+(200b^2+36d)u-16d^2
\]
为平方。取 \(M=162500,\ N=50000\)。在整个粗格 \(j=7+Ms,\ n=44+Nt,\ j\ge1\) 上，两种步进在下列素数处均为非零标量。齐次四次式乘上的因子因此是四次方。

| 素数 | \(\gamma^M,\ \beta^N\) | 基点 \((a,b)\) | \(F(a,b)\) |
|---|---|---|---|
| \(19\) | \(11,1\) | \((5,7)\) | \(2\)，非平方 |
| \(41\) | \(1,1\) | \((2,17)\) | \(19\)，非平方 |

每一行独立排除整个粗格，也覆盖保留 \(3,13\) 原相位的三倍步进子格。于是模 \(19R\) 和模 \(41R\) 都有统一负证。

对**全部原指数**，\(19\) 处真平方当且仅当 \(j\equiv0\pmod5\)，或 \(j\equiv4\pmod5\) 且 \(n\) 偶。\(41\) 处按 \(j+5n\bmod10\) 的符号依次为
\[
(+,-,-,+,-,0,-,-,+,+).
\]
零类落在 \(x=a/b\equiv0\pmod{41}\) 的简单根盘。因为 \(f'(0)\equiv3\) 且 \(\beta^2\equiv-1+1435\sqrt{250}\pmod{41^2}\)，固定 \(j\) 和 \(n\) 奇偶后的真实指数遍历该盘的每个有限层。对偶赋值壳求和，平方比例恰为 \(1/84\)。因此这两处同时通过的全指数矩形密度恰为 **\(127/840\)**。

真提升控制取 \(j=100,\ n=37+150000k\)。在 \(k=234,70\) 时，\(F\bmod41^3\) 分别是 \(41^2\cdot31\) 和 \(41^2\cdot38\)。前者是 \(\mathbf Q_{41}\) 平方，后者虽有偶赋值，单位仍非平方。两点均通过原列出的 \(2,3,5,7,13,31,59,103\) 门，也通过 \(19,43,9438893953\)。


Run `python3 -I -B check.py`. The density 127/840 is for passing these two complete local tests only, not all original requirements or the actual global rational set.
