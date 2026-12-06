# A303656 审计索引增量 · #3546–#3550

接续 [#3545 固定索引](https://github.com/Samsen879/a303656/blob/863deb5e2eced5f6af36010ace2ac143e83d5ebb/analysis/index-delta-3536-3544/INDEX.md)，头 `863deb5e2eced5f6af36010ace2ac143e83d5ebb`。五个新增条目均为基于冻结主干 `21ca85cc4eb2058ea165ceedabeb60425532a54d` 的开放草稿。#367、#356、#693、#765–774 沿用前序指针和状态。

## [#3546 Gap-24 对数阈值](https://github.com/Samsen879/a303656/tree/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail)

固定头 `9b8df23f62a2b172e35c97fa64afad0a18fb6490`。固定 C>0、0<ε≤1/100，所有充分大的实 X、各原实起点 Z∈[X/3,X]、相位 73 和 181 分别。H=C X^(2/3)，v=floor(X^(1/128))，D=v^29。对 (1+bitlength(v))^7≤B≤D 一致，原 b>B、保留全部允许 a 的几何绝对尾和开频带 X^(1/6)<t<X^(3/8) 的净离散尾均为 o(Ha_v)。

原窗双移位 Shiu–Cauchy 权覆盖 b₁b₂²≤X^(29/64)，正支撑留在绝对上界，常数谱为零，按 #3539 同投影扣项并保留双物理端点及边界原子。原 τ₃ 备用账为 log^12。

本轮核验。公布 Python 有限 CRT、端点、native 矩阵及账本回放逐字匹配，另算 Shiu 指数余量和归一化对数指数。原谱论输入沿用。

仍待解决。b≤(1+bitlength(v))^7 的有符号余池逐实窗下界、逐窗 Boolean、数值起点。

## [#3547 Pell 双根禁位 Lean 工具](https://github.com/Samsen879/a303656/tree/50de6b2b612bd9e2d025155ec7335ccd03150ca5/analysis/lean-two-forbidden-pell-59-479)

固定头 `50de6b2b612bd9e2d025155ec7335ccd03150ca5`。Lean Std 4.28.0。对 gcd(k,d)=gcd(p,d)=1、合法根地址和两个不同禁用数字，沿 e+kt 得 t≤2d−1 且性质沿 d,p 公倍数平移保持。p|k 时有 t<d。原根类 59/移位10 为 11→40、17→18（模29），479/移位6 为 10→328、228→150（模239），界为 e+57k、e+477k。

内核化 Bézout 命中、二进制模幂语义、带符号仿射 lifted clock 和精确深度一。Lean 官方提交 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b。

本轮核验。四个 #3541/#3544 源的内容哈希和已发布 25 条声明的公理输出读回。独立整数递推复算四根类全部相应高位及坏数字。本环境未执行 Lean 编译，源码交付的冷内核重建沿用。

仍待解决。未列根类的穷尽、跨素数联合回返及实际阶数条件的机械化、移位 34 与一般 JR4。

## [#3548 D13 f34 零相位奇分量必要门](https://github.com/Samsen879/a303656/tree/97bbab8012edd18c3a21ccbc563fe748a60f6bbe/analysis/d13-f34-zero-odd-component-saturation)

固定头 `97bbab8012edd18c3a21ccbc563fe748a60f6bbe`。完整 U（146417 位）的 f34、τ=0、v3(a)=22609、v3(b)=1、s=1、w=k≡1 mod96，保留原整数库存、Gaussian 逆向、L/t 两闭裁切。任何原点的 E1/E3 商像均在各已知有理线全饱和外，且其无扭商类在模 5/7/17/19 下各非零。依赖已知五锚，若有原点则两商各秩≥2、genus-5 Jacobian 秩≥7。

八有限格与扭约化证出线饱和的奇像为零，完整 45220 分量仍含 22610。度八推拉与交叉项为零证全 Jacobian 的双奇像是两个椭圆奇像直积。任一个全局椭圆奇像为真子群即足以排除该子槽。

本轮核验。以固定五源冷回放逐字匹配 receipt，另用直接配对剩余计数核对八格群阶及 9892 逆元。真库存局部 (2,2) 在两闭切内仍有模 11 非平方 2、7。

仍待解决。各全局奇像是否满、其余原零相位及共同原整数点、一般 D13 / SourceCoverage。

## [#3549 H91 原固定值局部次数判据](https://github.com/Samsen879/a303656/tree/f2538b26053cbdeecc53d18a5ce00294af55d7f7/analysis/h91-native-local-degree-odd-transfer)

固定头 `f2538b26053cbdeecc53d18a5ce00294af55d7f7`。对每个原冻结 u≥0，保留 V=W/[1621(10079·1439·90227)^2] 与 N+25=5Q₀V。在任意数域 F 有 r²−11s²=V 当且仅当对每个 p≡3 mod4 且 v_p(V) 奇及各 w|p，局部总次数 [F_w:Q_p] 为偶。

原钟保证 V≡11801 mod30360，本地未分歧二次范数门由 ef 奇偶决定；H=Q(√−11) 的奇相对次数不能抹去原障碍。对同一个 V，B₀ 与 Q(√3795) 同时可解等价于 Q 可解。原 e=73 保留。

本轮核验。全量短标准库回放逐字匹配，核对 #3208 原两生产源只读取常数，1907 的原深一无穷进程、独立深二及偶扩域反控。

仍待解决。H91 第十个原正见证、任何一般系数高度保证。

## [#3550 D13 f34 真库存同点 11-adic 门](https://github.com/Samsen879/a303656/tree/955694f0ffd06e8650890ed85ce531b0ef8b64e3/analysis/d13-f34-zero-p11-product)

固定头 `955694f0ffd06e8650890ed85ce531b0ef8b64e3`。先在 #3548 完整原支路以 r=uk 合成 A₀N 真因子并由两个 gcd 唯一恢复原因子；高层结论只在 k≡4,u≡1 mod11 同点子槽。D(r) 为 11-adic 平方当且仅当 r−ρ 为平方。固定 r 的当地可解允许选择当地 k，不证明任意指定 k 或 gcd 恢复的整数 k 可解。

保留两真实闭切、原根符号、库存及逆 Gaussian。11 中心顺次 4,92,939,7594,36876；其本身不可能来自原整点。10 个二位类及 5 个三位类排除，另有原 U 上的判别式互素门。普通平方为必要门，仍须回填真实 k²。

本轮核验。以固定五源短冷回放逐字匹配。另直接枚举原库存方程 mod121/1331 而非判别式筛，复得两层排除，直接在所选 r 槽核对 mod11^5 唯一中心。

仍待解决。选定槽剩余类、全 f34 零相位、D13 原整数点。

## 原全窗口前沿

这五项未增加全窗口数值点。对每个实数 \(X\ge 2^E\)，严格异常比例按 \(\lfloor2X\rfloor-\lfloor X\rfloor\) 归一化。

| 固定证书 | 指数 \(E\) | 严格上界（分母 \(10^{18}\)） |
|---|---:|---:|
| [#3540](https://github.com/Samsen879/a303656/tree/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window) | 71682264748427796 | 224253923505229 |
| [#3457](https://github.com/Samsen879/a303656/tree/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths) | \((7/30)2^{77}\) | 224201500981391 |

两点互不支配。#3540 仍同时支配 #3523。原逐点猜想、D13 一般覆盖、H91 第十原正见证和短窗低负支持池仍开放。未终结的网页 Pro 结果未入账。

参见 [依赖图](DELTA.json)、[逐文件读回](READBACK.tsv) 和 [复验收据](CHECKS.txt)。
