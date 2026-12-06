# Periodic-prefix convolution with constant (1+sqrt(2))/2

Independent reusable lemma for any finite additive group and two periodic lists of distinct states. Used here in exactly two whole-window cycle terms. Exact antecedent #2522 head 1290a63049479107becce46ea919f0506308a8c4. No pointwise conclusion.

Run `python3 -I -B replay_L20_cycle.py --controls`; then run the full replay against the frozen index as shown below. The controls are not used to justify global validity.

**固定 \(X\ge 2^{2^{30}}\)，物理矩候选上界从 \(16.2739\%\) 降至 \(14.6596\%\)。** 这次证明了真实循环前缀的平方卷积常数可取 \((1+\sqrt2)/2\)，并在原整窗证明的两处循环付款中使用它。两套标尺均完成全量重放。根线程已跑完整两套标尺。

| 付款或上界分子 | 原分层证书 | 新循环常数 |
|---|---:|---:|
| 光滑遗漏主行，含原尾项和粗尾付款 | `86230013081226485` | `83765608621812510` |
| 保留导子前缀平方 | `70056003080970959` | `56377816883597931` |
| 安全矩整窗分子 | `162771122972403193` | `146628532315616190` |
| 物理矩整窗分子 | `162739005249764162` | **`146596414592977160`** |

各行以 \(10^{18}\) 为刻度。物理上界降 **1.614259 个百分点**。完整 \(Q,Q_I\)、全尾输入 `1161265482257150324`（\(10^{-24}\) 刻度）、signed 终段和 AP 余量均保留。标签重数及两端 \(X-\sigma,2X-\sigma\) 沿用原计数，分母仍是 \(\lfloor2X\rfloor-\lfloor X\rfloor\)。

### 真实循环前缀的通用不等式

设有限加法群上的两个循环分别有 \(a,b\) 个互异状态，\(a\le b\)。\(P,Q\) 是全循环均匀律，\(\mu,\nu\) 是沿各自循环取任意正整数长度的前缀律。用计数二范数，记
\[
D_1=\|\mu-P\|_2^2,\quad D_2=\|\nu-Q\|_2^2,\quad
D=\|\mu*\nu-P*Q\|_2^2 .
\]
则
\[
\boxed{D\le \kappa(D_1+D_2),\qquad \kappa=\frac{1+\sqrt2}{2}.}
\]

令 \(r=a/b,\ x=aD_1,\ y=aD_2,\ s=x+y\)。对两个均匀循环的加法纤维做条件 Jensen。因 \(P*Q\le1/b\)，原有限振幅估计给出 \(aD\le rx+y+xy\)。

若一轴已走完至少一圈，设余段占周期的比例为 \(u\)。该轴的归一化平方误差至多 \(u(1-u)/(1+u)^2\le1/8\)，最后一个不等式等价于 \((3u-1)^2\ge0\)。所以 \(\min(x,y)\le1/8\)，Jensen 界已给出 \(aD\le(9/8)s\)。若两轴都未走完一圈且 \(s\le s_0=2\sqrt2-2\)，则 \(aD\le s+s^2/4\le\kappa s\)。

剩下两轴都未走完且 \(s\ge s_0\)。两条前缀均为各自子集上的均匀律，其卷积逐点至多是 \(P*Q\) 的 \(\mathcal M=(1+x)(r+y)/r\) 倍。于是展开平方时，交叉内积至少为 \(\|\mu*\nu\|_2^2/\mathcal M\)。若 \(\mathcal M\le2\)，立即有 \(aD\le r\le1=\kappa s_0\)。否则令 \(\alpha=\min(1+x,r+y)\)，\(H=1+r+s\)。由 Young 不等式，
\[
aD\le r+\alpha-\frac{2r}{H-\alpha}
\le r+\frac H2-\frac{4r}{H}.
\]
第二步使用 \(\alpha\le H/2\) 及 \(H/2\ge\sqrt{2r}\)，因此中间表达式随 \(\alpha\) 递增。末式关于 \(r\in[0,1]\) 凸，只需看两端。\(r=0\) 给 \((1+s)/2\)，\(r=1\) 给 \(2+s/2-4/(2+s)\)。两者在 \(s_0\) 处均至多为 1，之后导数至多为 1，故均至多为 \(\kappa s\)。

有瞬态时，各轴先写成循环前缀与瞬态的精确混合。循环偏差乘循环质量后，其平方至多为该轴的完整平方偏差。展开两轴混合，其余项的总质量至多 \(e_3/L_3+e_5/L_5\)，仍用原 \(\sqrt2\) 瞬态付款。若某轴长度尚不足以进入循环，其瞬态付款已覆盖整个差。证明在每个完整模数上成立，保留跨素数坐标的共享指数。参见定理索引 #787 的 Wave 308。

因此光滑遗漏循环项可把 \(3/2\) 换成定向上包 `1207107/10^6`。保留导子行的 \(\Phi\) 已按两倍轴误差定义，故将根号内的 \(3\Phi/4\) 换成 `1207107*Phi/(2*10^6)`。原瞬态、粗尾及所有 signed 付款照付。精确有限控制检查了模数 \(2\) 至 64 的 **4,661** 个原生周期前缀对，并用字面模幂核对瞬态混合恒等式。所扫平方比的最大值恰为 1。该有限控制不决定所有原生导子的最优常数。



    python3 -I -B replay_L20_cycle.py replay_L20_ranked.py replay_L20_prefix.py replay_L20.py /path/to/research-index
