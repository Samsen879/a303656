# Sharp fixed denominator for the relative norm of the actual frozen Pell quotient

**原冻结余因子 \(C=D/101\) 有一个统一且最优的分母上界。** 若 \(C\) 是高斯范数，则对应的相对范数方程一定有
\[
\gamma=u^2+v^2,\qquad u,v\in\tfrac14\mathbb Z[\sqrt{31}]
\]
的见证。反之，这样的见证可以恢复 \(C\) 的整数两平方坐标。分母上界 \(4\) 是紧的，同一商形式的 \(Z=72\) 正控排除了分母 \(1,2,3\)，并在分母 \(4\) 恢复了实际整数坐标。

这把字面 \(k=6721\) 上的无限分母搜索降成一个完整的固定分母整数判定。**该判定仍随实际坐标高度增长，本轮没有跑完该指数，也没有得到第十正项。**

### 局部充要条件与分母 \(4\) 的证明

令 \(s=\sqrt{31}\)，\(K=\mathbb Q(s)\)，\(L=K(i)\)。沿原冻结轨道保留原商
\[
\gamma=\frac{H+s}{73-3s}=a+bs,\qquad
a=24+73\ell,\quad b=1+3\ell,\quad
\ell=\frac{H-1659}{5050},\qquad C=N_{K/\mathbb Q}(\gamma)=D/101.
\]
这里 \(3a-73b=-1\)，\(\gamma\) 全正，\(C\) 为奇数且 \(31\nmid C\)。

在这些假设下，局部条件恰好是 **每个整除 \(C\) 的 \(p\equiv3\pmod4\) 都有偶赋值**。理由如下。

- 两个实处由全正性通过。
- 在 \(2\) 处，\(-31\equiv1\pmod8\) 是 \(\mathbb Q_2\) 中的平方，故 \(K_2=\mathbb Q_2(i)\)，相对扩张分裂。
- 每个奇 \(p\mid C\) 在 \(K\) 中分裂。因为 \(\gcd(a,b)=1\) 且 \(p\ne31\)，只有一个分支整除 \(\gamma\)，其赋值恰是 \(v_p(C)\)。在该分支，\(L/K\) 分裂当 \(p\equiv1\pmod4\)，否则是不分歧二次扩张，其范数恰要求偶赋值。
- 其余奇素处的 \(\gamma\) 是单位，分裂和不分歧二次扩张的单位范数都满射。

下面的理想构造同时证明这些条件充分，并给出分母界。\(K\) 的 Minkowski 界为 \(\sqrt{124}/2<6\)，范数为 \(2,-3,5\) 的元素 \(39+7s,11+2s,6+s\) 处理了全部小素理想，所以 \(h(K)=1\)。判别式 \(-31\) 有三个约化正二元型，故 \(h(\mathbb Q(is))=3\)。Kuroda 公式给出 \(h(L)=3Q/2\)，其中单位指数 \(Q\in\{1,2\}\)。由整数性得 \(h(L)=3\)。[Lemmermeyer 的 Kuroda 类数公式](https://www.impan.pl/pl/wydawnictwa/czasopisma-i-serie-wydawnicze/acta-arithmetica/all/66/3/108152/kuroda-s-class-number-formula)

记横线为 \(i\mapsto-i\)。局部条件允许构造整理想 \(J\) 使 \(J\bar J=(\gamma)\mathcal O_L\)。设 \(P,\bar P\) 是 \(L/K\) 中两个二进素理想。\(P\) 在 \(\mathbb Q(is)\) 中的理想范数是一个范数为 \(2\) 的非主素理想，因为 \(x^2+31y^2=8\) 无解。因此 \([P]\ne1\)。又因 \(P\bar P\) 来自 \(K\) 的主理想，\([P/\bar P]=[P]^2\) 生成整个三阶类群。

所以可选 \(j\in\{-1,0,1\}\)，使 \(J(P/\bar P)^j=(w)\)。两个二进素处至多一个出现赋值 \(-1\)，且 \(1+i\) 在两处的赋值都是 \(1\)，故 \((1+i)w\in\mathcal O_L\)。相对范数 \(w\bar w\) 与 \(\gamma\) 只差一个全正单位。基本全正单位 \(1520+273s\) 是积分单位 \((39+7s)/(1+i)\) 的相对范数，因此可调整 \(w\) 使 \(w\bar w=\gamma\)，并保持 \((1+i)w\) 的整性。最后，\(\mathcal O_L=\mathbb Z[i,(1+is)/2]\)，这是两个互素判别式 \(-4,-31\) 的整数基的乘积。再除以 \(1+i\)，实部和虚部都落在 \(\frac14\mathbb Z[s]\)。

这个充要条件涉及 **\(C\) 的全部实际惰性素因子**。有限素数面板通过不能代替该条件。

### 固定分母判定

设 \(u=(x+ys)/d,\ v=(z+ws)/d\)。令
\[
E=y^2+w^2,\quad B=\frac{bd^2}{2},\quad W=xw-yz,\quad X=ad^2-62E.
\]
原方程推出 \(X^2+124W^2=Cd^4\)。反过来，枚举这个二元式的整数解，由 \(X\) 计算整数 \(E\)。对每个 \(E=y^2+w^2>0\)，检查
\[
x=\frac{By+Ww}{E},\qquad z=\frac{Bw-Wy}{E}
\]
是否为整数；通过就得到见证。\(E=0\) 直接检验。这只需枚举 \(|W|\le d^2\sqrt{C/124}\)，每个候选 \(E\) 至多检查 \(1+\sqrt E\) 个 \(y\)。故 **只跑 \(d=4\) 就是完整判定**，其成本仍是实际高度的幂。

在 \(Z=72\) 对照，固定分母程序得到
\[
u=(-181+s)/4,\qquad v=(157+9s)/4.
\]
向 \(\mathbb Q(i)\) 取相对范数直接给出 \(662-3587i\)，进而 \(t+10=106563^2+45631^2\)。在冻结 \(k=0\)，**同一个商**有 \(v_{302851}(C)=1\)，所以所有分母都被严格排除。冻结 \(k=6721\) 仍缺完整判定。


## Replay

Run `python3 -I -S -B replay.py`. The relative norm class-number step uses [Lemmermeyer, Kuroda’s class number formula](https://doi.org/10.4064/aa-66-3-245-260). The minimal denominator control is the same quotient-form Z=72, not a new protected positive. The fixed-denominator test remains expensive in actual coordinate height and was not evaluated at k=6721. This is not a finite small-prime equivalence.
