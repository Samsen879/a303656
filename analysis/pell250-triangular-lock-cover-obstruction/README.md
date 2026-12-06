# Exact CRT densities and no finite cover by normally lifting Pell locks

Continuation of [#1200](https://github.com/Samsen879/a303656/pull/1200). Distinct test primes share tame activation periods; no independence is assumed before conditioning on the shared CRT base. Only normally lifting simple reachable roots and the explicitly safe constant phases satisfy the no-cover guarantee. Permanent odd phases in anomalous classes are not ruled out here.

**任何有限组正常升阶的奇锁都不能覆盖原 \(+10\) 保护子进程，即使各锁的周期共享素数。** 对更一般的面板，我得到一个精确的 CRT 公式。它区分了共享周期、已冻结的根数字，以及真正可以相乘的剩余概率。未增加新素数面板，未取得第十个正项。

### 联合密度的精确公式

在 \(k=20487+27532j\) 上，对每个不同的测试素数 \(p\)，设 \(h_p\) 是其模 \(p\) 的周期，且 \(p\nmid h_p\)。先按 \(j\bmod h_p\) 分类。每一类的赋值或者恒定，或者有形如
\[
v_p(t+10)=d+v_p(j-\alpha),\qquad \alpha\in\mathbb Z_p
\]
的单根公式。这里 \(d,\alpha\) 可以随该类改变。

令 \(H=\operatorname{lcm}_p h_p\)，固定一类 \(j\equiv r\bmod H\)，并置 \(e_p=v_p(H)\)。定义 \(b_p(r)\) 为这一类中 \(p\) 给出奇赋值的条件密度。

- 若赋值恒定，\(b_p(r)\) 直接取 \(0\) 或 \(1\)。
- 若根的前 \(e_p\) 位与 \(r\) 不同，令 \(a=v_p(r-\alpha)<e_p\)，则 \(b_p(r)\) 是 \(d+a\) 的奇偶。
- 若前 \(e_p\) 位吻合，则
  \[
  b_p(r)=
  \begin{cases}
  p/(p+1),&d+e_p\text{ 为奇数},\\
  1/(p+1),&d+e_p\text{ 为偶数}.
  \end{cases}
  \]

固定 \(r\) 后，**剩余**的各素数数字由 CRT 独立，所以共同逃逸的自然密度恰为
\[
\boxed{\frac1H\sum_{r\bmod H}\ \prod_p(1-b_p(r)).}
\]
有限深度的公式直接来自 CRT。截断深度趋于无穷时，遗漏的尾密度由各根邻域的几何级数控制。对任意子面板使用同一公式，就能检验无条件独立性。各 \(h_p\) 两两互素且 \(H\) 与所有测试素数互素，是可以直接相乘的充分条件。存在共享周期时，应先条件化再求平均。

### 为什么正常升阶的有限 Pell 面板必有逃逸

对 Pell 锁，\(h_p\mid p-(10/p)\)。若另一个**奇**素数 \(q\mid h_p\)，必有 \(q<p\)，因为 \(p+1\) 是偶数，其任一奇素因子至多为 \((p+1)/2\)。因此激活 \(p\) 的周期只会读取较小的测试素数数字。先固定面板以外的周期数字，再按 \(p\) 递增处理。轮到 \(p\) 时，激活类已经确定，自己的 \(p\)-进数字仍自由。

若每个激活类是单根型或恒偶型，则这一步的条件逃逸概率至少为 \(1/(p+1)\)。所以
\[
\boxed{\operatorname{dens}(\text{共同逃逸})\ge\prod_p\frac1{p+1}>0.}
\]
这也能构造一个逃逸同余类：按同一顺序为每个活跃根选择足够的数字，使赋值有限且为偶数。

在 \(p\nmid2\cdot3\cdot5\cdot31\cdot43\) 的好素数处，迹多项式的根是简单的，也不在环面的 \(\pm1\) 相位。写 \(\rho=\beta^4,\ V=27532M\)，并令 \(\delta_p=v_p(\rho^{Vh_p}-1)\)。正常升阶 \(\delta_p=1\) 给出上述单根型。若 \(\delta_p>1\)，某一激活类可能在进入可动数字之前已经固定了较低的奇赋值。**因此，全覆盖至少需要一个永久奇赋值的周期类。** 仅有跨素数周期依赖，无法弥补这一缺口。对含异常类的面板，精确判定仍可用上面的 \(H\) 行公式：每一行都必须有一个 \(b_p(r)=1\)。

### 复验对照

真实的 \(55171\) 锁在根类 \(j=351+1061u\) 上，未冻结根数字时的奇赋值条件概率是 \(55171/55172\)。冻结 \(u\equiv17834\bmod55171\) 后，条件概率反转为 \(1/55172\)。实际取 \(u=17834\) 得到赋值二。下面另有一个**抽象相关反控**，展示共享数字造成的乘法失效。它不是新增 Pell 素数证书。

The complete [exact verifier](verify.py) uses the frozen #213 source beside it.

实跑通过，并重放了原九正、全部 47 负门及 \(e=73\) 的精确赋值一。逃过有限面板的指数仍需独立整数范数证书。未写 GitHub。 [#213 冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)
