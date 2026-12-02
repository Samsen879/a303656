# A303656：O3 字面 C，第四轮独立数学研究

## 结论与对象

**原 C 的两平方状态仍为 UNKNOWN。** 本轮没有取得 C=x²+y² 的整数见证，没有取得原 C 的认证奇赋值惰性素因子，也没有取得原 C 的 unitary 3 mod 4 因子。下面的四元数点、理想定理、不同域障碍和有限计算均按自己的量词报告。

冻结对象是仓库 main `21ca85cc4eb2058ea165ceedabeb60425532a54d`，以及用户指定的

\[
C=\frac{3^{540}+5^{270}+7986363-3^{113}-5^{200}}{441\cdot39929},\qquad T=39929C.
\]

输入为 832-bit 正奇整数；十进制字符串 SHA-256 为
`1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2`。
全部代码重新从这个表达式构造 C，不把相邻整数、倍数或局部点当成 C 的判据。本轮没有重跑 #2212 的 729 方向 CF。

冻结来源：[仓库快照](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d)，[PR #2212](https://github.com/Samsen879/a303656/pull/2212)。仅作只读使用；没有 GitHub 写入、Space 创建或对外通信。

## 1. 实际整数结果：正、负四元数范数都恰为原 C

令 d=4881=3·1627，K=Q(i)，

\[
B_\epsilon=K\oplus Kj,\quad j^2=\epsilon d,\quad jz=\bar z j,
\qquad \operatorname{Nrd}(A+Bj)=N(A)-\epsilon dN(B).
\]

本轮得到并独立复验

\[
\begin{aligned}
a^2+b^2-4881(4^2+4^2)&=C,\\
x^2+y^2+4881\cdot746^2&=C,
\end{aligned}
\]

其中

```
a = 68248115439546959849817435571092475379441525015751864585003434745847789594235503208832147887304406718898971078813839167419831
b = 142991727069295733093077558431480169822414060291263111500248325524833351284140893769883117806547903152781318606457660987374980
x = 126486535191847620663967929100395960554098739324243886260240298197442372808914657019468991688747949101449162963713572879118427
y = 95423245000739644803107651060481140277995385197770424227723410472159704702682958594252363190364843574756710858422206648212562
```

这是原 C 的两个**整数四坐标范数点**。a,b 表示的是 C+156192；x,y 表示的是 C−2716354596。两对都不是 C 的两平方见证。发现这些点时使用了附近整数，但证明只使用上述原 C 的精确等式，不需要任何邻数素性推断。

另外，从原 3、5 幂恒等式出发，存在完整可重放的原残差路线：先构造范数 `87500²·39929·C` 的四元数整数，再按范数 `5^10,16,49,39929` 的四个小右因子精确相除，随后用五个范数一整数单位，得到最大坐标 419-bit、范数恰为 C 的另一点。每步均核查整除、乘回和范数。见 `factor_agent/O3_exact_norm_anchor_verify.py`；这提供了不依赖上述邻数发现过程的第二条实际构造。

正号使用

\[
R=\mathbb Z[i]+\mathbb Z[i]e,\qquad e=(1+j)/2.
\]

有 e²=e+1220、ei=i−ie，迹配对行列式为 −d²。B+ 仅在 3、1627 分歧，故 R 是最大序。以下主要定理均在这个固定 R 中。

负号必须使用不同的整数序

\[
R_-=\mathbb Z\langle1,i,j,(1+i+j+ij)/2\rangle.
\]

其乘法表已完整复验，reduced discriminant 为 2d=9762，与 B− 在 2、3、1627、∞ 分歧一致。不能把正号的半整数序直接套到负号。

## 2. 完整 Gaussian 理想入口：覆盖非 primitive 两平方表示

**定理 A。** 对每个正整数 N 满足 gcd(N,2d)=1，下列条件等价：

1. 存在整数 x,y，使 x²+y²=N；
2. 存在满秩整数格 J⊂R，满足 RJ⊂J、[R:J]=N²、Ji⊂J。

量词没有平方自由假设，也没有 primitive 假设。特别覆盖含惰性素数偶次方的 N。

**证明。** 令 O=Z[i]⊕Z[i]j；[R:O]=4。J 的指数为奇数，故 J+O=R 且 [O:J∩O]=N²。J∩O 对除以 2 饱和。对 w=X+Yj∈J∩O，左右 i 稳定性给

\[
w-iwi=2X,\qquad w+iwi=2Yj,
\]

因此 J∩O=A⊕Bj，其中 A,B 是 Gaussian 整数理想，Norm(A)Norm(B)=N²。左乘 j 得 \(\bar A\subset B\)、\(d\bar B\subset A\)，故 \(A\subset\bar B\)，且有限群 \(\bar B/A\) 被 d 杀掉。该群的素支撑又只可能来自 N；gcd(N,d)=1 迫使 A=bar(B)。于是 Norm(A)=N。Z[i] 为 Euclidean 域，A 有生成元 z，Nz=N。

反向，若 Nz=N，取 J=Rz。右乘 z 的四维行列式为 N²，且 z 与 i 交换，故 Ji⊂J。证毕。

**直接解码。** 若 J 的四个整数基列在 (1,i,e,ie) 中是 (a_l,b_l,c_l,d_l)，则

\[
J\cap K=
\big((2a_l+c_l)+i(2b_l+d_l):1\le l\le4\big)_{\mathbb Z[i]}.
\]

证明投影等式只用 2A⊂G⊂A 和 J 模 2R 满射；G 模 2Z[i] 亦满射，遂 G=A。对四个投影作 Gaussian gcd 就直接输出原 N 的整数两平方坐标，无需分解 N。

`gaussian_agent/full_ideal_gate.py` 用标准库检查 det=±N²、左 i/e 稳定性、右 i 稳定性，再解码。实际控制：41 被接受；245=7²·5 被接受并输出 (14,7)；范数 133 的四元数点因缺右 i 稳定性被拒绝。

**原 C 尚未找到通过该条件的 J。** 这是完整验收入口，不是已有正证书。理想到 Gaussian 表示的思路属于标准结构，项目此前也有泛型理想接口；本轮交付的是固定小判别式序上的精确条件、原 C 候选的审查，以及可直接执行的无因数分解解码器，不声称一般原理的历史首创。

## 3. 原 C 单侧路线的完整分母定理

固定第一节的

\[
\beta=a+bi+Ej,\quad E=4+4i,\quad Nrd(\beta)=C.
\]

实算 gcd(C,2N(E))=1。

**定理 B（整切片）。**

\[
(R\beta)\cap K=(\beta R)\cap K=C\mathbb Z[i].
\]

若 z=βu∈K、u∈R，则 z∈Z[i]，u=bar(β)z/C 的 j 系数为 −E bar(z)/C。其双倍为 Gaussian 整数，故 C|2E bar(z)。2E 模 C 可逆，遂 C|z；反向直接乘 bar(β)。左侧相同。

这排除了所有单侧整数范数一单位，任意字长、任意高度；没有搜索边界。

**定理 C（所有有理目标）。** 对任意整数 x,y,q 满足 q>0、gcd(x,y,q)=1、x²+y²=Cq²，令 h=gcd(x,y)。唯一把 β 单侧送到 (x+iy)/q 的范数一乘子，其最小 R 清分母恰为

\[
\boxed{\operatorname{den}_R(u)=Cq/h.}
\]

因为 D0u∈R 当且仅当 D0(x+iy)/q∈CZ[i]，即 Cq 同时整除 D0x、D0y。又 gcd(h,q)=1、h²|C，所以公式精确成立。原 C 非平方，故任何此类分母均 >√C，且 C|den(u)²。

进一步，对**任意正整数 D0**，

\[
\exists u\in B_+^1:\ D_0u\in R,\quad u\beta\in K
\iff
[C\text{ 为 Gaussian 范数且 }C\mid D_0^2].
\]

这里 D0 是“可清分母”，不是声称最小分母恰等于 D0。若 C 是 Gaussian 范数，令

\[
H_{\rm square}=\prod_p p^{\lfloor v_p(C)/2\rfloor},
\]

则所有有理单侧成功乘子的最小可能分母为 C/H_square。取 C/H_square² 的 Gaussian 表示再乘 H_square 可达；任何有理目标由 Cq/h 公式给同一下界。

对**任意有限素数集合 S**，有完整 iff：

\[
\exists u\in R[S^{-1}]^1:\ u\beta\in K
\iff
[C\text{ 为 Gaussian 范数且每个 }p\mid C\text{ 都在 }S].
\]

左右相同。本项目已知支持 `{2,3,5,7,37,41,1627,67362697,P,39929}` 的乘积与 C 互素。因此这些支持中的任意分母幂、任意单位词，在单侧范围内全部排除。

## 4. 单侧整单位间隙和所有同域共轭

写 u=U+Vj∈R¹。若 u 不在 K，|V|≥1/2，N(U)=1+dN(V)。uβ 或 βu 的 j 系数 W 满足

\[
|W|\ge |V|\sqrt{C+32d}-\sqrt{32}\sqrt{1+d|V|^2}
\ge\frac{\sqrt{C+32d}-\sqrt{32(d+4)}}2>2^{414}.
\]

中间函数严格递增；最后一步由整数平方根独立验证。若 u∈K，则 u=±1,±i，N(W)=32。故对整个单侧完整整数单位群，最小残差范数就是 32，其余全部 >2^828。这里 |W| 是复数模，不能说两个实坐标各自超过 2^414。

另外

\[
F=\mathbb Q(\beta)=\mathbb Q(\sqrt{32d-b^2}),\qquad
(b-1)^2<b^2-32d<b^2.
\]

所以 F 不同构于 K。对**每个**在 β 处有定义的 f∈Q(t)、**每个**Q-代数自同构 σ，若 σ(f(β))∈K，它必为有理 scalar，其 reduced norm 是平方，不会是 C。这包括任意幂、Möbius 变换、同域单位、任意有理共轭及这些单对象操作的任意有限迭代；不包括混合多个不同元素的非交换运算。

在两个符号下还有另一个独立边界：原 C 在 3、1627 处均为非平方单位。因此 B± 中**每个有理范数 C 元素**的迹，在 3 和 1627 处都是单位。证明是 Gaussian 范数赋值为偶数，而 d 倍 Gaussian 范数赋值为奇数，两项不能抵消；随后 trace 被 p 整除会迫使 C 模 p 为平方。故 trace=0 的新域路线对两个符号都不可能。它不禁止 trace-gcd 抓取 C 的未知素因子。

## 5. 真正双侧单位：完整分类与最小分母代价

单侧排除不能推广到双侧。

**定理 D。** 对本节固定 β，

\[
\exists u,v\in R^1:\ u\beta v\in\mathbb Z[i]
\iff C\text{ 有 primitive 整数两平方表示}
\iff\forall p\mid C,\ p\equiv1\pmod4.
\]

必要性：β 在每个 p|C 处 primitive，左右整单位保持这一点。Gaussian 输出若含共同坐标因子就不 primitive。充分性：对每个 p^e||C，p∤d，R_p≅M₂(Z_p)；β 和所给 primitive Gaussian g 同行列式 C，均可经 SL₂ 左右操作化为 diag(1,C)。CRT 与完整 R¹ 的 reduction surjectivity 提升一侧，另一侧由 g bar(v) bar(β)/C 得到并在所有 p 处整。这保留了所有 prime-power 条件。所用外部定理是 Voight *Quaternion Algebras* 28.2.11(c)；没有声称实验用的几枚单位生成完整群。

更一般，对任意有限 S：

\[
\exists u,v\in R[S^{-1}]^1:\ u\beta v\in K
\iff
[C\text{ 为 Gaussian 范数且 C 的每个惰性素因子均在 }S].
\]

把输出要求提高为 Z[i]，这个 iff 仍成立。必要性来自 S 外的 local primitiveness。充分性选择一个整数 Gaussian g，在所有 split 素因子处 primitive；只对 S 外 p|C 提升局部 SL₂ 变换，剩余分母仅在 S 内。

若 C 是 Gaussian 范数，令

\[
h_{\rm inert}=\prod_{p\equiv3\ (4)}p^{v_p(C)/2}.
\]

则在全部有理范数一双侧成功对中，

\[
\boxed{\min\operatorname{den}_R(u)\operatorname{den}_R(v)=h_{\rm inert}.}
\]

在惰性 p^{2m}||C 处，任何 Gaussian 范数 C 元素等于 p^m 乘当地单位。由 β=u⁻¹gv⁻¹ 的 primitive 性，若两乘子分母指数分别为 a,b，则 a+b≥m，给 h_inert 整除分母乘积。反向，可令 u 为整数单位，只在 split 处用强逼近；v 的精确分母就是 h_inert。

**实际控制。** 在同一 R 的坐标中，

\[
\beta_{245}=(11,140,4,0),\quad
u=(141578,97641,0,-4884),
\]

\[
v=(-3357872,-3983659,-103432,-110440)/7.
\]

逐整数验证 Nβ245=245、Nu=Nv=1、uβ245v=(7,14,0,0)。双侧分母乘积 7 达到最优；单侧送到相同 7+14i 的精确分母却是 35。这是含惰性平方内容的真控制，不是局部点。

## 6. 哪些理想与因子通道已关闭，哪些仍开放

### 6.1 线性理想闭包

对 I=Rβ，

\[
I+Ii=R,\quad I\cap Ii=CR.
\]

和包含 C 和 βi−iβ；后者范数 −128d 与 C 互素，Bezout 给整个 R。指数公式再给交。故求和、求交、右乘整数 Gaussian 单位 {±1,±i} 的**任意有限词**只有 I、Ii、R、CR 四种状态。其 Gaussian 切片指数为 C² 或 1，没有 N=C 的 Gaussian 理想。

三个实际范数 C anchor 各自的两个右 i 平移，共六个初始理想，全部 15 对 join=R、meet=CR；闭包恰有八种状态。独立 4×4 整数格核查已通过。此量词不包括任意其他单位共轭和非单位缩放。

进一步，把 canonical 点与原式剥离链的 419-bit 点作非交换混合：相对范数一商的最小分母都为 C；两点生成的四维序格行列式与 C 互素，所以模每个 p^e|C 生成完整代数，commutator 可逆。选定 trace-gcd 仍为 1。范数 41 的真正正控和范数 133 的真正负控均具有同样这些性质。因此“生成整个代数”本身也不是 C 的判定。

### 6.2 Gaussian 块 norm-gcd 只能抓 split 因子

对任意 u,v∈R¹，令 uβv=A+Bj。则

\[
\gcd(C,N(2A)),\quad\gcd(C,N(2B))
\]

的素因子只能为 1 mod 4。因为惰性 p|C 时 F_p[i] 为域；若 N(2B)=0，则 B=0，再由 N(A)=dN(B) 得 A=0，与 primitive 矛盾。A 同理。两侧分母与 C 互素时，先以与 C 互素的整数清分母、再取整分子 gcd，结论仍成立。所以这些 norm-gcd 的 unitary saturation 也为 1 mod 4，不能直接给所需负证书。

### 6.3 Trace-gcd 在完整群中没有这一障碍

**定理 E。**

\[
\{\operatorname{tr}(u\beta)\bmod C:u\in R^1\}=\mathbb Z/C\mathbb Z.
\]

证明：模 p^e||C，primitive 且 determinant=0 的矩阵可写成两个 primitive 向量的外积 vw^t。SL₂ 在 primitive 列向量上传递，而 primitive 行 w 对某个 primitive 列的取值可以是任意指定 t（换基后取列 (t,1)）。CRT 加 R¹ reduction surjectivity 得结论。

因此**每个 d0|C** 都可写成 gcd(C,tr(uβ))，某个 u∈R¹；全高度存在性完整。又

\[
C\text{ 不是两平方和}
\iff
\exists u\in R^1:\ d_0=\gcd(C,\operatorname{tr}(u\beta)),\quad
d_0\equiv3\pmod4,\quad\gcd(d_0,C/d_0)=1.
\]

这是 trace 通道的完备性，不是构造出了原 C 的有效 u。尤其 unitary 条件不可删除：245=7²+14²，却有同域 primitive anchor 迹 70，gcd(245,70)=35≡3 mod 4；35 与 245/35=7 不互素。反面 133=7·19 的实际 anchor 迹 19 则给真 unitary 负证书。

模 C 的一步还可完全显式化，不需要知道 C 的因子。令

\[
u_0=(a+b)/8,\quad v_0=(b-a)/8\pmod C;
\qquad u_0^2+v_0^2=d\pmod C.
\]

则 i↦`[[0,-1],[1,0]]`、j↦`[[u0,v0],[v0,-u0]]` 给出 R/CR≅M₂(Z/CZ)，并将 β 送到 `[[2a,0],[2b,0]]`。实际 gcd(2a,C)=1；置 z=(2a)⁻¹ mod C，则对每个 τ mod C，矩阵 `[[τz+2b,-2a],[z,0]]` 的 determinant 为 1，乘 β 后的 trace 为 τ。`modular_trace_normal_form.py` 给出该映射、逆映射与精确复验。

这些只是 **mod C** 的范数一元素；任意整数提升只保证 Nrd≡1 mod C，不能冒充真正 R¹ 单位。更何况预先指定 τ 所得因子就是 gcd(C,τ)，选择有用 τ 本身仍需新算术信息。这个明确结构不会凭空产生原 C 的负因子证书。

## 7. 两个有符号 conic 的不同域下降

令

\[
r=\frac{25000^2(3^{113}-7986363)+8\cdot5^{70}+1}{9},
\quad Q_\epsilon(r,T):X^2-\epsilon rY^2=TZ^2.
\]

### 7.1 真压缩，但必须保留方向

精确分解

\[
r=4881s,\quad s=37\cdot41\cdot67362697\cdot P,
\quad P=114399845016951322909879911366867541743002035181.
\]

P 为认证 157-bit 素数；s 平方自由、193-bit。取

\[
\gamma=-56962480503192132809140520580
+91900520975963674722294420113i,\quad N\gamma=s.
\]

对两个符号都有真正 Q-代数同构 i↦i、j_r↦γj_d。标准四维范数矩阵压缩 M=diag(I₂,Gγ) 同时保留两个符号。4881 是这一形状中可达的最小正整数系数：任何相似目标在 3、1627 的系数赋值都必须奇数，否则会改变当地各向异性。

但原 conic 嵌入的像是 (X,0,Re(γ)Y,Im(γ)Y)，必须保留

\[
x_1=0,\qquad \operatorname{Im}(\gamma)x_2-
\operatorname{Re}(\gamma)x_3=0.
\]

环境代数变小，并不把原嵌入的 Q(sqrt(εr)) 换成 Q(sqrt(ε4881))。放掉两条线性条件，就变成不同的四变量问题。

还有可核验的整体解码代价。对任意精确有理等距矩阵，逆矩阵共同清分母必为 s 的倍数，M 达到 s。即使允许任意有理相似缩放 λ，若正反共同清分母为 Df,Db，仍有 s|DfDb，且

\[
\min\max(D_f,D_b)=\min_{h\mid s}\max(h,s/h)=P.
\]

最后等号因 s/P=102189211349<P，M/P 达到。它是整个线性算子的分母界，不是每一个输入点的分母界。

### 7.2 真正成对下降的 Brauer 与局部门

若对某个非零 r',T' 存在两个 Q-birational 同构，分别把 Q±(r,T) 送到 Q±(r',T')，则

\[
T/T'\in N_{\mathbb Q(i)/\mathbb Q}(\mathbb Q(i)^\times).
\]

因为两源 conic 的 Brauer 类之和为 (r,T)+(-r,T)=(-1,T)，两目标之和为 (-1,T')。同构 conic 对应同一 quaternion 类，故商的 Gaussian 类必须平凡。两张映射允许完全不同；这里没有假设共同 CF。若两目标的 radicand 不同，必须保留额外类 (r'_+r'_-,T')，不能删掉。

有更强、适用于任意映射次数的实际排除：原 T 在 Q3 和 Q1627 都是平方（非零模根分别 1、554）。因此对**任意 r'∈Q***、**任意 T'∈Q***，若 v3(T') 或 v1627(T') 为奇数，就不可能同时存在两个非恒定 Q-有理映射 Q±(r,T)→Q±(r',T')。光滑射影 conic 间的有理映射延拓为态射，会传递当地点；两个目标同时有点会强迫 T' 为当地 Gaussian 范数，惰性处赋值必须偶数，矛盾。

特别排除所有 T'=r h² 和 T'=4881h²，h∈Q*。这是无限下降族的严格边界，没有判定原 C。

### 7.3 两个 conic 的实际点如何解码

在 Y≠0 图上，把两点写为 α=a+b√T、β'=c+d√T，范数分别为 r、−r。则 β'/α=u+v√T 的范数为 −1，故 T=(u/v)²+(1/v)²。再除以 173+100i（范数 39929），得到原 C 的有理 Gaussian 点；通过 Gaussian Euclidean gcd 消去分母，得到真正整数坐标。

`paired_conic_decoder.py` 实现这条完整验收链。原 T 已用整数平方根确认为非平方，所以任何非零原方程射影点的 Y 自动非零，这个图不会漏掉原任务的见证。它只接受满足两个原方程的全局整数射影坐标；原 C 尚未提供这样的输入。实际控制 r=3,T=13 的两点 (4,1,1)、(7,1,2) 输出 (2,3)。一般地，固定 r 的两 conic 同时可解，还额外要求第一 conic 可解；并不等价于仅 C 是 Gaussian 范数。

### 7.4 一个保留两符号的新 genus-one 候选族

令 n=rT。两个原 conic 同时有 Q 点，当且仅当存在 λ∈Q*，使以下交二次曲线有 Q 点：

\[
\Gamma_\lambda:\quad X^2-rY^2=TZ^2,\qquad
A^2+r\lambda^2Y^2=TZ^2.
\]

原 r、T 都非平方，因此原点的 Y、Z 均非零；将两个 Z 归一化为 1，并取 λ=Y_-/Y_+ 即得上述全参数等价。每个 λ∈Q* 的交是光滑 genus-one 曲线：投影至 Y/Z 的双二次覆盖有四个不同分支值，Riemann–Hurwitz 给 genus 1。

有显式映射到

\[
E_\lambda:y^2=x(x+n)(x-n\lambda^2),\quad
x=T^2Z^2/Y^2,\quad y=T^2ZXA/Y^3.
\]

必须保留下降类

\[
x\in\mathbb Q^{*2},\qquad x+n\in T\mathbb Q^{*2},\qquad
x-n\lambda^2\in T\mathbb Q^{*2}.
\]

反向取三个指定平方根，即可精确 lift 回两个原 conic。只找到 Eλ 的任意有理点不足以 lift。λ=1 是 y²=x³−n²x，但原问题的量词是“存在任意 λ”；任何单个 fiber 或有限多个 fiber 失败都不能否定全部原 pair，更不能否定 C。

正控 r=3,T=13,λ=1/2 的 (X,A,Y,Z)=(4,7/2,1,1) 精确映到 (x,y)=(169,2366)，并逆向复验。所有已知 p|r、2 和实处，因为 T 已是当地平方，每个 fiber 都有 Y=0 的局部点，所以这些已知处不会产生新的障碍。**这是一条量词完整、映射已验证的候选路线；没有找到原 C 的全局点或新阻碍。** 完整文件为 `conic_agent/genus_one_family.md/.py`，未进行 λ 扫描。

## 8. 同量词反控，含任意有限局部精度

反控 A 使用同一个 d、同一个 R 和同一个额外系数 E=4+4i，构造无限正、负两族；两族都满足本轮的精确单侧切片、所有有理分母公式、非 Gaussian 子域障碍和随 N 变化的单位间隙公式，固定数值 2^414 的界适用于所取 832-bit 成员及更大尾部。还使其与 C 在 mod64、3、5、7 下同余，并与全部已知支持 S 互素。正族有展示的 primitive 两平方坐标，负族有 v11=1 的真负证书。实际生成各一个 832-bit 成员并复验。见 `same_gamma_counterfamilies.py` 和 `compact_order_results.md` 第 9 节。

反控 B 更直接针对“两个符号四变量松弛 + 多个局部测试”。令

\[
c(t)=10t^2-117114t+381010885.
\]

恒等式

\[
(19519-3t)^2+t^2+4881\cdot2^2=c(t),
\]

\[
(19520-3t)^2+(t+3)^2-4881\cdot2^2=c(t)
\]

给所有整数 t 的真正两符号整数四坐标。令 p=1000000007。对**任意 2≤B<p、任意 K≥7**，明确 CRT 构造出无限等差数列 t，使：

- v_p(c(t))=1，所以它不是两平方和；p 是认证惰性素数且为 unitary 因子；
- 没有 q≤B 的素数整除 c(t)；
- c(t)≡C mod2^K，且保留 mod3、5 和全部已知 r 素因子上的指定条件；
- 39929c(t) 模每个 p|r 是非零平方；
- 两个符号在原固定 r 下也有显示的全局有理四坐标。

证明使用 c(974)=29·1759·5419 的种子、t=466270881 mod p² 的奇赋值条件、正确处理 v2(c')=1 的 Hensel lift，以及互素 CRT。完整常数、证明和代码在 `matched_quaternion_counterfamily.md/.py`。实际运行档为 B=100,K=7 和 B=1000,K=128；没有实跑 B=10^9 的 primorial。原 C mod p=644163704，这不是原 C 的负证书。

还构造了固定 r=5、实际 Gaussian 正数 T 的无限族，但两个原 signed conic 都在 Q13 无点。这严格反控“固定 r 两 conic 必须同时可解才算 Gaussian”的错误必要性。

## 9. 有限实验及独立复验

有限 ECM 不是排除证明。实际 C 的主要批次如下：

| B1 | B2 | 固定曲线预算 | seed | wall 秒 | CPU 秒 | 结果 |
|---:|---:|---:|---:|---:|---:|---|
| 20000 | 200000 | 128 | 20261203 | 149.079 | 148.590 | 未找到因子 |
| 250000 | 25000000 | 64 | 20261206 | 1372.945 | 1369.072 | 未找到因子 |

还进行了小层校准。真正 832-bit、两因子均已认证的 semiprime 控制在 B1=2000、B2=20000、最多 8 曲线时抽出 p=1000000007。另有 d=4881 新域单位的 Lucas 指数实验，结果 gcd=1；它不构成 C 的任何全局判定。所有有限失败都保留为失败，不外推。

复验采用了不同实现：R 基整乘法、双倍标准四元数坐标、Fraction 有理运算，以及独立 4×4 HNF/整数格检查。完整理想解码器另用手推的三个 Z 线性算子和 cofactor adjugate，不依赖生产者的乘法代码。主数学等式和控制的重放均不需要网络。

## 10. 最短重放与下一步

`A303656_O3_core_verify.py` 是原 C 两个实际四元数点及所有主要有限算术前提的短标准库复验。它输出 UNKNOWN，不把有限检查当成无限定理的自动证明。无限量词由本文与专题证明给出。

建议重放：

```bash
python -I -B A303656_O3_core_verify.py
python -I -B gaussian_agent/full_ideal_gate.py
python -I -B conic_agent/two_sided_localization_control.py
python -I -B paired_conic_decoder.py
python -I -B factor_agent/O3_exact_norm_anchor_verify.py
```

下一轮优先级：

1. **完整理想路线。** 交付整数 4×4 基矩阵 J，精确指数 C²、左 R 稳定、右 i 稳定；由已写好的无因数分解解码器产出实际整数坐标。这覆盖全部 C，包括惰性平方内容。当前四状态/八状态闭包已经排除，应改变生成操作。
2. **Trace 类结构性分裂。** 相比两个 Gaussian 块的 norm-gcd，trace-gcd 有严格的全群完备性。若抽得 d0，立即验 d0|C、d0≡3 mod4、gcd(d0,C/d0)=1；不能省 unitary。当前没有这样的原 C d0。
3. **真正成对 conic 证书。** 保留两个符号、映射分母、原嵌入方向和目标 Gaussian 类。最终交付两个原方程的全局坐标，或能将目标坐标精确拉回的有理映射；只给小系数环境范数点不够。

数学推导、量词审查和公开文献核验适合网页 Pro；若进入实际大规模因子提取，应另列固定预算与输入哈希在执行环境中进行。本轮没有以追加同一 CF 或无限扩展有限面板作为下一步。

## 外部数学来源

本轮的新具体定理与原 C 算术由正文证明和代码支持；以下只提供所调用的一般数学工具，不表示来源已经判定 C。

- John Voight, *Quaternion Algebras*, Theorem 28.2.11(c), strong approximation/reduction surjectivity；Theorem 15.5.5，最大序判别式。作者公开书稿：<https://jvoight.github.io/quat-book.pdf>。
- J.-L. Colliot-Thélène and A. N. Skorobogatov, *The Brauer–Grothendieck Group*, §1.1，尤其 Theorem 1.1.14（Witt 的 quaternion/conic 对应）：<https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf>。
- J. E. Cremona and D. Rusin, *Efficient Solution of Rational Conics*, §2.1，完整系数同余证书与已给证书后的下降：<https://johncremona.github.io/papers/conics.pdf>。不能把“得到完整证书后不再需要分解”读成“当前未知大系数无需证书即可解决”。

## 时间口径

工具记录的研究起点为 2026-12-01 13:44:57 UTC（用户时区为 05:44:57 PST），最终交付包全部短重放通过的记录点为 15:15:25 UTC（07:15:25 PST），墙钟跨度约 **90 分 28 秒**。并行代理分钟没有相加，ECM 的 CPU 秒也不等于净推导时间。持续工作覆盖推导、实际实验、独立复验和证明整理，没有安排空等待。**平台没有提供可严格审计的净研究计时器，因此不能声称已独立核验了 90 分钟净研究。** 可核验的是这段墙钟跨度以及附带的具体工作、13 项短重放结果和实验日志。`RESEARCH_AUDIT.json` 中净研究秒数明确记为 null。
