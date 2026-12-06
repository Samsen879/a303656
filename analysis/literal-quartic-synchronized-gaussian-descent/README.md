# Descend the reciprocal Pell blocks and isolate a new inert gate

**两条互反 Pell 表示可以同步下降为原 \(C\) 的一个整数高斯范数。** 下降给出两类新约束。原 \(C\) 的分裂素因子若进入某一块，其高斯取向由进入的是哪一块决定。原 \(C\) 的惰性素因子则必须通过一个额外平方类门，即使它在 \(C\) 中的赋值为偶数。后者确实能排除一个已有整数两平方表示的控制。字面 \(C\) 仍为 **UNKNOWN**。

### 同步下降与取向约束

保留
\[
C=\frac{3^{540}+5^{270}+7986363-3^{113}-5^{200}}{441\cdot39929},
\quad u=2370,\quad M=C-u^2,\quad r=u-1,\quad s=u+1 .
\]
设共享虚坐标图中有整数点。令
\[
n=(Y^2+r^2)/M,\quad d=Y^2+s^2,\quad X=Y^2+u^2+1,\quad Z=B+2i.
\]
有 \(NZ=nd,\ d-Mn=4u\)。同步 gcd 读数决定各块哪些完整素幂要翻转。取目标方向的两个因子 \(\alpha,\beta\)，满足 \(Z=\alpha\beta,\ N\alpha=n,\ N\beta=d\)。也可以直接用高斯 Euclid 求 \(\alpha=\gcd_{\mathbb Z[i]}(Z,n)\)，再精确除出 \(\beta\)，无需知道 \(n,d\) 的分解。

令 \(W=X+iuB\)。两条互反式给出
\[
W=d+iuZ=Mn+iu\bar Z,\qquad NW=Cnd.
\]
于是 \(\beta\mid W,\ \bar\alpha\mid W\)。即使 \(n,d\) 共享素数，\(\beta,\bar\alpha\) 也互素，因为本原的 \(Z\) 只采用一个方向。故
\[
\boxed{\gamma=\frac{X+iuB}{\bar\alpha\beta}\in\mathbb Z[i],\quad N\gamma=C.}
\]
同一个 \(\gamma\) 同时满足
\[
\gamma\bar\alpha^2=B+i(un-2),\qquad
\gamma\beta^2=MB+i(ud+2M).
\]
这两式分别除以 \(n,d\)，正是两条有理范数表示。整数耦合还给出以下精确约束：

- **分裂取向。** 若 \(p\mid C\) 且 \(p\mid n\)，则 \(\gamma\) 在 \(p\) 上的整幂与 \(Z\) 反向。若 \(p\mid C\) 且 \(p\mid d\)，则与 \(Z\) 同向。因为 \(\gcd(C,u)=1\)，这样的 \(p\) 至多进入一块。分别在 \(p\) 的两个方向上看 \(\gamma\beta=M\alpha+iu\bar\beta\) 和 \(\gamma\bar\alpha=\bar\beta+iu\alpha\)，其中一个方向的右端是单位，便得到结论。
- **整数内容。** \(\gcd(\Re\gamma,\Im\gamma)=\gcd(X,B)\)。两边均为奇数。若一个素数整除任一侧，它整除 \(C,X,B\)，因而在 \(nd=B^2+4\) 上为单位。此时除以 \(\bar\alpha\beta\) 保持坐标的共同赋值，且 \(p\nmid u\)，所以两侧逐素数相等。

### 原 \(C\) 的惰性素因子门

对任意 \(p\equiv3\bmod4\) 且 \(p\mid C\)，字面图在 \(p\) 处有局部点，当且仅当
\[
v_p(C)\ \text{为偶数},\qquad
\left(\frac{-(u^2+1)}p\right)=1.
\]
这里使用了已核对的 \(\gcd(C,u(u^2+1))=1\)。必要性来自 \(X^2-MB^2=4C\) 和 \(M\equiv-u^2\bmod p\)。这个二元范数在模 \(p\) 各向异性，所以 \(X,B\) 同时被 \(p\) 整除，范数赋值为偶数，而 \(X=Y^2+u^2+1\) 给出平方类条件。反过来，若 \(v_p(C)=2e\)，先在非分裂二次扩张中解单位范数 \(4C/p^{2e}\)。有限域范数满射，且所得解至少有一个单位坐标，可用 Hensel 提升。乘回 \(p^e\) 后，再从模 \(p\) 的非零根提升 \(Y^2=X-(u^2+1)\)。

失败的惰性素数不会出现在同步翻转块里。因为一旦有局部点，\(p\mid B\) 即给出 \(nd\equiv4\bmod p\)。**所以仅从两条翻转 gcd 的素因子读数，无法验收这一门。** 本轮核对了字面 \(C\) 的所需互素性，未取得一个触发该门的字面素因子。

### 精确控制与复验

小正控分别验收了普通下降、非本原下降和进入第二块的同向约束。严格反控为 \(u=2,\ M=2053,\ C=2057=44^2+11^2\)。虽然 \(v_{11}(C)=2\)，但 \(-5\equiv6\) 在模 \(11\) 非平方，所以整个四次图无解。

Replay with `python3 -I -S -B verify.py`.

实跑得到 \(\gamma=(-47,-10),(3,0),(5,2)\)，以及反控在 \(11\) 处拒绝。下降需要一个完整四次图整数点作为输入。它提供了验收和排除条件，尚未构造字面点或判定原 \(C\)。
