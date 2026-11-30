# Exact inert square content in the literal rank-seven projection lattice

原 rank‑7 的 \(C\) **仍是 UNKNOWN**。这次在原三平方见证的投影格上得到了一条精确的平方内容判据：**在惰性素数处，投影范数的 gcd 完全由输入向量已有的公因子决定。** 因此原始投影可以提取分裂块，却不能发现未知的偶次惰性块。字面 \(C\) 的最短投影基和两条对角向量均未提取到因子。转到算术包络后，得到无条件界
\[
\boxed{\quad g^2\mid C\ \Longrightarrow\ C/g^2\ge1121.\quad}
\]
这个界来自原分母及已知近邻范数的平方剩余条件，无需扩大试除。

### 投影商的精确灵敏度

设 \(n=x^2+y^2+z^2\) 为奇数，且 \(\gcd(z,n)=1\)。对整数正交向量 \(\ell=(u,v,w)\)，即 \(xu+yv+zw=0\)，令 \(S=u^2+v^2\)。有精确整数等式
\[
(xv-yu)^2+z^2(u^2+v^2+w^2)=nS.
\]
所以在这个构造中，提升平方后除以 \(n\) 得到的商就是投影范数 \(S\)，可以直接分析其 gcd。

设 \(p^e\parallel n\) 且 \(p\equiv3\pmod4\)。由于 \(-1\) 在模 \(p\) 下非平方，
\[
v_p(S)=2\min(v_p(u),v_p(v)).
\]
正交关系及 \(p\nmid z\) 说明这个最小值也是三个坐标的共同深度。于是
\[
v_p\bigl(\gcd(n,S)\bigr)
=\min\!\left(e,\,2v_p\bigl(\gcd(n,u,v,w)\bigr)\right).
\]
这覆盖整个投影格，与选基无关。若向量在模 \(n\) 下原始，命中的素因子只能分裂；一旦 gcd 非平凡，坐标比 \(u/v\) 就给出该块的 \(-1\) 根，可以提升到饱和块并做高斯 gcd。偶次惰性内容则必须已在输入向量中出现。

字面 \(C\) 的原见证满足 \(x\equiv887,\ y\equiv1940\pmod{2370}\)。投影格 \(xu+yv\equiv0\pmod{2370}\) 的一组基为
\[
(-10,40),\qquad(60,-3).
\]
两向量的行列式绝对值为 \(2370\)，正好等于投影格指标。其 Gram 数据为 \((1700,-720,3609)\)，因此最小非零投影范数为 \(1700\)。基和两条对角投影的范数是 \(1700,3609,3869,6749\)，与 \(C\) 的 gcd 全为 \(1\)。若想借这条路线携带一个惰性素数 \(p\)，投影范数至少要达到 \(1700p^2\)，且输入已含因子 \(p\)。

### 同一 \(C\) 的算术包络

设 \(C=g^2M\)。原稀疏表达式给出 \(C\equiv1\bmod8,\ C\equiv2\bmod3,\ C\equiv4\bmod5\)。因此 \(M\equiv41\) 或 \(89\bmod120\)。再用原分母和见证坐标中的三个固定素数 \(7,79,39929\)，有
\[
(M/p)=(C/p),\qquad p\in\{7,79,39929\}.
\]
在 \(1\le M\le1121\)，这两个等差类中过门的只有 \(401,1121\)。

原三平方见证还给出 \(N=C-2370^2>0\)，且 \(\gcd(C,N)=1\)。故 \(M\equiv(2370/g)^2\bmod N\)，必有 \((M/N)=+1\)，无需求 \(N\) 的因子。实算 \((401/N)=-1\)，排除 \(401\)。因此 \(g\le\lfloor\sqrt{C/1121}\rfloor\)。这个界没有断言 \(1121\) 是 \(C\) 的因子。


## Replay

Run `python3 -I -S -B replay.py`. Reconstructs the literal witness and lattice, checks exact local controls and the character exclusion leading to C/g²≥1121. This bound is not a factorization or a global norm decision.
