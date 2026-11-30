# Give a cross-norm HNF criterion and 819-bit height barrier for literal rank 7

## Exact cross norm and the actual auxiliary prime

**对原固定 \(C\)，得到了一条可用 HNF 复验的交叉范数判据。** 它使用已证为素数的辅助数 \(M=C-2370^2\)。若找到一个指定的实二次整数范数，就能通过理想和恢复原 \(C\) 的两平方坐标，无需先分解 \(C\)。目前没有找到该范数或奇赋值惯性素数，**\(C\) 仍为 UNKNOWN**。

本轮重跑了已有的 38 层 ECPP 证书和 Gaussian HNF 对照。实跑确认 \(M\) 是 832 位二进制素数，原 \(C\) 也是 832 位，且 \(C\equiv17\bmod24\)。

### 原数字上的交叉判据

记 \(u=2370\)、\(\alpha=u+\sqrt{-M}\)，并令
\[
F_+=\mathbb Q(\sqrt M),\qquad F_-=\mathbb Q(\sqrt{-M}),\qquad L=F_+(i).
\]
对这个固定 \(C\)，有
\[
\boxed{
\exists\,z\in\mathcal O_L:\ N_{L/F_-}(z)=\alpha
\iff
\exists\,\beta\in\mathcal O_{F_+}:\ N_{F_+/\mathbb Q}(\beta)=C .
}
\]
任一命中都给出 \(C\) 的整数两平方坐标。已给出右侧 \(\beta\) 时，所需的四维理想直接是
\[
\boxed{\mathfrak A=(\alpha,\beta)\mathcal O_L.}
\]
可由两个乘法矩阵的列做 HNF 得到，构造过程无需 \(C\) 的素因子表。

**主理想保证。** \(L/\mathbb Q(i)\) 只在 \(M\) 上的两个素理想分歧。由于 \(M\equiv5\bmod8\)，单位 \(i\) 在这两个剩余域中都非平方，因此不是分歧局部扩张的范数；\(-1=N_{L/\mathbb Q(i)}(i)\)。模糊类数公式给出固定类群大小 \(2/2=1\)。又因 \(\mathbb Z[i]\) 类数为 1，该相对共轭在类群上作用为取逆，所以 \(\mathrm{Cl}(L)\) 的阶为奇数。对 \(F_+/\mathbb Q\)，只有 \(M\) 一个分歧素数。强模糊类数公式也给出一个范数为 \(-1\) 的整数单位，可用于修正符号。[模糊类数公式，定理 1](https://arxiv.org/abs/1309.1071)

**取向与恢复。** 对 \(p\mid C\)，有 \(M\equiv-u^2\bmod p\)，且 \(p\nmid 2uM\)。所以 \(p\) 在 \(F_-\) 分裂，\((\alpha)\) 只占一个取向；\(p\) 在 \(F_+\) 分裂当且仅当 \(p\equiv1\bmod4\)。逐素理想取 \((\alpha)\) 和 \((\beta)\) 的较小赋值，恰得
\[
N_{L/F_-}\mathfrak A=(\alpha),\qquad
N_{L/F_+}\mathfrak A=(\beta).
\]
在分裂支上，这一步沿 \((\alpha)\) 指定的虚二次取向，保留 \((\beta)\) 的两个实二次指数。在惰性支上，\((\beta)\) 已强制 \(v_p(C)\) 为偶数，理想和取其一半。

令 \(c=[\mathfrak A]\)。到 \(F_-\) 和 \(\mathbb Q(i)\) 的两个相对共轭都把 \(c\) 送到 \(c^{-1}\)，故它们的乘积，也就是到 \(F_+\) 的相对共轭，固定 \(c\)。到 \(F_+\) 的范数为主理想又给出 \(c^2=1\)。奇类数迫使 \(c=1\)。取生成元并修正相对范数符号，最后取到 \(\mathbb Q(i)\) 的相对范数，就得到实际整数坐标。

### 字面高度障碍

写 \(\beta=(a+b\sqrt M)/2\)。正范数目标要求
\[
a^2-Mb^2=4C,\qquad a\equiv b\bmod2 .
\]
模 \(M\) 给出 \(a\equiv\pm2u\bmod M\)。若 \(|a|<M-2u\)，只能有 \(a=\pm2u\)，代回却要求 \(b^2=-4\)。故原 \(C\) 上的**每一个**整数提升都满足
\[
\boxed{|a|\ge M-4740,\qquad b^2\ge M-9484.}
\]
最小允许的 \(|b|\) 已是 **416 位二进制整数**。这是整支低高度障碍，适用范围是这个实二次整数提升。原 \(C\) 的直接高斯范数仍待判定。

### 短复验

`replay.py` 与 `M_ecpp.json` 是此前配套的原 \(M\) 素性证书。以下复用它，并检查字面下界和两个同余匹配的控制。



## Strengthened complete height bound

**交叉范数的两项关键前提成立。** 我重跑了辅助数 \(M=C-2370^2\) 的 38 层素性证书，并在原数字上把正范数整数提升的 \(|b|\) 下界从 **416 位提高到 819 位二进制**。证书只需检查 235 个连分数收敛分数。原 \(C\) 仍为 **UNKNOWN**。

### 数学前提复核

设 \(F_+=\mathbb Q(\sqrt M)\)、\(F_-=\mathbb Q(\sqrt{-M})\)、\(L=F_+(i)\)，取原 \(\alpha=2370+\sqrt{-M}\)。

- **负范数单位。** \(M\) 为素数且 \(M\equiv5\bmod8\)，故 \(F_+\) 的判别式为 \(M\)，只有一个有限分歧素数，无无穷分歧。对 \(F_+/\mathbb Q\) 用**强**模糊类数公式，所得类数为 \(1/[\{\pm1\}:N\mathcal O_{F_+}^{\times}]\)。它是正整数，因此该指数为 1，确实存在整数单位的范数等于 \(-1\)。这一步保障的是单位，并不需要求出它的坐标。
- **奇类数。** \(L/\mathbb Q(i)\) 恰在 \(M\) 上的两个素理想分歧。两个剩余域里的 \(i\) 都非平方，所以 \(i\) 不是局部范数，而 \(-1=N_{L/\mathbb Q(i)}(i)\)。普通模糊类数公式给出固定类群大小 \(2/2=1\)。因 \(\mathbb Z[i]\) 类数为 1，相对共轭在类群上作用为取逆，故 \(\mathrm{Cl}(L)\) 的阶为奇数。[模糊类数公式，定理 1](https://arxiv.org/abs/1309.1071)

理想取向也成立。对每个 \(p\mid C\)，\(M\equiv-2370^2\bmod p\)，且 \(p\nmid2\cdot2370M\)。因此 \((\alpha)\) 在 \(F_-\) 只占一个取向。若有 \(N_{F_+/\mathbb Q}(\beta)=C\)，则 \((\alpha,\beta)\mathcal O_L\) 的两个相对理想范数恰为 \((\alpha)\) 和 \((\beta)\)。其类被固定 \(F_-\) 和 \(\mathbb Q(i)\) 的两个 involution 各自取逆，故被它们的乘积固定。到 \(F_+\) 的主范数再给出类的平方为 1，奇类数保证该理想为主理想。负范数单位用于最后的符号修正。

### 原数上的完整高度证书

令 \(u=2370\)、\(S=\lfloor\sqrt M\rfloor\)。对正范数提升 \(\beta=(a+b\sqrt M)/2\)，有 \(a^2-Mb^2=4C\) 且 \(a\equiv b\bmod2\)。模 \(M\) 后，可取
\[
|a|=Mk\pm2u,\qquad k\ge1,\qquad
b^2-Mk^2=\pm4uk-4.
\]
\(k=0\) 会给出 \(b^2=-4\)。令 \(g=\gcd(|b|,k)\)。上式排除任何奇素因子进入 \(g\)，也排除 \(4\mid g\)，所以 \(g\in\{1,2\}\)。

对原 \(M\)，实算有 \(M-4u-4>(S-1)^2\)。因此当
\[
k\le B_g=\left\lfloor\frac{g^2(2S-1)-9}{8u}\right\rfloor
\]
时，\(\bigl||b|/k-\sqrt M\bigr|<1/(2(k/g)^2)\)。由 Legendre 判据，约分后的 \(|b|/k\) 必为 \(\sqrt M\) 的连分数收敛分数。下面的复验完整走到两支所需的最大分母，检验两种符号与原奇偶，没有命中。于是
\[
\boxed{|a|\ge 2^{1234},\qquad |b|\ge 2^{818}.}
\]
这个下界适用于右侧的**正范数整数提升**。它尚未给出 \(C\) 的高斯坐标或奇赋值惯性素数。



The later 819-bit bound supersedes the 416-bit bound for this specific real-quadratic lift. Replay with `python3 -I -S -B cross.py && python3 -I -S -B height.py`. No integer square coordinates or obstructing odd inert factor for C were found.
