# H91: carry circuits for fixed literal anchor exclusions

Scoped to the two fixed sum/product anchor conditions in each actual block. They are not necessary phase conditions, so this does not evaluate G, the actual full-top blocks or H_B. The auxiliary infinity family does not substitute for the literal E,S arithmetic. See #2530 for the distinct explicit-volume obstruction.

Run `python3 -I -B check_fixed_anchors.py` and `sha256sum -c SHA256SUMS`.

**用整式进位电路，剔除了两个字面全顶块中的两类联合迹约束。** 同一个证书构造还覆盖无界辅助指数族 \(d\,257^j\)。这次有限计算验证的是该无限族的一个饱和状态；结论来自阶的单调性。完整粗 \(G\) 和 \(H_B\) 仍未知。

### 两向联合约束与整式证书

在原二次迹环 \(R=\mathbb Z[T]/(T^2+356T+49284)\) 中，令
\[
Y=D_{5^a}(T),\quad Z=D_{11}(-356-T),\quad c=D_{1152}(38).
\]
同一有序谱对的两个相对迹 \(r_+,r_-\) 满足
\[
r_++r_-=YZ,\qquad r_+r_-=Y^2+Z^2-4.
\]
所以两类待剔除条件是
\[
C_+=YZ-c=0,\qquad C_\times=Y^2+Z^2-4-c=0.
\]
在字面原块的共同深度上，\(c\) 是字面原点 \(\beta^E\) 的逆地址幂的迹，因为 \(\beta^E=(\lambda^{1152})^{5215595E/g}\)，且 \(5215595E/g\) 与 \(9d\) 互素。两类条件都使用同一谱对的两向，三个原点相位均保留。

对 \(a=1,2\) 和两类 \(C\)，四个固定正整数 \(M=\operatorname{Nm}_R(C)\) 都是 12089 位。设 \(V(n)=D_{15gn}(38)-1\)。在字面 \(n=d\)，四个 \(\gcd(V(d),M)\) 均为 1，并已实际生成进位电路。

具体地，每个 Dickson 运算节点保存 \(x=Mq_x+r_x\)，其中余数 \(r_x\) 是普通小整数，商 \(q_x\) 是电路。乘法节点的精确更新为
\[
q_{xy}=M q_xq_y+r_yq_x+r_xq_y+\left\lfloor r_xr_y/M\right\rfloor .
\]
加减法直接用余数的 `divmod`。若末端小整数满足 \(u r+vM=1\)，则
\[
uV(n)+(v-uq)\overline C\,C=1
\]
是 \(R\) 中的精确整式 Bézout 见证。字面指数的每个见证用了 15721 个进位电路节点。程序还用模 \(M\cdot1000000007\) 的独立 Dickson 读数交叉检验了商。对粗物理行 \(U_0(n)=D_{1728n}(38)-1\)，只需把 \(V(n)/U_0(n)\) 的固定 Dickson 差商乘入物理系数；该差商可逐门生成，无需整数除法或展开 \(U_0\)。

### 一次饱和读数剔除无限族

四个范数都满足 \(257^{1510}\le M+1<257^{1511}\)。精确复验均给出
\[
\gcd\bigl(D_{257^{1510}}(D_{15gd}(38))-1,M\bigr)=1.
\]
对任一 \(p\mid M\)，令 \(z\) 是初态迹的倒数二次根。Frobenius 固定或反演 \(z\)，所以它的阶整除 \(p-1\) 或 \(p+1\)。到第 1510 层时，阶的 257 部分已经全部去掉。任何较早的迹 1 命中都会因 \(D_{257}(1)=1\) 持续到这一层；以后各层的阶保持不变。迹 1 只依赖该阶，包括 \(p=2,3\) 的退化情形。因此四个固定范数在**所有** \(n=d\,257^j\)、\(j\ge0\) 上都与 \(V(n)\) 互素。

此外，若再乘以只含大于四个 \(M\) 的最大值加 1 的素因子的整数，也不会改变这些局部阶。取 \(j=0\) 和平方自由乘数，便得到无界的平方自由辅助库存。辅助指数沿用固定递推；字面 \(E,S\) 和原轨道均未替换。

在原负签名深度一素数 \(8566145281\)，两组谱根给出的四个锚读数均非零。将和约束的比较常数偏移 \(1163840728\)，同一素数立即命中 \(a=1\) 的变更锚。这限定了证书的适用范围，且该素数的原谱阶与两个全顶块不同。原九正、47 负及字面 \(e=73\) 均已重放通过。


The included independent implementation counts 3,156 composite recurrence/quotient nodes per anchor; the reported 15,721 counts a different expansion of elementary arithmetic gates. These are implementation counts rather than a theorem about minimum circuit size.
