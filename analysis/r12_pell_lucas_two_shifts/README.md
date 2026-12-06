# Use an exact Lucas trace to control two missing shifts on the protected Pell family

在**替代七正曲线的原保护进程**上，找到了一个新的 Lucas 原始素因子证书：1483 排除 \(+4\) 的一整条子进程。另一个由同一迹多项式选出的素数 41，是 \(+8\) 在整条进程上的确切高斯范数因子。两项都在实际 Pell 指数上计算。

### 原生 \(+4\) 否决

沿用上一轮的共同指数
\[
m=m_0+Pr,\qquad
m_0=n+66(T/67)+67T\cdot21513,\qquad
P=67T\cdot479^2\cdot3559^2 .
\]
令 \(\delta=\gamma^4\)。模 1483，\(\delta\) 的阶恰为 \(371=7\cdot53\)。因此 1483 首次整除固定 Lucas 序列
\[
U_j=\frac{\delta^j-\delta^{-j}}{\delta-\delta^{-1}}
\]
的第 371 项。这里分母模 1483 可逆，且阶为奇数，所以 \(U_j\equiv0\) 当且仅当 \(371\mid j\)。

发现阶段使用了七阶迹多项式。若 \(V=\operatorname{Tr}(\delta^m)\)，则
\[
4D^2(t+4)=125(V-2)^2+180D(V-2)+16D^2.
\]
把右端与七阶迹多项式 \(V^3+V^2-2V-1\) 取结式，得到候选因子 1483。回到原进程，模 1483 的步长阶为 53，完整轨道只有 \(r=10\bmod53\) 命中。提升到平方模得到
\[
\frac{t(m_0+P(10+53u))+4}{1483}
\equiv430+431u\pmod{1483}.
\]
所以除 \(u\equiv319\bmod1483\) 外，这一根类全部有确切奇赋值一。特别地，
\[
\boxed{r\equiv10\pmod{78599}\quad\Longrightarrow\quad
t+4\equiv637690=1483\cdot430\pmod{1483^2}.}
\]
1483 是 \(3\bmod4\) 的素数，故此子进程没有 \(+4\) 两平方表示。它仍保留原七正、47 负和 \(e=73\)。\(r=0\) 给出严格反控，\(1483\nmid t+4\)，所以该素数无法排除整条父进程。

对 \(+8\)，同一七阶迹选出了 41。原进程上 \(\delta^m\equiv(7,5)\bmod41\)，等价于 \(50Z^2+9\equiv0\bmod41\)。由
\[
5(t+8)=(50Z^2+9)^2-41
\]
可知整条进程上 \(v_{41}(t+8)=1\)。因 \(41=5^2+4^2\) 且 \(v_2(t+8)=3\)，\(+8\) 精确归约到判断 \((t+8)/(8\cdot41)\) 是否为两平方和。该余因子仍未判定。

### 标准库复验

使用此前同一份 `verify47.py`。以下重建单位、复验结式因子、走完 53 个浅相位，并检查模 \(1483^2\) 的完整重复周期。



Replay: `python3 -I -S -B verify.py`. The exact 1483 obstruction concerns one progressional slice; the 41 norm factor concerns the full rephased progression. Neither yields a new positive.
