# A303656 · Wave 4 · R03 S1 · D-INC 原生 trace 修订

## 1. 可替换进 R01 的陈述

**FINITE COMPUTATION｜有全素数归约的证书结论。** 对固定非零目标，若一个惯性素数的两个有效主阶都大于 1 且不相等，将各个**完整主坐标按素数递增**揭示，在该素数的实际末轮，每个低位原子的相对命中数都满足
\[
                         \tau_z(x)\le \frac{2}{125}.
\]
常数可以取到。取 \(p=4051,c=(0,0),z=6\)，末轮是 5，低位原子模 81。在 \((29,26)\) 取到同大陪集的等号，在 \((7,68)\) 取到异大陪集的等号。两行共用一个目标。上界对任意大的 \(p\) 成立。其无穷范围来自 §4 的穷尽归约，有限运算在证明上界时只处理归约后指定的整数。

**PROVED｜较宽的揭示次序。** 若允许对所考察的单个素数任选一个完整主坐标最后揭示，以上全参数最佳常数为 \(2/27\)。R01 的 \(p=127\) 取等例按这一口径使用。完整层按素数递增时，127 分配到第 7 轮，991 分配到第 11 轮。例如在 127 的支撑上先揭示 7 再揭示 3，便会实际看见这张完整的 3 主层。这是对单素数顺序的选择；在同一轮预算中仍须给所有素数使用同一个揭示次序。相同、不同两类各自存在取等例；要求它们共用一个 \(p,c,z\) 时，见 §5。R01 的量词可由这两条陈述分别引用。

| 所计对象 | 固定的内容 | 所求的分数 | 结果 |
|---|---|---|---|
| 任选最后主坐标的完整原生层 | 固定其余主坐标和一个 \(z\) | 全部 \(nm\) 个有效新坐标中的命中比例 | 非零且双活跃不等阶，sharp \(2/27\)，§3 |
| 素数递增的实际末轮 | 再要求 \(\ell=\max\operatorname{supp}(p)\) | 同一完整均匀直积上的命中比例 | 相同条件下 sharp \(2/125\)，§4 |
| 指定 pin 或 lift section | 先给定数位、允许集合或 representatives | 从保留下来的指数对中取样 | 取决于所留的集合，可达 \(3/27\)，§6 |
| 存在一个 lift 的低位投影 | 固定目标，在每个低位标签上询问是否有命中 lift | 非空标签数除以标签总数 | 所有标签可同时非空，§6 |

**UNRESOLVED｜审查状态。** W4-R01-S2 已有 W4-R02-S4 的第一张 scoped OpenAI ACCEPT 票，frontier 是 PENDING 1/2。W4-R02-S5 提供 red-team 证据。本槽是修订与自证，没有第二张独立票或人工审查。D-INC 建议维持 PARTIAL，(N) 及 A303656 仍开放。

## 2. 原生坐标、分母与零目标

**PROVED。** 设 \(p>3\) 为素数，\(p\equiv3\pmod4\)，\(c=(c_1,c_2)\in\{0,1\}^2\)。置
\[
\begin{split}
h&=\operatorname{ord}_p9,\quad k=\operatorname{ord}_p25,\quad \ell\mid hk\text{ 为素数},\\
n&=\ell^{v_\ell(h)},\quad m=\ell^{v_\ell(k)},\quad
r=h/n,\quad t=k/m,\quad s=\min(n,m),\quad L=\max(n,m).
\end{split}
\]
\(z=z_p\) 固定于 \(\mathbb F_p\)，对所有原子、行、列、lifts 共用。下文的非零 sharp 界均要求 \(1<s<L\)。\(\mu_d\) 表示域中全部 \(d\) 次单位根，\(d\mid p-1\)。

用到的有限群事实可直接证明。令 \(E\) 为 \(\mathbb F_p^\times\) 中各元素阶的最小公倍数。每个阶借子群的陪集分拆整除 \(p-1\)。多项式 \(T^E-1\) 有 \(p-1\) 个根，故 \(p-1\le E\le p-1\)。对 \(E\) 的每个素数幂因子 \(q^j\parallel E\)，取某个阶被 \(q^j\) 整除的元素，升至其阶的余素部分，得到阶为 \(q^j\) 的元素。各元素可交换，阶两两互素，其积的阶为 \(E\)。这给出循环性、每个除数对应的唯一子群，以及 \(U\mu_d=V\mu_d\iff U^d=V^d\)。平方群的阶为奇数 \((p-1)/2\)，故 \(h,k\) 均为奇数。

在完整层中固定有效低位原子 \(x=(a_0\bmod r,b_0\bmod t)\)，写
\[
 a=a_0+ri\pmod h,\quad b=b_0+tj\pmod k,\qquad
 U=3^{c_1}9^{a_0},\quad V=5^{c_2}25^{b_0}.
\]
\(9^r\) 的阶为 \(n\)，\(25^t\) 的阶为 \(m\)。让 \((i,j)\) 取遍 \(\mathbb Z/n\times\mathbb Z/m\) 得到到 \(U\mu_n\times V\mu_m\) 的双射。因此
\[
 N_x(z)=\#\{(X,Y)\in U\mu_n\times V\mu_m:X+Y=z\},\qquad \tau_z(x)=N_x(z)/(nm).
\]
公共 lcm 环面中每个有效点的原像数相等，分子、分母同时乘上该重数。同大陪集和异大陪集分别指 \(U^L=V^L\) 和 \(U^L\ne V^L\)。任意 \(z\) 下，选定短边的一个值后长边至多有一个补数，故 \(N_x\le s\)，\(\tau_z(x)\le1/L\)。恰一侧活跃时这给出零或一次命中的精确形式。等阶或单活跃的非零 trace 使用各自的原有界。§§3–4 的改进专用于双活跃不等阶。

**PROVED｜P-z0。** 映射 \((u,v)\mapsto u/v\) 从 \(\mu_n\times\mu_m\) 满射到 \(\mu_L\)，核有 \(s\) 个点。因此
\[
 N_x(0)=s\,\mathbf1_{-V/U\in\mu_L},\qquad
 \tau_0(x)=L^{-1}\mathbf1_{-V/U\in\mu_L}.
\]
非空时留下核的一整个仿射陪集。对任选完整主坐标的双活跃不等阶层，\(L\ge9\)；127 的见证给 \(1/9\)。对递增末轮，§4.1 排除 \(L=9\)，故 \(\tau_0\le1/25\)。这个界也取到，可直接从同一个 4051 的周期推导。其域内有本原三次根 \(w\)，故 \((1+2w)^2=-3\)。\(-1\) 在该域是非平方，因此 3 是非平方。已知 \(\operatorname{ord}_{4051}9=405\)，所以 \(3^{405}\) 是平方根 \(\pm1\) 之一；若为 1，则 3 属奇阶子群，必为平方。于是 \(3^{405}=-1\)。取 \(c=10,z=0,(a,b)=(202,0)\)，即有 \(3\cdot9^{202}+1=0\)。所在原子为 \((40,0)\bmod81\)，上式给 \(5/125=1/25\)。这是从同一已检周期得到的代数推论。

## 3. 完整主坐标可自选次序时的 \(2/27\)

**PROVED。** 若 \(L\ne9\)，由于两边是同一个奇素数的不同正次幂，有 \(L\ge25\)。故 \(\tau\le1/25<2/27\)。剩下 \(s=3,L=9\)。交换两边，使短边在前。用固定的 \(z\ne0\) 归一化，令
\[
 T=X/z,\qquad a=(U/z)^3,\qquad b=(V/z)^9 .
\]
三点全中意味着 \(T^3-a\) 的三个互异根全部满足 \((1-T)^9=b\)。用 \(T^3=a\) 作除法，余式为
\[
 1-84a+84a^2-a^3-b
 -9(1-14a+4a^2)T+9(4-14a+a^2)T^2 .
\]
余式次数至多 2，三个根使全部系数消失。两个括号的差给 \(3(a^2-1)=0\)，从而 \(a=1\) 或 \(-1\)。在 \(a=1\) 第一括号为 \(-9\)，在 \(a=-1\) 为 19。因此仅特征 19 可能，且常数项迫使 \(b=170\equiv-1\pmod{19}\)。反向代回全余式确实为零。对一般乘法陪集而言这说明特征和陪集标签均有实质作用。

在原生层，\(9^3\equiv25^3\equiv7\pmod{19}\)，\(7^3\equiv1\pmod{19}\)，所以 \((h,k)=(9,9)\)。此特征不能产生原生 \(3\times9\) 整层。其余所有允许的整层都有 \(N_x\le2\)，得 \(2/27\)。§5 的两个 127 原子给下界。这个证明也解释了为何从 19 的 \(9\times9\) 父层内截下的 \(3\times9\) 会表现不同。

## 4. 真实递增末轮的全素数证书

### 4.1 穷尽形状

**PROVED。** 要求 \(\ell=\max\{q:q\text{ 为素数},\,q\mid hk\}\)。若 \(L\ge63\)，则 \(\tau\le1/L\le1/63<2/125\)，因为 \(125<126\)。否则 \(\ell^2\le L\le62\)，只可能有五种无序形状。

| \((s,L)\) | 排除或上界 | 使用条件 |
|---|---|---|
| \((3,9),(3,27),(9,27)\) | 均无对应的真实递增末轮 | \(h,k\) 都是纯 3 幂 |
| \((5,25)\) | \(N_x\le2\) | 有序原阶为 \((5\cdot3^a,25\cdot3^b)\) 或对调主阶 |
| \((7,49)\) | \(N_x\le5\)，且 \(5/343<2/125\) | 任意两个该尺寸的乘法陪集；\(49\mid p-1\) |

**FINITE COMPUTATION。** 当最大支撑素数是 3 时，\(h=n,k=m\)。因此 \(p\) 必须整除 \(\gcd(9^h-1,25^k-1)\)。对表中三个形状，两个方向的 gcd 分别为 \((56,56),(56,56),(1064,1064)\)。其中 \(56=8\cdot7,1064=8\cdot7\cdot19\)。7 的两个原阶同为 3，19 的两个原阶同为 9。故三种形状全部排除。第一对 gcd 已有 R02-X06 的有限控制，全部六个值在本次程序中直接重算。

### 4.2 五阶短边的三个命中给出的必要同余

**PROVED。** 若 \(5\times25\) 有至少三个命中，短边的三个指数可重排为模 5 的三项等差数列。具体地，每个中点、每个非零步长（忽略正负）给一个三元素集合，共 \(5\cdot 2=10\) 个；两个不同中点同时成立会迫使它们的差乘 3 为零。故这十个恰是 \(\binom53\) 个集合。三组值对可写为
\[
 (X,Y),\quad (X\omega,Yv),\quad (X\omega^2,Yw),\qquad
 \operatorname{ord}(\omega)=5,\quad v,w\in\mu_{25}.
\]
其中 \(1,v,w\) 两两不同。同一个 \(z\) 给
\(X(\omega-1)=-Y(v-1)\) 和 \(X\omega(\omega-1)=-Y(w-v)\)，故
\[
                      w-v-\omega v+\omega=0.
\]
若 \(v=\omega\)，第二组的和为 \(\omega z=z\)，与 \(z\ne0\) 矛盾。选本原 25 次根 \(\eta\) 使 \(v=\eta^i\)：若 \(v\) 阶为 25 则取 \(i=1\)，若阶为 5 则取 \(i=5\)（本原 5 次根均为某个本原 25 次根的五次幂）。写 \(\omega=\eta^b,w=\eta^j\)，得到
\[
 i\in\{1,5\},\quad b\in\{5,10,15,20\}\setminus\{i\},\quad
 1\le j\le24,\quad j\ne i.
\]
共 \((4+3)23=161\) 种。必要方程为 \(P(\eta)=0\)，其中
\(P(T)=T^j-T^i-T^{i+b}+T^b\)。

令 \(\Phi(T)=1+T^5+T^{10}+T^{15}+T^{20}\)。构造 20 阶整数矩阵，第 \(d\) 行（\(0\le d<20\)）为 \(T^dP(T)\bmod\Phi(T)\) 的升幂系数。模 25 约简幂次合法，因为 \((T^5-1)\Phi=T^{25}-1\)。对本原 \(\eta\)，\(\Phi(\eta)=0\)。若三个命中存在，向量 \((1,\eta,\ldots,\eta^{19})^t\) 是该矩阵模 \(p\) 的非零核向量，故 \(p\) 整除行列式的绝对值 \(E_{ibj}\)。这里只需要必要性。

**FINITE COMPUTATION。** 161 个行列式全部非零，其绝对值恰有以下 24 种。程序另外将 \(P(T^u)\) 对模 25 的二十个单位 \(u\) 全部相乘后按 \(\Phi\) 约简，每一行都恢复相同的绝对值。其根据是把次数小于 20 的多项式在全部复本原 25 次根上取值，得到双射；乘以 \(P\) 在这组坐标中为对角矩阵。

```text
5, 25, 505, 755, 1255, 2005, 2525, 3125, 3775, 5255, 6275, 6505,
11255, 14255, 15005, 15025, 126755, 140755, 176005, 200755, 585505,
1405505, 9765625, 503284375
```

**PROVED｜将实际轮次条件代入整数证书。** 设 \(D\) 为这些数的最小公倍数。若有违规特征，则 \(p\mid D\)，而且 \(p\le\max E_{ibj}=503284375<3^{19}\)；最后一个界用的是单个非零行列式。最大支撑素数是 5，令 \((n,m)=(5,25)\) 或 \((25,5)\)，就有 \(h=n3^a,k=m3^b\)，其中 \(a,b\ge0\)。由于 \(3^a\le h<p<3^{19}\)，\(3^b\le k<p<3^{19}\)，故 \(h\mid n3^{19},k\mid m3^{19}\)。于是必有
\[
 p\mid G_{n,m}=\gcd\!\left(D,\ 9^{n3^{19}}-1,\ 25^{m3^{19}}-1\right).
\]

**FINITE COMPUTATION。** 两个方向分别给
\[
\begin{split}
D&=124794915899007780074474249453653567772139993628514153330078125,\\
G_{5,25}&=11,\qquad G_{25,5}=11 .
\end{split}
\]
直接用三参数模幂即可重算。\(25\nmid 11-1\)，两个方向均无违规特征。这个做法用同一组 161 个已给定的形状，省去了对候选特征名单及其各自原阶表的依赖。反例若把 7 等较大素数放在 5 之后，\(h=n3^a,k=m3^b\) 的推导便失去前提。

### 4.3 七阶短边的六个命中给出的必要同余

**PROVED。** 取短边在前，以 \(z\ne0\) 归一化，置 \(a=(U/z)^7\ne0,b=(V/z)^{49}\)。令 \(R(T)\) 为 \((1-T)^{49}-b\) 对 \(T^7-a\) 的余式。对 \(1\le i\le6\)，其 \(T^i\) 系数为 \(49C_i(a)\)，其中
\[
 C_i(A)=\sum_{q=0}^6
  \frac{(-1)^{i+7q}}{49}\binom{49}{i+7q}A^q .
\]
上述各二项式都是 49 的倍数，因为 \(j\binom{49}j=49\binom{48}{j-1}\) 且 \(7\nmid j\)。在域中可除以 49。七个互异根若全为命中，则 \(R=0\)。若恰有六个，记缺失的短边根为 \(d\)，则次数至多 6 的 \(R\) 是
\[
      (T^7-d^7)/(T-d)=T^6+dT^5+\cdots+d^6
\]
的非零常数倍。两个情形的六个非常数系数均满足相邻的二阶子式消失。因此
\[
 H_1(a)=H_3(a)=H_4(a)=0,\qquad H_i=C_iC_{i+2}-C_{i+1}^2 .
\]
对 \((H_1,H_3)\)、\((H_1,H_4)\) 分别作整数矩阵。两多项式 \(F,G\) 均为 12 次；24 行取 \(A^jF,A^jG\) 的升幂系数，\(0\le j<12\)，补零到 24 列。有公共根 \(a\) 时，向量 \((1,a,\ldots,a^{23})^t\) 位于模 \(p\) 的右核，故两个行列式均被 \(p\) 整除。

**FINITE COMPUTATION。** 两行列式绝对值的二进制位数分别为 1387 和 1377，二者的精确 gcd 为
\[
                                2^{26}5^{13}7^{144}.
\]
核验器同时用整数矩阵消元和有理多项式余式递归求两数，逐一相等。以上三个素因子都不满足 \(49\mid p-1\)，因此六命中不可能。得 \(N_x\le5\)，且 \(5/343<2/125\) 等价于 \(625<686\)。

**FINITE COMPUTATION｜上界封口。** §4.1 的大尺寸分支给严格不等式。小尺寸分支中，仅 \(\{5,25\}\) 可取等，且须恰有两个命中；§5 展示实际原生见证。由此得到第 1 节对全体惯性素数的 sharp 常数。整套归约只用初等代数和 §4 明列的整数计算。

## 5. 等号见证、共同目标与有效原子数

### 5.1 实际取等的行

**FINITE COMPUTATION。** 下表列出各指定原子的全部指数命中。\(S,D\) 表示同、异大陪集，由 \(U^L=V^L\) 直接检验。每组指数可回代 \(3^{c_1}9^a+5^{c_2}25^b\pmod p\)。两种复算分别逐个取遍指定原子的直积、先建真实 fibre 再按低位同余筛选。

| \(p;(h,k)\) | \(c,z\) | \(\ell\)；原子 | 类型 | 全部 \((a,b)\) | \(\tau_z\) |
|---|---|---|---|---|---|
| 127；\((63,21)\) | 00，1 | 3；\((6,2)\bmod7\) | S | \((27,9),(34,2)\) | \(2/27\) |
| 127；同上 | 00，3 | 3；\((3,4)\bmod7\) | D | \((17,4),(45,11)\) | \(2/27\) |
| 127；同上 | 01，0 | 3；\((0,3)\bmod7\) | D | \((0,10),(21,3),(42,17)\) | \(3/27=1/9\) |
| 991；\((165,495)\) | 00，3 | 3；\((28,38)\bmod55\) | S | \((28,423),(138,93)\) | \(2/27\) |
| 991；同上 | **00，3** | 3；\((0,34)\bmod55\) | D | \((0,89),(55,474)\) | \(2/27\) |
| 4051；\((405,2025)\) | 00，6 | 5；\((29,26)\bmod81\) | S | \((29,1970),(353,1160)\) | \(2/125\) |
| 4051；同上 | **00，6** | 5；\((7,68)\bmod81\) | D | \((7,68),(250,1607)\) | \(2/125\) |

4051 的四对域元素是 \((1907,2150),(2150,1907),(2789,1268),(3925,132)\)，每对的整数和均为 \(4057\)。原阶为 \(81\cdot5,81\cdot25\)，所以所有其他有效主坐标都来自 3。991 的两组域元素是 \((342,652),(652,342)\) 和 \((1,2),(113,881)\)，其和均为 \(3\bmod991\)；991 的支撑是 \(\{3,5,11\}\)。127 的第一行域元素给和 \(128\)，第二行给和 \(130\)，对应两个目标 1、3。

**FINITE COMPUTATION｜固定目标的整张低位商。** 对 991 的上述目标还有第三个取等原子 \((1,17)\)，对 4051 的上述目标还有 \((74,57)\)，二者均为 D。精确计数如下，其中零点格也计入分母。

| \(p,c,z\) | 空原子 | 一点原子 | 两点原子 | 两点原子的均匀质量 | \(\mathbb E_U\tau_z^2\) |
|---|---:|---:|---:|---:|---:|
| 991，00，3 | 2938 | 84 | 3 | \(3/3025\) | \(96/(3025\cdot27^2)=32/735075\) |
| 4051，00，6 | 6360 | 198 | 3 | \(3/6561=1/2187\) | \(210/(6561\cdot125^2)=14/6834375\) |

两种大陪集类型可以在一个真实目标下共存，同时达到最大值的原子在该目标下只占上表所示的质量。这里按单个 \(p\) 的有效低位商计数；若在公共环面工作，同一原子的等重副本合并。

### 5.2 同一目标究竟容许哪些原子

**PROVED。** 设一个原子有两个命中 \((X,Y),(uX,vY)\)。两点不同且目标非零，故 \(u\in\mu_n\setminus\{1\},v\in\mu_m\setminus\{1\},u\ne v\)。联立两次求和给唯一的归一化锚
\[
 x(u,v)=\frac{1-v}{u-v},\qquad y(u,v)=\frac{u-1}{u-v}.
\]
要属于给定的 \(p,c,z\)，必须分别满足
\[
 zx\in3^{c_1}\mu_h,\qquad zy\in5^{c_2}\mu_k .
\]
两项通过时，各锚值均有唯一真实原指数，另一端因 \(u\in\mu_n,v\in\mu_m\) 自动在同一低位原子。大陪集类型由 \(x^L=y^L\) 判别。如果每个原子已知至多两点，每个二点格贡献两个有序锚。因此实际 \(\{5,25\}\) 末轮的二点格数至多 \(((5-1)(25-1)-(5-1))/2=46\)；对指定目标做两次母陪集检验可得精确值。46 仅是上界。

**PROVED｜较宽次序中，固定目标至多三个 \(2/27\) 原子。** 只有 \(\{3,9\}\) 可取等。以下将长边写在前，固定本原三次根 \(v\)。两点有唯一一种排序使短边第二值与第一值之比为 \(v\)。长边比值属于 \(\mu_9\setminus\{1,v\}\)，总共七个。对固定目标，每个比值至多确定一个有效原子。两真实母群都是平方子群的子群，因此可行的 \(x,y\) 分别有预定二次特征 \(\chi(x),\chi(y)\)；这是必要条件。六个本原九次根以外只剩 \(u=v^2\)，它给 \((x,y)=(-v^2,-v)\)。

若要求 \(\chi(y)=-1\)，将六个本原根按 \(u\mapsto vu\) 分成两个三循环。从公式得 \(x(vu)=x(u)/(v y(u))\)，而 \(\chi(v)=1\)。可行起点必须使 \(\chi(x)\) 从指定符号变到另一符号；一个三循环至多有一次这样的指定方向变号。故六根最多两项，另加 \(v^2\) 仍至多三项。若要求 \(\chi(y)=1\)，\(u=v^2\) 不合，因为 \(-v\) 非平方。对合 \(u\mapsto v/u\) 将六根分成三对（固定点需 \(u^2=v\)，其阶不可能为 9）。直接代入有
\[
 y(v/u)=1/(v y(u)),\qquad x(v/u)=-u x(u)/(v y(u)).
\]
\(u,v\) 均为平方，\(-1\) 为非平方，每对中满足 \(\chi(y)=1\) 的两端有相反的 \(\chi(x)\)。每对至多一项，仍得三项。991 的例子达到这个固定目标上限。

**FINITE COMPUTATION｜最小见证与 4051 的目标范围。** 三个容易混同的最小素数分别是 127、991、4051。本次只用已给定的两个有限区间中满足必要同余的素数，检查方法如下。

1. 任选完整主坐标时，取等要求 \(9\mid p-1\)，故 \(p\equiv19\pmod{36}\)。至 991 的该等差数列逐项试除判素、从 \(p-1\) 逐次去素因子求两原阶。原生 \(\{3,9\}\) 仅有 127、199、739、991。故 127 是首次单原子取等。
2. 对前面三个素数分别用七个有向比值求锚。令 \(h_L,h_s\) 为对应长、短边的真实总阶。固定 \(c,z\) 时 \((x^{h_L},y^{h_s})\) 固定；对每个这样的标签，七个比值中出现的类型只有 S 或只有 D。因此 991 是同一 \(p,c,z\) 在这两个类型同时取等的首次见证。特别在 127，取原根 \(g=3\)，\(5=g^{87}\)，令 \(v=g^{42},u=g^{14i}\)，\(i=1,2,4,5,6,7,8\)。七组 \((\log_g x\bmod2,\log_g y\bmod6)\) 依次为 \((0,0),(1,0),(0,5),(1,5),(1,3),(1,1),(0,1)\)，全部不同。对 127 的任一固定 \(c,z\) 至多有一个取等原子。
3. 递增末轮取等须有原生 \(\{5,25\}\)，因而 \(p\equiv51\pmod{100}\)。至 4051 的该同余类有 14 个素数，仅 1051 和 4051 有所需主阶。1051 两阶为 105、525，两者都有因子 7；4051 的实际末轮是 5。故 4051 也是递增末轮首次取等，且当次已有共同目标。
4. 在 4051，10 的阶为 4050。令 \(j=\log_{10}z\bmod10\)。共同乘以 \(\mu_{405}\) 的任意元素，会平移两个真实母陪集内的指数，双射地运送低位原子，保持其命中数及大陪集类型。因此每个类只需取 \(z=10^j,0\le j<10\)。对四个 parity classes 和十个目标代表，逐个检验上面 92 个允许的有序比值的两个母陪集条件，按 S、D 各除以 2。两类均有等号当且仅当 \(c_1=0\) 且 \(j=2\)；\(c_2\) 任取。每个这样的目标有一个 S、两个 D。每轨道有 405 个非零目标，\(z=6\) 位于 \(j=2\) 轨道。这个充要条件只涉及 4051。全素数 sharpness 的下界只需 §5.1 中的两行。

## 6. Prescribed pins、lift sections 与 existential projections

**PROVED｜三个分母。** 在固定原子的 \(n\times m\) 表上令 \(F\) 为给定 \(z\) 的命中集合，\(\pi\) 投到 \(u\times v\) 标签（\(u\mid n,v\mid m\)）。每格有 \(K=nm/(uv)\) 个 lifts，记 \(N_y=|F\cap\pi^{-1}(y)|\)。下列三种统计可以从同一份解集计算：
\[
\begin{aligned}
\text{完整层密度} &=\frac1{uv}\sum_y\frac{N_y}{K},\\
\text{指定 section 的命中率} &=\frac1{uv}\sum_y\mathbf1_{s(y)\in F},
\quad\pi(s(y))=y,\\
\text{投影占用率} &=\frac1{uv}\sum_y\mathbf1_{N_y>0}.
\end{aligned}
\]
product section 要求 \(s(i,j)=(a_i,b_j)\)，同一行或列标签共用一个代表。预先固定若干指数 digits 则给一个限定集合 \(D\)，应计算 \(|F\cap D|/|D|\)。这样的 pin 可以在一个标签上保留多个 lifts。原指数的 canonical digits 指 \(a\bmod n,b\bmod m\) 在标准非负代表中的数位；高位随代表原点、CRT 参数的改变而改变。

**FINITE COMPUTATION｜同一个 19 的五个读数。** \(p=19,c=00,z=2,(h,k)=(9,9)\)，全 fibre 恰为
\[
 (0,0),(2,8),(5,5),(7,2),(8,4).
\]

| 取样方式 | 分子 / 分母 |
|---|---:|
| 整个原生 \(9\times9\) 父层 | \(5/81\) |
| 存在命中 lift，投到两坐标各模 3 | \(4/9\) |
| 指定 product section，行代表 \(\{0,7,8\}\)，列代表 \(\{0,4,2\}\) | \(3/9\) |
| 指定终端小块 \(a\equiv b\equiv2\pmod3\) | \(2/9\) |
| 仅固定 \(a\equiv2\pmod3\)，\(b\bmod9\) 全取 | \(3/27\) |

最后一行仍是乘法陪集直积；其父层两原阶相等，§3 排除原生 \(3\times9\) 时用到的条件已经改变。

**PROVED｜保留低位前缀条件的精确用途。** 若父层本来双活跃不等阶，在每个原指数上仅固定从最低位开始的连续前缀，则每一侧的剩余值仍为乘法陪集。这是因为原子的指数步长与 \(\ell\) 互素，指定模 \(\ell^j\) 的同余后，余下指数步长多一个因子 \(\ell^j\)。若剩余的两边仍双活跃不等阶，则它们的完整乘法陪集上有 \(2/27\) 上界：长边至少 25 时用短边唯一性；剩余 \(\{3,9\}\) 时用 §3 的一般陪集证明，唯一例外特征 19 的原生父层为等阶。对 \(2/125\)，即使父层处于真实递增末轮，这个前缀论证也无法保留更小的常数。事实上取已给的 \(p=163,c=00,(h,k)=(81,27)\)，两侧固定 \(a\equiv b\equiv0\pmod9\)。剩下 \(\mu_9\times\mu_3\)，选本原三次根 \(w\) 和共同非零目标 \(z=1+w\)，则 \((1,w),(w,1)\) 都命中，依 §3 恰有两点；密度为 \(2/27>2/125\)。这是同一父层的代数推论。

**NEGATIVE STRUCTURAL｜指定实际末轮的数位。** 固定的非连续数位还能越过 \(2/27\)。在 \(p=163,c=00,z=10\) 的完整递增末轮上，取
\[
 a=1+3u+27v,\qquad b=3+j,\qquad u,v,j\in\{0,1,2\}.
\]
这指定了 \(a\) 的第 0、2 个 trit 和 \(b\) 的第 1、2 个 trit（从 0 计）。父层为 \(81\times27\)，子表为 \(9\times3\)，两者都双活跃不等阶。子表的三个命中为 \((4,5),(28,3),(31,4)\)。每个列值至多配一行，三点就是全部，条件密度 \(3/27\)。这已足以否定把完整层常数直接赋给一般指定 pins。

**先前证书的范围。** S5 §6 将标准原指数上恰固定一个有效 digit、父子层皆双活跃不等阶的情形另列为 \(2/27\) 的受限结论。§6.3 对真实递增末轮报告更强的 \(2/125\) 单 pin 上界，要求只在一侧取恰好 \(1/\ell\) 的指数值、另一侧全取，所得子表仍双活跃不等阶且按均匀直积计数。该项有额外的 \(5\times125\)、\(7\times343\) 证书。4051 的完整层见证固定的是零位。S5 对恰好固定一位时的升序取等另列存在性前提“存在一个真实递增末轮的原生 \(\{5,125\}\) 父层”。这个存在问题仍开放。本次修订不以那两套额外证书为输入。

**NEGATIVE STRUCTURAL｜投影反例。** \(p=1459\) 的 \((h,k)=(729,243)\)，实际末轮为 3。对四个类和每一个固定 \(z\ne0\)，投到 \((a\bmod3,b\bmod9)\) 的 \(3\times9\) 商，每一格都有命中 lift。证明可直接压缩到六个固定矩形。每个标签内都是 \(U\mu_{243}\times V\mu_{27}\)，同除以 \(V\)，目标仍为非零。以下代表覆盖全部 \(\mu_{243}\) 陪集；其 243 次方两两不同。逐对相加计数所得的最小值，取遍该行的全部非零目标。

| 第一侧代表 | 1 | 2 | 3 | 6 | 9 | 18 |
|---|---:|---:|---:|---:|---:|---:|
| 非零目标的最少命中 | 1 | 1 | 1 | 1 | 1 | 1 |
| 非零目标的最多命中 | 10 | 9 | 8 | 9 | 9 | 10 |
| 零目标命中 | 0 | 27 | 0 | 0 | 0 | 0 |

行中所有非零目标均可达，故同一个原目标 \(z\) 对全部 27 格各有一个 lift。量词是“每格各有至少一个”，每格有 6561 个可选 lifts。具体取 \(c=00,z=1\)，全层仅 121 个命中，密度 \(121/(729\cdot243)\)，投影占用率却为 \(27/27\)。因此在所讨论的真实递增末轮里，仅凭父层与商双活跃不等阶，投影占用率的全参数最佳上界已经是 1。反向商和所有 product sections 的分布均无需用于这个证明。

**PROVED｜同一目标下的 section 量词。** 上例还可直接比较“每格可自选一个 lift”和“每个行、列标签只能选一个代表”。一般地，把投影后的行、列标签作为二分图的两侧，某格非空就连一条边。固定目标的原始 fibre 每行、每列至多一点。一张 product section 上的命中边因而不能共用行端点或列端点。反过来，给定一组无公共端点的边，可为每条边选一个真实命中，其两端各自给出所需代表，其他标签随意补齐。所以最优 product section 的命中数等于这张图的最大 matching 数。1459 的正向投影对给定的每个非零目标都有完整的三行九列二分图：每一张预定 product section 至多 3 个命中，而针对这个目标可以选出一张恰有 3 个命中的 product section。若允许对每个标签对单独选一对 lift，则可以选出 27 个命中。最后两种存在量词中，所选 section 允许依赖该固定目标；它们都不规定事先给定的 section 有多少命中。

## 7. D-INC 可交给二阶矩的输入

**PROVED。** 对任意低位概率律 \(P\)，给定低位原子后新坐标按完整的均匀直积分布取样。非零目标和双活跃不等阶的前提下，令 \(\kappa=2/125\)（真实递增末轮）或 \(2/27\)（自选完整主坐标）。由逐点 \(0\le\tau_z\le\kappa\) 得
\[
              \mathbb E_P[\tau_z^2]\le\kappa\,\mathbb E_P[\tau_z].
\]
在真实 \(\{5,25\}\) 层，记 \(D_j=\{x:N_x(z)=j\}\)，则有更具体的精确输入
\[
 \mathbb E_P[\tau_z^2]
       =\frac{P(D_1)+4P(D_2)}{125^2},\qquad
 \mathbb E_P[\tau_z]=\frac{P(D_1)+2P(D_2)}{125}.
\]
对固定低位律取目标最坏值时，合法的一阶目标是 \(\max_{z\ne0}\sum_x P(x)\tau_z(x)\)。把 \(\max\) 移入求和仍可给上界，但产生的各原子最大值未必由同一个目标实现。在零目标分支应直接使用 \(P(-V/U\in\mu_L)/L^2\)。固定目标几何给出集合，真实低位律决定其质量。若只知道新坐标各自边际均匀，联合命中概率仍可改变。例如在 127 的 \(z=1\) 见证原子，写 \(a=6+7i,b=2+7j\)，两解的 \((i,j)\) 是 \((3,1),(4,0)\)。让 \(i\) 在九值中均匀，令 \(j=1-i\bmod3\)，两侧各自均匀，实际联合命中概率为 \(2/9\)。

**UNRESOLVED。** 要在真实 distortion 过程中得到有用的数值轮预算，尚缺先前固定目标诱导的低位边际质量控制、同轮异素数交叉项，以及能与有限头部相接的有效尾界。以上单素数等号不能选出对全部素数同时成立的避开者。单个 parity class 的反向推论仍须遵守 dossier §2.4 的限制。本次没有全局组装。

## 8. 证据归属、复现与计时

**审查记录。** 冻结输入为本次给定的 P00、A2 模板、frontier、TASK、dossier、fibrekit 和附件列出的 R01 作者报告、R02 第一 referee、red-team 与 X06 报告。ACP 定义固定于 `4548059e32dbbec29cc6bf597bea3591698a380c`，Wave 3 integration 固定于 `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa`。R02-X06 自述其 integration base 为 `9f29a785f7bc03297738410e5e9d609a0dedf71a`。全素数上界在本报告内归约，无外部论文依赖。

| 证据 | 对本次断言的实际作用 |
|---|---|
| W4-R01-S2 §§2、4、7 | 原生完整层、任选末坐标的 \(2/27\)、零目标与固定目标细格碰撞 |
| W4-R02-S4 §§2、3、8 | 第一张 scoped ACCEPT；区分默认升序与任意选最后，给升序 \(1/25\) 粗界 |
| W4-R02-S5 §§2–7 | 提出 \(2/125\) 的归约与见证，并区分 pins、sections 和投影；无 referee 票 |
| R02-X06 的 S4、S5 两行 | 对两个方向的 \(3\times9\) gcd、19 的 \(5/4/3/2\) 及部分层、127 的三项、4051 的两个指定切片、1459 的 5832 个固定目标正向投影及反向控制、两张 \(3\times27\) 父层的 12 和 84 个三命中原子的 canonical long-trit 控制有回执。S4 另有 43 的标签平移控制 |
| 本槽核验器 | 重建 §§4.1–4.3 整数证书，固定目标见证及 §5 的受限区间，§6 所用的指定反例；对 1459 用六矩形归约。X06 的收条没有覆盖全素数定理或 991 的共同目标见证 |

上述内部重构不新增 referee 票。R01 的其他命题如 Wronskian、Jacobi-sum 网格、较大池计算各保留原审查记录；本报告没有将它们作为 \(2/125\) 的前提。未访问网页、未联系外部人员、未写 GitHub、未执行其他槽或轮次。

**复现。** 运行 `python3 -I W4-R03-S1-verify.py`，Python 3.10+，只用标准库。程序源码完整内嵌于 §9。可另运行 `python3 -I -S W4-R03-S1-verify.py "fibrekit(9).py"` 与本次附件逐项比对；选项 `-S` 使该次运行只用标准库。程序直接构造两条真实周期序列，依据 \(z-X\) 查找唯一的列，与附件 `fibrekit.fibre`、`slice_count` 的定义一致。全部 assert 启用；若用优化模式禁用 assert，程序会退出。最后一行 `PASS` 表示各项固定值同时满足。核心工作量为六个 3 主 gcd、161 个 20 阶整数行列式及其 20 个共轭的乘积检查、两个 24 阶整数行列式及其有理多项式复算。见证与两项最小性检验只取 §5 列明的既定范围；1459 的证书计算 \(6\cdot243\cdot27=39366\) 次有限域加法。

**PROVED｜计算正确性。** 行列式程序使用分数自由的消元，每步的整除余数另行检查。其不变量可由普通消元得到：前 \(k\) 个主元选好后，待消元矩阵等于前 \(k\) 阶主块行列式 \(d_k\) 乘上当前的 Schur complement，\(d_0=1\)。下一主元为 \(d_{k+1}\)。交叉乘积减去消元行列的乘积再除以 \(d_k\)，得到 \(d_{k+1}\) 乘以新的 Schur complement；末格即行列式，交换行另计符号。对七阶证书还有另一条路径：令 \(m=\deg F,n=\deg G\)，\(R=F\bmod G\ne0\)，\(r=\deg R\)。在 \(G\) 的各复根上 \(F=R\)，从多项式根的乘积即得
\[
 |\operatorname{Res}(F,G)|=|\operatorname{lc}(G)|^{m-r}
                    |\operatorname{Res}(G,R)|.
\]
程序保留符号并约去有理余式的 content。两个独立算式核对的是每个行列式本身。

**计时。** 首次读取冻结输入时的 UTC 记录为 2026-12-07 15:21:51；证明、见证和复算记录封稿于同日 15:38:07。这段可观察墙钟为 16 分 16 秒，包含阅读、推导、核验与成文。本次附加真实 fibrekit 比对、使用 Python 3.12.16 且禁用第三方包的完整核验器运行，程序内测为墙钟 0.154424 秒、进程 CPU 0.154427 秒。该时长仅对应下方所录的一次执行。没有可核验的模型净研究时长，也没有平台返回的明确 90 分钟硬上限。本次未达到 90 分钟目标；不同并行工作的时间不相加。

## 9. 可独立运行的完整核验器

**FINITE COMPUTATION。** 以下代码与交付的 Python 文件逐字相同，SHA-256 为 `cad0ca1f21e9de3f5a01041b8da155047ba3e854be1cd2ac9f46432ea576e2c2`。输入范围、断言和见证均在代码中。附加参数仅用于与给定版本的 fibrekit 比对。

```python
#!/usr/bin/env python3
"""Exact replay of the scoped W4-R03-S1 trace revision. Python 3.10+, stdlib."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, lcm
from time import perf_counter, process_time


def determinant(matrix):
    """Bareiss elimination with row pivots and exact division at every step."""
    a = [row[:] for row in matrix]
    size = len(a)
    assert size and all(len(row) == size for row in a)
    sign, last = 1, 1
    for k in range(size - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, size) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = a[k][k] * a[i][j] - a[i][k] * a[k][j]
                a[i][j], remainder = divmod(numerator, last)
                assert remainder == 0
            a[i][k] = 0
        last = a[k][k]
    return sign * a[-1][-1]


def factor(n):
    """Complete trial division on the bounded witness progressions and their periods."""
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def cycles(p, c=(0, 0)):
    assert p > 3 and p % 4 == 3 and all(p % d for d in range(2, isqrt(p) + 1))
    def orbit(first, step):
        values = [first]
        x = first * step % p
        while x != first:
            values.append(x)
            assert len(values) <= p - 1
            x = x * step % p
        assert len(set(values)) == len(values)
        return values
    return orbit(3 ** c[0], 9), orbit(5 ** c[1], 25)


def fibre(A, B, p, z):
    column = {v: j for j, v in enumerate(B)}
    return [(i, column[(z - u) % p]) for i, u in enumerate(A) if (z - u) % p in column]


def layer(A, B, p, ell, cell):
    def complementary_part(order):
        while order % ell == 0:
            order //= ell
        return order
    r, t = complementary_part(len(A)), complementary_part(len(B))
    a, b = cell
    assert 0 <= a < r and 0 <= b < t
    rows, cols = range(a, len(A), r), range(b, len(B), t)
    return rows, cols, max(len(rows), len(cols))


def norm25(i, j, b):
    # Rows: T^shift * (T^j - T^i - T^(i+b) + T^b) mod Phi_25(T).
    # T^25=1; for d=20,...,24 replace T^d by -sum_{k=1}^4 T^(d-5k).
    matrix = []
    for shift in range(20):
        row = [0] * 25
        for degree, coefficient in ((j, 1), (i, -1), (i + b, -1), (b, 1)):
            row[(degree + shift) % 25] += coefficient
        for d in range(20, 25):
            for k in range(1, 5):
                row[d - 5 * k] -= row[d]
        matrix.append(row[:20])
    return abs(determinant(matrix))


def conjugate_norm25(i, j, b):
    # Multiply all 20 conjugate four-term polynomials in Z[T]/(T^25-1).
    coeff = [1] + [0]*24
    for u in range(1,25):
        if u % 5 == 0:
            continue
        nxt = [0]*25
        for d,t in enumerate(coeff):
            for exponent,sign in ((j,1),(i,-1),(i+b,-1),(b,1)):
                nxt[(d+u*exponent) % 25] += sign*t
        coeff = nxt
    # Reduce the final product modulo Phi_25.
    for d in range(20,25):
        for k in range(1,5):
            coeff[d-5*k] -= coeff[d]
    assert not any(coeff[1:20])
    return abs(coeff[0])


def certificate5():
    triples = {tuple(sorted({a, (a + d) % 5, (a + 2*d) % 5}))
               for a in range(5) for d in range(1, 5)}
    assert triples == set(combinations(range(5), 3))
    rows = [(i,j,b) for i in (1,5) for b in (5,10,15,20)
            for j in range(1,25) if b != i and j != i]
    values = [norm25(*row) for row in rows]
    assert values == [conjugate_norm25(*row) for row in rows]
    assert len(values) == 161 and len(set(values)) == 24 and min(values) > 0
    assert max(values) == 503284375 < 3**19
    union = lcm(*values)
    assert union == 124794915899007780074474249453653567772139993628514153330078125
    def screen(n, m):
        return gcd(union, pow(9, n * 3**19, union) - 1,
                   pow(25, m * 3**19, union) - 1)
    survivors = (screen(5, 25), screen(25, 5))
    print("5 x 25: rows, distinct, max, two arithmetic gcds:",
          len(values), len(set(values)), max(values), survivors)
    # A putative characteristic must divide the corresponding gcd and be 1 mod 25.
    assert survivors == (11,11) and 11 % 25 != 1


def convolution(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def poly_resultant(f,g):
    """Resultant via Euclidean remainders over Q, separate from the matrix method."""
    m,n = len(f)-1,len(g)-1
    if n == 0:
        return Fraction(g[0]**m)
    rem = list(map(Fraction,f))
    while len(rem) >= len(g):
        k = len(rem)-len(g)
        multiple = rem[-1] / g[-1]
        for i,b in enumerate(g):
            rem[i+k] -= multiple*b
        while rem and rem[-1] == 0:
            rem.pop()
    if not rem:
        return Fraction(0)
    den = lcm(*(a.denominator for a in rem))
    integral = [int(a*den) for a in rem]
    content = gcd(*integral)
    primitive = [a//content for a in integral]
    r = len(primitive)-1
    return ((-1)**(m*n) * g[-1]**(m-r) * Fraction(content,den)**n
            * poly_resultant(g,primitive))


def certificate7():
    C = {}
    for i in range(1, 7):
        coefficients = [(-1)**j * comb(49, j) for j in range(i, 50, 7)]
        assert all(a % 49 == 0 for a in coefficients)
        C[i] = [a // 49 for a in coefficients]
    def minor(i):
        return [a - b for a, b in zip(convolution(C[i], C[i + 2]),
                                        convolution(C[i + 1], C[i + 1]))]
    def resultant(left, right):
        assert len(left) == len(right) == 13 and left[-1] and right[-1]
        rows = [[0]*k + poly + [0]*(11 - k) for poly in (left, right)
                for k in range(12)]
        answer = abs(determinant(rows))
        assert answer == abs(poly_resultant(left,right))
        return answer
    first = resultant(minor(1), minor(3))
    second = resultant(minor(1), minor(4))
    assert (first.bit_length(), second.bit_length()) == (1387, 1377)
    assert gcd(first, second) == 2**26 * 5**13 * 7**144
    print("7 x 49: determinant bits:", first.bit_length(), second.bit_length(),
          "gcd = 2^26 * 5^13 * 7^144")


def certificate3():
    shapes = [(3, 9), (3, 27), (9, 27)]
    pairs = [(gcd(9**h - 1, 25**k - 1), gcd(9**k - 1, 25**h - 1))
             for h, k in shapes]
    assert pairs == [(56, 56), (56, 56), (1064, 1064)]
    assert [tuple(map(len, cycles(p))) for p in (7, 19)] == [(3, 3), (9, 9)]
    print("ascending 3: gcds", pairs)


def fixed_targets():
    rows = [
        (127, (0, 0), 1, 3, (6, 2), True, [(27, 9), (34, 2)]),
        (127, (0, 0), 3, 3, (3, 4), False, [(17, 4), (45, 11)]),
        (127, (0, 1), 0, 3, (0, 3), False, [(0, 10), (21, 3), (42, 17)]),
        (991, (0, 0), 3, 3, (28, 38), True, [(28, 423), (138, 93)]),
        (991, (0, 0), 3, 3, (0, 34), False, [(0, 89), (55, 474)]),
        (4051, (0, 0), 6, 5, (29, 26), True, [(29, 1970), (353, 1160)]),
        (4051, (0, 0), 6, 5, (7, 68), False, [(7, 68), (250, 1607)])]
    periods = {127: (63, 21), 991: (165, 495), 4051: (405, 2025)}
    for p, c, z, ell, cell, same, expected in rows:
        A, B = cycles(p, c)
        assert (len(A), len(B)) == periods[p]
        ra, rb, L = layer(A, B, p, ell, cell)
        direct = [(i, j) for i in ra for j in rb if (A[i] + B[j]) % p == z]
        by_fibre = [(i, j) for i, j in fibre(A, B, p, z) if i in ra and j in rb]
        assert direct == by_fibre == expected
        assert (pow(A[cell[0]], L, p) == pow(B[cell[1]], L, p)) == same
        print("witness", p, c, z, ell, cell, "S" if same else "D",
              f"{len(direct)}/{len(ra)*len(rb)}", [(A[i],B[j]) for i,j in direct])
    # Two prescribed fixed-target data sets from the red-team report, sections 3 and 4.
    for p, z, modulus, expected in [
        (991, 3, 55, {(28, 38), (0, 34), (1, 17)}),
        (4051, 6, 81, {(29, 26), (7, 68), (74, 57)})]:
        A, B = cycles(p)
        counts = Counter((i % modulus, j % modulus) for i, j in fibre(A, B, p, z))
        assert max(counts.values()) == 2
        assert {q for q, v in counts.items() if v == 2} == expected
        L = max(len(A)//modulus,len(B)//modulus)
        eq_same = {(i,j) for i,j in expected if pow(A[i],L,p) == pow(B[j],L,p)}
        assert eq_same == {991:{(28,38)}, 4051:{(29,26)}}[p]
        histogram = (modulus**2-len(counts), sum(v == 1 for v in counts.values()), len(expected))
        assert histogram == {991:(2938,84,3), 4051:(6360,198,3)}[p]
        area = len(A)*len(B)//modulus**2
        moment = Fraction(histogram[1]+4*histogram[2],modulus**2*area**2)
        assert moment == {991:Fraction(32,735075),4051:Fraction(14,6834375)}[p]
        print("all equality cells for", p, "z =", z, sorted(expected),
              "histogram", histogram, "Haar second moment", moment)
    # The seven possible uniquely oriented collisions for p=127, ell=3.
    p, g = 127, 3
    logs = {pow(g, j, p): j for j in range(126)}
    assert len(logs) == 126 and logs[5] == 87
    v = pow(g, 42, p)
    signatures = []
    for i in (1, 2, 4, 5, 6, 7, 8):
        u = pow(g, 14*i, p)
        x = (1-v) * pow((u-v) % p, -1, p) % p
        y = (1-x) % p
        signatures.append((logs[x] % 2, logs[y] % 6))
    assert signatures == [(0,0),(1,0),(0,5),(1,5),(1,3),(1,1),(0,1)]
    assert len(set(signatures)) == 7
    print("p=127 anchor signatures", signatures)


def subgroup_order(p, g):
    order = p - 1
    for d in factor(order):
        while order % d == 0 and pow(g, order // d, p) == 1:
            order //= d
    return order


def minimal_witnesses():
    # These are sublists of the frozen finite ranges in R02-S5 §§3–4.
    def prime_progression(start, stop, stride):
        return [p for p in range(start, stop+1, stride)
                if all(p % d for d in range(2, isqrt(p)+1))]
    def primary_part(k, ell):
        part = 1
        while k % ell == 0:
            k //= ell
            part *= ell
        return part
    small = []
    for p in prime_progression(19, 991, 36):
        h, k = subgroup_order(p, 9), subgroup_order(p, 25)
        if sorted((primary_part(h,3), primary_part(k,3))) == [3,9]:
            small.append((p,h,k))
    assert [p for p,_,_ in small] == [127,199,739,991]
    print("native {3,9} candidates through 991", small)
    # Only three earlier primes. For a common target, both anchor
    # coordinates must have the same parent-coset labels for both pairs.
    for p,h,k in small[:-1]:
        A, B = cycles(p)
        big, short = (A,B) if primary_part(h,3) == 9 else (B,A)
        eta = big[len(big)//9]
        v = pow(eta,3,p)
        types = {}
        for i in (1,2,4,5,6,7,8):
            u = pow(eta,i,p)
            x = (1-v) * pow((u-v) % p,-1,p) % p
            y = (1-x) % p
            same = pow(x,9,p) == pow(y,9,p)
            key = pow(x,len(big),p), pow(y,len(short),p)
            types.setdefault(key,set()).add(same)
        assert all(len(vset) == 1 for vset in types.values())
    progression = prime_progression(51, 4051, 100)
    candidates = []
    for p in progression:
        h,k = subgroup_order(p,9), subgroup_order(p,25)
        if sorted((primary_part(h,5), primary_part(k,5))) == [5,25]:
            candidates.append((p,h,k,max(factor(h*k))))
    assert len(progression) == 14
    assert [p for p,h,k,top in candidates if top == 5] == [4051]
    print("native {5,25} candidates through 4051 from 14 primes", candidates)


def classify_4051():
    # Enumerate ten target orbits, four parities, and admissible ordered
    # ratio pairs within the native 5 x 25 layer. No loop over field targets.
    p = 4051
    assert subgroup_order(p,10) == 4050
    A,B = cycles(p)
    g5,g25 = A[81], B[81]
    pairs = [(pow(g5,i,p),pow(g25,j,p)) for i in range(1,5) for j in range(1,25)]
    anchors = []
    for u,v in pairs:
        if u == v:
            continue
        x = (1-v)*pow((u-v)%p,-1,p) % p
        y = (1-x)%p
        anchors.append((x,y,pow(x,25,p) == pow(y,25,p)))
    assert len(anchors) == 92
    both = []
    for c1 in (0,1):
        for c2 in (0,1):
            for j in range(10):
                z = pow(10,j,p)
                oriented = [0,0]  # first different, then same
                for x,y,same in anchors:
                    if (pow(z*x,405,p) == pow(3**c1,405,p)
                            and pow(z*y,2025,p) == pow(5**c2,2025,p)):
                        oriented[int(same)] += 1
                assert all(t % 2 == 0 for t in oriented)
                diff,same_count = [t//2 for t in oriented]
                if diff and same_count:
                    both.append((c1,c2,j,same_count,diff))
    assert both == [(0,0,2,1,2),(0,1,2,1,2)]
    assert pow(6*pow(100,-1,p)%p,405,p) == 1
    print("4051 common-type orbits (c1,c2,j,same,different)", both)


def adverse_controls():
    p = 19
    A, B = cycles(p)
    pts = fibre(A, B, p, 2)
    assert pts == [(0, 0), (2, 8), (5, 5), (7, 2), (8, 4)]
    projected = {(i % 3, j % 3) for i, j in pts}
    section = [(i,j) for i,j in pts if i in {0,7,8} and j in {0,4,2}]
    terminal = [(i,j) for i,j in pts if i % 3 == j % 3 == 2]
    partial = [(i,j) for i,j in pts if i % 3 == 2]
    assert tuple(map(len,(pts,projected,section,terminal,partial))) == (5,4,3,2,3)
    print("p=19 full, projection, product section, terminal, partial: 5 4 3 2 3")
    p = 163
    A, B = cycles(p)
    assert (len(A),len(B)) == (81,27)
    rows = sorted(1+3*u+27*v for u in range(3) for v in range(3))
    cols = [3,4,5]
    pinned = [(a,b) for a in rows for b in cols if (A[a]+B[b]) % p == 10]
    assert pinned == [(4,5),(28,3),(31,4)]
    print("p=163 four canonical pins", pinned)
    # Reduced six-coset certificate for the specified forward projection.
    # Iterate the six frozen rectangles, avoiding a second all-target sweep.
    p = 1459
    A, B = cycles(p)
    assert (len(A),len(B)) == (729,243)
    short = [u for u in range(1,p) if pow(u,27,p) == 1]
    long = [u for u in range(1,p) if pow(u,243,p) == 1]
    reps = (1,2,3,6,9,18)
    assert len(short) == 27 and len(long) == 243
    assert len({pow(r,243,p) for r in reps}) == 6
    summaries = []
    for r in reps:
        hist = [0]*p
        for u in long:
            for v in short:
                hist[(r*u+v) % p] += 1
        summaries.append((min(hist[1:]), max(hist[1:]), hist[0]))
    assert summaries == [(1,10,0),(1,9,27),(1,8,0),(1,9,0),(1,9,0),(1,10,0)]
    pts = fibre(A,B,p,1)
    assert len(pts) == 121 and len({(a%3,b%9) for a,b in pts}) == 27
    print("p=1459 six coset summaries", summaries)


def compare_reference(path):
    """Optional: compare seven specified slices against the supplied fibrekit.py."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("frozen_fibrekit", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for p,c,z,ell,cell in [
        (127,(0,0),1,3,(6,2)), (127,(0,0),3,3,(3,4)), (127,(0,1),0,3,(0,3)),
        (991,(0,0),3,3,(28,38)), (991,(0,0),3,3,(0,34)),
        (4051,(0,0),6,5,(29,26)), (4051,(0,0),6,5,(7,68))]:
        A,B = cycles(p,c)
        assert module.periods(p) == (len(A),len(B))
        assert module.fibre(p,c,z) == fibre(A,B,p,z)
        ra,rb,_ = layer(A,B,p,ell,cell)
        N,e,f = module.slice_count(p,c,z,ell,*cell)
        assert (ell**e,ell**f) == (len(ra),len(rb))
        assert N == sum((A[i]+B[j])%p == z for i in ra for j in rb)
    print("supplied fibrekit: seven fixed slices, native periods and fibres agree")


if __name__ == "__main__":
    import sys
    if not __debug__:
        sys.exit("Run Python without -O or -OO so all assertions are active.")
    wall, cpu = perf_counter(), process_time()
    certificate3()
    certificate5()
    certificate7()
    fixed_targets()
    minimal_witnesses()
    classify_4051()
    adverse_controls()
    if len(sys.argv) == 2:
        compare_reference(sys.argv[1])
    elif len(sys.argv) > 2:
        sys.exit("Usage: python3 -I W4-R03-S1-verify.py [fibrekit.py]")
    print(f"PASS; wall={perf_counter()-wall:.6f} s; CPU={process_time()-cpu:.6f} s")
```

本次实测输出如下。

```text
ascending 3: gcds [(56, 56), (56, 56), (1064, 1064)]
5 x 25: rows, distinct, max, two arithmetic gcds: 161 24 503284375 (11, 11)
7 x 49: determinant bits: 1387 1377 gcd = 2^26 * 5^13 * 7^144
witness 127 (0, 0) 1 3 (6, 2) S 2/27 [(64, 64), (11, 117)]
witness 127 (0, 0) 3 3 (3, 4) D 2/27 [(30, 100), (8, 122)]
witness 127 (0, 1) 0 3 (0, 3) D 3/27 [(1, 126), (107, 20), (19, 108)]
witness 991 (0, 0) 3 3 (28, 38) S 2/27 [(342, 652), (652, 342)]
witness 991 (0, 0) 3 3 (0, 34) D 2/27 [(1, 2), (113, 881)]
witness 4051 (0, 0) 6 5 (29, 26) S 2/125 [(1907, 2150), (2150, 1907)]
witness 4051 (0, 0) 6 5 (7, 68) D 2/125 [(2789, 1268), (3925, 132)]
all equality cells for 991 z = 3 [(0, 34), (1, 17), (28, 38)] histogram (2938, 84, 3) Haar second moment 32/735075
all equality cells for 4051 z = 6 [(7, 68), (29, 26), (74, 57)] histogram (6360, 198, 3) Haar second moment 14/6834375
p=127 anchor signatures [(0, 0), (1, 0), (0, 5), (1, 5), (1, 3), (1, 1), (0, 1)]
native {3,9} candidates through 991 [(127, 63, 21), (199, 99, 33), (739, 369, 123), (991, 165, 495)]
native {5,25} candidates through 4051 from 14 primes [(1051, 105, 525, 7), (4051, 405, 2025, 5)]
4051 common-type orbits (c1,c2,j,same,different) [(0, 0, 2, 1, 2), (0, 1, 2, 1, 2)]
p=19 full, projection, product section, terminal, partial: 5 4 3 2 3
p=163 four canonical pins [(4, 5), (28, 3), (31, 4)]
p=1459 six coset summaries [(1, 10, 0), (1, 9, 27), (1, 8, 0), (1, 9, 0), (1, 9, 0), (1, 10, 0)]
supplied fibrekit: seven fixed slices, native periods and fibres agree
PASS; wall=0.154424 s; CPU=0.154427 s
```

=== RESULT CARD ===
Claim ID: W4-R03-S1
Lane / sub-task / target: A / A2 / D-INC
Headline (one sentence): 固定非零目标的双活跃不等阶完整原生层，在素数递增的实际末轮有 sharp 界 2/125，允许自选最后主坐标时有 sharp 界 2/27。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 对每个有效低位原子 x，真实递增末轮有 τ_z(x)≤2/125，等号仅可能在 {n,m}={5,25} 的二点格。4051、c=00、z=6 在不同原子同时实现同、异大陪集等号。自选完整主坐标时 τ_z(x)≤2/27；127 的两个类型用不同 z，991、c=00、z=3 可共用目标。z=0 时 τ_0(x) 为 0 或 1/max(n,m)，两种次序的 sharp 零目标上界依次为 1/25、1/9。指定 pins 可给 3/27，存在 lift 的投影可给 27/27。
Hypotheses / conditions (verbatim): “p>3 为素数，p≡3 mod 4，c∈{0,1}²，ℓ 为素数且 ℓ|h3·h5，h3=ord_p 9，h5=ord_p 25，z 对全部低位状态和行固定。” “原生 sharp 常数使用完整 ℓ 主层。” n=ℓ^vℓ(h3)，m=ℓ^vℓ(h5)，1<min(n,m)<max(n,m)。非零分支 z≠0。固定全部其余有效主坐标后，新坐标取完整均匀直积。递增末轮另要求 ℓ=max supp(p)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 定义 4548059e32dbbec29cc6bf597bea3591698a380c；Wave 3 integration b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa；W4-R01-S2 §§2、4、7，W4-R02-S4 §§2、3、8，W4-R02-S5 §§2–7，随附 R02-X06 的 S4、S5 有限控制。全素数归约及所需整数证书见本报告，无外部定理依赖。
Proof location (section numbers of this report): §§2–3 为原生层、零目标和 2/27；§4 为 2/125 全素数归约；§5 为共同目标与取等原子；§6 为 pins、sections 和投影；§7 为对角项；§§8–9 为证据归属及完整代码。
Most fragile step: 5×25 的两个原阶方向都必须施加最大支撑素数为 5 的条件；7×49 的六命中必须在同一非零目标下迫使两个整数行列式同时消失模 p。
Numerical checks done (what, code location, result): §9 标准库程序重算六个 3 主 gcd、161 个 5×25 行列式及其共轭积（24 个绝对值，两个方向 gcd 均为 11）、两个 7×49 行列式及其多项式复算（gcd=2^26·5^13·7^144）。核对 §§5–6 的指定见证、既定最小性区间、4051 的 40 个带类目标轨道及 1459 的六矩形投影证书；七个指定切片与附件 fibrekit 逐项一致。
What this does NOT show: 单素数的 sharp trace 不能推出跨素数共同避开者、全轮费用小于 1、(N)、LP 或 A303656。X06 未独立认证本条全素数定理；R01 D-INC 的正式审查仍为 1/2。
Inputs still missing for the target: 真实低位失真边际在固定目标命中原子上的质量控制、同轮异素数交叉项及有效无限尾界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 独立 referee 可优先核查 §4.2 的两个原阶方向、§4.3 的六命中消元，以及 §5 中固定同一个 z 的取等量词。
=== END CARD ===
