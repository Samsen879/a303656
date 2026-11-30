# Complete all 47 negative gates for one actual H91 shift-27 subprogression

Run with the frozen #213 verifier beside it. This follows #1211; it preserves all original unshifted gates separately.

**\(s=27\) 的 47 个平移负门已在同一个原生子进程上全部认证。** 取
\[
k=192202593880212558302
  +759393183556142237551901\,n,\qquad n\ge0,
\]
并令 \(T=t+27\)。该子进程包含于 \(k\equiv7\bmod41\)，因此保住 \(t+61\) 的 \(83\) 证书。原目标 \(t\) 的九正、47 负门和 \(e=73\) 也仍成立。**对平移后的 \(T\)，本轮完成的是负门。**

### 原来缺失的四行

| 平移负式 | 原目标写法 | 惰性素数 \(p\) | 模 \(p^2\) 的余数 |
|---|---|---:|---:|
| \(T+31\) | \(t+58\) | 2203 | \(2203\cdot410\) |
| \(T+37\) | \(t+64\) | 439 | \(439\cdot405\) |
| \(T+38\) | \(t+65\) | 1283 | \(1283\cdot1022\) |
| \(T+41\) | \(t+68\) | 1319 | \(1319\cdot962\) |

发现时只对这四行求迹二次式的候选根，再检验根是否落入**当时已保留**的子进程，最后加入模 \(p^2\) 的赋值一相位。发现阶段限定 \(p<10000\)。验收不依赖搜索过程：表中每个素数及 \(t+61\) 的 \(83\)，都直接验证了公共步长的单位幂在模 \(p^2\) 下为 \(1\)。

其余 11 个直接负门由二进保护或 \(v_3=1\) 认证，完整表在下方。31 个双倍负门统一满足 \(2T+e\equiv3\bmod4\)，其中包括**平移后**的 \(e=73\)。**原目标**的 \(e=73\) 另行复验为 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。

平移后还有两个可直接给坐标的正偏移：
\[
\begin{aligned}
T+2 &= (20Z^2+2)^2+(10Z^2+5)^2,\\
T+18 &= (20Z^2+6)^2+(10Z^2-3)^2.
\end{aligned}
\]
这是两个已证正项，未对平移后其余正偏移作判断。

### 完整验收

与 #213 冻结的 `verify_nine.py` 同目录运行。该文件先检查原九正和 47 负门。以下用独立的 \(\sqrt{10}\) 坐标幂算法核验平移证书。 [#213 冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

Run the [exact replay](verify.py) with the pinned inputs.

实跑确认 `16+31 negative`，原 \(e=73\) 的余数为 `17108403`。这完成了所选 \(s=27\) 的同一子进程负门证书。未写 GitHub。

## Follow-up: exact status of all sixteen required positive offsets

The certified shifted progression cannot realize H91. It violates the target's 28224 divisibility requirement independently, and thirteen required positive offsets have actual negative certificates, not merely missing witnesses.

在已认证 47 负门的 \(s=27\) 子进程上，16 个 H91 指定正偏移现在有 **2 个真正项、13 个真负项、1 个未判定项**。新增的关键证书是
\[
\boxed{v_{107}(T+25)=v_{107}(t+52)=1.}
\]
它实际上对整个原保护 \(t\) 轨道成立。唯一未判定的指定偏移是 \(T+26=t+53\)。

### 完整正偏移清单

令 \(T=t+27\)。原九个真正偏移在 \(T\) 下变为
\[
-27,-26,-22,-14,-11,-10,-9,-1,2.
\]
其中只有 \(2\) 属于 H91 的指定清单。此前已经得到的 \(t+45,t+50\) 则分别成为 \(T+18,T+23\)，其中只有 \(18\) 属于指定清单。 [H91 指定清单 #184](https://github.com/Samsen879/a303656/pull/184/files)

| \(T\) 的指定偏移 | 状态 | 证书 |
|---|---|---|
| \(2,18\) | 真正 | 下列整数坐标 |
| \(0,1,4,5,9,10,13,16,17\) | 真负 | 映回 #213 原直接负门 |
| \(8,20\) | 真负 | 分别为 \(t+35,t+47\)，均为 \(3\bmod4\) |
| \(25\) | 真负 | \(t+52\) 在 \(107\) 处赋值一 |
| \(29\) | 真负 | \(t+56\equiv7\bmod49\)，故 \(v_7=1\) |
| \(26\) | 未判定 | \(t+53\) |

两个真坐标为
\[
\begin{aligned}
T+2&=(20Z^2+2)^2+(10Z^2+5)^2,\\
T+18&=(20Z^2+6)^2+(10Z^2-3)^2.
\end{aligned}
\]

\(107\) 来自原步长 \(M\) 的已知因子。我直接核验了 \(\beta^M\equiv1\bmod107^2\) 及 \(t|_{k=0}\equiv5298\bmod107^2\)。加上 \(52\) 得 \(5350=107\cdot50\)，所以整个轨道的赋值恒为一。这是可移植的验收方法：对原步长支撑上的指定素数，先验单位周期，再验一枚非零的深度二余数，无需展开 Pell 坐标或扫描保护指数。

### 复验

与 #213 冻结的 `verify_nine.py` 同目录运行。脚本重放原九正、47 负门，并核验 \(s=27\) 子进程中五个专用素数证书及原 \(e=73\)。 [冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

```python
from math import isqrt
from runpy import run_path

s = run_path("verify_nine.py")
R, M, P = s["R"], s["M"], s["power"]
K, H = 192202593880212558302, 759393183556142237551901
A = {0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29}
assert K%41 == 7 and H%41 == 0

old = {a-27 for a in s["coordinates"](1,0)}
assert sorted(old) == [-27,-26,-22,-14,-11,-10,-9,-1,2]
assert 20**2+10**2 == 500
for a,b,c in ((2,2,5),(18,6,-3),(23,1,7)):
    assert b*b+c*c == 27+a and 2*(20*b+10*c) == 180
pos = A & (old | {18,23})

def tmod(k,q):
    y,w = P(R+M*k,q)
    Z = 2*y*w % q
    return (500*Z**4+180*Z*Z)%q

p = 107
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert P(M,p*p) == (1,0)
assert (tmod(0,p*p)+52)%(p*p) == p*50
assert P(M,49) == (1,0) and (tmod(0,49)+56)%49 == 7

neg = {a for a in A if a+27 in s["D"] or (a+27)%4==3}
neg |= {25,29}
assert pos == {2,18} and neg == A-{2,18,26}

for d,p,b in ((31,2203,410),(34,83,42),(37,439,405),
              (38,1283,1022),(41,1319,962)):
    assert P(M*H,p*p) == (1,0)
    assert (tmod(K,p*p)+27+d)%(p*p) == p*b
assert all((54+e)%4==3 for e in s["E"])
assert P(M*H,4259**2) == (1,0)
assert (2*tmod(K,4259**2)+73)%4259**2 == 4259*4017
print("positive", sorted(pos), "negative", sorted(neg),
      "unknown", sorted(A-pos-neg))
```

实跑得到 `positive [2, 18]`、13 个指定负项和 `unknown [26]`。这排除了 **\(s=27\) 这一子进程**作为完整 H91 实现；该平移的目标也不满足 #184 要求的 \(28224\mid T\)。原 H91 问题仍开放。
