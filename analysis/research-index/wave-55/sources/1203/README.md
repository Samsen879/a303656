# Reduce finite protected +10 coverage to a strict torus Wieferich class

This certifies the exact progression multiplier factorization and uses triangular CRT noncoverage from [#1201](https://github.com/Samsen879/a303656/pull/1201). A torus Wieferich prime alone is insufficient; a reachable class must have a strictly smaller odd valuation than the lifting depth. The locked controls do not show that such an original-step prime exists.

**原保护子进程的 \(p\mid V\) 路径已完整排除。** 对 \(k=20487+27532j\)、\(m=W+Vj\)，其中 \(V=27532M\)，我认证了 \(V\) 的全部 54 个不同素因子，无未知余因子。其 41 个高斯惰性素因子在整条子进程上都满足 \(p\nmid t+10\)。因此，若有限惰性面板能统一覆盖，必须使用一个 \(p\nmid V\) 的环面 Wieferich 素数，并在某个原生周期类上通过下述严格的 Taylor 奇赋值门。

### \(p\mid V\) 的完整审计

- **30 个**是 #213 的原保护素数。24 个赋值一门给出 \(ct+d\equiv0\bmod p\)，而 \(p\nmid10c-d\)。六个固定素数处 \(t\equiv0\bmod p\)。所以 \(t+10\) 都是单位。
- **6 个**由 \((31/p)=-1\) 排除，分别是 \(47,67,71,107,131,6883\)。
- **剩余 5 个**是 \(43,83,179,239,263\)。除 \(83\) 外，\(\rho^V\equiv1\bmod p\)，直接算得 \(t+10\) 的余数依次为 \(10,10,212,10\)。对 \(83\)，步长阶为 \(41\)，两个候选迹 \(26,33\) 的 \(\tau_{41}\) 值为 \(26,50\)，均不等于原生相位 \(2\)。

这里的 \(43\) 用直接模值处理，包含了不满足一般简单迹根假设的边界。冻结检查器同时重放原九正和全部 47 负门。 [#213 冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

### \(p\nmid V\) 的严格等价

写 \(\rho=\beta^4\)，\(B_p=p-(10/p)\)，\(L_p=\operatorname{ord}_p(\rho)\)，\(h=L_p/\gcd(L_p,V)\)。对好惰性素数 \(p\nmid 2\cdot3\cdot5\cdot31\cdot43\)，且 \(p\nmid V\)，有
\[
\delta=v_p(\rho^{Vh}-1)=v_p(\rho^{L_p}-1)=v_p(\rho^{B_p}-1).
\]
第一步的指数倍数 \(V/\gcd(L_p,V)\) 与 \(p\) 互素，第二步的倍数 \(B_p/L_p\) 也与 \(p\) 互素。因此 **\(\delta\ge2\) 恰好是 \(\rho^{B_p}\equiv1\bmod p^2\) 的环面 Wieferich 条件**。

在模 \(p\) 激活的类 \(j=a+hn\) 上，令 \(F(n)=t+10\)。迹根简单，且对应环面点不为 \(\pm1\)，故步长的首个非零切向系数在 \(F\) 中保持为单位。具体地，若 \(b\) 为 \(p\)-单位，
\[
F(n+p^r b)-F(n)\equiv p^{\delta+r}\,b\,c\pmod{p^{\delta+r+1}},
\qquad c\in\mathbb Z_p^\times.
\]
若 \(v_p(F(0))<\delta\)，赋值恒定。若 \(v_p(F(0))\ge\delta\)，逐位提升给出唯一根 \(\alpha\)，且 \(v_p(F(n))=\delta+v_p(n-\alpha)\)，两种奇偶都实现。因此该类**永久为奇**当且仅当
\[
0<v_p(F(0))<\delta,\qquad v_p(F(0))\text{ 为奇数}.
\]
这比 Wieferich 条件本身严格。当前没有认证原生成元在 \(p\nmid V\) 处存在这样的类。

用已知 \(55171\) 锁作受控对照。原生成元的 \(\delta=1\)。只在对照中换成 \(\rho^{55171}\)，物理上即在同一保护轨道把步长额外乘 \(55171\)，得到 \(\delta=2\)。从 \(j=351\) 出发恒为赋值一。从 \(j=351+1061\cdot17834\) 出发，初始为赋值二，移动 \(1061\cdot55171\cdot1160\) 后实际达到赋值三。两例共享异常升阶，只有第一例满足永久奇门。这个对照没有把新的生成元当作原生成元的 Wieferich 证据。

### 独立复验

The [exact verifier](verify.py) runs with the frozen #213 verifier beside it.

实跑通过。结论限于原保护子进程上的有限素数覆盖；逃逸仍需整数范数证书。未写 GitHub。
