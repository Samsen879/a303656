**原 \(C,T\) 仍为 UNKNOWN。** 用字面三平方坐标 \(C=a^2+b^2+c^2\) 和已证邻素数 \(N=a^2+b^2\)，我得到两个不依赖实二次单位的精确下界：

- 正定范数方程 \(\xi^2+C\eta^2=ND^2\) 的任何非零整数解都满足 \(|D|>2^{218}\)。
- 任何整数三元组 \(x^2+y^2=Cz^2,\ z>0\) 都满足 \(Cz-ax-by>2^{223}\)。特别地，原 \(C\) 的整数两平方坐标不能落在以已知 \((a,b)\) 为中心、半径平方 \(2^{224}-c^2\) 的闭圆盘内。

这两个范围都已用实际字面系数穷尽，没有延长旧连分数或 Farey 扫描。

### 两个格子为什么完备

对正定范数方程，模素数 \(N\) 有 \(\xi^2\equiv-c^2\eta^2\)。选择 \(\xi\) 的符号，使 \(\xi+ic\eta\) 被 \(a+ib\) 整除。令其高斯商为 \(u+iv\)，则
\[
u^2+v^2+\eta^2=D^2,\qquad bu+av=c\eta.
\]
于是 \((v,u,-\eta)\) 落在法向量为 \((a,b,c)\) 的完整整数正交格上，范数平方为 \(D^2\)。

对任意 \(x^2+y^2=Cz^2\)，置 \(d=Cz-ax-by>0\)。直接展开得到
\[
w=(c(x-az),\,c(y-bz),\,d-c^2z),\qquad
w\cdot(a,b,c)=0,\qquad \|w\|^2=d^2 .
\]
这里 \(w\) 落在更稀疏的子格，由 \((c,0,-a),(0,c,-b)\) 生成。两个格的 Gram 行列式分别为 \(C,c^2C\)。

将基约化后，范数型 \(Ai^2+2Bij+Dj^2\) 可按
\[
A\,\|w\|^2=(Ai+Bj)^2+(AD-B^2)j^2
\]
精确枚举。模整体正负，完整格查了 **1,759,211** 个向量，子格查了 **760,111** 个，二者均无平方范数。子格结论约束实际的线性高度 \(d\)，不把它冒充齐次约分后的分母。

### 同时匹配原条件的反控

这次用的是**同一个** 832 位正控。它和字面目标使用同一 \(c=2370\)，模 1920 同为 449，都与 \(c\cdot441\cdot39929\) 互素，且都无 \(\le10^5\) 的素因子。正控及其邻数 \(M-c^2\) 均为 832 位，子研究已用 PARI 确定性核验此邻数素性（另附可复制脚本）；根侧标准库独立恢复并核对了实际本原高斯坐标，但未执行 PARI，因此这项素性待第二次独立复验。正控 \(M\) 有显式整数两平方坐标，但 \(v_{1048583}(M)=26\)，其中 \(1048583\equiv3\bmod4\) 是素数。故它的每个 \(A^2+W^2=MZ^2\) 都要求 \(1048583^{13}\mid W\)，并且 \(1048583^{13}>2^{212}\)。这排除了仅靠上述共同条件把旧的短分母区间升级为全局判定的办法。它不提供字面 \(C\) 的平方内容信息。


## Reproduce

Run `python3 -I -B verify.py` for the complete original plane/chart enumerations and exact matched-size control, including its verified Gaussian coordinates. For the independent neighbor-primality claim on the unrelated 832-bit control, run `gp -fq -s 128M verify-neighbor.gp` with PARI/GP, expected output 1 (not rerun in the standard-library environment). No global literal C/T conclusion. Dependencies: #1760, #1805, #1808 and #1812.


## Independent neighbor certification

Audit Wave 173 independently reran PARI/GP and produced a portable 31-row ECPP proof for the matched-size stress-control neighbor. The root replayed this portable certificate with only the Python standard library. See the pinned [verifier and certificate bundle](https://github.com/Samsen879/a303656/tree/49b6cf7b9029e71490989418078a30d5164d2a8a/analysis/research-index/wave-173). This is separate from the original literal C and does not determine it.
