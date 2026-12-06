# Native H91 companion units and two exact forbidden slopes per phase

The two units are taken on one actual matched root at one physical depth. The fixed certificates remove only their two specified neighboring relations and the stated necessary low-order situations. This is not a claim of whole-block absence, independent spectral pairing, or H_B resolution. The included replay obtains all twelve literal fixed norms and tests the original physical row modulo them, without materializing that row.

**私有谱归一化给出了第二个实际 \(d\) 阶单位。** 用它和原相位单位 \(w_i\)，可以精确恢复两条谱的库存部分，并剔除一族线性关系。另有十二个固定范数证书，排除了每个字面块、每个原相位中的两个联合关系；这两个关系若成立，\(w_i\) 本来会有完整 \(d\) 阶，所以此前的低阶排除无法处理它们。原全顶支撑和 \(H_B\) 仍未知。

### 两个单位恢复同根、同深度的库存

沿用原共同深度 \(p^k\) 和字面原点方向，设 \(m=5^a\)、\(n=11\)、\(x=\alpha_1^m\)、\(y=\alpha_2^n\)、\(G_0=\lambda^{1152}\)，以及
\[
w_i=xyG_0^{-s_i},\qquad (s_1,s_2,s_4)=(-2,4,1).
\]
在实际相位 \(i\)，\(w_i^d=1\bmod p^k\)。取下表中的 \(v_a,c_a,h_a\)：

| 块 \(a\) | \(v_a\) | \(c_a=mv_a\) | \(h_a=11-c_a\) |
|---|---:|---:|---:|
| 1 | 4 | 20 | \(-9\) |
| 2 | \(-1\) | \(-25\) | 36 |

原始单位 \(\alpha_1\alpha_2^{v_a}\) 的两个私有部分恰为 \(m,11\)。去掉它们，再用原相位归一化，得到
\[
B_i=(\alpha_1\alpha_2^{v_a})^{11m}G_0^{-c_as_i}.
\]
选择 \(c_a\equiv11\bmod9\) 使九阶部分也由原相位消掉。具体地，
\[
B_i=x^{h_a}w_i^{c_a},\qquad
x^{h_a}=B_iw_i^{-c_a},\qquad
y^{h_a}=G_0^{s_i h_a}w_i^{11}/B_i .
\]
这些等式在同一个 \(p^k\) 上成立。两条右端都是 \(d\) 阶单位，取 \(h_a/9\) 模 \(d\) 的逆次幂即可恢复 \(x^9,y^9\)。

因此，对每个 \(q\mid d\)，令 \(W_q=w_i^{d/q}\)、\(B_q=B_i^{d/q}\)，两条谱的满库存条件恰为
\[
B_q\ne W_q^{c_a},
\qquad B_q\ne (G_0^{s_i h_a})^{d/q}W_q^{11}\pmod p.
\]
若 \(w_i\) 缺少 \(q\)，伴随单位必须避开两个不同的值。特别地，若 \(B_i=w_i^j\)，则真实全顶必有 \(\operatorname{ord}(w_i)=d\) 且 \(\gcd(j-c_a,d)=1\)。例如字面库存含 13，所以第一块的 \(j\equiv7\bmod13\)、第二块的 \(j\equiv1\bmod13\) 全部排除。

### 两个通过阶条件的联合关系也被排除

取 \(e=\pm1\)。若 \(B_i=w_i^{c_a+e}\)，则 \(w_i=x^{e h_a}\)，故
\[
x^{1-e h_a}y=G_0^{s_i}.
\]
对每个 \((a,i,e)\)，在原二次迹环中取
\[
X=D_{m|1-e h_a|}(T),\qquad Y=D_{11}(-356-T),\qquad
C=D_{1152|s_i|}(38).
\]
上述关系会使 \(C^2-XYC+X^2+Y^2-4\) 在同一有序根上消失。其范数 \(M\) 是固定整数。**十二次精确计算均给出**
\[
\gcd\bigl(M,D_{15gd}(38)-1\bigr)=1.
\]
所以两个邻近斜率都被实际算术排除。模 \(p\) 的相等在两个 \(d\) 阶单位间会唯一提升到共同深度，故这里没有丢掉高层。

原生对照用负签名深度一素数 \(8566145281\) 和字面 \(E\)。按其真实谱阶归约，得到相位 4，\(w=1983847934\) 的阶恰为 \(1073\)。两种伴随公式给出 \(4371684102=w^{479}\)、\(4746176770=w^{285}\)，两者也都有阶 \(1073\)。斜率通过库存必要条件，且都避开被排除的两个邻值。该对照的原始谱阶与字面全顶不同。


Run `python3 -I -B check.py`.
