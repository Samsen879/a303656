# One shared native index in the four-reading hard-window energy

**恰有一侧共享指数时，仍可在真实硬窗上得到两重对数的计数节省。** 对固定的三个不同指数，四枚互异读素数的同时命中至多为 \(O(V\log\log X/(\log X)^2)\)。另一侧两个余因子的公因子还给出一条可移植的共同进程。该公因子至少为 \(X^\eta\) 的部分有幂节省。这里保留原签名和实际权重来定义和，所证上界来自绝对计数。 [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files) [#961 的硬窗换元](https://github.com/Samsen879/a303656/pull/961/files)

### 三条真实仿射形式

固定低模类 \(D'=\rho+CZ\)，其中 \(C=cL_0\)。对三个不同的原指数，写
\[
\frac{D'e_i+w}{c}=A_i+B_iZ,\qquad B_i=L_0e_i,
\]
再各自约去 \((A_i,B_i)\)，得到本原形式 \(F_i'=A_i'+B_i'Z\)。恰有一侧共享指数时，真实命中读作
\[
F_1'=pp'u,\qquad F_2'=qv,\qquad F_3'=q'z.
\]
第二侧的两枚素数读取两个不同的整数值。

若 \(b\mid(v,z)\)，本原性给出 \((b,B_2'B_3')=1\)，且
\[
b\mid \Delta_{23}:=B_3'A_2'-B_2'A_3'\ne0.
\]
所以两条右侧形式在模 \(b\) 上强制同一个 \(Z=\zeta_b\bmod b\)。在这个**同址进程**上，左侧的真实换元为
\[
u p p'\equiv A_1'+B_1'\zeta_b\pmod{B_1'b}.
\tag{1}
\]
给定 \(u,p\) 后，(1) 无解或令 \(p'\) 读取模 \(B_1'b/(u,b)\) 的一个余类。这里用了 \((u,B_1')=1\)，以及在下面的小 \(b\) 范围 \(p\nmid B_1'b\)。

### 保留硬窗的界

取 #945 的正肩部小盒，使 \(F_i'\asymp B_i'V\)，并在固定比例的真实读素数盒中工作。若 \(p,p'\) 的尺度为 \(P,P'\)，则 \(u\asymp U=B_1'V/(PP')\)。对 \(b\le X^{.045}\)，(1) 的模数至多为 \(X^{.4202+o(1)}\)，而 \(p'\ge X^{.4278}\)。在包含实际硬端点的 \(p'\) 盒上用 Brun–Titchmarsh，再数第一枚真实 \(p\)，得到
\[
\#\{\text{真四命中且 }b\mid v,z\}
\ll
\frac{V\log\log X}{(\log X)^2}\frac{\tau(b)}b.
\tag{2}
\]
具体地，每个 \(u\) 的预算含 \((u,b)/b\)，而 \(\sum_{u\asymp U}(u,b)\ll U\tau(b)\)。每组 \(u,p,p'\) 恢复至多一个实际 \(Z\)，两个右侧整数值各只有 \(O(1)\) 枚原尺度读素因子。取 \(b=1\) 即得全盒界。 [Montgomery–Vaughan 的区间 Brun–Titchmarsh 界](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)

若 \((v,z)\ge X^\eta\)，直接枚举 \(b=(v,z)\mid\Delta_{23}\)。每个共同进程在原硬窗内只有 \(O(V/b+1)\) 个地址，故该尾为 \(O(X^{o(1)}(VX^{-\eta}+1))\)。对原带权和，乘四条原行的绝对权上界即可。两侧共同指数的旧结论使用两个双素数积。本轮只在共享侧使用双素数积，另一侧的约束由两条不同的实际形式交出。

完整的双右读条件仍比 (1) 强。固定 \(q,q'\) 后，右侧读的是 \(Z\bmod qq'\)，左侧 (1) 的模数随之换成 \(B_1'qq'\)。仅 \(qq'\) 就超过 \(p'\) 窗尺度。因此当前的素数进程方法没有为右侧完整占用再支付一轮对数，也没有证明带符号相消。 [#945 的指数盒](https://github.com/Samsen879/a303656/pull/945/files)


## Replay

Run `node replay.mjs`. The example independently checks a finite negative signed four-hit with three actual indices and exact original affine conditions. The finite control does not assert membership in the shrinking asymptotic exponent band. The bound is absolute and scoped to one shared side; the fully distinct four-index term remains open.
