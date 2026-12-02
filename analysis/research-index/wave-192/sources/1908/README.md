# Factor every pairwise frozen H91 gcd into exact orbit branches

Three pairwise-coprime Integer gcd components account for same-root, reciprocal-root and cross-trace factors at all powers. A distance-only quartic controls cross-trace support, followed by at most two literal starting addresses per prime power. Root exact 3061²/³ and protected controls replayed. No tenth positive; independent audit queued.

**冻结 H91 的任意两个目标，其整数最大公因子可以精确拆成三部分。** 其中跨迹分支的全部公因子由一个只依赖两点距离的四次整数控制。对每个素数幂，给定距离后，跨迹分支最多出现在两个实际起始余类。原式复验在 \(3061^2\) 达到了这个上界，并用距离条件排除了该距离下的全部 \(3061^3\) 跨迹命中。

九个受保护整数正项、全部 47 个负门和 \(e=73\) 原否决已重跑。第十个受保护整数正项仍未知。

### 精确的两点公式

记 \(F_t=W(Z_{E+St})\)。对任意 \(t\ge0,\ d\ge1\)，令
\[
g=Sd,\qquad h=2E+S(2t+d),\qquad
C(x)=x^4-12322x^2+7921,\quad L=X_gX_h+89.
\]
则
\[
\boxed{\;
\gcd(F_t,F_{t+d})=
\gcd(F_t,Z_g)\,
\gcd(F_t,Z_h)\,
\frac{\gcd(|C(X_g)|,L)}{10}.
\;}
\]
三项两两互素。它们分别对应同一 Pell 根、互逆 Pell 根、以及不同迹分支。特别地，若 \(p^k\) 在跨迹分支同时整除两个目标，则 \(p^k\mid C(X_{Sd})\)，与起始参数 \(t\) 无关。反过来，只要再满足 \(X_{Sd}X_{2E+S(2t+d)}\equiv-89\bmod p^k\)，两端就确实同时命中。

**证明。** 写 \(n=E+St,\ m=n+Sd\)，并令 \(u=2X_{2n},\,v=2X_{2m}\)。原恒等式给出
\[
10000F_t=u^2+356u+49284.
\]
由 Pell 加减公式，
\[
5(F_{t+d}-F_t)=2Z_gZ_hL.
\]
冻结轨道上 \(2,3,5,11,23,89\) 均不整除 \(F_t\)。对任何共同素因子，\(Z_g,Z_h\) 不能同时为零，否则 \(Z_{2n}=0\)，从而 \(u=\pm2\)，与原四次式在这些点的取值矛盾。若 \(Z_g\) 或 \(Z_h\) 为零，则 \(v=u\bmod p\)。此时若再有 \(L=0\)，就会迫使 \(2u+356=0\)，进而 \(p\mid17600\)。因此，每个共同素因子只能落在三因子中的一项，且原差值恒等式保留其全部赋值。

对跨迹项，取 \(x=X_g,\ y=X_h\)。若 \(p^k\mid F_t,L\)，则 \(xy=-89\bmod p^k\)，且 \(v=-356-u\bmod p^k\)。由 \(uv=4(x^2+y^2-1)\)，得到
\[
x^2+y^2=12322,\qquad x^2y^2=7921\pmod{p^k}.
\]
这给出 \(C(x)=0\bmod p^k\)。反过来，若 \(C(x)=L=0\bmod p^k\) 且 \(p\ne2,5,89\)，则 \(x\) 是单位，上述两式倒推成立，故 \(u,v\) 都满足原迹二次式。冻结模 \(89\) 下 \(L\equiv90\)，没有例外。最后，\(X_g,X_h\equiv1\bmod8,25\)，所以 \(\gcd(C(X_g),L)\) 在 \(2,5\) 上各恰有一次赋值。这正是公式中的除数 \(10\)。

**起始地址上界。** 固定 \(d,p^k\) 后，跨迹项确定 \(X_h=-89/X_g\bmod p^k\)。若 \(X_h^2=1\bmod p\)，上述两式会迫使 \(p\mid4400\)，已排除。因此 \(250Z_h^2=X_h^2-1\) 至多有两个简单提升。实际地址 \(t\mapsto\gamma^{2E+Sd}(\gamma^{2S})^t\) 在模 \(p^k\) 的实际步长阶上单射，故最多两个起始余类。

### 实际冻结控制

| 素数幂 | 固定距离 \(d\) | 全部跨迹起始类 | 下一层 |
|---:|---:|---|---|
| \(3061\) | \(563\) | \(208,1445\bmod1531\) | \(C(X_{Sd})\equiv7707598\bmod3061^2\) |
| \(3061^2\) | \(1763149\) | \(1400105,1525353\bmod4686391\) | \(C(X_{Sd})\equiv7420819032\bmod3061^3\) |

第二行四个原目标的 \(3061\)-赋值都恰为二。第一行另有独立反控：\(t=0\) 时，距离四次式通过，但相位乘积 \(L\equiv1777\bmod3061\)，原 \(W\) 两端读数为 \(2599,1271\)。这说明距离条件本身不能代替实际相位条件。

### 离线复验

运行 `python3 pair.py h91_crossphase.py`。第二个文件是此前完整的标准库复验，入口先执行 9/47/e73 检查。新增部分复验原整数恒等式、三种取向、地址阶和全部表中读数。

Run `python3 -I -B pair.py h91_crossphase.py`. The second file is the pinned protected fixture replay.
