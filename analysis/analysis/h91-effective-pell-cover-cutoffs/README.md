# Derive effective cutoffs for two H91 Pell norm covers

A truncated Laurent square-root plus quadratic-field norm gives explicit finite cutoffs for two branched covers with square leading coefficient. Complete exact search through e=97 and e=98 finds only the same old off-orbit e=8 hit. No frozen hit or tenth positive; nine positives, 47 negatives and e=73 replayed by root.

两张新的分歧范数覆盖已做完**有效截止和完整整数枚举**。它们在原 Pell 序列 \(e\ge0\) 上都恰好命中 \(e=8\)，因而在冻结轨道上都没有命中。这里的枚举终点分别是 97、98，由显式高度界推出，不依赖上一轮的 Siegel 非有效有限性。

令 \((U_8,Z_8)\) 是原指数 8，\((x_8,y_8)\) 是复验中重构的原整数高斯坐标。两张覆盖如下，均取方程 \(Y^2=W-h^2\)。

| 固定坐标 \(h\) | 有效枚举终点 | 原 Pell 指数命中 |
|---|---:|---:|
| \(6Z^2+x_8-6Z_8^2\) | 97 | \(8\) |
| \(8Z^2+U+y_8-8Z_8^2-U_8\) | 98 | \(8\) |

枚举允许 \(Y\in\mathbb Q(\sqrt{10})\)，也检查了整数平方和十倍整数平方两个分支。唯一命中来自整数平方。它复用了既有的离轨正项 \(e=8\)。冻结 \(E\) 已超过两个终点，故本轮没有冻结 \((g,k)\) 或第十个正项。九个原整数正项、47 个负条件和 \(e=73\) 保护读数均已复验。

### 可迁移的有效截止

令 \(K=\mathbb Q(\sqrt{10})\)、\(T=\gamma^e\)。考虑固定的 Laurent 多项式 \(D(T)\in K[T,T^{-1}]\)，最高项为 \(\ell^2T^{2m}\)，取实际实嵌入下的 \(\ell>0\)。另一个实嵌入把 \(T\) 送到 \(T^{-1}\)。选 \(k\ge0\) 使 \(-k\) 不高于 \(D\) 最低指数的一半。把形式平方根从 \(\ell T^m\) 截到 \(T^{-k}\)，得 \(G\)，则
\[
R=D-G^2,\qquad \deg R\le m-k-1.
\]
若 \(R\ne0\)，可以直接计算所有 \(Y\in K,\ Y^2=D(T)\) 的高度截止：

- 取整数 \(M\) 清掉 \(D,G\) 的系数分母。由于 \(T\) 是整数单位，\(M(Y-G(T))\) 是代数整数。
- 对足够大的 \(T\) 取 \(Y\ge0\)。由 \(Y-G=R/(Y+G)\) 得 \(|Y-G|\le C T^{-k-1}\)。共轭一侧由 \(D,G\) 的最低指数得 \(|Y'-G'(T^{-1})|\le C'T^k\)。
- 所以非零整数范数的绝对值至多 \(M^2CC'/T\)。一旦 \(T>M^2CC'\)，只可能 \(Y=G(T)\)。此时 \(R(T)=0\)，对 \(R\) 乘一个单项式后再用多项式根界，即得最终截止。

对两张覆盖，\(m=k=2\)。恒等式
\[
Z^2=\frac{T^2-2+T^{-2}}{1000},\qquad
U=\frac{T+T^{-1}}2
\]
使计算全部落在有理系数上。两张图的 \(D=W-h^2\) 首系数分别为 \((4/500)^2,(3/500)^2\)，且截断余式均非零。如果 \(D\) 在代数闭包上的有理函数域中为平方，其平方根只能是指数在 \([-2,2]\) 的 Laurent 多项式，恰等于所算的 \(G\)。所以两张覆盖都确有分歧。最低、最高指数都是偶数，分歧发生在 \(T\ne0,\infty\) 的有限位置。

这个方法要求选定端点的首系数在 \(K\) 中为平方。它没有为任意分歧覆盖给出统一截止。

### 完整标准库复验

Run `python3 -I -B check.py` from this directory.

```text
6 0 2528 -2 31250 97 [(8, 1)]
8 1 2563 -1 546750000 98 [(8, 1)]
protected 9/47/e73 checked
```
