**整除反链已强化为互素商积下界。** 对固定原 \(\Xi\) 的任意两个不同、合格、普通高度的真实互补范数 \(E_1,E_2\)，令 \(g=\gcd(E_1,E_2)\)。则
\[
\boxed{\frac{E_1E_2}{g^2}>1581075006950472694512.}
\]
这也排除了互不整除、但约掉公因子后两侧都小的分划。

对真实因子的压缩有一条直接推论。若取得任意实际因子包 \(S\mid C\)，且 \(S\) 不超过上述界，则
\[
E\longmapsto E/\gcd(E,S)
\]
在合格分划上是单射，像落在 \(C/S\) 的因子中。若两个像相同，它们互素商的分子、分母之积必整除 \(S\)，与下界冲突。这是一条**给定真实因子包后的压缩**，本轮没有取得这样的新因子包。

### 有界核验

设 \(E_2/E_1=a/b>1\) 已约分，已知因子放法为 \(u,v\)，写 \(v/u=n/d\)。原生 \(D_1/D_2=ad/(bn)\)。两头及 \(1181,5501,956353,5301533\) 四行给出模
\[
M=3162150013900945389024
\]
的 3,888 个 \(D_1/D_2\) 剩余类，配合 81 个已知放法比值，得到 \(a/b\bmod M\) 的有限表。

若某一类为 \(r\)，且 \(2ab<M\)，写 \(rb-a=jM\)。则
\[
\left|\frac rM-\frac jb\right|=\frac{a}{bM}<\frac1{2b^2}.
\]
因为 \(j/b\) 已约分，Legendre 连分数判据保证它是 \(r/M\) 的收敛分数。所以普通整数欧几里得下降穷尽了全部待验短商。再加入余下三行和精确高度比，只剩 **55** 个投影商。逐一对字面原生 \(C\) 做 gcd，**55 个分子、分母全都与 \(C\) 互素**，因此没有一个能来自两个真实因子。等号 \(ab=M/2\) 也不可能，因为 \(a,b\) 都是奇数而 \(M/2\) 为偶数。

最小的投影反控是 \((a,b)=(410967526195,171154999)\)，对应已知比值 \(n/d=2956614893/385829\)。它通过全部七行的比值条件和精确高度比，仍在真实因子检查处失败。


## Reproduce

Run `python3 -I -B verify.py`. The seven complete root sets, CRT transfer, entire bounded Euclidean scan and all 55 final exact literal gcds are checked. This supplies an injectivity result conditional on a real optional known factor pack, not a discovered factor or sixth original row. Dependencies: #1776, #1780, #1784, and #1788.
