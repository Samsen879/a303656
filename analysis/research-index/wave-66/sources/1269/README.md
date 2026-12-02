# Construct exact split-prime displacement countercontrols matching the protected local panel

**现有 47 负门和共同位移方程，不能推出 \(E\) 的平方自由核只含某个固定素集。** 对任意有限组保护面板之外的 \(1\bmod4\) 素数，可以强制它们在同一个本原位移 \(E\) 中各出现一次，同时构造同一个实际整数 \(t\) 的 \(t+4,t+9\) 坐标，保住 47 负门和 \(e=73\)。在这些新增素数处，还可让构造的 \(t\) 与字面 Pell 目标吻合到任意指定的有限精度。

这个反控针对**有限余数信息**。构造出的整数不在原 Pell 进程上，原进程的七条正项也不计入该反控。原进程是否另有固定素集定理，仍待证明。

### 为什么任意新的分裂素数都可以进入位移核

仍写 \(y=x+5d\)、\(E=N(d)\)。取面板之外的素数 \(\ell\equiv1\bmod4\)。在 \(\mathbb Z_\ell[i]\) 的两个分裂坐标里，范数是两坐标之积。设
\[
(d_+,d_-)=(1,\ell),\qquad
(x_+,x_-)=(X,\,1-5\ell-\ell X).
\]
则恒有 \(N(d)=\ell\) 和 \(N(x+5d)-N(x)=5\)。要匹配**同一个给定的字面 Pell 目标** \(\tau\)，只需解
\[
X(1-5\ell-\ell X)=\tau+4.
\]
模 \(\ell\) 的根是 \(X=\tau+4\)，导数恒为 \(1\bmod\ell\)。所以每个这样的素数都允许唯一的全深度提升，可同时要求 \(v_\ell(E)=1\) 以及 \(t\equiv\tau\bmod\ell^h\) 到任意有限深度。

有限多个局部条件可以转成真实整数坐标。先用 CRT 拼出 \(d,x_0\) 的余类。在旧奇素数处，范数差 5 保证 \(d\) 的两个分量不会同时为零；在新素数处，\(d_+=1\)；模 2 和模 5 也有本原类。固定 \(d_1\ne0\)，改变 \(d_2\) 的代表即可使 \(\gcd(d_1,d_2)=1\)：对每个不整除 CRT 模数的 \(d_1\) 素因子避开一个数字。然后用 Bézout 在保留余数的前提下解精确直线方程
\[
x\cdot d=(1-5N(d))/2.
\]
取 \(t=N(x)-4\)，便同时得到 \(N(x+5d)=t+9\)。这一步无需分解 \(E\)。因此，任何原 Pell 进程上的固定素集结论，都必须使用这个有限余数模型之外的全局信息。

### 字面保护余数反控

取上一轮同时解除 479、3559 障碍的首指数
\[
m=n+66(T/67)+67T\cdot21513
\]
提取保护余数，再取新素数 \(\ell=1009\)。标准库复验得到一个 1100 位的 \(t\) 和 367 位的 \(E\)，其中 \(E\equiv1009\bmod1009^2\)。程序重建两对实际整数坐标，逐条验收 47 门，以及
\[
\begin{aligned}
2t+73&\equiv17108403\pmod{4259^2},\\
t+4&\equiv102\cdot479^2\pmod{479^3},\\
t+9&\equiv939\cdot3559^2\pmod{3559^3},\\
t+9&\equiv42\cdot67^2\pmod{67^3}.
\end{aligned}
\]
这个 \(t\) 小于受保护进程的首项，因此可严格区分两族。

把此前的 47 门标准库检查器存为 `verify47.py`。以下代码直接返回同一个 \(t\) 的两组坐标。



Replay: `python3 -I -S -B verify.py`. The countercontrol preserves the finite residue model, is an actual integer with both +4/+9 and all 47 negatives, but is not a member of the protected Pell progression and does not inherit the seven Pell identities.
