# Genus-two quotient with trivial rational lifting obstruction

**恢复判别式的亏格三曲线可精确降到亏格二，而且该商上的每个有理点都恰有两个有理提升。** 商上的平方自由扭型原本只可能由 \(2,3,5\) 支撑，三处局部检验排除了除 \(+1\) 外的全部扭型。这个结论没有高度限制。亏格二曲线的有理点尚未穷尽，本轮没有扩大高度搜索。

### 两个商及双向映射

将 \(\gamma\) 写成 \(A+B\sqrt5\)。定义
\[
P=2AB,\quad Q=A^2+5B^2,\quad G=A^2-5B^2,
\qquad U=Q^2-5P^2,\quad S=Q^2+10PQ+5P^2.
\]
直接展开得 \(U=G^2\)、\(S=\operatorname{Tr}(\omega\gamma^4)\)。设 \(q=P/Q\)，并令
\[
F(q)=15(1+10q+5q^2)^2-14(1-5q^2)^2.
\]
原恢复曲线 \(\mathcal C\) 的方程是 \(d^2=15S^2-14G^4\)。它有两个二次商：
\[
\mathcal E:\ y^2=F(q),\qquad y=d/Q^2,
\]
\[
\mathcal B:\ w^2=(1-5q^2)F(q),\qquad w=Gd/Q^3.
\]
相应对合在权射影坐标中是 \([A:B:d]\mapsto[5B:A:\pm25d]\)。

\(F\) 的四个根均为单根，且与 \(1-5q^2\) 互素。可用 \(x=(1+10q+5q^2)/(1-5q^2)\) 验证：方程 \(x=\pm\sqrt{14/15}\) 的二次判别式是 \(20(x^2+4)\ne0\)，而从 \(B/A\) 到 \(q\) 的分支值恰为 \(q=\pm1/\sqrt5\)。因此 \(\mathcal C,\mathcal E,\mathcal B\) 的亏格分别为 \(3,1,2\)。尤其 \(\mathcal C\to\mathcal B\) 是无分歧二重覆盖。 [Riemann–Hurwitz 公式](https://stacks.math.columbia.edu/tag/0C1B)

### 为什么亏格二有理点都能提升

把有限的 \(q\) 写成本原 \(P/Q\)，\(Q>0\)。设 \(F_h=15S^2-14U^2\)。若它来自 \(\mathcal B(\mathbb Q)\)，则 \(UF_h\) 是整数平方。因两者均非零，可以写成 \(U=\delta R^2,\ F_h=\delta T^2\)，其中 \(\delta\) 为带符号的平方自由整数。

- \(S-U=10P(P+Q)\)，所以 \(\gcd(U,F_h)\) 的素因子只可能是 \(2,3,5\)。若其他素数同时整除 \(U,S\)，本原性迫使 \(Q\equiv-P\)，继而给出 \(U\equiv-4P^2\ne0\)。
- \(U\) 为奇数或满足 \(v_2(U)=2\)，所以 \(2\nmid\delta\)。模 \(3\) 有 \(U\equiv P^2+Q^2\ne0\)，且 \(F_h\equiv1\)。
- 若 \(5\mid Q\)，则 \(v_5(U)=v_5(S)=1\)、\(v_5(F_h)=2\)，使 \(UF_h\) 的赋值为奇数。因此 \(5\nmid Q\)，也有 \(5\nmid U\)。

于是 \(\delta=\pm1\)，而 \(F_h\equiv1\pmod3\) 排除 \(-1\)。故 \(U,F_h\) 分别都是整数平方。

具体反向恢复时，对 \((q,w)\in\mathcal B(\mathbb Q)\)，取两个符号的 \(\eta=\pm\sqrt{1-5q^2}\)。当 \(\eta\ne-1\) 时设 \([A:B]=[1+\eta:q]\)，再取 \(d=Q^2w/\eta\)，其中 \(Q=A^2+5B^2\)。若 \(\eta=-1\)，必有 \(q=0\)，此时取 \([A:B:d]=[0:1:-25w]\)。反向从 \(\mathcal E\) 提升也用同一对 \([A:B]\)，但须另检验 \(1-5q^2\) 为平方，再取 \(d=Q^2y\)。

\(\mathcal B\) 无有理无穷远点，因为其六次式首项系数为 \(-125\)。\(\mathcal E\) 有两个有理无穷远点，但 \(Q=A^2+5B^2>0\) 排除了它们的有理提升。原恢复曲线在 \(B/A=0,\infty\) 的四个点都映到 \(q=0\)。若要回到本原 \(u+v\omega\)，将 \((A-B,2B)\) 缩成互素整数，同时将 \(d\) 乘同一缩放因子的四次幂。之后还需检查原来的整数平方门 \((G^2\pm d)/2\)；仅有曲线点还不能宣称恢复了比例。

### 最小复验

\(\mathcal E\) 上的 \(q=2/69,\ y=-15959/4761\) 是一个有限真点，且 \(1-5q^2>0\)，但该数不是有理平方，所以没有有理提升。这个反控也检验了两个商的区别。


Run `python replay_recovery_curve.py` for exact map evaluation, both lifts at the exceptional rational points, local twist exclusions, and the elliptic nonlifting control. The statement does not classify rational points on the genus-two quotient or the full even-ratio problem.
