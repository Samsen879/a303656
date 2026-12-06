# D13 有限 stock 账本续接到 #3134

这是有限账本补丁的源码增量。基线补丁 D13-finite-stock-ledger-lean.patch 的 SHA-256 是 bfd844e6703f6458c141217c6576eb1eaceac7ea0571b52783f80ed22057c84e。基线定理、检查器及原生数据源文件保持原样。

## 真实接缝

固定 [#3129 3ae033376562b42efa9d9826fa65db3a4591904d](https://github.com/Samsen879/a303656/tree/3ae033376562b42efa9d9826fa65db3a4591904d/analysis/d13_j9_post3124_two_stock_keys) 和 [#3134 0f81c20d82e22a3968e5248894e7a52bc52e26e3](https://github.com/Samsen879/a303656/tree/0f81c20d82e22a3968e5248894e7a52bc52e26e3/analysis/d13_j9_post3129_nonunit97_mod173)。恢复的原 JSON 哈希分别是 ae5d2f5dbd222c2a7595348ef465e33584ec1e357b115f787624754c3aabb192 和 a5168a63c25a81e06c85a93084512eef09bfa18bcdb113909342366bee14d490。

extract_3134.py 核对两份原始收据、已验 #3129 前缀源码、前驱链和固定相位、原 N 标识、高度与步长。#3134 承接的有序六键摘要是 3a09623916c64772767fe2ddbd51a3f3e89529623c7eb2357b13ef7d3931bb0f。真实退休键为 (97,1)、(97,17)，精确有序输出为 (193,1)、(17,1)、(17,17)、(1,1)。

native_prefix_join 使用已编译的 #3129 前缀定理及单步检查，构造 17 阶段的 38→4 结构结论。它的 34 个退休键无重复。漏掉或重复一条 97 记录、跳过 #3134、留白和伪造空表均由内核检查拒绝。

## 从当前四键继续

checked_ledger_append 接受已通过检查的前缀和从其精确有序输出开始的续段。续段可以有任意数量的阶段。每个位置须提供真实 Stage，带完整签名键、收据身份、原范围及真实输入输出。resolveStages 遇到任何 none 都拒绝整个续段。遗漏阶段后余键未清零也会失败。单独给出一个结构上合法的空表转移仍不足以通过 closeDraft，后者还需要每个退休键的独立检查。

下一次只需添加实际收据生成的数据与对应的独立证书，调用 close_after3134。它要求已验前缀的退休证书及其可靠性、从上述四键到空表的已验续段、以及续段证书的可靠性。结论仅涉及基线初始 38 键。当前没有封闭任何后续键，也未复算库存、原生 GCD 或 C++。结构核验与真实 stock 证书的可靠性分开。

## 冷复验

在空目录按顺序应用基线补丁与本增量，再运行 bash replay-3134.sh。脚本核对两个哈希清单并重编两套源码。可用 Elan 工具链标记或 LEAN 指定 4.28.0 release 二进制。冷审计覆盖 20 项基线和 14 项新增声明。

可用两份固定原收据重新生成这一步，而不重新读取历史收据。脚本还校验基线的 NativeLedgerData.lean。

~~~sh
set -o pipefail
python3 -IB extract_3134.py RECEIPT_3129 RECEIPT_3134 NativeLedgerData.lean |
  cmp Native3134.lean -
~~~
