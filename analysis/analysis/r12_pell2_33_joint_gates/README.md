# Certify 33 joint negative gates for the integer Pell +2 family

**在同一个整数子进程上，原指派最多能认证 \(30/47\) 行，且这 30 行可以同时成立。保留上一轮的 \(103\) 替换，再加入两条新替换后，实际联合证书达到 \(33/47\)。** \(+2\) 的整数坐标、\(28224\mid t\)、原 \(e=73\) 和 \(e=9\) 的精确余数均保留。余下 14 行未证。

### 原面板的联合上限与达成

在上一轮的指数类 \(n=K+Hj\) 上，对 24 条指定大素数行逐一检查完整的模 \(p\) 单位周期。**17 条的原指定素数连整除相位都没有**，所以提高深度也不能用这些原指派认证它们。其余七条，加上 23 条固定小门，给出上限 30。

这 30 条不是分别可行的计数。以下五个条件共同给出一个实际整数子进程：
\[
j\equiv0\pmod3,\quad
j\equiv43\pmod{27473},\quad
j\equiv106\pmod{108811},\quad
j\equiv8\pmod{35297},\quad
j\equiv24\pmod{10063}.
\]
后四个依次加入原 \(e=13,41,53,81\) 门。复验还在这个**同一类**上逐项检查了 23 条固定小门。 [#213 冻结面板](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

### 两条新替换

只从小整数 \(Z\) 的行值取候选因子，再检验其与当前单位轨道的交集。到 \(Z=3\) 为止检查了 16 个候选行–素数对，得到：

| 负式 | 原指派 | 替换 | 新子进程上的模 \(p^2\) 余数 |
|---|---:|---:|---:|
| \(t+37\) | 2143 | 239，来自 \(Z=1\) 的 \(717=3\cdot239\) | \(239\cdot226\) |
| \(2t+37\) | 227 | 1187，来自 \(Z=3\) 的 \(84277=71\cdot1187\) | \(1187\cdot649\) |

加上先前 \(t+34\) 的 \(103\)，最终公共指数类为
\[
n=1776202894214605029591072187094433950599921752
  +10506256912702922159396711569052628046016814686520\,r,
\qquad r\ge0.
\]
其中原 \(e=73\) 仍为 \(4259\cdot4017\bmod4259^2\)。未证的是 \(t+36,t+40,t+41\)，以及 \(2t+e\) 中 \(e=1,5,17,25,29,45,49,61,65,85,89\) 的各行。

### 完整联合验收

与冻结的 `verify_nine.py` 同目录运行。代码先独立核验 17 条原指派在旧指数类上无模 \(p\) 根，再在新类上核验全部 33 条，不依赖发现过程。


Here the upper bound of 30 with original assignments is scoped to the incoming four-gate progression of #1236 (the variables K and H in the verifier). The verified strengthened progression checks all four exponent residues per newly constrained prime, not just its base point. The scoped upper bound with original assignments does not preclude 47 with replacement primes.

Replay with `python3 -I -S -B verify.py`. The second script is the frozen #213 input; its nine positives are not claimed for this alternative family.
