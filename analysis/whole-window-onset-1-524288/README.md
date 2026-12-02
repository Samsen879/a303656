# A303656 density: split-domain low Euler factors and L=2^-19

 \(L=2^{-19}\)

同一 \(h\)-Abel 和在 \(Z=2^{27}\) 的分段 AP 输入下通过全重放。对每个实数 \(X\ge2^{2^{31}}\)，以字面分母 \(\lfloor2X\rfloor-\lfloor X\rfloor\) 计算的整窗异常比例严格低于下表分子除以 \(10^{18}\)。完整 \(Q,Q_I\)、实际标签重数和两个物理端点均保留。

| 项 | 安全矩 | 物理矩 |
|---|---:|---:|
| 扫至 \(Z\) 的低段付款 | `40030362336800` | `25806107023654` |
| 整窗一次取整付款 | `98986124660320984` | `98961807835546309` |
| 最终分子 | **`99210326245327394`** | **`99186009420552719`** |

全尾付款是 `619741376420373928` 个 \(10^{-24}\) 单位。物理矩上界约为 **9.9186%**，起点更早、上界更宽。

将下列完整驱动保存为 `replay_L19.py`，运行 `python3 -B replay_L19.py /path/to/analysis/research-index`。本地镜像对应 [Wave 314 底本](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-314/sources/2478/replay.py) 所在的 `a303656-codex-audit/updates`。驱动默认执行全部阶段，内部校验底本及依赖哈希。下面原样重放的驱动 SHA-256 为 `c5faa6bdde459556d37f0b5dd3300b4a95ba86a7cdb4852c8f36b6dd1d07de51`。


The earlier mh-bucket payment at this same onset is looser. Here we use the proved h-only Abel approach of [#2509](https://github.com/Samsen879/a303656/pull/2509), absorbing the logarithm through monotonicity in a before applying the h-bin capacity. The rate is an upper density, not a pointwise theorem.


## Explicit window domain, independently checked

Set Z=2^27, H3=40000, H5=10000, T=4800162889, z=log Z, and v=log T. Use [BMOR Corollary 1.7](https://arxiv.org/pdf/1802.00085#page=7) for the two mod-four classes on [Z,T), with theta coefficient c_-=3/125, and [Theorem 1.2's modulus-four row](https://arxiv.org/pdf/1802.00085#page=5) on [T,infinity) with the outward constant c_+=1/2000>0.0004822. Partial summation from Z, retaining both signed endpoints of the boundary term, bounds the log error of the squared Euler factors by

    2*[c_-*(1/z+3/(2*z^2))-(c_--c_+)*(1/v+1/(2*v^2))] < 1/1600.

Including the first eight genuine inert square factors, the guarded bounds are C1²<.602 log Z, C3²<(4/3) log Z, and W0²<7.60 log Z, with the scalar using 7.61. The ordinary slope bound 1±.0027 follows from the two classes and the prime 2. For psi minus theta, separate the squares, cubes, and remaining powers; the uniform bound theta(x)<1.02x is [Rosser–Schoenfeld Theorem 9](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=8). This gives psi(Z)<1.003Z. The ordinary, split and inert reservoir support payments are .09, .061, and .0566; the signed terminal is Z and only actual new inert support remains above it. The true retained v5 and v17 are 11,6; any replay text mentioning the older pair 26,14 labels a separate native positive control.

For the h-only off-diagonal tail the derivative sign is explicit: the derivative of (log a+3)a^(-2/3) has negative numerator 1-(2/3)(log a+3) on a≥1. Bounding m≥a≥H3 absorbs the log before using the actual h-clock; then the joint-order capacity at the right end of each dyadic bin is valid verbatim from #2509. The 3/p component retains the negative Abel boundary, giving sum_{p>Z}(log p)/p²<(1+3*.0027)/Z. High powers use the independent full-L3 theorem in its original domain (H3≥35801 and sqrt Z>7481). These are sums over the same collision modulo the full cofactor, not products of marginal probabilities.

The latest exact source and log report the safe bound 9.9210326245327394% and the physical-moment bound 9.9186009420552719%, both for every real X≥2^(2^31). Later certificates give smaller caps on their own ranges. This is not a pointwise result.
