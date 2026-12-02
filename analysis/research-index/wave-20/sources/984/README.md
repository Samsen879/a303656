# Exact equal-norm rotation factor circularity for the literal rank-seven Gram form

**原 rank‑7 的 \(C\) 仍是 UNKNOWN。** 本轮排除了整个“用已知 Gram 型的有理旋转生成等范数向量，再比较两根找因子”的构造路线：只要共同范数在模 \(C\) 下是单位，比较所给出的饱和因子，**恰好就是旋转参数已给出的因子**。此外，字面 \(C\) 的约化 Gram 型根本没有等范数的整幺模基。

### 等范数比较究竟提供什么

设 \(G=\left(\begin{smallmatrix}A&B\\ B&H\end{smallmatrix}\right)\) 正定，行列式为奇数 \(n\)，且 \(\gcd(A,n)=1\)。记 \(Q(v)=v^{\mathsf T}Gv\)、\(\ell(v)=Av_1+Bv_2\)。已知 \(\rho^2\equiv-A\pmod n\) 时，
\[
\left(\frac{\rho\,\ell(v)}A\right)^2\equiv-Q(v)\pmod n.
\]
所以等范数向量的确能给同一个数的两根，值得检验是否会产生非平凡分裂。

对整数向量 \(v,w\)，设 \(q=Q(v)=Q(w)\)、\(\gcd(q,n)=1\)、\(h=v^{\mathsf T}Gw\)、\(d=\det(v,w)\)。若 \(d\ne0\)，以互素整数 \(r,s\) 写
\[
\frac rs=\frac{q+h}{d}.
\]
这是将 \(v\) 送到 \(w\) 的有理旋转参数。比较同一平方的两根给出精确等式
\[
\boxed{\gcd(n,\ell(v)+\ell(w))=\gcd(n,r),\qquad
       \gcd(n,\ell(v)-\ell(w))=\frac n{\gcd(n,r)}.}
\]
两块互素。

证明只用两个恒等式。模 \(n\) 有 \(Aq\equiv\ell(v)^2\equiv\ell(w)^2\) 和 \(Ah\equiv\ell(v)\ell(w)\)，所以在每个 \(p^e\parallel n\) 上，两根只能同号或反号。另一方面，
\[
(q+h)(q-h)=n d^2.
\]
在反号支撑上，\(q-h\) 是 \(p\)-单位，故 \(v_p(q+h)=e+2v_p(d)\)。约分后 \(v_p(r)=e+v_p(d)\)，仍包含整个 \(p^e\)。在同号支撑上，\(q+h\) 是单位，故 \(p\nmid r\)。这给出两条等式。若 \(d=0\)，正定性迫使 \(w=\pm v\)，两 gcd 直接是 \(1,n\)。

因此，若从给定互素参数 \((r,s)\) 生成向量，**混合符号所需的真因子在生成前已经出现在 \(\gcd(n,r)\) 中**。该结论覆盖全体有理旋转，含清除分母和约分后的输入。若等范数向量来自独立的算术构造，公式仍可作为因子提取器。共同范数非单位时不在定理范围内，此时首先应直接检查 \(\gcd(q,n)\)。

### 字面 \(C\) 上的整基排除

复验 #925 的原 Gram 基得到 \(0<2|B|<A<H\)。由
\[
Q(x,y)\ \ge\ (A-|B|)x^2+(H-|B|)y^2
\]
可知唯一最短向量为 \(\pm(1,0)\)。若有行列式 \(-1\) 的整数等距，乘 \(-I\) 后可令其固定 \((1,0)\)，并把 \((0,1)\) 送到 \((k,-1)\)。保内积要求 \(Ak=2B\)，与严格约化不等式矛盾。等范数整幺模基的两列若可交换，就会给出这样的等距。因此 **所有行列式 \(\pm1\) 的等范数比较在字面型上都不存在**。

正控 \(65=1^2+8^2\) 给出块 \(5,13\)，且旋转参数的分子已经是 \(5\)。严格反控 \(161=7\cdot23\) 也能分出 \(7,23\)，但 \(v_7(161)=1\)，所以等范数分裂并不证明高斯范数。字面轨道的两个端点参数 \(r=1,C\) 已实算，只给 \((1,C)\) 和 \((C,1)\)。没有改变原 \(C\) 或写入 GitHub。


## Replay

Run `python3 -I -S -B replay.py`. This covers unit same-norm arithmetic, not arbitrary independent constructions or a nonunit common norm. The literal rank-seven C stays UNKNOWN.
