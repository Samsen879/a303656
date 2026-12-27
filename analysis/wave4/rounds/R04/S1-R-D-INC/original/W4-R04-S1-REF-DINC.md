# A303656 · Wave 4 R04 S1 · REF-DINC 独立审查报告

**受审主张**　W4-R03-S1 / D-INC。**审查人**　1 of 2。**裁决**　ACCEPT。

## 1. 裁决及其量词

**FINITE COMPUTATION｜VERIFIED。** 原 RESULT CARD 的证据标签保留为 `FINITE COMPUTATION`。六个小阶 gcd、五阶整数证书的两个原阶方向、七阶整数证书及同一固定目标的等号见证均通过独立复算。

**PROVED｜VERIFIED。** 对报告中的全素数断言另作裁决：**ACCEPT**。其证明是穷尽形状的全称归约，加上上一项可复算的有限整数证书。结论适用于任意大的惯性素数。具体陈述如下：

- 设 \(p>3\) 是素数，\(p\equiv3\pmod4\)，\(h=\operatorname{ord}_p9\)，\(k=\operatorname{ord}_p25\)。固定 \(c=(c_1,c_2)\in\{0,1\}^2\) 和一个对所有原子、行、列共同使用的 \(z\in\mathbf F_p^\times\)。
- 按素数递增，同时揭示两个指数坐标的**完整**主分量。取 \(\ell=\max\{q:q\text{ 为素数},\ q\mid hk\}\)，置 \(n=\ell^{v_\ell(h)},\ m=\ell^{v_\ell(k)}\)，并要求 \(1<\min(n,m)<\max(n,m)\)。
- 对固定其余有效主坐标得到的**每一个**原子 \(x\)，以完整新坐标的均匀直积为分母，都有 \(\tau_z(x)\le 2/125\)。等号当且仅当该实例的 \(\{n,m\}=\{5,25\}\) 且该原子有两个命中。
- 取 \((p,c,z)=(4051,(0,0),6)\)，可以在**不同原子**取得同大陪集与异大陪集等号。因此一个共同目标足以证明该常数对这两类分别 sharp。这里的存在量词只须一个有序原阶方向；两个方向都已纳入上界。

**UNRESOLVED。** 按冻结 frontier，这是新主张 W4-R03-S1 的第一张 scoped 票。本审查没有给 W4-R01-S2 的 \(2/27\) 增票。D-INC 仍为 PARTIAL，(N) 与 A303656 仍开放，材料尚无人工审查。

## 2. 完整原生层、零目标与五种形状

**PROVED｜VERIFIED（原稿 §2）。** 设 \(r=h/n,t=k/m\)。固定原子 \(x=(a_0\bmod r,b_0\bmod t)\)。所有可能的原指数恰为
\[
 a=a_0+ri\pmod h,\quad b=b_0+tj\pmod k,\qquad
 0\le i<n,\quad 0\le j<m.
\]
记 \(U=3^{c_1}9^{a_0}, V=5^{c_2}25^{b_0}\)，均在 \(\mathbf F_p^\times\) 内计算。\(9^r,25^t\) 的阶分别为 \(n,m\)。设 \(\mu_d\) 为所有 \(d\) 次单位根，上述指数双射到 \(U\mu_n\times V\mu_m\)。在公共 lcm 环面上，完整新坐标到这张有效表的投影为满同态的平移，所有原像等势。故
\[
 N_x(z)=\#\{(X,Y)\in U\mu_n\times V\mu_m:X+Y=z\},
 \qquad\tau_z(x)=\frac{N_x(z)}{nm}.
\]
用到的有限群事实可内部证明：元素阶都整除 \(p-1\)，它们的最小公倍数 \(e\) 也整除 \(p-1\)。多项式 \(T^e-1\) 有全部 \(p-1\) 个非零域元素为根，所以 \(e=p-1\)。为 \(e\) 的各个极大素数幂取具有该素数幂阶的元素（从相应元素取幂即可），其乘积有阶 \(e\)。这给出循环性、各阶子群的唯一性和 \(U\mu_L=V\mu_L\Longleftrightarrow U^L=V^L\)。因为 \((p-1)/2\) 为奇数，而 9、25 都是平方，\(h,k\) 均为奇数。

**PROVED｜VERIFIED（P-z0）。** 写 \(s=\min(n,m), L=\max(n,m)\)。短边取一个值，长边的补数唯一。因此 \(N_x\le s\)。在 \(z=0\) 时，\((u,v)\mapsto u/v\) 的像为 \(\mu_L\)，核大小为 \(nm/L=s\)。非空解集恰为核的一个仿射陪集，且
\[
 N_x(0)=s\,\mathbf1_{-V/U\in\mu_L},\qquad
 \tau_0(x)=L^{-1}\mathbf1_{-V/U\in\mu_L}.
\]
这一步保留了整条零目标线。给定下述小形状排除，递增末轮必有 \(L\ge25\)。

**FINITE COMPUTATION｜VERIFIED。** \(p=4051,c=(1,0),z=0\)，在 \((40,0)\bmod81\) 有五点，其中 \((a,b)=(202,0)\) 给 \((X,Y)=(4050,1)\)。这一原子的密度为 \(5/125=1/25\)，所以非零定理确实需要排除零目标。

**PROVED｜VERIFIED（原稿 §4.1）。** \(L\ge63\) 时 \(\tau_z\le1/L\le1/63<2/125\)，末一严格不等式为 \(125<126\)。其余情形的长边是同一奇素数的至少二次幂，至多 62。因此只有下表五种形状。这一穷尽只用 \(L\)，不对 \(p\) 预设截点。

| 无序主阶 \((s,L)\) | 对实际递增末轮的判定 | 核查位置 |
|---|---|---|
| \((3,9),(3,27),(9,27)\) | 原生阶不可能 | 本节 |
| \((5,25)\) | 每原子至多两点 | §§3–4 |
| \((7,49)\) | 每原子至多五点，\(625<686\) 给 \(5/343<2/125\) | §5 |

**FINITE COMPUTATION｜VERIFIED。** 当最后一个素数为 3，两个奇阶只有素因子 3，即 \(h=n,k=m\)。因此 \(p\mid\gcd(9^h-1,25^k-1)\)。按上表三个小形状，正反方向的 gcd 依次为 \((56,56),(56,56),(1064,1064)\)。\(56=8\cdot7\)，\(1064=8\cdot7\cdot19\)。在 7 两阶为 \((3,3)\)，在 19 两阶为 \((9,9)\)。两个基数的所有有序情形均已覆盖。由此，原稿 §3 的旧 \(2/27\) 证明不构成本次全素数归约的前提。

## 3. 五阶短边：从同一目标的三个命中到 161 个整数

**PROVED｜VERIFIED（原稿 §4.2 几何部分）。** 这一节只为几何计算把短边放在前。若有三点命中，短边三个不同指数属于 \(\mathbf Z/5\)。每个三元素集都有唯一中点：以五个中点和两个无向步长构造十个集合，中点 \(a\) 满足三元素之和为 \(3a\)，所以不同中点不能重复；给定中点的两个集合也不同。总数正好是 \(\binom53\)。

因此同一目标的三对值可写成 \((X,Y),(X\omega,Yv),(X\omega^2,Yw)\)，其中 \(\omega\) 阶为 5，\(1,v,w\in\mu_{25}\) 两两不同。相邻两次等和相减给
\[
 X(\omega-1)=-Y(v-1),\quad X\omega(\omega-1)=-Y(w-v),
 \quad w-v-\omega v+\omega=0.
\]
若 \(v=\omega\)，第二对的和为 \(\omega z=z\)，这与 \(z\ne0\) 矛盾。若 \(v\) 阶为 25，取 \(\eta=v\)；若阶为 5，可选本原 25 次根 \(\eta\) 使 \(\eta^5=v\)，因为在循环的 25 阶群中，五次幂把生成元映到所有 5 阶生成元。写 \(v=\eta^i,\omega=\eta^b,w=\eta^j\)。于是
\[
 i\in\{1,5\},\quad b\in\{5,10,15,20\}\setminus\{i\},\quad
 1\le j\le24,\ j\ne i,\qquad
 P(T)=T^j-T^i-T^{i+b}+T^b .
\]
\((4+3)23=161\) 行，\(j=b\) 没有被误删。必要条件为 \(P(\eta)=0\)。

**PROVED｜VERIFIED（从有限域到整数）。** 令 \(\Phi=1+T^5+T^{10}+T^{15}+T^{20}\)。在自由秩 20 的 \(\mathbf Z[T]/(\Phi)\) 上，乘以 \(P\) 有整数行列式 \(E\)。按原稿的行约定，矩阵乘列向量 \((1,\eta,\ldots,\eta^{19})^t\) 为零，因为每个行多项式在 \(\eta\) 的值为 \(\eta^d P(\eta)\)。故三点命中蕴含 \(p\mid E\)。这个方向不要求由 \(p\mid E\) 构造出原生指数或共同目标。

**PROVED｜独立复算原理。** 为避免依赖作者的矩阵消元，我用四个分裂素数重建每个整数。复数域上，\(\Phi\) 的 20 个不同根是全部本原 25 次根。在这些根上取值是次数小于 20 的多项式空间的同构：单射来自根数，维数相同。故若 \(\xi\) 是一个本原根，
\[
 E=\prod_{u\in(\mathbf Z/25)^\times}P(\xi^u),\qquad 0\le E\le4^{20}.
\]
非负性由成对复共轭给出。在一个 \(q\equiv1\bmod25\) 的素域中同样有 20 个互异根，故在该域将 20 个值相乘得到 \(E\bmod q\)。用互素模数逐次提升：若当前是 \(e\bmod M\)，新余数为 \(a\bmod q\)，取 \(e+M[(a-e)M^{-1}]_q\)。最后模积大于 \(4^{20}\)，区间内只有一个可能的整数。

**FINITE COMPUTATION｜VERIFIED。** 四组 \((q,\xi_q)\) 为 \((1051,55),(1151,110),(1201,96),(1301,44)\)，逐个试除判素并核对根的阶为 25。模积 \(1890159022201>4^{20}=1099511627776\)。161 个复原值全部为正，共 24 种，最大值 \(503284375\)。独立核验器逐一核对以下完整集合：

```text
5, 25, 505, 755, 1255, 2005, 2525, 3125, 3775, 5255, 6275, 6505,
11255, 14255, 15005, 15025, 126755, 140755, 176005, 200755, 585505,
1405505, 9765625, 503284375
```

## 4. 五阶短边：把两个有序原阶接回实际末轮

**PROVED｜VERIFIED（本审查最危险步骤）。** 重新按基数 9、25 排列坐标。最大支撑素数为 5，且两阶都是奇数，故只有 \(h=n3^a,k=m3^b\)，其中 \((n,m)\) 要分别取 \((5,25)\) 和 \((25,5)\)。若三点命中，设上节 24 个值的 lcm 为 \(D\)，则 \(p\mid D\) 且 \(p\le503284375<3^{19}=1162261467\)：\(p\) 整除的是某一个非零行列式。由 \(3^a\le h<p\), \(3^b\le k<p\)，有 \(a,b<19\)。于是 \(h\mid n3^{19}, k\mid m3^{19}\)。必要条件变为
\[
 p\mid\gcd(D,9^{n3^{19}}-1,25^{m3^{19}}-1).
\]
原始行列式在交换几何长短边后仍通用；把 9、25 接回时必须使用各自那一列的指数。

**FINITE COMPUTATION｜VERIFIED。** 复算得到
\[
D=124794915899007780074474249453653567772139993628514153330078125.
\]

| \((n,m)\)，按基数 \((9,25)\) | \(\gcd(D,9^{n3^{19}}-1)\) | \(\gcd(D,25^{m3^{19}}-1)\) | 两列 gcd |
|---|---:|---:|---:|
| \((5,25)\) | 121 | 16885312411 | 11 |
| \((25,5)\) | 10980871 | 11 | 11 |

**PROVED｜VERIFIED。** 两种方向都要求 \(p=11\) 且 \(25\mid p-1\)，矛盾。故至多两点。这里不需要给高素数安排另一个渐近起点。

**FINITE COMPUTATION｜独立检查算术方向。** 只对上节的 24 个整数试除，取素因子中满足 \(p\equiv51\pmod{100}\) 者，得到以下完整表。每个原阶 \(d\) 均检查 \(g^d=1\) 及对每个 \(q\mid d\) 的 \(g^{d/q}\ne1\)。

| \(p\) | 151 | 251 | 1051 | 2251 | 2851 | 28151 | 40151 |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(\operatorname{ord}_p9\) | 25 | 125 | 105 | 125 | 19 | 14075 | 20075 |
| \(\operatorname{ord}_p25\) | 75 | 25 | 525 | 1125 | 95 | 14075 | 20075 |

**FINITE COMPUTATION｜反向压力测试。** 表中只有 \(p=1051\) 具有恰好 \(\{5,25\}\) 的主阶。其原阶 \(105,525\) 都含 7。在它的完整 5 主层上，取 \(c=(1,0),z=107,(a_0,b_0)=(0,14)\bmod21\)。三个且全部命中为 \((0,14),(21,308),(63,497)\)；域值为 \((3,104),(962,196),(28,79)\)，均同余于目标和 107。密度 \(3/125\)。这是原稿所列候选素数上的单原子检查，直接显示丢失末轮条件会使五阶结论为假。

## 5. 七阶短边：六根条件、两个行列式和独立 Bézout 证书

**PROVED｜VERIFIED（原稿 §4.3）。** 这里可以审查原稿较强的几何版本。设 \(p\) 是素数、\(49\mid p-1\)，取任意 \(U\mu_7,V\mu_{49}\) 和固定 \(z\ne0\)。短边除以 \(z\)，令 \(T=X/z\)、\(a=(U/z)^7\ne0\)、\(b=(V/z)^{49}\)。短边的七个 \(T\) 是 \(T^7=a\) 的全部互异根。命中恰等价于 \((1-T)^{49}=b\)。将 \((1-T)^{49}-b\) 除以 \(T^7-a\)，余式 \(R\) 的次数至多 6，对 \(i=1,\dots,6\) 有
\[
 [T^i]R=49C_i(a),\qquad
 C_i(A)=\sum_{u=0}^6 (-1)^{i+7u}\binom{49}{i+7u}A^u/49 .
\]
由 \(j\binom{49}j=49\binom{48}{j-1}\) 及 \(\gcd(j,49)=1\) 知这些整数系数确可除以 49。\(p\ne7\)，约去 49 合法。唯一含 \(b\) 的是常数项。

**PROVED｜VERIFIED。** 七根全命中，余式恒为零。恰六根命中，取唯一漏根 \(d\)，有 \(d^7=a\)；非零余式必须为
\[
 \lambda\frac{T^7-d^7}{T-d}
 =\lambda(T^6+dT^5+d^2T^4+\cdots+d^6),\qquad \lambda\ne0 .
\]
理由是六个互异根的六个一次因子都整除余式。在此情形，六个非常数系数按升幂排列是 \(\lambda(d^5,d^4,d^3,d^2,d,1)\)；在全命中情形它们全部为零。因此两情形都使
\[
 H_i(a)=0,\qquad H_i=C_iC_{i+2}-C_{i+1}^2,\quad i\in\{1,3,4\}.
\]
三个消失条件使用一个原子、同一个 \(z\)、同一个 \(a\)。无需证明子式消失足以反推出六根。

**PROVED｜VERIFIED。** 对 \((F,G)=(H_1,H_3),(H_1,H_4)\)，分别以 \(A^jF,A^jG\)（每种取 \(0\le j<12\)）的升幂系数作 24 行、补齐 24 列。如果 \(a\) 是公共根，每一行作用在 \((1,a,\ldots,a^{23})^t\) 上都为零。其首项为 1，故两个整数行列式都被 \(p\) 整除。即使某个多项式模 \(p\) 后降次，这个必要条件仍逐行成立。

**FINITE COMPUTATION｜VERIFIED。** 我用两条不同的算术路径核查该消元：

1. 从 1 连乘 49 次 \((1-T)\)，每一步把 \(T^7\) 换成不定元 \(A\)，再核对六行系数与二项式公式完全相同。对每个 24 阶矩阵 \(B\)，从 \(\operatorname{tr}(B^j)\) 恢复行列式。令 \(D(t)=\det(I-tB)=\sum c_i t^i\)。行列式按行求导及伴随矩阵恒等式给 \(D'(t)=-D(t)\operatorname{tr}(B(I-tB)^{-1})\)；因 \((I-tB)^{-1}=\sum_{i\ge0}t^iB^i\)，故 \(c_0=1\)，\(k c_k=-\sum_{j=1}^k\operatorname{tr}(B^j)c_{k-j}\)。程序每步检查整除，末项即 \(\det B\)（维数为偶数）。两个绝对值的位数依次为 **1387、1377**，精确 gcd 为 \(2^{26}5^{13}7^{144}\)。
2. 另对 \((H_1,H_i)\), \(i=3,4\)，用有理多项式扩展 Euclid，维持余式为两输入的线性组合。末余式为非零常数。归一化至 1 后统一清分母，程序逐系数复乘，验证 \(U_i H_1+V_i H_i=d_i\)，其中 \(U_i,V_i\in\mathbf Z[A]\)、\(d_i>0\)。两个 \(d_i\) 的位数为 **933、569**，且 \(\gcd(d_3,d_4)=2^4 5^2 7^{23}\)。这两个常数来自整系数恒等式，数值与前项的行列式有别；二者给出的可能特征集合完全一致。

**PROVED｜VERIFIED。** 公共根迫使特征只可能是 \(2,5,7\)。逐个都不满足 \(49\mid p-1\)。故七阶短边至多有五点命中。这个排除对任意上述两乘法陪集有效，允许两边交换；没有借用五阶的原生算术筛。

**FINITE COMPUTATION｜临界根数检查。** 另取一个归一化的 \(7\times49\) 小表，\(p=197,z=1,a=84,b=196\)。五个命中短根是 \(17,30,71,165,192\)，而 \((H_1,H_3,H_4)(84)\equiv(64,83,90)\pmod{197}\)。因此漏两根时不能沿用漏一根的等比系数条件。197 用于一般陪集几何分支。再取惯性素数 \(491\)，\(a=223,b=101,z=1\) 的三个命中短根为 \(3,176,459\)；计算的余式在整张七根集合上与原多项式一致。

## 6. 等号的共同目标、两种大陪集与有限最小性

**FINITE COMPUTATION｜VERIFIED（原稿 §5.1）。** 直接由列值查原指数，先在整个原生环面求解，再按两个指数各自模 81 分组。\(4051\) 的两原阶为 \(405=81\cdot5,2025=81\cdot25\)，支撑为 \(\{3,5\}\)。取定 \(c=(0,0),z=6\)，全部二点原子如下。域值每一对之和都是 \(4057\)。

| 原子 \(x\bmod81\) | 类型 | 全部指数对 \((a,b)\) | 域值对 \((9^a,25^b)\bmod4051\) |
|---|---|---|---|
| \((29,26)\) | 同大陪集 | \((29,1970),(353,1160)\) | \((1907,2150),(2150,1907)\) |
| \((7,68)\) | 异大陪集 | \((7,68),(250,1607)\) | \((2789,1268),(3925,132)\) |
| \((74,57)\) | 异大陪集 | \((236,462),(317,138)\) | \((1085,2972),(1066,2991)\) |

**FINITE COMPUTATION｜VERIFIED。** 类型由 \(U^{25}=V^{25}\) 逐原子单独核对。依表顺序，两边的 25 次幂分别为 \((3373,3373),(3641,1459),(2480,3875)\)。全体 \(81^2\) 个原子中，空、一点、二点数依次是 \(6360,198,3\)。均匀低位律的二点质量为 \(3/6561=1/2187\)，二阶矩为 \((198+4\cdot3)/(6561\cdot125^2)=14/6834375\)。最大值的分母始终是该原子的 125 个有效指数对。

**PROVED｜VERIFIED（原稿 §5.2 的固定目标锚）。** 一个原子的两个不同命中写作 \((X,Y),(uX,vY)\)。若 \(u=1\) 或 \(v=1\)，两点会相同。若 \(u=v\)，则 \(uz=z\) 迫使 \(u=1\)。所以
\[
 (X/z,Y/z)=(x,y)=\left(\frac{1-v}{u-v},\frac{u-1}{u-v}\right).
\]
对给定 \(p,c,z\)，检验 \(zx\in3^{c_1}\mu_h\)、\(zy\in5^{c_2}\mu_k\) 后，每个锚在两个原生指数循环中有唯一位置；乘上 \(u,v\) 保持在同一有效原子。反过来每一有向命中对给出这些比值。\(u,v\) 活跃、互异且排除 1，因此在 \(5\times25\) 上至多 \(4\cdot24-4=92\) 个比值对。在已经证得每格至多两点的前提下，每个二点格有且仅有两个方向，给出每一固定目标至多 46 个二点原子。46 是上界，4051 的上表只描述 \(z=6\)。

**PROVED｜VERIFIED（目标轨道）。** 在 4051，共同乘以 \(t\in\mu_{405}=\mu_{405}\cap\mu_{2025}\) 将两个原生母陪集各自映回自身。乘法在指数上是平移，在低位商上给双射；和由 \(z\) 变成 \(tz\)，\(U^{25}=V^{25}\) 的真假也保持。10 有阶 4050，因此每一 parity class 考察 \(z=10^j\), \(0\le j<10\)，正好覆盖每轨 405 个非零目标。

**FINITE COMPUTATION｜VERIFIED。** 独立核验器直接重建 40 张固定目标 fibre，按原指数同余分组，并将真实有向指数对集合与锚公式恢复的集合逐对匹配。两种类型都取得等号的充要条件是 \(c_1=0\)、\(j=2\pmod{10}\)，\(c_2\) 任取，每张均为一同二异。\(6/10^2\in\mu_{405}\)。作为量词对照，同在 \(p=4051,c=(0,0)\)，\(z=10\) 给四个异类二点格、零个同类二点格。固定目标“6”的计数不能沿用到“10”。另外，\(p\equiv3\pmod4\)、\(25\mid p-1\) 合为 \(p\equiv51\pmod{100}\)。至 4051 的该数列中有 14 个素数，仅 1051 和 4051 有恰好 \(\{5,25\}\) 的主阶；前者实际末轮为 7。结合 §§2–5 已排除其余取等形状，4051 是此口径的最小取等素数。

**PROVED｜VERIFIED（§5.2 中新增的任意完整层共同目标计数）。** 仅追查 \(3\times9\) 表中的二点格量词，沿用旧上界的冻结范围。把长边写在前，固定阶为 3 的 \(v\)。一对命中有唯一方向使短边比值为 \(v\)。长边比值 \(u\in\mu_9\setminus\{1,v\}\) 有七种，每个 \(u\) 通过上面的锚至多给一个原子。真实母群均由平方构成，给定 \(c,z\) 后 \(\chi(x),\chi(y)\) 各有一个指定值。六个本原九次根之外只有 \(u=v^2\)，这时 \((x,y)=(-v^2,-v)\)。因为 \(-1\) 为非平方，\(\chi(-v)=-1\)。

- 指定 \(\chi(y)=-1\) 时，\(u\mapsto vu\) 在六个本原根上给出两个长度 3 的循环。由锚公式，\(x(vu)=x(u)/(v y(u))\)，故一个可行起点必沿该边把 \(\chi(x)\) 从其指定符号翻到相反符号。三个顶点的循环中，这一指定方向的翻转至多一次。六根合计至多两项，另一个 \(v^2\) 至多一项。
- 指定 \(\chi(y)=1\) 时，\(u=v^2\) 已排除。\(u\mapsto v/u\) 将六根配成三对；固定点要求 \(u^2=v\)，与 \(u\) 的九阶矛盾。直接化简得到 \(y(v/u)=1/(v y(u))\)，\(x(v/u)=-u x(u)/(v y(u))\)。若一对的 \(y\) 为平方，两个 \(x\) 的符号相反，因为 \(u,v\) 均为平方。每对至多一项。

故共同目标至多有三个这种二点原子。这个计数针对 \(\{3,9\}\)；它不参与 \(2/125\) 的上界证明。

**FINITE COMPUTATION｜VERIFIED。** \(p=991,c=(0,0),z=3\)，在完整 3 主层，\((28,38)\bmod55\) 是同类二点原子，\((0,34),(1,17)\) 是异类。空、一点、二点数为 \(2938,84,3\)，Haar 二阶矩为 \(32/735075\)。取等需要 \(27\mid nm\)，故 \(\ell=3\)；若 \(L\ge27\)，粗界 \(1/L\) 又已严格小于 \(2/27\)。所以最小性检查只需考虑 \(\{3,9\}\)。在必要数列 \(p\equiv19\pmod{36},p\le991\) 内，原生 \(\{3,9\}\) 候选仅 \(127,199,739,991\)。对前三个素数，按共同母群交集 \(\mu_{\gcd(h,k)}\) 取目标轨道代表，将四类的实际 fibre 分组，没有同一 \(c,z\) 同时提供两种类型。在 127，\(z=1,3\) 分别给同类和异类，任一固定 \(c,z\) 至多一个二点原子。原稿的七个对数标签也逐项吻合。上述三个最小性口径因此各有明确对象：任意完整层单原子为 127，同一目标两类为 991，实际升序末轮为 4051。127、991 的实际末轮分别是 7、11。

## 7. 原稿 §§6–7、已知陷阱与引文边界

**PROVED｜VERIFIED（只核对原稿所区分的对象）。** 若把完整表投影至 \(u\times v\)，每格有 \(K=nm/(uv)\) 个 lifts，命中数记为 \(N_y\)。完整密度是 \(\sum_y N_y/(uvK)\)，指定 section 的密度是 \(\sum_y\mathbf1_{s(y)\in F}/(uv)\)，投影占用率是 \(\sum_y\mathbf1_{N_y>0}/(uv)\)。product section 的行代表和列代表分别共用；同一目标的 fibre 每行、列至多一点，所以能选中的边构成 matching。一组 matching 边可各选一个命中后补齐其余代表，正好解释原稿中依赖目标的 section 量词。本票的全称结论仅使用第一种分母。

**FINITE COMPUTATION｜VERIFIED（原有边界例）。** 19 的全表、投影、指定 product section、指定终端块、单侧固定低位五个原始读数分别为 \(5/81,4/9,3/9,2/9,3/27\)。163 的已给定连续前缀例为 \(2/27\)，非连续数字例为 \(3/27\)。1459 只复核原稿的六个指定矩形，每个 \(243\times27\)。六个长侧陪集穷尽非零域，非零目标的最小命中数全为 1，最大数依次为 \(10,9,8,9,9,10\)，零目标读数为 \(0,27,0,0,0,0\)。每格除以自己的长短边尺度时，原先给定的非零目标映为某个非零域元，六张表已经覆盖它。给定 \(c=00,z=1\) 时，原表 121 点，指定投影占用 \(27/27\)。这些是分母的边界检查。历史上额外的 single-pin 证书与一般 pins、投影的推广都在本票之外。

**PROVED｜VERIFIED（原稿 §7 的单素数对角项）。** 对任意低位概率律 \(P\)，若给定低位后新坐标按完整均匀直积取样，固定 \(z\ne0\)，逐点 \(0\le\tau_z\le\kappa=2/125\) 立即给
\[
 \mathbf E_P\tau_z^2\le\kappa\mathbf E_P\tau_z .
\]
在实际 \(5\times25\) 分支，记 \(D_j=\{x:N_x(z)=j\}\)，则
\[
 \mathbf E_P\tau_z^2=\frac{P(D_1)+4P(D_2)}{125^2},\qquad
 \mathbf E_P\tau_z=\frac{P(D_1)+2P(D_2)}{125}.
\]
零目标的二阶矩为 \(P(-V/U\in\mu_L)/L^2\)。在固定 \(P\) 上取最坏的一阶目标，应取 \(\max_{z\ne0}\sum_xP(x)\tau_z(x)\)；把最大值移入各原子求和只保证得到上界。原稿的 127 非乘积例中，九个等概率 \(i\) 配 \(j=1-i\bmod3\)，两解 \((3,1),(4,0)\) 均被选中，两侧边际均匀却给 \(2/9\)。这核对了新坐标联合分布的前提。

| 核查项 | 审查记录 |
|---|---|
| 零目标 / P-z0 | VERIFIED。§2 用完整核陪集，4051 有 \(1/25\) 的独立实测。 |
| P-proj、预定 pins、sections | VERIFIED。原稿三个分母分明。上述指定有限控制仅用于口径核对。 |
| 所有目标与共同目标 | VERIFIED。上界先固定任意 \(c,z\)，保留到所有原子；等号见证同取 \(z=6\)。 |
| 同一避开者、single-class converse | 两者均未被调用。本次没有构造跨素数的共同避开者。 |
| Effectivity | VERIFIED。全素数覆盖来自五种小形状和显式整数，较大 \(L\) 由严格初等界处理。没有引用渐近尾项。 |
| 已关闭路线 | 本证明在 D-INC 内处理单素数 trace。没有进入 ppm、固定测度预算、点态平均、Wieferich 搜索或旧路线。 |
| 外部定理 | 新上界没有外部文献定理依赖。无需网络引文核查。 |
| 内部材料与票数 | 核对了随附 dossier、frontier、fibrekit、受审报告与原卡、R03-X06 中与 S1 有关的有限回执。历史 R01/R02 源文件及额外 single-pin 证书本次未验，未用作新上界的前提。X06 的有限回执不计为独立 referee 票。 |

**UNRESOLVED。** 一般低位失真律在这些原子上的质量、同轮异素数交叉项、有效无限尾项及其全局组装仍缺。没有发现触发 P00 冻结结果停机条款的反例。新主张范围内，数学步骤没有标为 FIXABLE、FALSE 或 UNJUSTIFIED 的项目。

## 8. 输入、证书与时间记录

冻结的 ACP 定义版本为 `4548059e32dbbec29cc6bf597bea3591698a380c`，Wave 3 背景版本为 `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa`。审查按所附文件执行。受审报告 SHA-256 为 `4b4aa335d2bf00849776c55dff9f32d8bdb3b7d32d705de08d99bffe95cf5d0e`，随附原卡为 `a781aff326412b69cb3557fc46725c6f18de585b684d3ec5b3f28ae5c8ffea0e`，随附 fibrekit 为 `ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674`。技术比较使用本轮独立编写的核验器，未运行作者的程序。没有咨询其他 referee，没有外部联络、GitHub 写入、其他槽或轮次工作。

**FINITE COMPUTATION｜复现。** 附录给出本轮全部核验代码，独立 Python 文件与附录字节一致。Python 3.10+，仅标准库。第一条命令重算所有整数、目标与边界控制；第二条另外加载本次冻结 fibrekit，对 11 个指定切片比较原阶、最大支撑素数、整个 fibre 与切片计数。

```sh
python3 -I -B -S W4-R04-S1-verify.py
python3 -I -B -S W4-R04-S1-verify.py 'fibrekit(20261207-174341).py'
```

独立程序 SHA-256 为 `5674f7bc6c6cef7aaad2eed4d68fe26a25bae756bef7ac1a886f4c438731fee7`。选用含 11 项冻结接口比较的一次完整执行作计时记录：Python 3.12.16，PASS，程序内墙钟 **0.347479 秒**，进程 CPU **0.334715 秒**。该数值只对应这一遍证书执行。

首次读取冻结提示时为 2026-12-07 17:44:04 UTC，报告与证书封稿时为 2026-12-07 18:01:36 UTC。这段可观察墙钟为 **17 分 32 秒**。墙钟包含阅读、推导、程序、检查与写作，模型净研究时长不可核验。本轮未达到 90 分钟目标。平台没有报告强制结束本轮的 90 分钟硬上限。完成冻结的小规模审查后封稿，无等待凑时或重放耗时累加。

## 9. 独立核验器完整源码

```python
#!/usr/bin/env python3
"""Independent, exact R04 S1 checks. Python 3.10+ standard library only.
Run with: python3 -I -B -S W4-R04-S1-verify.py [path_to_frozen_fibrekit.py]
"""
from collections import Counter, defaultdict
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
from time import perf_counter, process_time
import hashlib
import sys


def prime(q):
    return q >= 2 and all(q % j for j in range(2, isqrt(q) + 1))


def prime_factors(value):
    factors = set()
    d = 2
    while d * d <= value:
        if value % d == 0:
            factors.add(d)
            while value % d == 0:
                value //= d
        d += 1
    if value > 1:
        factors.add(value)
    return factors


def primary(length, ell):
    part = 1
    while length % ell == 0:
        length //= ell
        part *= ell
    return part


def orbit(p, base, start=1):
    """Multiply until the starting value recurs; the list indexes a full period."""
    assert prime(p) and (base * start) % p
    found = []
    x = start % p
    while True:
        found.append(x)
        x = x * base % p
        if x == start % p:
            break
        assert len(found) < p
    assert len(set(found)) == len(found)
    return found


def order(p, base):
    assert prime(p) and base % p
    d = p-1
    for q in prime_factors(p-1):
        while d % q == 0 and pow(base, d//q, p) == 1:
            d //= q
    assert pow(base, d, p) == 1
    assert all(pow(base, d//q, p) != 1 for q in prime_factors(d))
    return d


def orders(p):
    return order(p, 9), order(p, 25)


def fibres(p, c, z):
    """Run through the *columns* and look up rows, independent of fibrekit.fibre."""
    rows, cols = orbit(p, 9, 3**c[0]), orbit(p, 25, 5**c[1])
    index = {v: i for i, v in enumerate(rows)}
    points = sorted((index[(z-y) % p], j) for j, y in enumerate(cols)
                    if (z-y) % p in index)
    return rows, cols, points


def grouped(p, c, z, ell):
    rows, cols, pts = fibres(p, c, z)
    n, m = primary(len(rows), ell), primary(len(cols), ell)
    r, t = len(rows) // n, len(cols) // m
    cells = defaultdict(list)
    for a, b in pts:
        cells[a % r, b % t].append((a, b))
    return cells, (n, m), (r, t), rows, cols


def census3():
    shapes = {(q**i, q**j) for q in range(3, 63, 2) if prime(q)
              for i in range(1, 6) for j in range(i+1, 6) if q**j <= 62}
    assert shapes == {(3, 9), (3, 27), (9, 27), (5, 25), (7, 49)}
    pairs = [(gcd(9**s - 1, 25**L - 1), gcd(9**L - 1, 25**s - 1))
             for s, L in ((3, 9), (3, 27), (9, 27))]
    assert pairs == [(56, 56), (56, 56), (1064, 1064)]
    assert orders(7) == (3, 3) and orders(19) == (9, 9)
    print('3-primary gcds, in both orders:', pairs)


def five_certificate():
    triples = set(combinations(range(5), 3))
    aps = {tuple(sorted(((mid-step) % 5, mid, (mid+step) % 5)))
           for mid in range(5) for step in (1, 2)}
    assert aps == triples
    units = [u for u in range(1, 25) if u % 5]
    short = (5, 10, 15, 20)
    patterns = {(i, b, j) for i in (1, 5) for b in short if i != b
                for j in range(1, 25) if j != i}
    # Check that changing primitive root really covers the unnormalized ratios.
    for v in range(1, 25):
        i = 1 if v % 5 else 5
        g = next(u for u in units if u*v % 25 == i)
        assert all((i, g*b % 25, g*j % 25) in patterns for b in short
                   for j in range(1, 25) if b != v and j != v)
    # All four moduli split Phi_25, hence the norm is a product in F_q.
    moduli = (1051, 1151, 1201, 1301)
    primitive = (55, 110, 96, 44)
    assert prod(moduli) > 4**20
    powers = []
    for q, root in zip(moduli, primitive):
        assert prime(q) and len(orbit(q, root)) == 25
        powers.append([pow(root, u, q) for u in range(25)])
    values = []
    for i, b, j in sorted(patterns):
        value, modulus = 0, 1
        for q, power in zip(moduli, powers):
            residue = prod((power[u*j % 25] - power[u*i % 25]
                            - power[u*(i+b) % 25] + power[u*b % 25]) % q
                           for u in units) % q
            value += modulus * ((residue - value) * pow(modulus, -1, q) % q)
            modulus *= q
        assert 0 < value <= 4**20
        values.append(value)
    expected = (5, 25, 505, 755, 1255, 2005, 2525, 3125, 3775, 5255,
                6275, 6505, 11255, 14255, 15005, 15025, 126755, 140755,
                176005, 200755, 585505, 1405505, 9765625, 503284375)
    assert len(patterns) == 161 and tuple(sorted(set(values))) == expected
    D = lcm(*values)
    assert D == 124794915899007780074474249453653567772139993628514153330078125
    assert max(values) < 3**19
    screens = []
    for n, m in ((5, 25), (25, 5)):
        first = gcd(D, pow(9, n * 3**19, D) - 1)
        second = gcd(D, pow(25, m * 3**19, D) - 1)
        screens.append((first, second, gcd(first, second)))
    assert screens == [(121, 16885312411, 11), (10980871, 11, 11)]
    print('5 x 25: CRT modulus', prod(moduli), 'norms', len(values),
          'distinct', len(set(values)), 'max', max(values), 'screens', screens)
    # Independent arithmetic interpretation: factor only the 24 small integers.
    characteristics = sorted({p for value in expected for p in prime_factors(value)
                              if p % 100 == 51})
    candidates = [(p, *orders(p)) for p in characteristics]
    assert candidates == [(151, 25, 75), (251, 125, 25), (1051, 105, 525),
                          (2251, 125, 1125), (2851, 19, 95),
                          (28151, 14075, 14075), (40151, 20075, 20075)]
    print('Inert norm characteristics supporting mu_25 (p,h,k):', candidates)


def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def add(f, g, sign=1):
    out = list(f) + [0]*max(0, len(g)-len(f))
    for j, x in enumerate(g):
        out[j] += sign*x
    return trim(out)


def multiply(f, g):
    out = [0]*(len(f)+len(g))
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i+j] += x*y
    return trim(out)


def rational_division(f, g):
    rem = list(map(Fraction, f))
    quotient = [Fraction(0)]*max(0, len(f)-len(g)+1)
    while len(rem) >= len(g):
        j = len(rem)-len(g)
        coeff = rem[-1]/g[-1]
        quotient[j] = coeff
        for i, value in enumerate(g):
            rem[i+j] -= coeff*value
        trim(rem)
    return trim(quotient), rem


def bezout_constant(f, g):
    """Construct U,V with U*f + V*g = a nonzero constant in Z[A]."""
    a, b, c, d = [1], [], [], [1]
    r, s = f, g
    while s:
        q, t = rational_division(r, s)
        a, b, c, d = c, d, add(a, multiply(q, c), -1), add(b, multiply(q, d), -1)
        r, s = s, t
    assert len(r) == 1
    a, b = [[Fraction(x)/r[0] for x in v] for v in (a, b)]
    D = lcm(*(x.denominator for x in a+b))
    a, b = [[int(x*D) for x in v] for v in (a, b)]
    assert add(multiply(a, f), multiply(b, g)) == [D]
    return D


def shift_determinant(f, g):
    """Characteristic polynomial via traces, no pivot or resultant algorithm."""
    assert len(f) == len(g) == 13 and f[-1] and g[-1]
    matrix = [[0]*j + poly + [0]*(11-j)
              for poly in (f, g) for j in range(12)]
    n = len(matrix)
    columns = [[(k, x) for k, x in enumerate(col) if x] for col in zip(*matrix)]
    power = matrix
    traces, coeff = [0], [1]
    for k in range(1, n+1):
        traces.append(sum(power[i][i] for i in range(n)))
        numerator = -sum(traces[j]*coeff[k-j] for j in range(1, k+1))
        c, rem = divmod(numerator, k)
        assert rem == 0
        coeff.append(c)
        if k < n:
            power = [[sum(row[j]*x for j, x in col) for col in columns]
                     for row in power]
    return abs(coeff[-1])


def seven_certificate():
    # Multiply by 1-T exactly 49 times, wrapping T^7 to the indeterminate A.
    rem = [[1]] + [[] for _ in range(6)]
    for _ in range(49):
        rem = [add(rem[0], [0]+rem[6], -1)] + [
            add(rem[i], rem[i-1], -1) for i in range(1, 7)]
    C = []
    for i in range(1, 7):
        expected = [(-1)**j * comb(49, j) for j in range(i, 49, 7)]
        assert rem[i] == expected and all(x % 49 == 0 for x in expected)
        C.append([x//49 for x in rem[i]])
    H = [add(multiply(C[i], C[i+2]), multiply(C[i+1], C[i+1]), -1)
         for i in range(4)]
    dets = [shift_determinant(H[0], H[i]) for i in (2, 3)]
    assert [d.bit_length() for d in dets] == [1387, 1377]
    assert gcd(*dets) == 2**26 * 5**13 * 7**144
    constants = [bezout_constant(H[0], H[i]) for i in (2, 3)]
    assert [d.bit_length() for d in constants] == [933, 569]
    assert gcd(*constants) == 2**4 * 5**2 * 7**23
    # Two individual 7 x 49 coset rectangles. The five-hit control also catches
    # an accidental replacement of the six-root threshold by a five-root one.
    for p, a, b, expected, minors in (
            (197,84,196,[17,30,71,165,192],[64,83,90]),
            (491,223,101,[3,176,459],[325,138,119])):
        assert prime(p) and (p-1) % 49 == 0
        small = [x for x in range(1,p) if pow(x,7,p) == a]
        long = {y for y in range(1,p) if pow(y,49,p) == b}
        assert (len(small),len(long)) == (7,49)
        assert [x for x in small if (1-x) % p in long] == expected
        def evaluate(f, t):
            return sum(value*pow(t,j,p) for j,value in enumerate(f)) % p
        R = [evaluate(f,a) for f in rem]
        R[0] -= b
        assert all(evaluate(R,x) == (pow(1-x,49,p)-b) % p for x in small)
        assert [evaluate(H[i],a) for i in (0,2,3)] == minors
        print('7 x 49 individual cosets:', p, a, b, 'hit roots', expected)
    print('7 x 49: determinant bits', [d.bit_length() for d in dets],
          'gcd = 2^26 * 5^13 * 7^144')
    print('Two Z[A] Bezout identities checked coefficientwise; constant bits',
          [d.bit_length() for d in constants], 'gcd = 2^4 * 5^2 * 7^23')


PARITIES = ((0, 0), (0, 1), (1, 0), (1, 1))


def wide_same(rows, cols, cell, L, p):
    a, b = cell
    return pow(rows[a], L, p) == pow(cols[b], L, p)


def equality_data(p, c, z, ell):
    cells, (n, m), (r, t), rows, cols = grouped(p, c, z, ell)
    hist = Counter(map(len, cells.values()))
    hist[0] = r*t-len(cells)
    groups = {k: (pairs, wide_same(rows, cols, k, max(n, m), p))
              for k, pairs in cells.items() if len(pairs) == 2}
    return hist, groups


def check_anchor_bijection(p, c, z, ell):
    """Compare every valid ordered ratio with the actual pair of native lifts."""
    cells, (n, m), (r, t), rows, cols = grouped(p, c, z, ell)
    log_x = {x:a for a,x in enumerate(rows)}
    log_y = {y:b for b,y in enumerate(cols)}
    left = orbit(p, pow(9,r,p))
    right = orbit(p, pow(25,t,p))
    assert len(left) == n and len(right) == m
    actual = {(first,second) for pts in cells.values()
              for first in pts for second in pts if first != second}
    recovered = set()
    for u in left[1:]:
        for v in right[1:]:
            if u == v:
                continue
            X = z*(1-v)*pow(u-v,-1,p) % p
            Y = (z-X) % p
            if X not in log_x or Y not in log_y:
                continue
            first = (log_x[X],log_y[Y])
            second = (log_x[u*X % p],log_y[v*Y % p])
            assert (first,second) not in recovered
            recovered.add((first,second))
    assert actual == recovered


def shared_targets():
    h, k = orders(4051)
    assert (h, k) == (405, 2025) and prime_factors(h*k) == {3, 5}
    hist, groups = equality_data(4051, (0, 0), 6, 5)
    assert hist == {0: 6360, 1: 198, 2: 3}
    assert groups == {
        (29, 26): ([(29, 1970), (353, 1160)], True),
        (7, 68): ([(7, 68), (250, 1607)], False),
        (74, 57): ([(236, 462), (317, 138)], False)}
    assert Fraction(198+4*3, 81**2 * 125**2) == Fraction(14, 6834375)
    for cell, (points, same) in sorted(groups.items()):
        labels = (pow(9,25*cell[0],4051), pow(25,25*cell[1],4051))
        assert labels == {(29,26):(3373,3373),(7,68):(3641,1459),(74,57):(2480,3875)}[cell]
        print('4051 fixed z=6:', cell, 'S' if same else 'D', points,
              [(pow(9,a,4051),pow(25,b,4051)) for a,b in points])
    assert order(4051, 10) == 4050 and pow(6*pow(100, -1, 4051), 405, 4051) == 1
    mixed = []
    for c in PARITIES:
        counts = []
        for j in range(10):
            hist, pts = equality_data(4051, c, pow(10, j, 4051), 5)
            check_anchor_bijection(4051, c, pow(10,j,4051), 5)
            assert max(hist) <= 2
            same = sum(flag for pairs, flag in pts.values())
            counts.append((same, len(pts)-same))
            if 0 < same < len(pts):
                mixed.append((c, j, same, len(pts)-same))
        print('4051 (same, different), ten z-orbits, c =', c, counts)
    assert mixed == [((0, 0), 2, 1, 2), ((0, 1), 2, 1, 2)]
    hist10, eq10 = equality_data(4051,(0,0),10,5)
    assert hist10 == {0:6369,1:188,2:4}
    assert {k:flag for k,(pts,flag) in eq10.items()} == {
        (1,12):False, (4,26):False, (9,70):False, (70,19):False}
    admissible = [p for p in range(51, 4052, 100) if prime(p)]
    native = [(p, *orders(p)) for p in admissible
              if sorted(primary(v, 5) for v in orders(p)) == [5, 25]]
    assert len(admissible) == 14 and native == [(1051,105,525),(4051,405,2025)]
    print('14-prime progression; native shapes:', native)

    # Perturb just the last-prime condition, on the excluded prime in this list.
    cells, shape, lower, _, _ = grouped(1051, (1, 0), 107, 5)
    check_anchor_bijection(1051, (1,0), 107, 5)
    assert shape == (5, 25) and lower == (21, 21)
    assert cells[0, 14] == [(0,14),(21,308),(63,497)]
    assert [(3*pow(9,a,1051) % 1051,pow(25,b,1051)) for a,b in cells[0,14]] == [
        (3,104),(962,196),(28,79)]
    assert max(prime_factors(105*525)) == 7
    print('1051, c=10, z=107, full 5-layer but last=7:', cells[0, 14])

    cells, shape, lower, _, _ = grouped(4051, (1, 0), 0, 5)
    assert shape == (5,25) and lower == (81,81)
    assert pow(3,405,4051) == 4050 and (202,0) in cells[40,0]
    assert len(cells[40,0]) == 5
    print('4051, c=10, z=0:', cells[40,0])

    # New shared-target observations with an arbitrarily chosen full layer.
    # No new vote on the earlier arbitrary-order upper bound.
    check_anchor_bijection(991,(0,0),3,3)
    hist, eq = equality_data(991, (0,0), 3, 3)
    assert hist == {0:2938,1:84,2:3}
    assert {cell: value[1] for cell, value in eq.items()} == {
        (0,34):False, (1,17):False, (28,38):True}
    assert Fraction(84+4*3, 55**2 * 27**2) == Fraction(32,735075)
    selected = [p for p in range(19, 992, 36) if prime(p) and
                sorted(primary(v,3) for v in orders(p)) == [3,9]]
    assert selected == [127, 199, 739, 991]
    for p in selected[:-1]:
        h, k = orders(p)
        d = gcd(h, k)
        gen = next(x for x in range(2,p) if order(p,x) == p-1)
        for c in PARITIES:
            for j in range((p-1)//d):
                hist, eq = equality_data(p, c, pow(gen,j,p), 3)
                assert len({mark for pts, mark in eq.values()}) <= 1
                if p == 127:
                    assert len(eq) <= 1
    # Both types occur at 127 with different z, as recorded.
    _, eq1 = equality_data(127,(0,0),1,3)
    _, eq3 = equality_data(127,(0,0),3,3)
    assert eq1 == {(6,2): ([(27,9),(34,2)],True)}
    assert eq3 == {(3,4): ([(17,4),(45,11)],False)}
    assert grouped(127,(0,1),0,3)[0][0,3] == [(0,10),(21,3),(42,17)]
    # The seven primitive-anchor signatures specifically printed in §5.2.
    logs = {x:i for i,x in enumerate(orbit(127,3))}
    assert logs[5] == 87 and len(logs) == 126
    v = pow(3,42,127)
    tags = []
    for i in (1,2,4,5,6,7,8):
        u = pow(3,14*i,127)
        x = (1-v)*pow(u-v,-1,127) % 127
        tags.append((logs[x] % 2, logs[(1-x) % 127] % 6))
    assert tags == [(0,0),(1,0),(0,5),(1,5),(1,3),(1,1),(0,1)]
    print('991 common-z cells: ', sorted(equality_data(991,(0,0),3,3)[1]))
    print('Earlier 3-layer candidates: ', selected[:-1], '; 127 signatures', tags)


def boundary_controls():
    # Only the stated local examples, with their original denominators.
    _, _, pts = fibres(19,(0,0),2)
    assert pts == [(0,0),(2,8),(5,5),(7,2),(8,4)]
    five = (len(pts), len({(a%3,b%3) for a,b in pts}),
            sum(a in (0,7,8) and b in (0,4,2) for a,b in pts),
            sum(a%3 == b%3 == 2 for a,b in pts), sum(a%3 == 2 for a,b in pts))
    assert five == (5,4,3,2,3)
    rows, cols, pts = fibres(163,(0,0),10)
    assert (len(rows),len(cols)) == (81,27)
    subset = {1+3*i+27*j for i in range(3) for j in range(3)}
    assert [(a,b) for a,b in pts if a in subset and 3<=b<=5] == [(4,5),(28,3),(31,4)]
    w = next(x for x in rows if x != 1 and pow(x,3,163) == 1)
    assert sum((rows[a]+cols[b]-1-w) % 163 == 0
               for a in range(0,81,9) for b in range(0,27,9)) == 2
    assert orders(1459) == (729,243)
    long = {pow(9,3*i,1459) for i in range(243)}
    short = {pow(25,9*j,1459) for j in range(27)}
    reps = (1,2,3,6,9,18)
    assert len(long) == 243 and len(short) == 27
    assert set.union(*[{r*x % 1459 for x in long} for r in reps]) == set(range(1,1459))
    summaries = []
    for r in reps:
        hist = Counter((r*x+y)%1459 for x in long for y in short)
        positive = [hist[z] for z in range(1,1459)]
        summaries.append((min(positive),max(positive),hist[0]))
    assert summaries == [(1,10,0),(1,9,27),(1,8,0),(1,9,0),(1,9,0),(1,10,0)]
    _, _, pts = fibres(1459,(0,0),1)
    assert len(pts) == 121 and len({(a%3,b%9) for a,b in pts}) == 27
    # 127 nonproduct coupling in §7: every i and every j has the advertised marginal.
    cells = grouped(127,(0,0),1,3)[0]
    hits = {((a-6)//7,(b-2)//7) for a,b in cells[6,2]}
    law = [(i,(1-i)%3) for i in range(9)]
    assert len(set(i for i,j in law)) == 9 and Counter(j for i,j in law) == {0:3,1:3,2:3}
    assert hits == {(3,1),(4,0)} and sum(pt in hits for pt in law) == 2
    print('Original boundary controls: 19', five, '; 163 2/27 and 3/27;',
          '1459 six rectangles', summaries, '; 127 coupling 2/9')


def frozen_comparison(path):
    source = Path(path)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest == 'ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674'
    spec = spec_from_file_location('frozen_fibrekit', source)
    kit = module_from_spec(spec)
    spec.loader.exec_module(kit)
    checks = [(4051,(0,0),6,5,(29,26)),(4051,(0,0),6,5,(7,68)),
              (4051,(0,0),6,5,(74,57)),(4051,(1,0),0,5,(40,0)),
              (1051,(1,0),107,5,(0,14)),(991,(0,0),3,3,(28,38)),
              (991,(0,0),3,3,(0,34)),(991,(0,0),3,3,(1,17)),
              (127,(0,0),1,3,(6,2)),(127,(0,0),3,3,(3,4)),(127,(0,1),0,3,(0,3))]
    for p, c, z, ell, cell in checks:
        assert kit.periods(p) == orders(p)
        assert kit.top_prime(p) == max(prime_factors(prod(orders(p))))
        assert kit.fibre(p,c,z) == fibres(p,c,z)[2]
        cells, (n,m), _, _, _ = grouped(p,c,z,ell)
        count, e, f = kit.slice_count(p,c,z,ell,*cell)
        assert (ell**e, ell**f, count) == (n, m, len(cells[cell]))
    print('Frozen fibrekit periods, last prime, fibre and slice:', len(checks), 'checks')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) > 2:
        sys.exit('Use python3 -I -B -S W4-R04-S1-verify.py [fibrekit.py], without -O.')
    wall, cpu = perf_counter(), process_time()
    census3()
    five_certificate()
    seven_certificate()
    shared_targets()
    boundary_controls()
    if len(sys.argv) == 2:
        frozen_comparison(sys.argv[1])
    print(f'PASS; wall={perf_counter()-wall:.6f} s; CPU={process_time()-cpu:.6f} s')
```

=== REFEREE CARD ===
Claim ID / target: W4-R03-S1 / D-INC
Referee number: 1 of 2 (W4-R04-S1 · REF-DINC)
Verdict: ACCEPT
Corrected statement (if any): 无需修正。原卡保留 FINITE COMPUTATION 标签。全素数断言另判 ACCEPT：对每个惯性素数、固定 parity 和固定非零目标，若按素数递增揭示完整主坐标，实际末轮两侧主阶均大于 1 且不等，则每个有效低位原子的完整均匀直积 trace 至多为 2/125。等号恰在 {5,25} 的二点原子取得；4051、c=(0,0)、z=6 在不同原子同时实现同、异大陪集等号。
Most dangerous step: 从 5×25 的三点几何证书返回有序原阶时，必须用 5=max supp(p) 并分别筛 (5,25) 和 (25,5)。1051 的实际末轮为 7，在其完整 5 主层上固定 c=(1,0)、z=107 已有 3/125。
Steps marked FALSE or UNJUSTIFIED (list): 受审新主张范围内均无。本票仅计 W4-R03-S1，R01 的 2/27 保留原审查记录。
Numerical tests run (what, result): 六个 3 主 gcd 为 (56,56)、(56,56)、(1064,1064)。独立 CRT 重建 161 个五阶 norm，24 个绝对值，两方向 gcd 均为 11。七阶行列式位数 1387、1377，gcd=2^26·5^13·7^144；独立 Bézout 常数 gcd=2^4·5^2·7^23。4051 固定 z=6 的原子直方图为 (6360,198,3)，三个二点原子一同二异；已核 40 个带类目标轨道、14 个素数的必要同余数列及 11 个冻结 fibrekit 切片。完整代码和其余小控制见报告。
Citations not verified: 新全素数断言不依赖外部文献定理。历史 R01/R02 报告、额外 single-pin 证书与 Wronskian 原件本次未核，均未用作该断言的前提。
=== END CARD ===
