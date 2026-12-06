**原 \(C\) 仍为 UNKNOWN，但得到了一条独立的字面算术结论。** 对每个 \(p\mid C\)，原稀疏多项式 \(G\) 在 \(\overline{\mathbb F}_p\) 的根集，与该根集逐点取 \(C\) 次幂后的像完全不交。这由一次降阶结式计算及模 \(C\) 的 Bézout 恒等式验证。它没有重用五个阶壳底数，也没有试扫素数。

### 用原指数构造检测

取
\[
A=3^{540}-3^{113}+7986363,\qquad t=5^{10},\qquad
G(Y)=Y^{27}-Y^{20}+A.
\]
因此 \(G(t)=441\cdot39929\,C\)。在模 \(C\) 下精确分出已知线性因子：
\[
G(Y)=(Y-t)Q(Y),\qquad
Q(Y)=\frac{G(Y)-G(t)}{Y-t}.
\]
对 26 次余因子，不展开 \(G(Y^C)\)，只计算
\[
B=Y^C\bmod(C,Q),\qquad H=B^{27}-B^{20}+A\bmod(C,Q).
\]

这个检验有直接出因子的分支。除法中若某个首项系数与 \(C\) 的 gcd 是真因子，即得到字面因子。更内在地，某个 \(p\mid C\) 出现在 \(\gcd(C,\operatorname{Res}(Q,H))\) 中，当且仅当存在 \(Q\) 的根 \(\lambda\) 满足 \(G(\lambda^C)=0\) 于 \(\overline{\mathbb F}_p\)。若得到分裂素数和相应的 \(-1\) 根，才交给高斯乘积树验收。

本次字面计算的结果是：

- \(\deg Q=26,\ \deg H=25\)。26 步多项式欧几里得除法均可逆，并构造出 \(UQ+VH=1\bmod C\)，其中 \(\deg U=24,\deg V=25\)。
- 已知线性分量也独立通过 \(\gcd(C,G(t^C\bmod C))=1\)。
- 因此 \(\gcd(C,\operatorname{Res}(G(Y),G(Y^C)))=1\)，无需构造这个高次数结式。

这还独立重证 \(C\) 不是素数幂。若 \(C=p^e\)，则 \(C\) 次幂在特征 \(p\) 下是弗罗贝尼乌斯迭代，必保持 \(G\) 的根集。更一般地，若 \(p^e\parallel C\)，令 \(m=C/p^e\)，则**没有** \(G\) 的根 \(\lambda\) 使 \(\lambda^m\) 又是根，因为其后再施加弗罗贝尼乌斯不会改变是否属于该根集。

小控制验证了判定边界。用 \(G_0(Y)=(Y-1)(Y-2)\) 和其余因子 \(Y-2\)，同一检验对 \(65\) 析出 \(5\)，对 \(133\) 析出奇惯性因子 \(7\)，对非范数 \(161=7\cdot23\) 却没有命中。对原 \(C\)，这条根输运关系已被完整排除，因此此处停止。它未产生高斯种子，也未否决原整数的范数性。

### 标准库复验

See `verify.py`.

复验通过。改变原 \(C\) 状态仍需整数两平方坐标，或真正的奇赋值惯性证书。

Independent root replay reconstructs all Bezout coefficients and all three small controls. The compositional detector excludes the stated transport property for all prime divisors, not the two-square status of C.
