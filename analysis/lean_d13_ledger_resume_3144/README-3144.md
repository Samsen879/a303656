# D13 有限 stock 账本续接到 #3144

本补丁叠加于 D13-finite-stock-ledger-lean.patch 和 D13-stock-ledger-resume-3134.patch。继续使用原有 Lean 定理与已验前缀。

## 固定接缝

[固定 #3134](https://github.com/Samsen879/a303656/tree/0f81c20d82e22a3968e5248894e7a52bc52e26e3/analysis/d13_j9_post3129_nonunit97_mod173) 的收据 SHA-256 为 a5168a63c25a81e06c85a93084512eef09bfa18bcdb113909342366bee14d490。[固定 #3144](https://github.com/Samsen879/a303656/tree/b3031fab2bbddced4ebc673fb05d6ef6567f410f/analysis/d13_j9_post3134_mod227) 的发布运输清单绑定收据 SHA-256 129c92df28a566ff5a7d388d11a58309224e88c08af1c10421cb866c957c7cd9。提取器核验两份原始收据字节、前驱链、固定范围、有序四键摘要和完整双分量退休键。

#3144 从 (193,1)、(17,1)、(17,17)、(1,1) 依序承接，退休 (193,1)、(17,1)。有序余表为 (17,17)、(1,1)，摘要为 300c1753a58602e4b5f4aadd706f15c7f8c4fe7bc3585e96bc5f026a69ed1939。Lean 通过已验前缀和本步检查合成 18 阶段、36 个互不重复的退休键。

checkSealedStage 把提交阶段绑定到从固定字节独立提取的阶段。反控将 (17,1) 换成 (17,17) 并同步篡改输出。单纯的过滤结构检查会通过，固定收据绑定拒绝。另有调序、错范围、错收据、漏签名键和跳步控制。

## 未来终止接口

checkLastTwo 从这两个真实有序键开始。它拒绝留白、空续段、重用 #3144 阶段或只退休一键。若通过，terminal_signed_coverage 证明真正完成的阶段序列恰好退休上述两个签名键，各一次。close_after3144 还要求前缀和续段的逐键独立证书及其可靠性，所得排除只及固定初始 38 键。

本增量停在两键。真实 stock 证书的数学有效性及原候选到固定范围的对应仍是外部前提。没有重跑库存或 GCD。

## 冷复验

在空目录依次应用基线、#3134 增量和本增量，再运行 bash replay-3144.sh。脚本验证三组清单，在临时目录以 Lean 4.28.0 Std 冷编译，审计 34 项既有声明和 13 项新增声明。

可独立再生新增数据。先按公开运输说明恢复 #3144 的原 JSON，保留原始字节。

~~~sh
set -o pipefail
python3 -IB extract_frontier.py RECEIPT_3134 RECEIPT_3144 Native3134.lean |
  cmp NativeFourToTwo.lean -
~~~
