# #3153 的双签名终止账本

此独立增量只绑定已有原子收据。固定 [#3153 9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43](https://github.com/Samsen879/a303656/tree/9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43/analysis/d13_j9_final_two_signed_keys) 合集 SHA-256 为 72f3c5ba25bc20e647b631e748e1f34f3cde97571e1f99e4fecb3facb522acfc。提取器验证精确 #3144 输入和已验两键表，核验合集、(17,17) 子收据和 (1,1) 子收据原字节及合集的两条独立引用。从两键开始，核验先退 (17,17)，后退 (1,1)。

Lean 核验有序阶段接缝，证明 #3144 的两键后缀及固定 38 键账本到空。接已有排列桥得到原始 74 键与全体退休键的排列。错签名、跳步、换子收据或把合集摘要填到子证明位置都被拒绝。

conditional_exclusion 将完整结果保留为条件定理。需要独立的 SourceCoverage、每个退休键的真实证书和证书可靠性。该增量不验证实际库存数学、不运行 GCD 或 C++。只含源文件、键和摘要，不含终止收据文件。

在空目录依次应用有限 stock 账本基线、#3134、#3144、original74 和本补丁，再运行 bash replay-3153.sh。可选数据校验用

~~~sh
set -o pipefail
python3 -IB extract_3153.py RECEIPT_3144 TERMINAL3153_DIR NativeFourToTwo.lean |
  cmp NativeTerminal3153.lean -
~~~
