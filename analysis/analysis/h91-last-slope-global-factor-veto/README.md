**最后一条斜率 \((11252,3016)/2017\) 的中心等式 \(f=G^2\) 已全族排除。** 矛盾对任意整数 \(Z\) 成立，因而同时覆盖冻结轨道的两个允许相位。关键是原坐标迫使一个整数因子为 \(2\bmod5\)，而四次剩余式的每个有符号因子只能为 \(\pm1\bmod5\)。

### 全族证明

设 \(N=x^2+w^2\)，保留原规范 \(5\mid x,\ N\equiv1\pmod{20}\)。沿用
\[
f=N(100Z^2+18+11N)-4,\quad
y=\frac{97x+26w-580Z}{217},\quad
j=\frac{97w-26x}{58},\quad
d=\frac{29}{217}(18+11y^2-j^2).
\]
原配平方中心及精确剩余式为
\[
G=\frac{58}{217}(9+50Z^2+11N)+\frac{10085}{25172}(N-y^2),
\qquad
f-G^2=P(y)-d(d-20yZ),\quad P(y)=11y^4+18y^2-4.
\]

若 \(f=G^2\)，则有理数 \(G\) 必为整数。上一轮的整性判据给出 \(y,j,d/29\in\mathbb Z\)。具体而言，模 \(4\) 的整性迫使 \(w\) 偶，模 \(29\) 的整性迫使 \(29\mid97w-26x\)。在 \(7,31\) 若 \(y\) 有分母，中心的 \(y^2\) 项会留下赋值 \(-3\)；取得 \(y\) 整性后，由 \(G=(217/58)(N-y^2)+d-10yZ\) 得 \(217\mid18+11y^2-j^2\)。

于是 \(x,y\) 均为奇数，且模 \(5\) 有 \(y\equiv3w,\ j\equiv4w,\ w^2\equiv1\)，从而
\[
y^2\equiv4,\qquad j^2\equiv1,\qquad d\equiv2\pmod5.
\]
另一方面，\(P(y)\) 为奇数且 \(P(y)\equiv4\pmod5\)，并且
\[
11P(y)=(11y^2+9)^2-125.
\]
对任意素数 \(p\mid P(y)\)，有 \(p\ne2,5\)，且 \(125\) 为模 \(p\) 的非零平方。二次互反律给出 \((5/p)=(p/5)=1\)，故 \(p\equiv\pm1\pmod5\)。所以 **\(P(y)\) 的每个有符号整数因子都为 \(\pm1\bmod5\)**。中心等式却要求 \(d\mid P(y)\) 且 \(d\equiv2\bmod5\)，矛盾。

### 原坐标对照与近根范围

我在上一轮的实际保护指数上保留了全部联合比较
\[
2^8 5^6 7^4 29^4 31^4 2017^4\mid f-G^2.
\]
再在同一目标上用两次保本原性的整数剪切，使原坐标读出 \((y,j)\equiv(1,4)\pmod{13}\)。整性和上述联合比较仍成立，而
\[
d\equiv0,\qquad P(y)\equiv f-G^2\equiv12\pmod{13}.
\]
这里 \(13\equiv-2\pmod5\)，是全族证明所预言的那类因子。这项对照也解释了原固定模数组为何能通过：矛盾利用的是随原坐标变化的整数因子。

令 \(D=116\cdot217^3\)。原规范给出 \(25\mid f\) 及 \(G\in(5/D)\mathbb Z\)。因此，对 \(f\ge0\)，当 \(\bigl|\sqrt f-|G|\bigr|<5/D\) 时，整数平方已被排除；在 \(G\in\mathbb Z\) 的分支，开区间半径可取 \(5\)。此前能迫使平方根等于 \(|G|\) 的近根窗也全部封闭。窗外仍可能有另一整数平方根，本轮没有得到第十个受保护整数正项。

Replay: `python3 -I -B verify.py`. In conjunction with #1724 and #1730 this excludes the prescribed matched center for all eight originally surviving slope directions in their stated scope; off-center squares and other slopes remain open.
