# A303656 第六轮 Q2：非平方首项的实际排除与两个精确全局门槛

**冻结输入：** `Samsen879/a303656`，`main = 21ca85cc4eb2058ea165ceedabeb60425532a54d`。

**结论状态：没有找到第十个实际冻结整数，也没有证明全部非平方首项都被排除。** 本轮新增的是整个整数偏移族的完整局部分类、两个无固定系数高度箱的实际物理排除族、对 P2 剩余曲线的明确 2-Selmer 类与全局 Kummer 门槛，以及一个小系数 genus 2 分支的条件下降。九正、47 负和原 e=73 已用独立整数运算及符号恒等式重新核验。

本报告的“已证”包括完整量词与证明；“条件定理”明确列出未证假设；有限搜索只作为实际点实验记录。局部可解、Selmer 成员、秩下界都没有被写成冻结见证。完整证明和复验代码在同一压缩包中。

## 1. 冻结合同与记号

令

\[
\beta=39480499+2496966\sqrt{250},\qquad
\beta^n=X_n+Z_n\sqrt{250},
\]
\[
W(Z)=100Z^4+36Z^2+5,\qquad N(Z)=5W(Z)-25.
\]

全部冻结量词是

\[
\forall \ell\in\mathbb Z_{\ge0},\qquad n=E+S\ell.
\]

E、S 取冻结原文件的逐字整数，不能换成近邻索引。E 有 230 位，且 \(4\cdot10^{229}<E<10^{230}\)。H91 常量沿用 P2 的独立不可变 research head 8533b1f43f34666b5a2f88700a3ab332e9ac614f，逐字比对该 git 对象和实际 P2 复验包一致；这不是声称该路径存在于冻结 main。原常量文件完整保存在 `q2_controls/h91_crossphase_source.py`，SHA256 为

`5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70`。

在原适用域内，真正的 signed 证书要求某个 \(s\in\{+1,-1\}\)、整数 \(R>0,J\) 同时满足

\[
R\equiv2s\pmod{10},\qquad 9R^2\le50W-16,
\]
\[
F_s(R):=11R^2+s(200Z^2+36)R-16=(10J)^2. \tag{1}
\]

下面的局部反证有时在更大的有理域成立；这是扩大待排除集合，不是缩减原合同。任何正见证仍必须回到原整数、冻结索引和全部保护条件。

若 \(n=2m\)，记 \(Y=X_m,T=Z_m\)。则

\[
Y^2-250T^2=1,\quad X_n=1+500T^2,\quad Z_n=2YT.
\]

双参数扭曲族写成

\[
R=d[(a^2+10b^2)X_n+100abZ_n-a^2]+2.
\]

始终保留

\[
C=5Ta+Yb,\quad k=2C^2-b^2,\quad R=10dk+2,
\quad \boxed{C\equiv Yb\pmod{5T}}. \tag{2}
\]

如果 signed 根存在，还要有

\[
K=11dk+10Z_n^2+4,\qquad K^2-11J^2=W(Z_n). \tag{3}
\]

原 Pell 指数、norm-2 单位指数、norm-11 单位指数和后来的 Mordell-Weil 坐标从未被强制同步。

## 2. 已证：整个整数偏移族的完整局部分类

令 \(\mathcal C_e\) 是下面 quartic 的光滑射影曲线，\(\Delta_e=\operatorname{disc}(f_e)\ne0\)。本轮最终证明的全称定理是

\[
\boxed{\forall e\in\mathbb Z,\ \forall v\ne41,\quad
\mathcal C_e(\mathbb Q_v)\ne\varnothing,}
\]
\[
\boxed{\forall e\in\mathbb Z,\quad
\mathcal C_e(\mathbb Q_{41})\ne\varnothing
\iff e\not\equiv4\pmod{41}\ \text{或}\ v_{41}(\Delta_e)\text{为奇数}.}
\tag{LC}
\]

这里 v 包括实处；判别式奇偶条款只有在 \(e\equiv4\pmod{41}\) 时才需要。各处的点可以不同，绝不表示存在统一有理点或冻结整数点。

### 2.1 精确量词

对每个 \(e\in\mathbb Z_{41}\)，若

\[
e\equiv4\pmod{41},\qquad
 e\not\equiv660,988\pmod{41^2}, \tag{4}
\]

则不存在 \(X,Z,q\in\mathbb Q_{41}\) 满足

\[
X^2-250Z^2=1,
\quad q^2=11(XZ+e)^2+(200Z^2+36)(XZ+e)-16. \tag{5}
\]

特别地，对每个满足 (4) 的整数 e，所有原整数 Pell 索引都没有这样的有理 q。

这不是只检查冻结 \(n=E\) 的若干余数：反证覆盖了整条 projective 曲线的 \(\mathbb Q_{41}\) 点。

### 2.2 最短证明

用 genus 1 商

\[
\tau=Z^2,\quad\sigma=XZ,
\quad \sigma^2=250\tau^2+\tau,
\]

在 \(\tau\ne0\) 取 \(x=\sigma/\tau,y=q/\tau\)，得

\[
y^2=f_e(x),\quad
f_e(x)=11[x+e(x^2-250)]^2+
[200+36(x^2-250)][x+e(x^2-250)]-16(x^2-250)^2.
\]

当 \(e\equiv4\pmod{41}\) 时，有精确恒等式

\[
f_e(x)\equiv17(x-13)^2(x-34)^2\pmod{41},
\]

而 17 是模 41 非平方。非整 x 对应的无穷远图同样因首项 17 非平方而不可能；整 x 只可能落入两个节点 \(x\equiv13,34\)。写 \(e=4+41k\)，则

\[
\frac{f_e(13)}{41}\equiv39-5k,\qquad
\frac{f_e(34)}{41}\equiv38-5k\pmod{41}.
\]

节点处导数模 41 为零，所以改变 \(x\) 的提升不会改变这些模 \(41^2\) 值。除 \(k\equiv16,24\pmod{41}\) 外，两处都具有奇数赋值 1，不能是平方。这正是 (4)。无穷远点、非整 x 和两个节点的所有提升均已覆盖。

### 2.3 每个冻结点上的真正物理 R，允许参数随点增长

对每个冻结 n，取

\[
h\ge0,\quad h\not\equiv18,27\pmod{41},\quad
 e=4+410h\le Z_n^2,\qquad R=X_nZ_n+e. \tag{6}
\]

冻结轨道有 \((X_n,Z_n)\equiv(1,8)\pmod{10}\)，故 \(R\equiv2\pmod{10}\)。又 \(X_n<16Z_n\)，因此

\[
0<R<17Z_n^2,\qquad9R^2<2601Z_n^4<50W(Z_n)-16.
\]

这些都是真正整数、原余数和原预算中的 R，而非参数形式上的候选。每个 (6) 都由上面的全曲线反证排除。若

\[
A_n=\left\lfloor\frac{Z_n^2-4}{410}\right\rfloor,
\]

每个冻结 n 上实际不同 R 的排除数恰为

\[
A_n+1-\left\lfloor\frac{A_n+23}{41}\right\rfloor-
\left\lfloor\frac{A_n+14}{41}\right\rfloor.
\]

每个固定 e 的形式首项都是
\(2750+1000\sqrt{10}\)，其范数为 \(-2437500\)，所以不属于 \(\mathbb Q(\sqrt{10})^{\times2}\)。允许 e 随 n 增长时，不能把联合族误写成单个固定系数渐近式；这里的排除不依赖任何渐近展开或系数高度箱。

### 2.4 完整分类的有限证书及 41 进充要条件

对第 6 节的系数 A,B,C,D,H，有 \(B^2-44A=2000\)。若素数 \(p\ge7\) 整除 A，B 就是单位，无穷远点平滑。A 为单位时，quartic 模 p 成为“常数乘二次式平方”的必要条件是

\[
B^3-4ABC+8A^2D=800P_3(e)=0,
\]
\[
64A^3H-(4AC-B^2)^2=-160000P_6(e)=0,
\]
\[
P_3=396e^3+944e^2-1673e+602,
\]
\[
P_6=484e^6+3168e^5+9826e^4+34772e^3+
47504e^2-57280e+12825.
\]

精确 resultant 为

\[
\operatorname{Res}(P_3,P_6)
=2^4\,3^4\,5^8\,11^8\cdot41\cdot1252721.
\]

末项确为素数。模 11 两式互素；模 41 的唯一共同根是 e=4；模 1252721 的唯一共同根是 e=836968，而此处 \(A\equiv194489^2\ne0\)，仍有平滑局部点。其余约化若光滑，有限域 genus 1 曲线有点；若奇异而非常数平方，正规化 conic 的 \(p+1\) 个点中至多两个被节点排除，仍有平滑点。故 Hensel 提升覆盖所有这些素数。

2 进的全部 e 模 8，由齐次坐标
\((1,2),(3,1),(1,0),(5,1),(1,6),(7,1),(1,4),(1,1)\)
依次给 \(f_e\equiv4\pmod{32}\)；关于 e 的二次恒等式保证整个余类，而非只查八个整数。3、5 的非零平方和实处 \(f_e(\sqrt{250})>0\) 给其余点。

在 41 的两个节点附近，将 f Hensel 分解成两个首一二次式之积再乘非平方单位。每个节点的方程等价于非分歧二次扩域的 norm 方程，恰在对应二次判别式赋值为偶数时可解。两节点提升余数差为 1，故两个判别式赋值中至少一个恰为 1；两赋值之和等于 \(v_{41}(\Delta_e)\)。因此存在一个偶赋值，恰等价于总赋值为奇数，证明 (LC) 的两个方向。

负控制 e=4 的判别式赋值为 2；e=660、988 的赋值为 3，且有实际 41 进 Hensel 点。这两个正控制仅是局部点。独立实现分别用 Sylvester 整数行列式和有理多项式 Euclidean resultant，得到相同的精确证书；详见 UNIFORM_LOCAL_CLASSIFICATION.md。

## 3. 已证：完整 \(\mathbb Q_7\) 圆锥排除与另一个物理无限族

### 3.1 完整系数量词

若 \(r,w,e\in\mathbb Z_7\) 且

\[
r\equiv0,\quad w\equiv\pm2,\quad e\equiv4\pmod7,
\]

则不存在 \(X,Z,J\in\mathbb Q_7\) 同时满足 Pell 圆锥与

\[
F_+(rX+wZ+e)=(10J)^2.
\]

证明很短：250 模 7 非平方，故 Pell 方程强迫 X、Z 在 7 进意义下整。完整圆锥只有 \(Z\equiv0,\pm2,\pm3\)。对 \(w=2\)，这些 Z 对应的 F 余数依次是 \(3,5,5,5,3\)，全为非平方；\(w=-2\) 仅重排 Z。

### 3.2 与原 C 同余完全相容的非平方扭曲

对每个正偶数原索引 n，取

\[
d=3+63h,\quad h\ge0,\quad d\le Z_n/20,
\qquad R=d(14X_n+200Z_n-4)+2. \tag{7}
\]

这里是 \(a=2,b=1\)。有 \(C=10T+Y\)，恰好保留 \(C\equiv Y\pmod{5T}\)，且 \(R=10d(2C^2-1)+2\)。

\(v_3(d)=1\)，故半角首项
\(d[10000(2+\sqrt{10})]^2\) 真正非平方。系数满足上一节的模 7 条件，而

\[
0<R<22Z_n^2,\quad R\equiv2\pmod{10},\quad
9R^2<4356Z_n^4<50W-16.
\]

故所有 (7) 均被排除。不同 h 给不同实际 R；数量为
\(\lfloor(Z_n-60)/1260\rfloor+1\)。在原 n=2 上这个数量已经是 156478513756；这是公式计数，不是声称枚举了这些点。

**同首项真有理正控制。** 固定 \(r=42,w=600\)，把 e 改为 \(-872/5\)，则

\[
(X,Z,R,J)=(7/3,2/15,18/5,-41/25)
\]

精确满足 Pell 和 signed 平方等式。它改变了 e 的必要余数，不是冻结整数。这说明“首项非平方”本身绝不是无解定理。

## 4. 已证：常数 norm 下降对物理扭曲族失效，但未否定所有下降

设 \(d>0\) 为整数且不在 \(\mathbb Q^{\times2}\cup10\mathbb Q^{\times2}\)，\(a,b\in\mathbb Z\) 不全零，记

\[
r=d(a^2+10b^2),\quad w=100dab,\quad z=d(a^2-10b^2)\ne0.
\]

在半 Pell 函数域 \(\mathbb Q(Y,T)\) 中，令 \(R=rX+wZ+e\)、\(F=F_+(R)\)。

**定理。** 若 \(ab\ne0\)，对每个有理 e、每个 \(D\in\mathbb Q^\times\)、每个有理函数 Q、每个 \(M\in\mathbb Q\)，都没有恒等式

\[
F=DQ^2+M.
\]

若 \(a=0\)，结论仍对所有有理 e 成立；若 \(b=0\)，在原物理余数 \(r+e\equiv2\pmod5\) 下成立。因此原物理族 \(e=2-da^2\) 完整包含在内。

证明先从 Laurent 环整闭性推出 Q 只能是唯一的奇三次主部；任意有理函数分母并没有被预先禁用。首项平方类又把全部 D 缩到 d、10d 两类。消去主部后，常数残差要求两个显式二次式同时为零；消元得到

\[
(275r^2+275z^2+40z-64)
(-605r^2+1210z^2+88z+144)=0.
\]

第一因子模 5 恒为 1，第二因子模 11 恒为 1；均不可能为零。第二平方类对应 \(z\mapsto-z\)，同一反证仍成立。边界 \(ab=0\) 的两个方向也有独立余数证明。全部主部、残差、消元式见 `twist_constant_barrier.md`，标准库脚本验证的是多项式恒等式，不是参数抽样。

**必要的正控制。** 去掉物理余数可真有常数 norm 恒等式：

\[
R=8X+152,\qquad
F=5[(800T^2+104)Y]^2+233264.
\]

这里 \(R\equiv0\pmod{10}\)，原条件不满足。辅助域是 \(\mathbb Q(\sqrt5)\)，不能误写为 \(\mathbb Q(\sqrt8)\)。

还证明：令 \(H=\max(1,r,|w|,|e|)\)，e 为整数且 \(r+e\equiv2\pmod5\)。对偶数原索引 \(n\ge16\)、\(H\le2^n\)，若实际 signed 根存在，那么本文唯一主部 \(Q_D\) 对应的
\(\mu=(10J+\sqrt D\,Q_D)\epsilon^j\)，对每个 norm-one 辅助单位 \(\epsilon\) 和每个独立 \(j\in\mathbb Z\)，都满足绝对对数高度 \(h(\mu)>4n\)。这仅否定把该主部构造的移动种子当成与原 n 无关的常数，不否定别种下降构造、任意大的系数函数上界或其他高亏格下降。

## 5. 独立指数和大模同余：已证的两项保护

### 5.1 norm-2 动作的合法指数是一个真正子群

设 \(M=5T\)、\(\epsilon_2=3+2\sqrt2\)，\(\epsilon_2^j=u+v\sqrt2\)。对给定 \((b,C)\)，单位动作保留 \(C\equiv Yb\pmod M\) 当且仅当

\[
\frac{M}{\gcd(b,M)}\mid v.
\]

合法 j 组成 \(r(q)\mathbb Z\)，其中 \(q=M/\gcd(b,M)\)。在原半索引 m=1、\(M=12484830\)、\(\gcd(b,M)=1\) 的实际控制上，最小合法正指数是 **7770**，不是 1。证书用 7770 的素因子逐一检验最小性。一步单位动作保持 norm 却破坏原 C 同余，确实不合法。

另有物理候选的最小别名高度反控：d=2、a=0、b=3^h 的所有同 d 有理别名（以既约共同分母定义高度）都至少有高度 \(3^h\)，原表示达到此下界。它反驳的是“每个满足余数和预算的候选都能降进 P2 高度箱”。原构造保持 C 同余，其余有理别名不另造同余定义；扩大比较集合仍能证明高度下界。整个冻结候选族已有模 7 反证，没有 J，所以不能用来反驳“每个完整 signed 解都可下降”。

### 5.2 norm-11 每条已存在的整数轨道恰有一个物理代表

在冻结域内，对每条**已经有整数 norm 点**的单位／共轭轨道，除 \(J\mapsto-J\) 外，恰有一个满足原双符号预算的代表。

置 \(A=100Z^2+18\)、\(K=(11R+sA)/10>0\)，以及

\[
x=\log\frac{K+|J|\sqrt{11}}{\sqrt W},\quad
c=\frac A{10\sqrt W},\quad
b=\frac{11}{30}\sqrt{50-16/W}.
\]

两个物理端点为 \(x_\pm=\operatorname{arcosh}(b\pm c)\)，且精确有

\[
\boxed{x_++x_-=\log(10+3\sqrt{11}).}
\]

整数证书不在端点，因为 \(50W-16\equiv2\pmod8\) 不会等于 \(9R^2\)。非零偶次单位动作要求距离至少两个基本区间，非零奇次动作要求距离至少一个区间，而两个物理点的距离严格小于相应长度，所以不可能。反过来先调整符号，再作单位约化，两条相邻区间恰好覆盖，得到唯一性与条件存在性。

它没有证明 W 是 norm，也没有固定或同步任何单位指数。它精确说明普通单位移动本身不能在两个物理证书间继续下降；若要真正下降，必须改变其他算术数据。

## 6. w1 分支：已证的 genus 1 商、处处局部可解与全局 2-Kummer 门槛

保留 P2 的字面参数

\[
w_1=145136801226917022041956472894336429954.
\]

### 6.1 商没有丢掉整数 Pell 点

取 \(R=XZ+e\)，商曲线为

\[
\mathcal C_e:\quad
\sigma^2=\tau(250\tau+1),\quad
q^2=11(\sigma+e)^2+(200\tau+36)(\sigma+e)-16.
\]

对**每个**整数点 \(\tau,\sigma>0\)，两个正因子 \(\tau,250\tau+1\) 互素、乘积为平方，因此分别是平方。于是唯一恢复 \(\tau=Z^2,\sigma=XZ\) 和真正正整数 Pell 点。原最小正 norm-one 单位就是 β，故有唯一原整数索引 n。然后仍须检查 n 冻结、q 属于 10Z、R 余数与预算。任意有理商点不自动具有这些性质。

商的 quartic 模型就是第 2 节的 \(y^2=f_e(x)\)。对每个有理 e，它都光滑、genus 1；判别式的齐次模 29 无根证书证明全部量词。

### 6.2 明确的全局类

写

\[
f_e(x)=Ax^4+Bx^3+Cx^2+Dx+H,
\]
\[
A=11e^2+36e-16,\quad B=22e+36,
\quad C=8011-17800e-5500e^2,
\]
\[
D=-5500e-8800,\qquad H=687500e^2+2200000e-1000000.
\]

令

\[
I=12AH-3BD+C^2,
\quad \mathcal J=72ACH+9BCD-27AD^2-27B^2H-2C^3,
\]
\[
E_e:\ v^2=u^3-27Iu-27\mathcal J.
\]

在字面 e=w1，cubic 模 17 为 \(u^3+5u+10\)，没有根，所以其有理不可约性已证。令

\[
F=\mathbb Q(\theta),\quad\theta^3-27I\theta-27\mathcal J=0,
\qquad \Lambda=-4A\theta+9B^2-24AC.
\]

已精确证明

\[
N_{F/\mathbb Q}(\Lambda)
=[27(B^3-4ABC+8A^2D)]^2\ne0.
\]

**真正的全局等价式是**

\[
\boxed{\mathcal C_{w_1}(\mathbb Q)\ne\varnothing
\iff[\Lambda]\in\delta(E_{w_1}(\mathbb Q)),}
\]

其中 \(\delta(O)=1,\delta((u,v))=[u-\theta]\)。全部十进制输入、范数平方根及相邻平方夹证书在 `rational_2descent_input.json`。

充分性没有被略过：在 \(\mathbb Q(\sqrt A)\) 上用 quartic 无穷远点作原点，得到反不变点 τ；没有二次扩域 2-torsion，所以 \(2P=U+\tau\) 等价于原 cocycle；再用 \(F\to F(\sqrt A)\) 的平方类核 \(\{1,A\}\) 和范数条件，恰好得到上面的 Λ 类。完整初等 halving 证明在独立说明中。

### 6.3 新状态：Λ 的 Selmer 成员资格已经证明

对字面 w1，精确整数计算给

\[
\gcd(B^3-4ABC+8A^2D,\;64A^3H-(4AC-B^2)^2)=19200,
\]
\[
\gcd(A,B)=4.
\]

因此每个 \(p\ge7\)：若 A 非零，则约化 quartic 不会是常数乘二次式平方；平方自由时是有有限域点的 genus 1 曲线；有重根时正规化是 conic，至多删去两个节点原像，仍有平滑点。若 A=0，则 B 非零，无穷远点直接平滑。Hensel 提升给 \(\mathbb Q_p\) 点。2、3、5 和实处由 A 的精确平方条件单独处理。

这证明的是

\[
\forall v\quad\exists Q_v\in\mathcal C_{w_1}(\mathbb Q_v),
\]

局部点可随 v 改变。它不是某个冻结 n 的统一局部见证。

还独立验证了把 quartic 点送到指定 Kummer 类的函数域平方恒等式，因此

\[
\boxed{[\Lambda]\in\operatorname{Sel}^{(2)}(E_{w_1}/\mathbb Q)}
\]

已证，而且该类**非平凡**：cubic 在模 11 的 u=1 处为简单根，导数为 3；在这个局部嵌入下 Λ≡2，而 2 为模 11 非平方。因此 Λ 在三次数域中不可能是平方。若 Λ 属于真实 Kummer 图像，则 E(Q) 的秩至少为 1；若不属于，就给出非零 Sha[2] 类。**尚未证明**它属于真实的 \(\delta(E(\mathbb Q))\)，也没有证明它是非平凡 Sha 元素。接下来的对象是一个具体全局类，不再是“继续增加 prime panel”。

## 7. 固定四次数域的无分母整数映射与精确高度门槛

置 \(k=\sqrt{250}\)、\(a^2=2750+200k\)，

\[
L=\mathbb Q(k,a)=\mathbb Q(\vartheta),\qquad
\vartheta^4-22\vartheta^2-39=0.
\]

本轮给出了对**每个整数 e、每个整数商点**都适用的多项式映射

\[
\mathcal C_e(\mathbb Z)\longrightarrow E_e(\mathcal O_L).
\]

它完全消除了随候选变化的分母。具体地，把 quartic 在 k 展开为
\(a^2+bt+ct^2+dt^3+h_4t^4\)，设

\[
h=\sigma+k\tau,\quad\bar h=\sigma-k\tau,
\quad C_1=2kq+ah,
\]
\[
D_1=(11\sigma+22e+36+200\tau)(1-k\bar h)+200e\bar h.
\]

则

\[
u=2aq+h(b+2aC_1),
\]
\[
v=2aD_1+bq+4aqC_1+hbC_1+2ahC_1^2-ad,
\quad U=9u+3c,\quad V=27v
\]

满足 \(V^2=U^3-27IU-27\mathcal J\)，即常数项为 \(-27\mathcal J\)。所有右侧都在 \(\mathcal O_L\) 中；\(\tau=\sigma=0\) 也由多项式恒等式覆盖。完整公式与逆变换见 `INTEGRAL_QUARTIC_FIELD_MAP.md`。

已提供不依赖软件猜测最大整环或基本单位的证书：

\[
|D_L|\le249600,\qquad R_L<48,\qquad h_L\le1680.
\]

对 e=w1 的任何真实正原索引解，取 q 的非负根，独立证明

\[
U>49\,500\,000 Z_n^4>2^{25}Z_n^4,
\qquad \boxed{h(U)>18n}.
\]

所以一个足够的门槛是相关整数点全部满足 \(h(U)<18E\)，且
\(\log_{10}(18E)=230.8756958\ldots\)。已查的 Bugeaud 1998、Bérczes–Evertse–Győry 2013 及后续 2025 通用界均无法跨过它；1998 定理仅度数常数已有 \(400^{400}\)。这不是证明实际高度很大到无界，而是诚实指出该上界不够小。

**取群迹不能免费回到有理整数点。** 两个共轭映射的群迹恰为旧 covariant map 的负值；四次域全群迹为其负二倍。实际整数输入
\(e=1322,\tau=\sigma=0,q=4390\) 给群迹横坐标

\[
\frac{11142109426065438}{192721}
=57814713633+\frac{45}{439^2},
\]

确实非整数。输入及两个共轭目标都是真整数／代数整数；这是相同量词的真实反控。它不是正原索引或冻结见证。

## 8. d=12：小系数 genus 2 入口及单秩门槛

### 8.1 必要的 genus 2 点与完整回拉

取 \(d=12,a=2,b=1\)。半 Pell 坐标给

\[
J^2=N_{12}(T,Y),\quad Y^2-250T^2=1,
\]

其中齐次 sextic 的系数（T 次数从 0 到 6）是

`[1681,130560,3559426,23462400,-684224500,-14016000000,-77505625000]`。

于是 \((\rho,v)=(T/Y,J/Y^3)\) 在光滑 genus 2 曲线

\[
G:\ v^2=1681+130560\rho+3559426\rho^2+23462400\rho^3
-684224500\rho^4-14016000000\rho^5-77505625000\rho^6.
\]

回拉必须保留 \(1-250\rho^2=1/Y^2\)、原整数半 Pell 点、\(m=(E+S\ell)/2\)、以及 \(C=10T+Y\equiv Y\pmod{5T}\)。任意 G 上有理点不是原证书。

### 8.2 已证明的 Jacobian 信息

G 有真实有理点 \(P_\pm=(0,\pm41)\)。设 \(D_0=[P_+-P_-]\)。

| p | #G(Fp) | #G(Fp²) | #Jac(G)(Fp) |
|---:|---:|---:|---:|
| 7 | 12 | 62 | 96 |
| 11 | 17 | 125 | 196 |
| 13 | 16 | 196 | 213 |

两套独立算法得到同表：一套直接扩域平方判定，另一套利用 \(\chi_{p^2}(z)=\chi_p(Nz)\)。好约化与素于 p 挠群注入证明

\[
J_G(\mathbb Q)_{tors}=0,\qquad D_0\ne0,
\qquad \operatorname{rank}J_G(\mathbb Q)\ge1.
\]

sextic 在模 13 不可约，模 29 分解型为 (1,5)，模 307 为 (1,1,1,1,2)，从而 Galois 群为 S6。Zarhin 的定理给 \(\operatorname{End}_{\overline{\mathbb Q}}J_G=\mathbb Z\)：它绝对单纯，不能再假装存在一个椭圆商来套用较小的椭圆整数点界。

还用 16 个 theta characteristic 的 S6 作用证明 \(D_0\notin2J_G(\mathbb Q)\)，因此 \(\langle D_0\rangle\) 在整个有理 Jacobian 中 2 饱和。这不证明秩上界。

### 8.3 条件下降：只剩一个精确秩上界

本轮进一步计算了 11 进方向：\(\bar D_0\) 在 \(J_G(\mathbb F_{11})\) 中的阶为 98，且 \(98D_0\) 的 Mumford 数据满足

\[
u\equiv(\rho+1)^2\pmod{11},\qquad
11v_*\equiv8+8\rho\pmod{11}.
\]

因此它的非零形式对数方向为 (1,−1)，相应 annihilator 的约化是

\[
(1+\rho)\,d\rho/v.
\]

这个微分在 \(P_+,P_-\) 都不为零。冻结合同强迫 \(T/Y\equiv0\pmod{11^2}\)，所以所有待查冻结点只落入这两个 residue disk。

**条件定理：** 若 \(\operatorname{rank}J_G(\mathbb Q)\le1\)，则整个冻结 d=12 分支无解。理由是秩一时任意非零 D0 已张成全体有理点的 11 进对数线；两个 disk 中积分的单位一次项强迫各自只有已知点 \(\rho=0\)，与正半索引矛盾。无需对其他 disk 求全部有理点，也无需把 D0 先证明为全体群的生成元。

**尚缺：** 一个无条件、可认证的 \(\operatorname{rank}J_G(\mathbb Q)\le1\) 证明。秩下界 1、解析秩数值、有限点搜索都不能代替它。详细证明、精度跟踪和独立算法见 `D12_CONDITIONAL_CHABAUTY.md` 及相关脚本。

本轮还在显式有限箱 \(1\le b\le2000,|a|\le b,\gcd(a,b)=1\) 检查 2433177 个参数 \(\rho=a/b\)，仅得到 \((0,\pm41)\)。这是精确平方检验的有限实验，绝非有理点完备性或秩上界。

### 8.4 最后落实的二下降输入与更小目标

已用精确行列式及 Pocklington 素性证书证明 sextic 的多项式判别式为

\[
\Delta=2^{43}3^2 5^{19}\cdot131\cdot37748303393
\cdot456533864996107255347163.
\]

根域为六次域，Sturm 精确计数给 signature (2,2)，普通单位秩为 3；没有把此多项式判别式当作最大整环的域判别式，也没有声称已得到基本单位或类群。取 \(u=1/\rho,w=v/\rho^3\) 后，反转 sextic 的首项为 \(41^2\)，可用保守有限支持

\[
\{2,3,5,41,131,37748303393,456533864996107255347163\}
\]

再加实处。41 是保守的坐标辅助素数，不是已经证明的坏约化素数。

Poonen–Schaefer Theorem 11.3 在这里给一个必须保留的核：通常的 fake \(u-\theta\) 下降
\[
J_G(\mathbb Q)/2J_G(\mathbb Q)\longrightarrow
K^\times/(K^{\times2}\mathbb Q^\times)
\]
**不是单射**，其核恰为由 \(D_0\) 生成的二阶群。S6 排除奇数次数因子和二次域中的共轭三次分解；原有理点保证定理的适用条件。因挠群为零，若秩为 r，则实际 fake 图像维数为 r−1。

因此可将下一计算具体设为：**认证一个覆盖全部 fake 图像的上界空间为零**。这足以得到 rank=1，从而完成第 8.3 节排除。这个空间尚未计算，不能把已观察到的零图像当成上界。完整输入及证书在 d12_certified_descent_input.md。

## 9. 其他已证边界：避免下一轮重复无效步骤

- 整个 genus 1 族在 \(\mathbb Q(e)\) 上没有有理 section，甚至在 \(e=u^{-1}\) 的 \(\mathbb Q((u))\) 上没有点。若 \(\tau\) 有极点，第一式强迫 \(\sigma/\tau\) 的首项平方为 250，矛盾；否则 \(\tau,\sigma\) 都整，第二式强迫 \(q/e\) 的首项平方为 11，矛盾。射影无穷远点同样需要 \(\sqrt{250}\)。这不妨碍特殊 e 有有理点，例如 e=2、\(\tau=\sigma=0,q=10\)；更不替代对字面 w1 的全局判断。
- 对 Jacobian 族 \(E_e\)，不存在 \(x,y\in\mathbb Q[e]\)、\(\deg x\le2,\deg y\le3\) 的多项式 section。完整代数消元与模 7 齐次无根证书已复验。正控制是在 \(\mathbb Q(i)\) 上有 \(x=33000e^2+106800e-47967,\ y=\pm21600i\)。结论严格限于给定次数，不能升级成 generic Mordell-Weil rank 为零。
- 对 R=λXZ+e，所有有理 λ≠0、e，在曲线光滑且首项非 K 平方的量词下，没有非恒定的 **Q 上全局正则**映射到某个 punctured Weierstrass 椭圆曲线。证明用四个无穷远点的单 Galois 轨道和精确非 4-torsion 证书。这不禁止本轮的四次数域映射，也不禁止只在特定整数子集上发生的分母消去。
- 标准 Runge 充分条件在每个数域常数扩张后仍失败：无穷远轨道数不超过 archimedean place 数。证明是 double-coset 计算，不是仅枚举若干域；它不否定加强版 Runge 或其他方法。
- 对字面 w1 的真实原解，旧有理 covariant 横坐标的既约分母在 n≥552 时大于 \(2^{100n}\)。这说明直接把那个有理坐标当整数套界不成立，不证明原解不存在。
- 对全部非零有理 d，混合族 \(d(14X+200Z-4)+2\) 的原曲线都恰是 hyperelliptic genus 3；半角覆盖 genus 5 另有上面的 genus 2 商。完整判别式齐次模 13 证书排除了所有有理 d 的重根退化，不能丢掉有理参数的奇分母而误称原曲线 genus 2。
- 这些 genus 3 曲线不能经非恒定有理函数直接变成光滑四次 Thue 曲线：两者同 genus，Riemann–Hurwitz 会迫使同构，而前者 hyperelliptic、后者是非 hyperelliptic 平面四次曲线。这个结论在任意特征零常数扩张后仍成立；它没有排除带额外覆盖、理想类和有限分支的算术下降。

## 10. 真正的正负控制与原保护条件

| 控制 | 精确状态 | 不允许的误读 |
|---|---|---|
| 原九正偏移 0,1,5,13,16,17,18,26,29 | 在冻结半 Pell 商环中逐项恒等式，整性另验 | 不新增第十项 |
| 原 47 负 | 24 个完整状态周期证书 + 9 dyadic + 14 小奇素数 | 没有改换原进程 |
| e=73 | 模 4259² 的精确值 17108403=4259·4017 | 没有替换任何保护偏移 |
| 原 n=8 | 真 Gaussian norm 与真 signed 证书，两个独立构造相合 | n=8 不在冻结进程 |
| n=8 非零 norm-11 邻单位 | signed/norm 真，四个预算全失败 | norm 保持不代表物理预算保持 |
| 原 n=2 的 d=3 和 d=12 | 真整数、真余数、真预算，但精确根不存在 | 物理候选不是完整解 |
| 同首项有理正控制 | (7/3,2/15,18/5,−41/25) 两等式真 | 不在冻结整数轨道 |
| e=1322 群迹反控 | 两个代数整数点的群和分母 439² | 不能直接回到 Q 整数点界 |
| w1 | 处处局部可解、指定 Selmer 类真 | 未知是否有有理点，更未知冻结整数点 |

n=8 的实际物理 minus 证书之一是

`R=41830332922451300201670540304841564188839937903752927648281883356464985650255169965887302400179586690486947859196767693422468`。

完整 X、Z、W、K、J、Gaussian 两平方坐标都在附带 JSON／控制脚本中；最终核验只用整数恒等式，不依赖 W 的素性、构造程序或未经证明的因子分解。

## 11. 给 Codex 的下一动作

### 优先 A：小系数 d=12 的秩上界

1. 原样重放本包的原合同、sextic 恒等式、S6、挠群零和 11 进方向证书。
2. 对本报告的精确 genus 2 Jacobian 做完整 2-Selmer／秩上界计算，记录数域单位与类群计算是否有条件假设。更具体的充分目标是第 8.4 节 fake 图像上界空间为零；保留其由 D0 生成的二阶核，不能误报秩零。
3. 若得到无条件上界 1，本轮条件 Chabauty 定理立即排除全部冻结 d=12 分支；补齐证明链即可，不必盲搜全部原超大整数。
4. 若得到上界大于 1 或发现第二个独立点，诚实保持“未完成”；不要把有限点搜索升级成秩一。

### 并行 B：w1 的具体全局 Kummer 类

1. 读取 `rational_2descent_input.json`，精验字面 e、cubic、Λ 和范数平方。
2. 局部成员资格本轮已经完成；下一步是判断 Λ 是否属于真实的 \(\delta(E(\mathbb Q))\)。可用完整 Mordell-Weil 图像及必要饱和，或可认证的非零 Cassels–Tate 配对。
3. 若证明不属于图像，整条有理商曲线被排除，因而该命名非平方分支的全部冻结索引也被排除。
4. 若属于图像，必须实际恢复原商曲线有理基点。之后所有有理点在固定域映射下构成 \(\psi(Q_0)+E(\mathbb Q)\)，可针对该 coset 的代数整数性继续下降。
5. 任何候选最终都须恢复正整数 \((\tau,\sigma)\)、原 β 指数、q∈10Z、n=E+Sℓ、全部物理条件及九正/47负/e73。全局有理点仍不等于第十个冻结整数。

不建议把下一轮预算用于继续旧 T 字、c=4462、扩大有限模通过面板、同步独立指数，或对并未得到整数坐标的映射直接套用整数点界。

## 12. 复验组织与独立性

- `run_minimal.py`：标准库核心复验，覆盖原保护条件、新 7/41 进排除、实际正负控制、d12 的 genus/Galois/挠群证书及具体 Kummer 输入。
- `run_all.py`：全部结论的回放，另包含 SymPy 的独立符号复验。是否需 SymPy 会在脚本启动时明确显示。
- `q2_controls`、`q2_audit`、`q2_global`、`q2_root`：各自证明与复验实现。独立复验共享冻结输入，但没有把重复运行上游程序称为独立证明。
- `MANIFEST_SHA256.json`：交付文件哈希。根报告与时间说明在最终保存前生成；原 fixture 的独立哈希另锁定。

全称证明中的有限计算均有明确逻辑作用：完整有限域穷举、精确多项式恒等式、或已证明次数界下的插值恒等式。它们与“在若干参数上都通过”的经验判断不同。

## 13. 公开数学来源

1. Beukers–Tengely, *An implementation of Runge's method for Diophantine equations*, Theorem 1.2：
   https://shrek.unideb.hu/~tengely/BTRunge.pdf
2. Hajdu–Herendi, *Explicit bounds for the solutions of elliptic equations with rational coefficients*：
   https://math.unideb.hu/sites/default/files/inline-files/ellracuj.pdf
3. Bugeaud, *On the size of integer solutions of elliptic equations*, Theorems 1–2（原作者稿，上标另以原页核对）：
   https://irma.math.unistra.fr/~bugeaud/travaux/ellipt1.ps
4. Bérczes–Evertse–Győry, *Effective results for hyper- and superelliptic equations over number fields* (2013), Theorem 2.2：
   https://real.mtak.hu/195575/1/1301.7168v1.pdf
5. Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, *Explicit bounds for the solutions of superelliptic equations over number fields*，作者预印本：
   https://arxiv.org/pdf/2310.09704
6. Bugeaud–Győry, *Bounds for the solutions of Thue–Mahler equations and norm form equations* (1996), Theorem 3：
   https://matwbn.icm.edu.pl/ksiazki/aa/aa74/aa7437.pdf
7. Zarhin, *Hyperelliptic Jacobians without complex multiplication* (2000), Theorem 2.1：
   https://arxiv.org/pdf/math/9909052
8. Stoll, *Independence of rational points on twists of a given curve*, Section 6（局部 Chabauty 机制）：
   https://mathe2.uni-bayreuth.de/stoll/papers/bounds-rev.pdf
9. Poonen–Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, Theorem 11.3、Proposition 12.4（偶次模型的 fake 下降核及支持）：
   https://math.mit.edu/~poonen/papers/descent.pdf

本报告的具体多项式、局部排除、映射、输入类和控制由本轮推导并用附带代码验证。引用文献提供所使用的一般定理；没有把文献未覆盖的候选分母、数域或量词默认为满足条件。

## 14. 时间与执行边界

工具时钟开始为 2026-12-01 09:32:08 PST，研究与复验截点为 11:04:01 PST，跨度 **91 分 53 秒**。**净研究时长无法独立核验，不能把这一跨度写成已认证的 90 分钟净数学研究。** 时间日志在 `RESEARCH_TIME.md`。记录 UTC 工具时钟的开始／结束和若干研究检查点，不把并行代理时长相加。平台没有独立的逐秒“净数学研究”计量器，所以不能把可核验墙钟跨度冒充净研究时长证明。

全过程只读冻结项目与公开数学资料；没有 GitHub 写入、Space 创建或对外消息。新生成的内容仅为本轮交付文件。
