# Four distinct native reads sharing the two actual exponent indices

**固定左右各一条实际指数、让两份乘积分别共用这两条指数时，四枚互异读素数的同时命中有严格节省。** 在 #945 的正肩部小盒，该部分对每对固定指数的计数为
\[
O\!\left(V\frac{(\log\log X)^2}{(\log X)^2}\right).
\]
若两侧去掉强制因子后的余因子有公因子至少 \(X^\eta\)，则该子集进一步为 \(O_\eta(VX^{-\eta+o(1)})\)。两界保留真实权，并通过实际素数进程取得。它们没有给出左右指数分别变化时的全四素数估计。 [#945 的肩部尺度](https://github.com/Samsen879/a303656/pull/945/files) [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files)

### 两条实际形式给出的双重约束

固定低模类 \(D'=\rho+CZ\)，\(C=cL_0\)。对实际 \(e_1\ne e_2\)，令
\[
F_i(Z)=\frac{D'e_i+w}{c}=A_i+B_iZ,\qquad B_i=L_0e_i.
\]
将各自的 \(g_i=(A_i,B_i)\) 约去，以 \(A_i',B_i',F_i'\) 表示约化后的量。四枚读素数大于 \(B_i\) 的素因子，因此同一地址的双侧命中给出
\[
F_1'=pp'u,\qquad F_2'=qq'v,\qquad
B_2'pp'u-B_1'qq'v=\Delta:=B_2'A_1'-B_1'A_2'\ne0.
\tag{1}
\]
这里 \(\Delta=L_0w(e_2-e_1)/(cg_1g_2)\)，使用同一个字面 \(w\)。特别是 \(d=(u,v)\mid\Delta\)。

第二条约束保留了原 \(Z\) 进程。固定 \(v\) 后，\((v,B_2')=1\)，故 \(v\mid F'_2(Z)\) 强制 \(Z\equiv z_v\bmod v\)。第一条形式于是要求
\[
u p p'\equiv A_1'+B_1'z_v\pmod{B_1'v}.
\tag{2}
\]
因为 \((u,B_1')=1\)，且 \(p\) 大于 \(B_1'\) 和 \(v\)，给定 \(u,v,p\) 后，(2) 无解或使 \(p'\) 读取模 \(B_1'v/d\) 的单一余类。相比只保留行列式 (1)，这一步还保留了原仿射进程。

### 计数和权重

取实际正肩部小盒 \(F_i'\asymp B_i'V\)，把原读素数区间分成固定比例盒。若 \(p,p'\) 的尺度是 \(P,P'\)，则 \(u\asymp U_1=B_1'V/(PP')\)。同理 \(v\asymp U_2\)。在 #945 的参数中，
\[
B_i'\ll X^{.3752},\qquad
U_i\ll X^{.0460},\qquad
B_1'v/d\ll X^{.4212},
\]
而 \(p'\ge X^{.4278}\)。因此可在包含实际 \(p'\) 窗的区间上用 Brun–Titchmarsh。非单位余类没有这样的素数。再数第一枚真实 \(p\)，固定 \(u,v\) 的代价至多为
\[
\ll \frac{PP'}{B_1'(\log X)^2}\,\frac{d}{v}\log\log X.
\]
这里已允许扩大计数集，未要求第二侧剩余商真能分成 \(qq'\)。[Montgomery–Vaughan 的区间 Brun–Titchmarsh 界](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)

按 \(d\mid\Delta\) 求和时，\(u,v\) 各只能读取 \(d\) 的倍数。固定 \(d\) 的 \(d/v\) 总预算为 \(O(U_1/d)\)。所以整个计数至多为
\[
\ll \frac{V\log\log X}{(\log X)^2}
       \sum_{d\mid\Delta}\frac1d.
\]
全和用 \(\sum_{d\mid\Delta}d^{-1}\ll\log\log X\)。若 \(d\ge X^\eta\)，则该和至多为 \(X^{-\eta}\tau(|\Delta|)\)，得到幂节省。原伴随素数、符号和 Vaughan 因子均随命中保留。对带权和，用四条原行的绝对权上界乘上述计数。这里得到的是密度界，未声称符号相消或第二侧再贡献两重对数节省。


## Replay

Run `node replay.mjs`. The original finite four-prime hit with all eight distinct companions and unit cofactor gcd checks the determinant, not the asymptotic estimate. The log saving is for two fixed shared indices in the defined positive shoulder and does not resolve changing both indices or the full signed moment.
