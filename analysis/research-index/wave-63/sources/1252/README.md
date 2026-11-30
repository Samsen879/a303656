# Classify all fixed rational-formula positives on the 47-protected Pell curve

同一条 \(D=2396217167350200\) 替代曲线现在有 **7 个指定正项和全部 47 条原负门**。从 #213 直接继承的六项是 \(0,5,17,18,26,29\)，加上本曲线已有的 \(+2\)。我也重跑了旧负门证书，\(e=73\) 仍满足 \(2t+73\equiv17108403\pmod{4259^2}\)。[原 #213](https://github.com/Samsen879/a303656/pull/213)

原十六正项中的其余九项
\[
1,4,8,9,10,13,16,20,25
\]
在这条曲线上**都不存在一对固定的有理函数坐标**，即使允许任意次数和分母。此结论也排除了用同一对有理函数覆盖受保护进程的任意无限子集。单个受保护指数上的整数表示仍待判定。

### 坐标与障碍

令 \(Z=2yw,\ U=w^2,\ t=500Z^4+180Z^2\)。六个继承项的坐标只用 \(Z\)，因此更换 Pell 系数后仍是原来的整数恒等式。

| 偏移 | 一对坐标 |
|---:|---|
| 0 | \(20Z^2-6Z,\ 10Z^2+12Z\) |
| 5 | \(20Z^2-4Z+2,\ 10Z^2+8Z+1\) |
| 17 | \(20Z^2+4,\ 10Z^2+1\) |
| 18 | \(20Z^2+3,\ 10Z^2+3\) |
| 26 | \(20Z^2+5,\ 10Z^2-1\) |
| 29 | \(20Z^2+2,\ 10Z^2+5\) |

对余下九项，把 \(y^2-Dw^2=1\) 写成
\[
y=\frac{1+Ds^2}{1-Ds^2},\qquad w=\frac{2s}{1-Ds^2}.
\]
逐项找到 \(p\equiv3\bmod4\) 和一个整数类 \(s\bmod p^2\)，使 \(v_p(t(s)+a)=1\)。这个类有无穷多个整数 \(s\)。若有固定有理函数坐标，可以取一个避开全部有限极点的 \(s\) 来特化。然而任意两个有理数的平方和若非零，在 \(p\equiv3\bmod4\) 处的赋值必为偶数。矛盾。若有理公式只声称在无穷多个受保护 Pell 点成立，清分母后得到的单变量多项式仍会有无穷多个零点，因此也必须是恒等式。

### 最短标准库复验



Replay both sides on the same family: `python3 -I -S -B verify_negative.py && python3 -I -S -B verify.py`. The nine excluded offsets concern fixed rational identities, not possible isolated protected integers.
