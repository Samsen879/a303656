# 真实前缀中已经用掉大量高度的方向

## 1. 两个符号分开计价（P-WALL-62 · PROVED）

[MODEL §6](MODEL.md) 的 (M1) 只给**新增量**。把它和原生上界直接相加会留下误差。这里处理更强的约束：要求包括未改标号在内的全表用量，也不超过按真实整数逐项计算的大小。

对 $W=(i,j)\ne0$ 写 $S=\|W\|_\infty,\ A=3^{i_+}5^{j_+},\ B=3^{i_-}5^{j_-}$，$i_\pm=\max(\pm i,0)$。令 $\Phi_r(X,Y)=\prod_{\operatorname{ord}(\zeta)=r}(X-\zeta Y)$ 为齐次分圆多项式。实际非平方底数和平方底数的阶分别记为
$$
 R_p(W)=\operatorname{ord}_p(b_{3p}^i b_{5p}^j),\qquad
 e_p(W)=R_p(W)/(R_p(W),2).
$$
上标 0 指原生值。对惰性 $p>3$，$e_p$ 为奇数，$R_p=e_p$ 或 $2e_p$。以下右侧**始终用 $3,5$**。要检验的总账为
$$
       \boxed{\quad
             \prod_{p:R_p(W)=r} p\ \le\ |\Phi_r(A,B)|
                   \quad (W\ne0,\ r\ge1).
              \quad}                                              \tag{LQ1}
$$
每颗只计一次。原生表满足更强的**整除**：$p$ 不整除 $AB$，且整除 $A^r-B^r$，不整除任一 $A^d-B^d$（$d\mid r,\ d<r$）。由恒等式 $X^r-Y^r=\prod_{d\mid r}\Phi_d(X,Y)$ 得 $p\mid\Phi_r(A,B)$。系数为整数可按 $r$ 递增对首一多项式作长除法。模型只检验 (LQ1) 的大小，**没有**冒充整数整除。

只需对本原 $W$ 做。若 $k\ge1$，则
$$
    \Phi_r(A^k,B^k)
         =\prod_{d:\,d/(d,k)=r}\Phi_d(A,B),                      \tag{LQ2}
$$
因左边为首一齐次式，令 $B=1$ 所有根无重，按其阶恰为右边，且 $d\mid kr$。另一方面 $R_p(kW)=R_p(W)/(R_p(W),k)$。各 $d$ 对应的标号互不相交。故 (LQ2) 也给**平方**底数 $9^i25^j$ 的全部准确阶检验。将 (LQ1) 对 $r\mid n$ 相乘，得到所有 $n\ge1$ 的 $|A^n-B^n|$ 检验；对 $r\mid 2n,\ r\nmid n$ 相乘，得到 $|A^n+B^n|$ 检验。

设 $e$ 为奇数，$r=e$ 或 $2e$，记 $T=S\varphi(e)=S\varphi(r)$。则
$$
 \log|\Phi_r(A,B)|\le T\log 30,\qquad
 \log|\Phi_r(A,B)|\ge (2/5)T\quad(T\ge2^{40}).                   \tag{LQ3}
$$
上界因 $\max(A,B)\le15^S$。若 $r>1$，对 $0\le t\le1$ 和 $|\zeta|=1$，由 $1-t\le|1-t\zeta|$ 有 $|1-\zeta|\le2|1-t\zeta|$，且 $|\Phi_r(1,1)|$ 是正整数。故对数至少 $\varphi(r)(\log\max(A,B)-\log2)\ge T\log(3/2)>2T/5$。若 $r=1$，一项为 1 时直接成立。其余为 $3^a,5^b$，$1\le a,b\le S$。引用 [基线 P01 引理 1](../n-tail-20261213/TOWER.md)，
$$
    |a\log3-b\log5|\ge \exp(-2^{22}\log^2(2S)),\quad S\ge2.
$$
用 $1-e^{-x}\ge\min(x,1)/2$，得 $\log|A-B|\ge S\log3-\log2-2^{22}\log^2(2S)$. 在 $2^{40}$ 处 $2^{22}\cdot41^2<2^{40}/4$，且 $\log^2(2S)/S$ 以后递减，足够。$4\mid r$ 时 $R_p(W)=r$ 永不发生，(LQ1) 直接成立。

## 2. 在真实前缀中找需要避开的方向

令 $P\ge7$，下文 $p$ 均为 $3<p\le P$ 的真实惰性素数，在这一节的所有阶都用原生 $3,5$。对固定 $e$ 只计本原 $W$，定义
$$
     R_P(W,e)=\sum_{p:e_p^0(W)=e}\log p,\qquad
     \mathcal B_e(P)=\{W:\ R_P(W,e)\ge T/8\}.
$$
这里把两种原生符号一起计，足以同时保护两条不同的 (LQ1)。空和不入选。对所有 $e$ **一致**有
$$
                    \boxed{\ e\,|\mathcal B_e(P)|
                                \le P^{8/9+o(1)}.\ }              \tag{LQ4}
$$
起点未有效化。若非空则 $e\le P$ 为奇数，$T\le8P\log P$。分 $M\le S<2M$ 的二进段即可，最多 $O(1+\log P)$ 段。

**本原方向的两次计数。** 每颗的 $D=[h,g]$ 是映射 $W\mapsto9^i25^j\bmod p$ 的像群阶。若 $e_p^0(W)=e$，则 $e\mid D$，且 $W$ 在乘 $e$ 后该映射的核中，核的指数 $D/e$。因而若两向量都有此条件，其行列式被 $D/e$ 整除。直接地，在一个生成元下两轴的指数模 $D$ 与 $D$ 合起来互素，模 $D/e$ 既同时消去两个行向量，也消去它们的行列式乘这两个系数，故消去行列式。若还对另一颗 $D'$ 同时成立，须有 $[D,D']/e$ 整除。

同一族本原向量间的行列式若都被 $l$ 整除，则模长 $\le B_*$ 的成员至多
$$
                           4+8 B_*^2/l .
$$
按绝对值较大的一轴（相等时取第一轴）及其符号分四组。小分量除以大分量是 $[-1,1]$ 中既约分数，组内不重复，间隔 $\ge l/B_*^2$。这与 [P472 §1](../n-tail-20261213/SLOPE_TREE.md) 的间距方法相同。

记 $L_D=\sum_{p:D_p=D}\log p$、$M_e'=\sum_{e\mid D} L_D$（此和遍历 $D$），
$$
       \Psi=\sum_D L_D/D,\qquad
       \Xi=\sum_{D,D'}\frac{L_D L_{D'}}{[D,D']}.
$$
在一段上对所有本原 $W$ 求和，单计及有序双计（含自项）分别得
$$
 \begin{split}
 \sum_W R_P(W,e)&\le4M_e'+32 M^2 e\Psi,\\
 \sum_W R_P(W,e)^2&\le4(M_e')^2+32 M^2 e\Xi.                       \tag{LQ5}
 \end{split}
$$
这一步之所以需要本原方向，是因为互相平行的非本原倍数不能用分数间距控制。

**估算三个与方向无关的量。** $M_e'\le(P/e)\log P$，因为 $e\mid(p-1)/2$。由 [MOMENTS §3](MOMENTS.md) 的原生 rank 2 高度 $\sum_{D\le t}L_D\le44 t^{3/2}$，按二进段分到 $t=P^{2/3}$，其余用总对数 $\le P\log P$，得 $\Psi\le P^{1/3+o(1)}$。用 $\sum_{l\mid n}\varphi(l)=n$，
$$
 \Xi=\sum_{l\le P}\varphi(l)\left(\sum_{l\mid D}L_D/D\right)^2
 \le (1+\log P)\sum_D \tau(D)L_D^2/D .
$$
确实，对每个 $l$ 用 Cauchy，$\sum_{l\mid D,\ D\le P}1/D\le(1+\log P)/l$，然后交换和。因 $p\mid 9^D-1$，有 $L_D\le D\log9$，亦有 $L_D\le(P/D)\log P$。在 $D\le P^{4/7}$ 用前者和 rank 2 计数，在其余处 $L_D/D\le P^{-1/7}\log P$，故
$$
                         \Xi\le P^{6/7+o(1)}
$$
（用 [BACKGROUND §2](BACKGROUND.md) 的 $\max_{d\le P}\tau(d)=P^{o(1)}$）。

**三段合并。** 因 $\varphi(e)\ge e/(2(1+\log P))$，记 $B$ 是本段中入选人数。下列 $o(1)$ 均对 $e,M$ 一致。
* $Me\le P^{4/9}$，全方框给 $eB\ll eM^2\le P^{8/9}$。
* $P^{4/9}<Me\le P^{5/9}$，用 (LQ5) 第一式，$eB\le P^{o(1)}(P/(Me)+Me\Psi)\le P^{8/9+o(1)}$。
* $Me>P^{5/9}$，用第二式，$eB\le P^{o(1)}(P^2/(e(Me)^2)+\Xi)\le P^{8/9+o(1)}$。

这给 (LQ4)。指数 $8/9$ 用于证明替换数有固定幂节省，未主张最优。

## 3. 计算核验

运行 `python3 -I -B -S code/signed_height.py`。对模长至多 7 的本原 $W$，$1\le e\le15$ 的奇数及两种 $r$，在 $7\le p\le1009$ 全部 86 颗惰性素数上用 fibrekit 取两个阶，2304 个齐次分圆整数中有 248 对 $(W,e)$ 的两个符号下都观测到素因子。全部检验真整除和 9216 个 $k=2,3,4,5$ 的 (LQ2)。这里检验的是真数据，并没有为局部替换表要求整除。

再取 $P=64,512,4096$，模长至多 12 的 368 个本原向量，$e=1,3,\ldots,19$。为避免浮点，$\log p$ 的权统一换成二进制位数。直接计数对照行列式、两矩及 $\Xi$ 的约数展开与 Cauchy 上界。三窗里 $\Xi$ 向下取整为 38、172、440，相应整数放宽上界向下取整为 355、1876、5680。最后一组查 311875 个行列式、56455 个含自项的无序标签对，每个满足 $4+8 B_*^2/l$。仅以位数演示两矩，不对数值样本断言 (LQ4) 的起点。
