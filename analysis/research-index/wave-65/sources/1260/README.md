# Reduce the same-integer +4 and +9 norm problem to a reconstructible discriminant

把 \(+4\) 和 \(+9\) 合成了一个**整数判别式，且命中后可以无分解恢复同一 \(t\) 的两对坐标**。在上一轮的受保护共同子进程上，这个判据还把位移平方限制到一个明确的同余类。尚未找到满足判别式的受保护指数，正项计数不变。

### 同一 \(t\) 的精确判据

令 \(t=500Z^4+180Z^2\)。则 \(t+4,t+9\) 同时是两个整数平方之和，当且仅当存在正奇数 \(E\)，使
\[
\boxed{E(t+4)-\left(\frac{1-5E}{2}\right)^2=k^2,\qquad k\in\mathbb Z.}
\]

要证明必要性，把两组坐标写成高斯整数 \(x,y\)。两者的范数模 5 均为 4，因此 \(y/x\bmod5\) 属于范数一群。该群恰由四个高斯单位的像组成。旋转 \(y\) 后可取 \(y=x+5d\)。令 \(E=N(d)\)，则范数差 5 给出
\[
2\operatorname{Re}(x\bar d)+5E=1.
\]
这同时推出 \(E\) 为奇数、\(d\) 的两个坐标互素，以及上面的判别式。

反过来，设 \(f=(1-5E)/2\)。因 \(\gcd(f,E)=1\)，可取 \(r=k/f\bmod E\)，且 \(r^2=-1\bmod E\)。在 \(\mathbb Z[i]\) 中计算
\[
g=\gcd(E,r-i).
\]
理想 \((E,r-i)\) 是代入 \(i\mapsto r\) 的核，指数为 \(E\)，所以 \(N(g)=E\)。又有 \(g\mid f+ik\)。于是
\[
x=(f+ik)/g,\qquad y=x+5\bar g
\]
是所需的整数坐标。这个过程只用高斯欧几里得算法。

### 受保护子进程上的整族限制

沿用上一轮同时通过 67、479、3559 的共同类。因为 \(t+4\) 在 479 处为赋值二，479 必须整除 \(x\) 的两个坐标。同理，67 和 3559 必须整除 \(y\) 的两个坐标。再用 \(64\mid t\) 和 \(3^4\mid t\)，由同一个等式 \(y=x+5d\) 得到
\[
E\equiv1\pmod{12},\qquad
5E\equiv-1\pmod{67},\quad
5E\equiv-1\pmod{3559},\quad
5E\equiv1\pmod{479}.
\]
因此任何共同整数见证都必须满足
\[
\boxed{E\equiv256670809\pmod{1370627844},\qquad
342656961\mid k.}
\]
第二个条件来自 \(k=\operatorname{Im}(x\bar d)\) 与 \(y=x+5d\)：在 \(x\) 或 \(y\) 的任一强制公因子处，\(x\bar d\) 的虚部为零。这里 \(342656961=3\cdot67\cdot3559\cdot479\)。

等价地，可在这条受保护进程上直接求一条整数曲线的点：
\[
4(342656961)^2j^2
=2000EZ^4+720EZ^2-(E-1)(25E-1)
\]
并附上上述 \(E\) 同余。特别地，所有 \(E<256670809\) 的对齐位移均被排除，即 \(|d|>16020\)。另有一个独立的退化反控：即使去掉保护门，\(E=1\) 对任何非零整数 \(Z\) 都失败，因为此时要求 \(5Z^2(25Z^2+9)\) 为平方，而它的 5 进赋值为奇数。

### 最短复验

正控用同一个四次式的 \(Z=6\)，但不属于受保护 Pell 进程。程序从 \(t,E\) 恢复两对坐标，并复验位移同余。



Reproduce `python3 -I -S -B verify_rephase.py && python3 -I -S -B verify.py`. The positive coordinates replay is a separate control (not a protected Pell point).
