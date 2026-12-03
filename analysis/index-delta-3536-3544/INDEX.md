# A303656 十轮交付后的索引增量 · #3536–#3544

本增量接续 #3535 固定头 `af00a5999e262921ba62a1ee6ea33d4050857ef5`，
沿用 #367、#356、#693、#765–774 的原状态。以下八项均为独立草稿，
冻结主干仍为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。
本轮回读 41 个提交文件并核对八份清单。下文的完整冷复验均属已有证据。
[前序索引](https://github.com/Samsen879/a303656/blob/af00a5999e262921ba62a1ee6ea33d4050857ef5/analysis/index-delta-3532-3534/INDEX.md)

## R10 六份交付

| 轮次 | 草稿与固定头 | 核验范围与开放条件 |
|---|---|---|
| R10-01 | [#3537](https://github.com/Samsen879/a303656/tree/58e761cef65884f25ba12ed5bb2a0aa5fc7e1ce0/analysis/r10-01-variable-coefficient-d13-exclusion) `58e761cef65884f25ba12ed5bb2a0aa5fc7e1ce0` | 原 D13 母域中，排除每个 \(n\ge2\) 的指定本原系数格。有 \(s\ne0,\ r^2\ne s^2,\ (n-1)r-(n+1)s\equiv0\bmod P,\ |r|+|s|\le2K_{29}n\)。29 素数面板的前序复验给 662,549 个首见证，首缺口 \(662551\) 起由原整高度界排除。自然族 \((n+1)/(n-1)\) 在实际指定负圆源避开旧 \(1103/1000\) 的全部有符号幂。#3519 仅作对照。一般 SourceCoverage 及放宽有理域未闭。 |
| R10-02 | [#3542](https://github.com/Samsen879/a303656/tree/86182ce84185b1383a8d6238101a19df91be6f0e/analysis/r10-02-native-phase-3490-19120-coset3514) `86182ce84185b1383a8d6238101a19df91be6f0e` | 完整 146,417 位 \(U\)、两个有向端点和原库存式保留。新 F 奇商区间和 G 严格高度证书接 #3522 的四个旧向量，得 \(F:\tau\le3490,\ G:\tau\ge19120\)。有理 Jacobian 陪集 \(5726D_++\ker\kappa\) 的两个原整数纤维 \(F/3514,\ G/19096\) 均被排除。相对 #3522，仅 \(F/3514\) 需要新缩限，\(G/19096<19097\) 已被旧下界排除。#3528 仅用作奇阶对照。零相位与完整有理曲线交仍开放。 |
| R10-03 | [#3538](https://github.com/Samsen879/a303656/tree/55e3e3cc500edd7ac2386ce7993df203b491d323/analysis/r10-03-native-h91-four-integer-norm) `55e3e3cc500edd7ac2386ce7993df203b491d323` | 对每个真实冻结 \(u\)，用固定 \(\Delta\) 得到整数商及与共轭互素。实际 \(V_u\) 的实有理范数、原 \(N+25\) 的两平方表示、带 \(\epsilon=\pm1\) 的四整数模型逐点等价，并有精确整数输出。前序复验保留九正、47 负及 \(e=73\)，并核对 Gaussian gcd 反控。第十范数仍未知，额外数域次数和系数高度断言不入账。依赖 #3208 两份原源。 |
| R10-04 | [#3539](https://github.com/Samsen879/a303656/tree/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail) `4013e990f32da8448badf6bc0c9c74fcaa89aec9` | 两原相位 73、181 分别成立。在实际实起点和两个物理端点上，对 \(B_*(v)\le B\le D\) 的 \(b>B\) 负支持，合并同特征值的有符号系数后，原离散开频带 \(X^{1/6}<t<X^{3/8}\) 尾为 \(o(Ha_v)\)。同投影连续扣项依赖 #3517，原有限算子和全 cusp 均方来自 #3448、#3455。保留池有正负系数且物理乘子不恒消灭；逐窗下界及原 Boolean 结论仍缺。只有前序有限整数控制，无 Maass 特征值计算。 |
| R10-05 | [#3536](https://github.com/Samsen879/a303656/tree/836925fcd701228b11ccfadc9731c90cf5fc2ea4/analysis/r10-05-fresh-lr34-jr3-reduction) `836925fcd701228b11ccfadc9731c90cf5fc2ea4` | 原 70/42 Pell 轨道的每条真实非负指标进程，避开任意给定有限素数支撑，仍可令移位 34 有惰性奇赋值。负指标反射、完整矩阵周期及一／两点界承担无界证明。逐固定模数有 JR4 等价 JR3，后者是移位 2、6、10。固定有限全层菜单可删 \((2,2)\)，保留零残差成功及移位 28 两个原标签。任意模数 JR3、无限菜单删项和原猜想仍开放。 |
| R10-06 | [#3540](https://github.com/Samsen879/a303656/tree/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window) `9a78e5f3399be5d05f06c37ad9ba36d08a96295c` | 在所钉 physical head、raw-square、加权 AP 和 test-tail 前提下，对每个实数 \(X\ge2^{71682264748427796}\)，原整窗异常分数严格小于 \(224253923505229/10^{18}\)。完整分母 \(\lfloor2X\rfloor-\lfloor X\rfloor\)，两个物理端点、移位 28 双标签、62 带和 63 条尾约束均保留。前序冷证书有 27 项 PASS，短证书恢复 54 池及未舍入七项的单次上整。未重扫全部原 head 物理地址，未断言点态或全局 Pareto 完备。 |

## 三项续推

- **[#3541](https://github.com/Samsen879/a303656/tree/02d0e9ebe002dbcf87b0a8b276990dae519ba23f/analysis/jr3-shift6-479-two-root-certificate)**，`02d0e9ebe002dbcf87b0a8b276990dae519ba23f`。从 #3536 的原轨道出发，若 \(239\nmid k\)，每条 \(e+k\mathbb Z_{\ge0}\) 都有 \(j\le e+477k\) 使 \(v_{479}(n_j-6)=1\)，并沿相应完整周期保持。若 \(239\mid\operatorname{ord}_m(T)\)，这个素数在零返回类上为单位；该反控不排除其他素数。
- **[#3543](https://github.com/Samsen879/a303656/tree/fb4926999395df92fc1ebf6646d0a8d12ec1a91e/analysis/jr3-shift2-signed-trace-and-joint-26)**，`fb4926999395df92fc1ebf6646d0a8d12ec1a91e`。精确负迹转移有直接、反射两根，并区分冻结和可调赋值深度。原模 4 返回反控中，211 可给移位 34 精确深度 1，而移位 2 的命中全部是精确深度 2。正证书另取实际 \(k=\operatorname{ord}_m(T)\)，在 \(\gcd(k,53\cdot239)=1\) 时以 211 锁移位 2、用 #3541 的 479 锁移位 6、再用 #3536 在同一点令移位 34 失败，包含所有 2/3/5 光滑模数。本包尚未处理移位 10；该适用范围的后续收束见 #3544。

- **[#3544](https://github.com/Samsen879/a303656/tree/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns)**：当完整返回阶与 29、53、239 都互素时（包括所有 2/3/5 光滑模数），在同一条无限原返回进程上让移位 2、6、10、34 同时失败。59 的两根提升在已有 2/6 进程内锁住移位 10，再由 #3536 补 34。含上述坏因子的回返及原猜想仍开。

## 全窗口早窗比较

| 证书 | 每个实数 \(X\) 的下端 \(2^E\) 的指数 \(E\) | 严格上界 ppm |
|---|---:|---:|
| #3523 A-sharp | 71682264820174295 | 224.254626443762 |
| #3540 R10-06 | 71682264748427796 | 224.253923505229 |
| #3457 B | \((7/30)2^{77}\) | 224.201500981391 |

#3540 同时改善 #3523 的起点和上界，指数少 71,746,499，上界分子少 702,938,533 个 \(10^{-18}\) 单位。B 的起点更晚而 cap 更紧。此比较保留同一字面分母和实窗量词，历史极限与优先链条不变。
[固定 B 对照](https://github.com/Samsen879/a303656/tree/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths)

[可机读依赖图及最短复验命令](DELTA.json) · [逐文件精确读回](READBACK.tsv) · [本轮小检查](CHECKS.txt)
