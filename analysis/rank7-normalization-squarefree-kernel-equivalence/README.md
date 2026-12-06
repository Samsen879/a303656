**原次数一分量上的二次阶正规化，与求 \(C\) 的奇赋值核精确等价。** 两个方向都可用有限模块基转换，无需先列出 \(C\) 的素因子。分裂与惯性的区别则由另一个二次代数保留。字面计算已验证正规化的输入，但没有取得所需的模块基。**原 \(C\) 仍为 UNKNOWN。**

### 字面二次阶与有限正规化接口

保留 \(t=5^{10}\)、\(u=t-\beta\)、\(G(\beta)=0\)，其中
\[
G(Y)=Y^{27}-Y^{20}+A,\quad A=3^{540}-3^{113}+7986363,\quad
G(t)=DC,\quad D=441\cdot39929.
\]
取已验证的二进种子 \(z_0=X+iY\)，令 \(v=uN(z_0)\)。在每个 \(p\mid C\) 的指定次数一分量中，设
\[
Q(Y)=\frac{G(t)-G(Y)}{t-Y},\qquad
v=C\eta,\qquad \eta=D\,N(z_0)/Q(\beta).
\]
\(Q\) 和 \(N(z_0)\) 在这些分量都是单位。这里的 \(\eta\) 可直接计算，无需分解 \(C\)。用 \(\beta\equiv t\bmod C\) 和可逆的 \(G'(t)\) 作 Hensel 提升，再用多项式 \(Q\) 求值即可。本轮实算到了模 \(C^2\)，并核对了 \(v=C\eta\) 的同余。

设
\[
C=m^2\kappa,\qquad
\kappa=\prod_{v_p(C)\text{ 为奇数}}p.
\]
在这些次数一分量的直积上，二次阶为 \(\mathcal B=\mathbb Z_p[\omega]\)（逐个 \(p\mid C\)），其中 \(\omega^2=C\eta\)。其正规化逐处为
\[
\widetilde{\mathcal B}=\mathbb Z_p\oplus\mathbb Z_p\,\omega/m.
\]
证明只用迹和范数。元素 \(a+b\omega\) 整当且仅当 \(2a\) 和 \(a^2-b^2C\eta\) 整。因为 \(p\) 为奇数且 \(\eta\) 为单位，这等价于 \(a\) 整及 \(v_p(b)\ge-\lfloor v_p(C)/2\rfloor\)。这个证明也覆盖二次代数分裂的情形。

只需给出正规化的有限迹零模块，就能读出 \(\kappa\)：
\[
\mathcal H=\{b\bmod C:(b/C)\omega\text{ 在所有指定分量整}\}
          =\{b\bmod C:b^2\equiv0\pmod C\}
          =(C/m)\mathbb Z/C.
\]
若正规化接口给出 \(\mathcal H\) 的生成元 \(b_1,\ldots,b_\ell\)，令 \(g=\gcd(C,b_1,\ldots,b_\ell)\)，即得
\[
m=C/g,\qquad \kappa=g^2/C.
\]
反过来，给定 \(\kappa\) 就能恢复 \(m\)、模块生成元和正规化的乘法参数 \((\omega/m)^2=\kappa\eta\)。因此这是**基或生成元接口**的双向归约。逐个查询 \(b^2\equiv0\) 不能代替返回生成元。对字面 832 位 \(C\)，均匀抽样命中非零模块元素的概率小于 \(2^{-415}\)。

### 奇赋值与分裂信息的边界

在 \(p\mid\kappa\)，两个正规化方程 \(W_+^2=\kappa\eta\) 和 \(W_-^2=-\kappa\eta\) 都是分歧二次方程，单看判别式指数或模 \(p\) 约化无法区分 \(p\equiv1,3\bmod4\)。若保留这**两个**方程，则在泛纤维中商 \(W_-/W_+\) 的平方为 \(-1\)，明确给出承载分裂信息的代数 \((\mathbb Z/\kappa)[i]\)。

因此读出 \(\kappa\) 后，原目标的剩余条件精确为
\[
\exists r:\ r^2\equiv-1\pmod\kappa.
\]
若给出 \(r\)，高斯 gcd \(\gcd_{\mathbb Z[i]}(\kappa,r+i)\) 的范数就是 \(\kappa\)，乘 \(m\) 即得原 \(C\) 的坐标。正规化保留了这个接口，但没有自动给出根。控制 \(65\) 和 \(161\) 都有零迹模块、各自的奇赋值核等于自身且同为 \(1\bmod8\)，前者有根 \(8\bmod65\)，后者在 \(7\) 处失败。另一个控制 \(4361=7^2\cdot89\) 的模块有七个元素，读出 \(\kappa=89\)，允许偶惯性幂并恢复 \((35,56)\)。

See `verify.py`.

复验通过，字面 \(\eta\bmod C^2\) 的 SHA-256 为 `f151180068990616e996b7163c164d213ddcbc82ace29007ab4503f18d9e9da1`。尚未取得 \(\mathcal H\) 的非零元素、原 \(C\) 的奇赋值惯性因子或整数两平方坐标。

Root independently replayed eta modulo C² and all module controls. The ratio of the two generic roots defines the separate étale Gaussian algebra; one cannot divide by the vanishing root inside the residue ring itself. No normalization generator, squarefree kernel or C decision is claimed.
